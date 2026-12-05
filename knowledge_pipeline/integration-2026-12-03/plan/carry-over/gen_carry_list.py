#!/usr/bin/env python3 -I
"""Generate the v1 -> v2 carry list from the research ledger, by rule. Stdlib only; reads the ledger READ-ONLY.

Run:  python3 -I gen_carry_list.py [--ledger PATH] [--out DIR]
Output: carry_list.json (rows + summary + source fingerprint) and carry_list.csv (one line per row), plus a summary on stdout.

Selection rules (a row is selected when ANY holds; every reason is recorded on the row):
  decision        every `decision` line
  status-note     every `note` whose text matches (case-insensitive) STATUS_RX
  verdict         every `verdict` line (kind verdict; it has no free text, so the row text is composed from its fields); result fail -> carry-negative, else carry-fact
  open-block      every `block` line of a task whose replayed final status is open (ready), in_progress or blocked
  engine-card     every `note` with an `engine` object
  measure         every `note` with `measures`
  rule-mode       every `decision` with `rule`/`mode`
  focus           every `focus` line
Voids: a LATER line whose text names this row's line id (L<n>, whole token) together with `withdraw` or `supersed`.
  precision "near" = the id sits within NEAR chars of such a word; "far" = named in the same line only.
Classes (first match wins): rule-mode; near-voided -> carry-negative; carry-decision (decision, focus);
  engine-card; measure; carry-open-ask (latest block of a still-blocked task); carry-negative (a negative status word);
  carry-fact (only SCORE / PASS style words, or an earlier block).
  A verdict line with result fail, and any line with MISS / MISSED, is a negative. The generator ASSERTS that no carry-fact row holds a negative signal,
  so `carry_apply.py --tier core` (which skips carry-fact rows) can never skip a negative.
Task ids and ids are never invented: the highest v1 ids are read from the ledger and new ids are proposed above them.
"""
import csv, hashlib, json, os, re, sys, argparse, collections

STATUS_RX = re.compile(r'SCORE|FAIL|PASS|WITHDRAWN|supersed|PROVISIONAL|NOT decided|no gain|at chance', re.I)
NEGATIVE_RX = re.compile(r'FAIL|WITHDRAWN|supersed|PROVISIONAL|NOT decided|no gain|at chance', re.I)
# MISS / MISSED: the ledger's word for a prediction that missed its range. Case-sensitive on purpose (the ledger writes it in capitals;
# lower-case "miss" / "missing" are ordinary words). A line with MISS is selected AND is a negative (review G P1-9).
MISS_RX = re.compile(r'\bMISS(?:ED)?\b')
VOID_RX = re.compile(r'withdraw|supersed', re.I)
LTOKEN = re.compile(r'(?<![A-Za-z0-9])L(\d+)(?![0-9])')
NEAR = 80
OPEN_STATUSES = {'ready', 'in_progress', 'blocked'}
DEFAULT_LEDGER = '/workspace/knowledge_pipeline/.ledger/ledger.jsonl'


def load(path):
    with open(path, 'rb') as f:
        raw = f.read()
    rows = [json.loads(x) for x in raw.decode('utf8').split('\n') if x]
    return rows, hashlib.sha256(raw).hexdigest()


def replay_status(rows):
    """Task status by replaying kinds in order: task/start/block/done/verdict/drop (cp.mjs engine.mjs commit())."""
    st, steps = {}, {}
    for r in rows:
        k, t = r['kind'], r.get('task')
        if k == 'task':
            st[t] = 'ready'; steps[t] = len(r.get('steps') or [])
        elif k == 'start': st[t] = 'in_progress'
        elif k == 'block': st[t] = 'blocked'
        elif k == 'done': st[t] = 'completed'
        elif k == 'verdict': st[t] = 'passed' if r.get('result') == 'pass' else 'failed'
        elif k == 'drop': st[t] = 'dropped'
    return st, steps


