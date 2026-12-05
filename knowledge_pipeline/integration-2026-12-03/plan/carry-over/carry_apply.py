#!/usr/bin/env python3 -I
"""Turn carry_list.json into `node cp.mjs <verb> ... --project <copy>` commands, run them, and check the result. Stdlib only.

NEVER point --project at /workspace/knowledge_pipeline/.ledger or /workspace/ledger: the script refuses those paths.

  python3 -I carry_apply.py --list carry_list.json --project COPY --shape B [--tier all|core] [--with-enforce] [--print-only] [--log F]
  python3 -I carry_apply.py --list carry_list.json --project COPY --shape A [--refile T171,...] [--with-enforce]
  python3 -I carry_apply.py --list carry_list.json --project COPY --shape B --verify [--close-step]

Shape B order (carries first; new ids only above the v1 highest D57 / T181):
  T182 carry-over (add, start) -> decisions + focus (old D-ids) -> step 1 -> negatives, facts, void markers (notes carrying `v1:L####`) -> step 2
  -> engine cards, measures -> open asks refiled as T183.. (add, start, block with the verbatim ask) -> rule-mode decisions -> step 3
  -> (optional) D58/D59 enforce no-acceptance and no-steps -> [--verify --close-step] step 4.
Shape A (release v2.0 in place, ids continue): void markers on the voided lines' tasks, enforce decisions, optional drop-and-refile
  (`--refile all` = every stepless open task: T148 T171 T173 T175 T176 T177 T178 in v1 as of L3066).
New decision ids are NOT fixed numbers: they are computed at run time as (highest decision id in the ledger that the list was generated from,
  which in shape A is the target itself) + 1, + 2. After owner decisions are recorded as D58-D62 (task I-pre) the enforce decisions are D63 and D64.
  The list must be regenerated after I-pre (`python3 -I gen_carry_list.py`); a list that no longer matches its source ledger is refused.
Real ledgers: refused unless --allow-real-ledger AND the environment variable CARRY_OWNER_YES is set (the owner's yes, quoted); --kit DIR names the
  folder holding cp.mjs when the project has none (shape B: the kit stays in .ledger, runbook B1).
Refusal of an id collision: the script reads the target ledger first and stops, writing nothing, when a carried D-id (or a planned T-id) is
already there, or when a planned new id is not above the v1 highest.
"""
import argparse, collections, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN = ['/workspace/knowledge_pipeline/.ledger', '/workspace/ledger']
STATUS_RX = re.compile(r'SCORE|FAIL|PASS|WITHDRAWN|supersed|PROVISIONAL|NOT decided|no gain|at chance', re.I)
NEGATIVE_RX = re.compile(r'FAIL|WITHDRAWN|supersed|PROVISIONAL|NOT decided|no gain|at chance', re.I)
MISS_RX = re.compile(r'\bMISS(?:ED)?\b')   # same rule as gen_carry_list.py (case-sensitive)
LEDGER_REF = 'knowledge_pipeline/.ledger/ledger.jsonl'
MAX_ARG = 120000


def prefix(r):
    return f"[v1:{r['line_id']} {r['task'] or '-'} {r['who']} {r['ts']}] "


def carried_text(r):
    """The text a carried line gets. A NEEDS YOU block keeps its first words (the viewer and amendment A2 key on them), so its v1 tag goes after."""
    if r['class'] == 'carry-open-ask':
        return r['text'] + ' ' + prefix(r).strip()
    return prefix(r) + r['text']


def negative_signal(r):
    return bool(NEGATIVE_RX.search(r['text']) or MISS_RX.search(r['text']) or (r['kind'] == 'verdict' and r.get('result') == 'fail'))


def ev_args(items):
    out = []
    for e in items:
        out += ['--evidence', f"{e['type']}:{e['ref']}"]
    return out


def read_lines(path):
    if not os.path.exists(path):
        return []
    return [json.loads(x) for x in open(path, encoding='utf8').read().split('\n') if x]


PREFERRED = {'no-steps': ['L2823', 'L2826', 'L2829']}  # the owner-facing examples: T171, T172, T173 start with no steps


def warning_lines(src, rule, k=3):
    """Warning lines of `rule` on k distinct tasks, read from the v1 ledger (read only). The preferred lines are used when they really are that rule."""
    seen, out = set(), []
    rows = read_lines(src)
    pref = PREFERRED.get(rule, [])
    if pref and all(rows[int(x[1:]) - 1]['kind'] == 'warning' and rows[int(x[1:]) - 1].get('rule') == rule for x in pref):
        return pref
    for r in rows:
        if r['kind'] == 'warning' and r.get('rule') == rule and r.get('task') not in seen:
            seen.add(r.get('task')); out.append(r['id'])
            if len(out) == k:
                break
    return out


def carry_task(L):
    """The carry-over task id: the next id above the highest task id of the list's v1 source (refiles start one above it, gen_carry_list.py)."""
    return f"T{int(L['summary']['highest_ids']['task'][1:]) + 1}"


def plan_B(L, a):
    rows, S = L['rows'], L['summary']
    carry_t = carry_task(L)
    P = []  # each: {'stage','argv','v1','kind'}
    add = lambda stage, argv, v1=None, kind='cp': P.append({'stage': stage, 'argv': argv, 'v1': v1, 'kind': kind})
    who = ['--who', a.who]
    add('setup', ['add', carry_t, '--title', 'carry-over',
                  '--why', f"Holds what v1 ({S['source_lines']} lines, sha256 {S['source_sha256'][:12]}) hands to v2; every carried line cites v1:L####.",
                  '--acceptance', 'Every row of carry_list.json is present once and cites its v1:L#### id',
                  '--acceptance', 'Every status word of a carried line reads exactly as in v1; no FAIL reads as pass',
                  '--acceptance', 'The ledger replays with 0 warnings and no refusal',
                  '--step', 'Carry decisions and focus lines with their old ids',
                  '--step', 'Carry negatives, facts and void markers as notes',
                  '--step', 'Carry engine cards, measures, rule modes, open asks',
                  '--step', 'Run the string check and the replay'] + who)
    add('setup', ['start', carry_t] + who)
    sel = lambda *cl: [r for r in rows if r['class'] in cl]
    # stage 1: decisions and focus, old ids, v1 order
    for r in sel('carry-decision'):
        if r['kind'] == 'focus':
            add('1', ['focus', '--order', *r['order'], *ev_args(r.get('evidence', [])), '--evidence', f"file:{LEDGER_REF}#{r['line_id']}", prefix(r) + r['text']] + who, r['line_id'])
        else:
            add('1', ['decision', r['decision_id'], prefix(r) + r['text'], *ev_args(r.get('evidence', [])), '--evidence', f"file:{LEDGER_REF}#{r['line_id']}"] + who, r['line_id'])
    add('1', ['step', carry_t, '1'] + who)
    # stage 2: negatives and facts as notes on the carry task (v1 order), then void markers
    notes = sel('carry-negative', 'carry-fact')
    if a.tier == 'core':
        skipped = [r for r in notes if r['class'] == 'carry-fact']
        leak = [r['line_id'] for r in skipped if negative_signal(r)]
        if leak:
            raise SystemExit(f"refused: --tier core would skip {len(leak)} carry-fact rows that hold a negative signal (first {leak[:5]}); regenerate the list or use --tier all")
        notes = [r for r in notes if r['class'] == 'carry-negative']
    for r in notes:
        add('2', ['note', carry_t, prefix(r) + r['text']] + who, r['line_id'])
    for r in rows:
        for v in r['voided_by']:
            if v['review'] == 'confirmed':
                word = 'withdraws' if v['word'].startswith('withdraw') else 'supersedes'
                line = {'kind': 'note', 'who': a.who, 'task': carry_t, word: f"v1:{r['line_id']}", 'by': f"v1:{v['by']}",
                        'text': f"VOID MARKER: v1:{v['by']} {word} v1:{r['line_id']} ({v.get('scope', '')}" + (f", replaced by v1:{v['replaced_by']}" if v.get('replaced_by') else '') + '). Both lines are carried; read the first as history only.'}
                add('2', ['@marker', json.dumps(line)], f"void:{r['line_id']}<-{v['by']}", 'marker')
    add('2', ['step', carry_t, '2'] + who)
    # stage 3: engine cards, measures (v1 order), open asks refiled, rule modes
    for r in rows:
        if r['class'] in ('engine-card', 'measure'):
            # through the kit's own writer: the engine/measure verbs drop text and evidence, so the v1 reference would be lost
            field = 'engine' if r['class'] == 'engine-card' else 'measures'
            line = {'kind': 'note', 'who': a.who, 'task': carry_t, field: r[field], 'text': carried_text(r),
                    'evidence': [*r.get('evidence', []), {'type': 'file', 'ref': f"{LEDGER_REF}#{r['line_id']}"}]}
            add('3', ['@marker', json.dumps(line, ensure_ascii=False)], r['line_id'], 'marker')
    for r in sel('carry-open-ask'):
        t, tl = r['refile_id_B'], r['task_line']
        crit = tl['acceptance'] or [f"The owner's answer is recorded as a decision citing v1:{r['line_id']} and the question text"]
        add('3', ['add', t, '--title', tl['title'][:60], '--why', f"Open owner ask carried from v1 {r['task']} (task line v1:{tl['line_id']}, block v1:{r['line_id']}); the old task had no steps.",
                  *sum([['--acceptance', c] for c in crit], []),
                  '--step', 'Put the carried ask to the owner, restated', '--step', 'Record the answer as a decision with evidence'] + who, r['line_id'])
        add('3', ['start', t] + who)
        add('3', ['block', t, carried_text(r)] + who, r['line_id'])
    for r in sel('carry-open-task'):
        t, tl = r['refile_id_B'], r['task_line']
        authored = []
        crit = tl['acceptance'] or ['The result is recorded as a decision or a done line with evidence; criteria restated by the owner']
        steps = tl['steps'] if 1 <= len(tl['steps']) <= 4 else ['Restate what is left of the v1 task from its notes', 'Do the work and record the result with evidence']
        if not tl['acceptance'] or not (1 <= len(tl['steps']) <= 4):
            authored.append('acceptance' if not tl['acceptance'] else '')
            authored.append('steps' if not (1 <= len(tl['steps']) <= 4) else '')
        authored = [x for x in authored if x]
        add('3', ['add', t, '--title', (tl['title'] or r['task'])[:60],
                  '--why', f"Open v1 task {r['task']} carried (task line v1:{tl['line_id']}, v1 status {tl['status']}); v1 needs {','.join(tl['needs']) or 'none'}; v1 why: {(tl['why'] or '')[:150]}"
                           + (f" [AUTHORED by carry_apply, restate with the owner: {', '.join(authored)}]" if authored else ''),
                  *sum([['--acceptance', c] for c in crit], []), *sum([['--step', c[:60]] for c in steps], [])] + who, r['line_id'])
        if tl['status'] == 'in_progress':
            add('3', ['start', t] + who)
            if 1 <= len(tl['steps']) <= 4:  # step position: only when the v1 steps are the ones used (authored steps start at 0)
                for k in range(1, min(tl.get('step_done', 0), len(tl['steps'])) + 1):
                    add('positions', ['step', t, str(k)] + who)
    for r in sel('rule-mode'):
        add('3', ['decision', r['decision_id'], prefix(r) + r['text'], *ev_args(r.get('evidence', [])), '--evidence', f"file:{LEDGER_REF}#{r['line_id']}",
                  '--rule', r['rule'], '--mode', r['mode']] + who, r['line_id'])
    add('3', ['step', carry_t, '3'] + who)
    if a.with_enforce:
        P += enforce_plan(L, a, 'file:' + LEDGER_REF + '#')
    return P