def find_voids(rows):
    """{target line number: [ {target, by, word, near, also_names} ]} from the rule above."""
    out = collections.defaultdict(list)
    for i, r in enumerate(rows, 1):
        text = r.get('text', '')
        words = [(m.start(), m.group(0)) for m in VOID_RX.finditer(text)]
        if not words:
            continue
        named = sorted({int(m.group(1)) for m in LTOKEN.finditer(text)})
        for m in LTOKEN.finditer(text):
            n = int(m.group(1))
            if n >= i or n < 1:
                continue  # only a LATER line voids an earlier one
            if re.search(r'\bby\s+$', text[max(0, m.start() - 6):m.start()]):
                continue  # "superseded by L3036": L3036 is the replacement, not the voided line
            hit = [w for p, w in words if abs(p - m.start()) <= NEAR]
            prior = [v for v in out[n] if v['by'] == f'L{i}']
            if prior:
                if hit and not prior[0]['near']:
                    prior[0]['near'] = True; prior[0]['word'] = hit[0].lower()
                continue
            out[n].append({'target': f'L{n}', 'by': f'L{i}', 'word': (hit or [words[0][1]])[0].lower(), 'near': bool(hit),
                           'also_names': [f'L{x}' for x in named if x not in (n, i)]})
    return out


def load_review(here):
    p = os.path.join(here, 'void_review.json')
    if not os.path.exists(p):
        return {}
    d = json.load(open(p))
    return {k: v for k, v in d.items() if '<-' in k}


def status_words(text):
    seen, out = set(), []
    for rx in (STATUS_RX, MISS_RX):
        for m in rx.finditer(text):
            if m.group(0) not in seen:
                seen.add(m.group(0)); out.append(m.group(0))
    return out


def verdict_text(r):
    """A verdict line has no `text` worth carrying ("T5 fail"); compose one from its own fields so the result and each criterion's result survive in words."""
    crit = '; '.join(f"[{c.get('result')}] {c.get('criterion')}" for c in (r.get('criteria') or []) if isinstance(c, dict))
    return f"VERDICT {str(r.get('result')).upper()} on {r.get('task')} (v1 verdict line, text {r.get('text')!r})" + (f"; criteria: {crit}" if crit else '')