def live_highest(L, a):
    """(highest decision number, highest task number) of the ledger the new ids must sit above, read NOW: shape A = the target itself (it already holds
    the I-pre decisions), shape B = the v1 source the carry reads. Never the numbers frozen in the list."""
    path = os.path.join(a.project, 'ledger.jsonl') if a.shape == 'A' else L['summary']['source']
    rows = read_lines(path)
    d = [int(r['decision'][1:]) for r in rows if r['kind'] == 'decision' and re.fullmatch(r'D\d+', r['decision'])]
    t = [int(r['task'][1:]) for r in rows if r['kind'] == 'task' and re.fullmatch(r'T\d+', r['task'])]
    return max(d, default=0), max(t, default=0)


def enforce_plan(L, a, ev_prefix):
    nd = max(int(L['summary']['highest_ids']['decision'][1:]), live_highest(L, a)[0])
    out = []
    for i, (rule, txt) in enumerate([('no-acceptance', 'a task without acceptance criteria'), ('no-steps', 'a task started without steps')]):
        lines = warning_lines(L['summary']['source'], rule)
        argv = ['decision', f'D{nd + 1 + i}', f"Enforce {rule} from the first line of the new record: {txt} is refused, not warned. Cites the first warnings on three separate tasks in v1.",
                '--rule', rule, '--mode', 'enforce'] + sum([['--evidence', f"{ev_prefix}{x}"] for x in lines], []) + ['--who', a.who]
        out.append({'stage': 'enforce', 'argv': argv, 'v1': None, 'kind': 'cp'})
    return out


def plan_A(L, a):
    rows = L['rows']
    P = []
    who = ['--who', a.who]
    for r in rows:
        for v in r['voided_by']:
            if v['review'] == 'confirmed':
                word = 'withdraws' if v['word'].startswith('withdraw') else 'supersedes'
                line = {'kind': 'note', 'who': a.who, word: r['line_id'], 'by': v['by'],
                        'text': f"VOID MARKER: {v['by']} {word} {r['line_id']} ({v.get('scope', '')}" + (f", replaced by {v['replaced_by']}" if v.get('replaced_by') else '') + '). Both lines stay; read the first as history only.'}
                if r['task']:
                    line['task'] = r['task']
                P.append({'stage': 'void', 'argv': ['@marker', json.dumps(line)], 'v1': f"void:{r['line_id']}<-{v['by']}", 'kind': 'marker'})
    if a.with_enforce:
        P += enforce_plan(L, a, 'line:')
    want = [x for x in a.refile.split(',') if x]
    if want == ['all']:
        want = list(L['summary']['stepless_open_tasks'])
    for t in want:
        ask = next((x for x in rows if x['class'] == 'carry-open-ask' and x['task'] == t), None)
        opn = next((x for x in rows if x['class'] == 'carry-open-task' and x['task'] == t), None)
        r = ask or opn
        if r is None:
            raise SystemExit(f'refused: --refile {t}: no open ask or open task of that name in the list')
        nt, tl = r['refile_id_A'], r['task_line']
        crit = tl['acceptance'] or [f"The owner's answer is recorded as a decision citing {r['line_id']} and the question text"]
        P.append({'stage': 'refile', 'argv': ['drop', t, f"Refiled as {nt} with steps and acceptance (no-steps is enforced); the task line {tl['line_id']} stays on record and is carried by {nt}"] + who, 'v1': r['line_id'], 'kind': 'cp'})
        if ask:
            P.append({'stage': 'refile', 'argv': ['add', nt, '--title', tl['title'][:60], '--why', f"Refiled from {t} (task line {tl['line_id']}, block {r['line_id']}); the old task had no steps.",
                      *sum([['--acceptance', c] for c in crit], []), '--step', 'Put the carried ask to the owner, restated', '--step', 'Record the answer as a decision with evidence'] + who, 'v1': r['line_id'], 'kind': 'cp'})
            P.append({'stage': 'refile', 'argv': ['start', nt] + who, 'v1': None, 'kind': 'cp'})
            P.append({'stage': 'refile', 'argv': ['block', nt, f"[refiled from {t} {r['line_id']} {r['who']} {r['ts']}] " + r['text']] + who, 'v1': r['line_id'], 'kind': 'cp'})
        else:
            crit = tl['acceptance'] or ['The result is recorded as a decision or a done line with evidence; criteria restated by the owner']
            steps = tl['steps'] if 1 <= len(tl['steps']) <= 4 else ['Restate what is left of the v1 task from its notes', 'Do the work and record the result with evidence']
            authored = [w for w, bad in (('acceptance', not tl['acceptance']), ('steps', not (1 <= len(tl['steps']) <= 4))) if bad]
            P.append({'stage': 'refile', 'argv': ['add', nt, '--title', (tl['title'] or t)[:60],
                      '--why', f"Refiled from open v1 task {t} (task line {tl['line_id']}, status {tl['status']}); v1 why: {(tl['why'] or '')[:150]}"
                               + (f" [AUTHORED by carry_apply, restate with the owner: {', '.join(authored)}]" if authored else ''),
                      *sum([['--acceptance', c] for c in crit], []), *sum([['--step', c[:60]] for c in steps], [])] + who, 'v1': r['line_id'], 'kind': 'cp'})
            if tl['status'] == 'in_progress':
                P.append({'stage': 'refile', 'argv': ['start', nt] + who, 'v1': None, 'kind': 'cp'})
    return P