def negative_signal(row):
    return bool(NEGATIVE_RX.search(row['text']) or MISS_RX.search(row['text']) or (row['kind'] == 'verdict' and row.get('result') == 'fail'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ledger', default=DEFAULT_LEDGER)
    ap.add_argument('--out', default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument('--allow-id-mismatch', action='store_true', help='write the outputs even when a line id differs from L<line number>')
    a = ap.parse_args()
    rows, sha = load(a.ledger)
    id_bad = [(n, r['id']) for n, r in enumerate(rows, 1) if r['id'] != f'L{n}']
    status, steps = replay_status(rows)
    task_line = {r['task']: r for r in rows if r['kind'] == 'task'}
    step_done = collections.defaultdict(int)
    for r in rows:
        if r['kind'] == 'step' and isinstance(r.get('step'), int):
            step_done[r['task']] = max(step_done[r['task']], r['step'])
    voids = find_voids(rows)
    review = load_review(os.path.dirname(os.path.abspath(__file__)))
    for tgt, lst in voids.items():
        for v in lst:
            rv = review.get(f"L{tgt}<-{v['by']}")
            v['review'] = rv['verdict'] if rv else 'unreviewed'
            if rv and rv.get('replaced_by'): v['replaced_by'] = rv['replaced_by']
            if rv and rv.get('scope'): v['scope'] = rv['scope']
    last_block = {}
    for n, r in enumerate(rows, 1):
        if r['kind'] == 'block':
            last_block[r['task']] = n
    max_l = len(rows)
    max_d = max(int(r['decision'][1:]) for r in rows if r['kind'] == 'decision')
    max_t = max(int(r['task'][1:]) for r in rows if r['kind'] == 'task' and r['task'].startswith('T'))
    out, open_ask_tasks, open_tasks = [], [], []
    for n, r in enumerate(rows, 1):
        k, text = r['kind'], r.get('text', '')
        if k == 'verdict': text = verdict_text(r)
        reasons = []
        if k == 'decision': reasons.append('decision')
        if k == 'note' and (STATUS_RX.search(text) or MISS_RX.search(text)): reasons.append('status-note')
        if k == 'verdict': reasons.append('verdict')
        if k == 'block' and status.get(r['task']) in OPEN_STATUSES: reasons.append('open-block')
        if k == 'note' and isinstance(r.get('engine'), dict): reasons.append('engine-card')
        if k == 'note' and r.get('measures') is not None: reasons.append('measure')
        if k == 'decision' and (r.get('rule') is not None or r.get('mode') is not None): reasons.append('rule-mode')
        if k == 'focus': reasons.append('focus')
        if k == 'task' and status.get(r['task']) in ('ready', 'in_progress'): reasons.append('open-task')  # EXTENSION: open work with no block line
        if not reasons:
            continue
        words = status_words(text)
        vs = voids.get(n, [])
        near = [v for v in vs if v['near'] and v['review'] != 'false']
        latest_open = k == 'block' and last_block.get(r['task']) == n and status.get(r['task']) == 'blocked'
        if 'rule-mode' in reasons: cls = 'rule-mode'
        elif k == 'verdict': cls = 'carry-negative' if r.get('result') == 'fail' else 'carry-fact'
        elif near and k not in ('decision', 'focus') and 'engine-card' not in reasons and 'measure' not in reasons: cls = 'carry-negative'
        elif k in ('decision', 'focus'): cls = 'carry-decision'
        elif 'engine-card' in reasons: cls = 'engine-card'
        elif 'measure' in reasons: cls = 'measure'
        elif latest_open: cls = 'carry-open-ask'
        elif 'open-task' in reasons: cls = 'carry-open-task'
        elif any(NEGATIVE_RX.search(w) or MISS_RX.search(w) for w in words): cls = 'carry-negative'
        else: cls = 'carry-fact'
        vstate = ('confirmed' if any(v['review'] == 'confirmed' for v in vs) else 'candidate' if any(v['near'] and v['review'] == 'unreviewed' for v in vs)
                  else 'reviewed-not-a-void' if any(v['near'] for v in vs) else 'far-mention-only' if vs else 'none')
        row = {'line_id': f'L{n}', 'n': n, 'id_in_file': r['id'], 'id_matches_line_number': r['id'] == f'L{n}', 'void_state': vstate, 'kind': k, 'who': r['who'], 'ts': r['ts'],
               'task': r.get('task'), 'decision_id': r.get('decision'), 'task_final_status': status.get(r.get('task')) if r.get('task') else None,
               'reasons': reasons, 'status_words': words, 'voided_by': vs, 'class': cls,
               'text': text, 'text_sha256': hashlib.sha256(text.encode()).hexdigest()}
        if k == 'verdict': row['result'] = r.get('result'); row['text_origin'] = 'composed from the verdict line fields (a verdict line has no free text)'
        for f in ('evidence', 'engine', 'measures', 'rule', 'mode', 'order'):
            if f in r: row[f] = r[f]
        if cls == 'carry-open-task':
            row['task_line'] = {'line_id': r['id'], 'title': r.get('title'), 'why': r.get('why'), 'acceptance': r.get('acceptance') or [], 'steps': r.get('steps') or [],
                                'needs': r.get('needs') or [], 'status': status[r['task']], 'step_done': step_done[r['task']]}
            open_tasks.append(r['task'])
        if cls == 'carry-open-ask':
            tl = task_line[r['task']]
            row['task_line'] = {'line_id': tl['id'], 'title': tl.get('title'), 'why': tl.get('why'), 'acceptance': tl.get('acceptance') or [], 'steps': tl.get('steps') or []}
            open_ask_tasks.append(r['task'])
        out.append(row)
    refile = {t: i for i, t in enumerate(sorted(set(open_ask_tasks), key=lambda x: int(x[1:])))}
    base_B = max_t + 2 + len(refile)
    stepless_open = sorted([t for t, s_ in status.items() if s_ in OPEN_STATUSES and steps.get(t, 0) == 0], key=lambda x: int(x[1:]))
    open_stepless_notask = [t for t in stepless_open if t not in refile]       # stepless open tasks that are not asks (T148): drop-and-refile too
    refile_open_A = {t: f'T{max_t + 1 + len(refile) + i}' for i, t in enumerate(open_stepless_notask)}
    open_ids_B = {t: f'T{base_B + i}' for i, t in enumerate(sorted(set(open_tasks), key=lambda x: int(x[1:])))}
    for row in out:
        t = row['task']; src = f"v1:{row['line_id']}"
        ev = f"file:knowledge_pipeline/.ledger/ledger.jsonl#{row['line_id']}"
        if row['class'] == 'carry-open-ask':
            i = refile[t]
            row['refile_id_A'] = f'T{max_t + 1 + i}'; row['refile_id_B'] = f'T{max_t + 2 + i}'
            a_act = (f"drop {t} and refile as {row['refile_id_A']} with 2-4 steps (no steps: enforced no-steps refuses `start`)" if steps.get(t, 0) == 0
                     else f'none: {t} has steps; the line and the block stay')
            b_form = {'verbs': ['add', 'start', 'block'], 'task': row['refile_id_B'], 'evidence': src}
        elif row['class'] == 'carry-open-task':
            row['refile_id_B'] = open_ids_B[t]
            stepless = not row['task_line']['steps']
            if t in refile_open_A: row['refile_id_A'] = refile_open_A[t]
            a_act = (f"drop {t} and refile as {refile_open_A.get(t)} with authored acceptance and 2-4 steps (a later block-and-restart is refused under enforced no-steps)" if stepless else 'none: the task stays')
            b_form = {'verbs': ['add'] + (['start'] if row['task_line']['status'] == 'in_progress' else []), 'task': row['refile_id_B'], 'evidence': src}
        elif row['class'] in ('carry-decision', 'rule-mode'):
            a_act = 'none: the line stays'
            b_form = {'verbs': ['focus' if row['kind'] == 'focus' else 'decision'], 'id': row['decision_id'], 'evidence': [ev, src],
                      **({'rule': row.get('rule'), 'mode': row.get('mode')} if row['class'] == 'rule-mode' else {})}
        elif row['class'] == 'engine-card':
            a_act = 'none: the line stays'; b_form = {'verbs': ['engine --card'], 'task': f'T{max_t + 1}', 'evidence': src}
        elif row['class'] == 'measure':
            a_act = 'none: the line stays'; b_form = {'verbs': ['measure --measures'], 'task': f'T{max_t + 1}', 'evidence': src}
        else:
            a_act = 'none: the line stays'; b_form = {'verbs': ['note'], 'task': f'T{max_t + 1}', 'evidence': src}
        near = [v for v in row['voided_by'] if v['near'] and v['review'] != 'false']
        if near:
            a_act += '; void marker: ' + ', '.join(
                f"note on {t or f'T{max_t + 1}'} {'withdraws' if v['word'].startswith('withdraw') else 'supersedes'}:{row['line_id']} by:{v['by']}"
                + ('' if v['review'] == 'confirmed' else ' (UNREVIEWED candidate: do not write)') for v in near)
        row['shape_A'] = a_act
        row['shape_B'] = b_form
    cls_ct = collections.Counter(r['class'] for r in out)
    rs_ct = collections.Counter(x for r in out for x in r['reasons'])
    w_ct = collections.Counter(w.lower() for r in out for w in r['status_words'])
    summary = {
        'source': a.ledger, 'source_sha256': sha, 'source_lines': len(rows),
        'id_check': 'all ids match L<line number>' if not id_bad else f'MISMATCH at {id_bad[:5]}',
        'highest_ids': {'line': f'L{max_l}', 'decision': f'D{max_d}', 'task': f'T{max_t}'},
        'new_ids_start_at': {'decision': f'D{max_d + 1}', 'task_A': f'T{max_t + 1}', 'task_B': f'T{max_t + 1} is the carry-over task, refiles from T{max_t + 2}',
                             'line_A': f'L{max_l + 1}'},
        'selected_rows': len(out), 'by_class': dict(cls_ct.most_common()), 'by_reason': dict(rs_ct.most_common()),
        'status_words_lowercased': dict(w_ct.most_common()),
        'void_state_counts': dict(collections.Counter(r['void_state'] for r in out)),
        'rows_with_near_void_not_false': sum(1 for r in out if any(v['near'] and v['review'] != 'false' for v in r['voided_by'])),
        'confirmed_voids': sorted(f"{v['by']} voids {r['line_id']}" for r in out for v in r['voided_by'] if v['review'] == 'confirmed'),
        'near_candidates_unreviewed': sorted(f"{v['by']} -> {r['line_id']}" for r in out for v in r['voided_by'] if v['near'] and v['review'] == 'unreviewed'),
        'near_candidates_reviewed_false': sorted(f"{v['by']} -> {r['line_id']}" for r in out for v in r['voided_by'] if v['near'] and v['review'] == 'false'),
        'rows_with_far_void_only': sum(1 for r in out if r['voided_by'] and not any(v['near'] for v in r['voided_by'])),
        'task_final_status': dict(collections.Counter(status.values())),
        'open_ask_tasks': sorted(set(open_ask_tasks), key=lambda x: int(x[1:])),
        'stepless_open_tasks': sorted([t for t, s in status.items() if s in OPEN_STATUSES and steps.get(t, 0) == 0], key=lambda x: int(x[1:])),
        'refile_map_B': {t: f'T{max_t + 2 + i}' for t, i in refile.items()},
        'open_task_refile_map_B': open_ids_B,
        'refile_map_A': {t: f'T{max_t + 1 + i}' for t, i in refile.items()},
        'refile_map_A_open_tasks': refile_open_A,
        'verdict_lines': {'total': sum(1 for r in rows if r['kind'] == 'verdict'), 'selected': sum(1 for r in out if r['kind'] == 'verdict'),
                          'fail_selected_as_negative': sum(1 for r in out if r['kind'] == 'verdict' and r['class'] == 'carry-negative')},
        'miss_lines': {'in_ledger': sum(1 for r in rows if MISS_RX.search(r.get('text', ''))), 'selected': sum(1 for r in out if MISS_RX.search(r['text'])),
                       'selected_as_negative': sum(1 for r in out if MISS_RX.search(r['text']) and r['class'] == 'carry-negative')},
        'tier_core_skips_no_negative': True,
    }
    # --tier core skips carry-fact rows: prove that none of them is a negative (a failed verdict, a FAIL/WITHDRAWN/... word, or MISS)
    leaked = [r['line_id'] for r in out if r['class'] == 'carry-fact' and negative_signal(r)]
    if leaked:
        print(f'ASSERT FAILED: {len(leaked)} carry-fact rows hold a negative signal (first {leaked[:5]}); --tier core would skip a negative', file=sys.stderr)
        sys.exit(3)
    sel_ids = {x['line_id'] for x in out}
    missed = [n for n, r in enumerate(rows, 1) if (MISS_RX.search(r.get('text', '')) or (r['kind'] == 'verdict' and r.get('result') == 'fail')) and f'L{n}' not in sel_ids]
    if missed:
        print(f'ASSERT FAILED: MISS / failed-verdict lines not selected: {missed[:5]}', file=sys.stderr)
        sys.exit(3)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'carry_list.json'), 'w') as f:
        json.dump({'summary': summary, 'rows': out}, f, indent=1, ensure_ascii=False)
    with open(os.path.join(a.out, 'carry_list.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['line_id', 'kind', 'task', 'decision_id', 'class', 'reasons', 'status_words', 'voided_by', 'task_final_status',
                    'shape_A', 'shape_B_verb', 'shape_B_evidence', 'text_sha256', 'text_head'])
        for r in out:
            b = r['shape_B']
            w.writerow([r['line_id'], r['kind'], r['task'] or '', r['decision_id'] or '', r['class'], '|'.join(r['reasons']), '|'.join(r['status_words']),
                        '|'.join(f"{v['by']}({v['word']},{'near' if v['near'] else 'far'},{v['review']})" for v in r['voided_by']), r['task_final_status'] or '',
                        r['shape_A'], '+'.join(b['verbs']), b['evidence'] if isinstance(b['evidence'], str) else ' '.join(b['evidence']),
                        r['text_sha256'], r['text'][:200].replace('\n', ' ')])
    print(json.dumps(summary, indent=1))
    if id_bad:
        print(f'ID MISMATCH: {len(id_bad)} lines whose id differs from L<line number>, first {id_bad[:5]}; line ids in the rows come from the position', file=sys.stderr)
        if not a.allow_id_mismatch:
            sys.exit(2)


if __name__ == '__main__':
    main()