def precheck(L, a, P):
    S = L['summary']
    hd, ht = int(S['highest_ids']['decision'][1:]), int(S['highest_ids']['task'][1:])
    ledger = read_lines(os.path.join(a.project, 'ledger.jsonl'))
    have_d = {r['decision'] for r in ledger if r['kind'] == 'decision'}
    have_t = {r['task'] for r in ledger if r['kind'] == 'task'}
    new_t = [p['argv'][1] for p in P if p['argv'][0] == 'add']
    carried_d = {p['argv'][1] for p in P if p['argv'][0] == 'decision' and int(p['argv'][1][1:]) <= hd}
    new_d = [p['argv'][1] for p in P if p['argv'][0] == 'decision' and int(p['argv'][1][1:]) > hd]
    problems = []
    live_d, live_t = live_highest(L, a)
    src = S['source'] if a.shape == 'B' else os.path.join(a.project, 'ledger.jsonl')
    if os.path.exists(src):
        raw = open(src, 'rb').read().split(b'\n')
        head = b'\n'.join(raw[:S['source_lines']]) + b'\n'
        if hashlib.sha256(head).hexdigest() != S['source_sha256']:
            problems.append(f"the list is STALE: the first {S['source_lines']} lines of {src} do not hash to the list's source sha. Regenerate it after I-pre: "
                            f"python3 -I gen_carry_list.py --ledger {src}")
        elif a.shape == 'B' and len(raw) - 1 != S['source_lines']:
            problems.append(f"the v1 source now holds {len(raw) - 1} lines, the list was made at {S['source_lines']}: regenerate the list")
    if live_d > hd or live_t > ht:
        problems.append(f'the ledger now holds D{live_d}/T{live_t} above the list (D{hd}/T{ht}): regenerate the list')
    if a.shape == 'B':
        if ledger and not a.allow_nonempty:
            problems.append(f'target ledger already holds {len(ledger)} lines (use --allow-nonempty only to resume a carry)')
        clash = sorted(carried_d & have_d)
        if clash:
            problems.append(f'id collision: carried decision ids {clash[:6]} already exist in the target; carries must run first (the engine would refuse them as `settled`)')
        clash_t = sorted(set(new_t) & have_t)
        if clash_t:
            problems.append(f'id collision: planned tasks {clash_t} already exist in the target')
        lo = [t for t in new_t if int(t[1:]) <= ht]
        if lo:
            problems.append(f'planned new task ids {lo} are not above the v1 highest T{ht}')
    else:
        if len(ledger) != S['source_lines']:
            problems.append(f"shape A expects the copy at v1's {S['source_lines']} lines, found {len(ledger)}")
        if new_t and any(int(t[1:]) <= ht for t in new_t):
            problems.append(f'planned new task ids {new_t} are not above the v1 highest T{ht}')
        if sorted(set(new_d) & have_d):
            problems.append(f'planned new decision ids {new_d} already exist')
    lo = [d for d in new_d if int(d[1:]) <= hd]
    if lo:
        problems.append(f'planned new decision ids {lo} are not above the v1 highest D{hd}')
    return problems


def run(P, a):
    cp = os.path.join(a.kit, 'cp.mjs')
    mk = os.path.join(HERE, 'append_marker.mjs')
    trace, counts = {}, collections.Counter()
    log = open(a.log, 'w') if a.log else None
    for i, p in enumerate(P, 1):
        argv = p['argv']
        cmd = ['node', mk, a.project, argv[1], a.kit] if argv[0] == '@marker' else ['node', cp, *argv, '--project', a.project]
        if sum(len(x) for x in cmd) > MAX_ARG:
            raise SystemExit(f'command {i} is too long for one argument; carry it by file')
        res = subprocess.run(cmd, capture_output=True, text=True)
        out = (res.stdout + res.stderr).strip()
        shown = ' '.join(x if len(x) < 160 else x[:150] + f'...<{len(x)} chars>' for x in cmd[2:] if x not in (a.project, a.kit))
        counts['commands'] += 1
        if log:
            log.write(f"#{i} [{p['stage']}] node cp.mjs {shown}\n   -> {out[:600]}\n")
        if out.startswith('refused') or res.returncode != 0:
            counts['refusals'] += 1
            print(f"REFUSED at command {i} [{p['stage']}] {shown}\n  {out}")
            if not a.keep_going:
                break
            continue
        m = re.match(r'(L\d+(?:, L\d+)*) appended', out)
        if m:
            ids = m.group(1).split(', ')
            counts['lines_written'] += len(ids)
            if p['v1']:
                trace.setdefault(p['v1'], []).extend(ids)
        w = out.count('warned:')
        if w:
            counts['commands_warned'] += 1
            counts['warnings'] += len(re.findall(r'\w[\w-]* \(', out.split('warned:', 1)[1]))
            if log:
                log.write('   WARNED\n')
    if log:
        log.close()
    return trace, counts


def verify(L, a):
    S, rows = L['summary'], L['rows']
    lines = read_lines(os.path.join(a.project, 'ledger.jsonl'))
    byid = {r['id']: r for r in lines}
    if not os.path.exists(a.trace):
        raise SystemExit(f'verify cannot run: the carry trace file is not at {a.trace}. It is written by the carry run into the project folder '
                         f'(default <project>/carry-trace.json); pass --trace PATH if it was moved.')
    trace = json.load(open(a.trace))
    bad, ok = [], collections.Counter()
    for r in rows:
        if a.tier == 'core' and r['class'] == 'carry-fact':
            continue
        ids = trace.get(r['line_id'])
        if not ids:
            bad.append((r['line_id'], 'not carried (no trace)')); continue
        c = r['class']
        t = next((byid[i] for i in ids if byid[i]['kind'] == 'block'), byid[ids[0]]) if c == 'carry-open-ask' else byid[ids[0]]
        pre = prefix(r)
        if c in ('carry-negative', 'carry-fact'):
            good = t['kind'] == 'note' and t['text'] == pre + r['text']
        elif c == 'carry-open-ask':
            good = t['kind'] == 'block' and t['text'] == carried_text(r)
        elif c == 'carry-open-task':
            t = next((byid[i] for i in ids if byid[i]['kind'] == 'task'), None)
            good = bool(t) and t['task'] == r['refile_id_B'] and f"v1:{r['task_line']['line_id']}" in t.get('why', '')
        elif c in ('carry-decision', 'rule-mode'):
            if r['kind'] == 'focus':
                good = t['kind'] == 'focus' and t['order'] == r['order'] and t['text'] == pre + r['text']
            else:
                good = (t['kind'] == 'decision' and t['decision'] == r['decision_id'] and t['text'] == pre + r['text']
                        and {'type': 'file', 'ref': f"{LEDGER_REF}#{r['line_id']}"} in t['evidence'] and all(e in t['evidence'] for e in r.get('evidence', []))
                        and (c != 'rule-mode' or (t.get('rule') == r['rule'] and t.get('mode') == r['mode'])))
        elif c == 'engine-card':
            good = t.get('engine') == r['engine']
        else:
            good = t.get('measures') == r['measures']
        if not good:
            bad.append((r['line_id'], f'carried line differs from v1 (class {c})')); continue
        ok['verbatim'] += 1
        ctext = t['text']
        if c == 'carry-open-task':
            ok['task_refiled'] += 1
        elif c not in ('engine-card', 'measure'):
            for w in r['status_words']:
                if ctext.count(w) < r['text'].count(w):
                    bad.append((r['line_id'], f'status word {w!r} lost'))
            if STATUS_RX.search(pre):
                bad.append((r['line_id'], 'carry prefix itself contains a status word'))
            if len(re.findall('PASS', ctext, re.I)) != len(re.findall('PASS', r['text'], re.I)):
                bad.append((r['line_id'], 'PASS count changed'))
            if len(re.findall('FAIL', ctext, re.I)) != len(re.findall('FAIL', r['text'], re.I)):
                bad.append((r['line_id'], 'FAIL count changed'))
            ok['status_words_checked'] += len(r['status_words'])
        else:
            ok['structured_equal'] += 1
    hd, ht = int(S['highest_ids']['decision'][1:]), int(S['highest_ids']['task'][1:])
    d_ids = [r['decision'] for r in lines if r['kind'] == 'decision']
    carried = {r['decision_id'] for r in rows if r['kind'] == 'decision'}
    v1_missing = sorted(carried - set(d_ids), key=lambda x: int(x[1:]))
    new_d = [d for d in d_ids if d not in carried]
    new_t = [r['task'] for r in lines if r['kind'] == 'task']
    id_bad = [d for d in new_d if int(d[1:]) <= hd] + [t for t in new_t if int(t[1:]) <= ht]
    first_new = next((i for i, r in enumerate(lines) if r['kind'] == 'decision' and r['decision'] not in carried), None)
    last_carry = max((i for i, r in enumerate(lines) if r['kind'] == 'decision' and r['decision'] in carried), default=-1)
    print(f"string check: rows checked {len(rows) if a.tier == 'all' else sum(1 for r in rows if r['class'] != 'carry-fact')}, "
          f"carried verbatim {ok['verbatim']}, status words checked {ok['status_words_checked']}, structured (engine/measures) equal {ok['structured_equal']}")
    if ok['task_refiled']: print(f"open tasks refiled with a v1:L#### reference in `why`: {ok['task_refiled']}")
    print(f"decision ids: carried {len(carried) - len(v1_missing)}/{len(carried)}; missing {v1_missing}; new decision ids {new_d}; new task ids {new_t}")
    print(f"new ids above v1 highest (D{hd}/T{ht}): {'yes' if not id_bad else 'NO ' + str(id_bad)}; carries before new decisions: {'yes' if first_new is None or first_new > last_carry else 'NO'}")
    for b in bad[:40]:
        print('  FAIL', *b)
    print(f"verify {'PASSED' if not bad and not v1_missing and not id_bad else 'FAILED'} ({len(bad)} problems)")
    return not bad and not v1_missing and not id_bad


def verify_A(L, a):
    """Shape A: the first source_lines lines are byte-identical to v1; every confirmed void has its marker with the right fields; the two enforce decisions
    carry the right rule names and mode at ids above the highest v1 decision (computed, not fixed); every refiled task has a drop and a new task with steps."""
    S = L['summary']
    raw = open(os.path.join(a.project, 'ledger.jsonl'), 'rb').read().split(b'\n')
    head = b'\n'.join(raw[:S['source_lines']]) + b'\n'
    same = hashlib.sha256(head).hexdigest() == S['source_sha256']
    lines = read_lines(os.path.join(a.project, 'ledger.jsonl'))
    old, new = lines[:S['source_lines']], lines[S['source_lines']:]
    want = {(f"{v['by']}", r['line_id'], 'withdraws' if v['word'].startswith('withdraw') else 'supersedes')
            for r in L['rows'] for v in r['voided_by'] if v['review'] == 'confirmed'}
    got = {(l['by'], l.get('withdraws') or l.get('supersedes'), 'withdraws' if 'withdraws' in l else 'supersedes') for l in new if 'by' in l}
    modes = [(l['decision'], l.get('rule'), l.get('mode')) for l in new if l['kind'] == 'decision']
    top = max((int(l['decision'][1:]) for l in old if l['kind'] == 'decision'), default=0)
    want_modes = [(f'D{top + 1}', 'no-acceptance', 'enforce'), (f'D{top + 2}', 'no-steps', 'enforce')] if a.with_enforce else []
    refile = list(S['stepless_open_tasks']) if a.refile == 'all' else [x for x in a.refile.split(',') if x]
    dropped = {l['task'] for l in new if l['kind'] == 'drop'}
    added = {l['task']: l for l in new if l['kind'] == 'task'}
    ref_bad = [t for t in refile if t not in dropped]
    ref_new = [t for t in (S['refile_map_A'].get(t) or S.get('refile_map_A_open_tasks', {}).get(t) for t in refile) if not (t in added and added[t].get('steps') and added[t].get('acceptance'))]
    print(f"shape A: first {S['source_lines']} lines byte-identical to v1: {'yes' if same else 'NO'}; added lines {len(new)}")
    print(f"void markers wanted {len(want)}, found {len(got & want)}, missing {sorted(want - got)}, unexpected {sorted(got - want)}; enforce decisions {modes}; wanted {want_modes}")
    print(f"refiled tasks {len(refile) - len(ref_bad)}/{len(refile)} dropped; new tasks without steps or acceptance: {ref_new}; not dropped: {ref_bad}")
    good = same and want <= got and modes == want_modes and not ref_bad and not ref_new
    print(f"verify A {'PASSED' if good else 'FAILED'}")
    return good


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', default=os.path.join(HERE, 'carry_list.json'))
    ap.add_argument('--project', required=True)
    ap.add_argument('--shape', choices=['A', 'B'], default='B')
    ap.add_argument('--who', default='S?')
    ap.add_argument('--tier', choices=['all', 'core'], default='all')
    ap.add_argument('--with-enforce', action='store_true')
    ap.add_argument('--refile', default='')
    ap.add_argument('--print-only', action='store_true')
    ap.add_argument('--positions-only', action='store_true', help='append only the step positions of refiled in-progress tasks (resume helper)')
    ap.add_argument('--keep-going', action='store_true')
    ap.add_argument('--allow-nonempty', action='store_true')
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--close-step', action='store_true')
    ap.add_argument('--rebuild-trace', metavar='LOG', help='rebuild the v1->v2 trace from a run log (same plan, no positions) and exit')
    ap.add_argument('--log')
    ap.add_argument('--trace', help='default <project>/carry-trace.json (inside the project folder, so a moved or renamed project keeps it)')
    ap.add_argument('--kit', help='folder holding cp.mjs (default: the project itself; shape B real run: knowledge_pipeline/.ledger)')
    ap.add_argument('--allow-real-ledger', action='store_true', help='needed (with env CARRY_OWNER_YES) to write a real ledger; never used in rehearsals')
    a = ap.parse_args()
    a.project = os.path.realpath(a.project)
    if any(a.project == os.path.realpath(f) or a.project.startswith(os.path.realpath(f) + os.sep) for f in FORBIDDEN):
        if not (a.allow_real_ledger and os.environ.get('CARRY_OWNER_YES')):
            raise SystemExit('refused: --project is a real ledger; this script writes copies only (a real run needs --allow-real-ledger and CARRY_OWNER_YES set to the owner\'s quoted yes)')
    a.kit = os.path.realpath(a.kit) if a.kit else a.project
    a.trace = a.trace or os.path.join(a.project, 'carry-trace.json')
    L = json.load(open(a.list))
    if a.verify:
        good = verify(L, a) if a.shape == 'B' else verify_A(L, a)
        if good and a.close_step and a.shape == 'B':
            r = subprocess.run(['node', os.path.join(a.kit, 'cp.mjs'), 'step', carry_task(L), '4', '--who', a.who, '--project', a.project], capture_output=True, text=True)
            print('step 4:', (r.stdout + r.stderr).strip())
        sys.exit(0 if good else 1)
    P = plan_B(L, a) if a.shape == 'B' else plan_A(L, a)
    if a.rebuild_trace:
        P = [p for p in P if p['stage'] != 'positions']
        ids = {}
        cur = None
        for ln in open(a.rebuild_trace, encoding='utf8'):
            m = re.match(r'#(\d+) ', ln)
            if m: cur = int(m.group(1)); continue
            m = re.match(r'\s+-> (L\d+(?:, L\d+)*) appended', ln)
            if m and cur: ids[cur] = m.group(1).split(', ')
        trace = {}
        for i, p in enumerate(P, 1):
            if p['v1'] and i in ids:
                trace.setdefault(p['v1'], []).extend(ids[i])
        json.dump(trace, open(a.trace, 'w'), indent=1)
        print(f'rebuilt trace: {len(trace)} v1 keys from {len(ids)} logged commands (plan has {len(P)})')
        return
    if a.positions_only:
        P = [p for p in P if p['stage'] == 'positions']
        a.allow_nonempty = True
    problems = [] if a.positions_only else precheck(L, a, P)
    if problems:
        print('REFUSED before writing anything:')
        for p in problems:
            print('  -', p)
        sys.exit(1)
    if a.print_only:
        for p in P:
            print('node cp.mjs', ' '.join(x if len(x) < 100 else x[:90] + '...' for x in (p['argv'] if p['argv'][0] != '@marker' else ['@marker', p['argv'][1][:90]])))
        print(f'{len(P)} commands planned', file=sys.stderr)
        return
    trace, counts = run(P, a)
    if a.shape == 'A':   # shape A needs no trace: verify_A reads the ledger itself, and the real .ledger folder gets no extra file
        print(f"commands run {counts['commands']}, lines written {counts['lines_written']}, refusals {counts['refusals']}, "
              f"commands that warned {counts['commands_warned']}, warnings {counts['warnings']}")
        return
    if os.path.exists(a.trace) and a.allow_nonempty:  # a resume appends to the trace, it never replaces it
        old = json.load(open(a.trace))
        for k, v in trace.items():
            old.setdefault(k, []).extend(v)
        trace = old
    json.dump(trace, open(a.trace, 'w'), indent=1)
    print(f"commands run {counts['commands']}, lines written {counts['lines_written']}, refusals {counts['refusals']}, "
          f"commands that warned {counts['commands_warned']}, warnings {counts['warnings']}; trace {a.trace}")


if __name__ == '__main__':
    main()
