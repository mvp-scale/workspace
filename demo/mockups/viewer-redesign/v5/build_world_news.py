#!/usr/bin/env python3
"""Builds v5/world-news.html (static mock-up) from window files only. Python stdlib only, no network.
Every number is computed here from run.json / chain.jsonl; S(n, source) records a number-to-source table that is printed.
Only the headline (field `title`) of an item is copied: never article body text, never the url."""
import json, html, re, os, statistics, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__))
V4 = os.path.join(HERE, '..', 'v4', 'engine.html')
W = '/workspace/demo/mockups/structure-live/runs-e2e-%d/trace/'
E = html.escape
src = []
def S(n, s):
    src.append((str(n), s)); return str(n)

run = {n: json.load(open(W % n + 'run.json')) for n in (104, 105, 107)}
R = run[107]
RJ, CJ = 'runs-e2e-107/trace/run.json', 'runs-e2e-107/trace/chain.jsonl'
items = []
for ln in open(W % 107 + 'chain.jsonl'):
    o = json.loads(ln); it = json.loads(o['line']); items.append(it)
N = len(items)
tot = lambda it: it['total_ms']
byms = sorted(items, key=tot)
fastest, slowest = byms[0], byms[-1]
sumsteps = lambda it: sum(s['ms'] for s in it['stages'])

# ---------- window numbers ----------
traced = R['counts']['traced']; found = R['counts']['rows_found_since_start']
p50, p90 = R['total_p50_ms'], R['total_p90_ms']
b50, b90 = R['budget_ms']['p50'], R['budget_ms']['p90']
st = R['stages']; NSTEP = len(st)
ran_steps = [k for k, v in st.items() if v['ran'] > 0]
na_steps = [k for k, v in st.items() if v['not_attached'] > 0]
def_steps = [k for k, v in st.items() if v.get('deferred')]
chain_med = statistics.median(tot(i) for i in items)
over_n = R['over_budget_n']
def verdict(v, b): return 'over budget' if v > b else 'within budget'
both = ('over budget at both' if p50 > b50 and p90 > b90 else 'within budget at both' if p50 <= b50 and p90 <= b90
        else 'over budget at the median only' if p50 > b50 else 'over budget at the slowest tenth only')

# ---------- draft step -> stage map (viewer.html line ~389 STEP_STAGE; 7 steps doubtful) ----------
STEP_STAGE = dict(windows='understand', area_function='understand', domain_rollup='understand', topic_landing='understand', condition='understand', place_student='understand', function_sentence='understand', time='understand', factuality_story='understand',
  scan_dates='extract', facts='extract', independent_counter='extract', tags_bundles='extract', span_rules='extract', place_linker='extract', ner_fewnerd='extract', claims_v1='extract',
  identity_g4='connect', contradictions='connect', journal_durable='connect', capability_list='connect', structure_pack='knowledge', novelty='knowledge', decider='decision')
RUN7 = [('read', 'Read'), ('understand', 'Understand'), ('extract', 'Extract'), ('connect', 'Connect'), ('knowledge', 'Knowledge'), ('world-state', 'World state'), ('decision', 'Decision')]
STEPNAME = dict(windows='Reads the article in windows', scan_dates='Finds dates', facts='Pulls out facts', independent_counter='Counts names, dates, amounts a second way', tags_bundles='Tags change words', span_rules='Finds spans (months, years, numbers)',
  place_linker='Links places to countries', area_function='Topic and story type (small model)', domain_rollup='Rolls the topic up to a domain', topic_landing='Lands the topic on the IPTC tree', condition='Reads the condition', place_student='Places the story in a world region',
  capability_list='Lists what the actors do', structure_pack='Places terms in the knowledge structure', decider='Decider: answer or abstain', function_sentence='Sentence function', novelty='Novelty', time='Time', factuality_story='Factuality',
  journal_durable='Checks the journal for repeats', ner_fewnerd='Names of people, places, organisations', claims_v1='Claims', identity_g4='Entity identity', contradictions='Contradictions')
STATE = dict(ran='ran', empty='ran, found nothing', abstain='abstained (not sure enough)', deferred='left for the slow clock', not_attached='not plugged in', error='error', timeout='timed out')
FIELD = dict(story_type='Story type', topic='Topic', topic_node='Topic node (IPTC tree)', change='Change', size='Size', traits='Traits')
OUTCOME = dict(ANSWER_PROVISIONAL='answered, provisional', ABSTAIN_LOW_CONFIDENCE='abstained: not sure enough', ABSTAIN_NOT_ADMITTED='abstained: this field is not admitted yet')
def nice(s): return str(s).replace('_', ' ')
def pc(x): return f'{round(float(x) * 100)}%'
def plural(n, w, ws=None): return f'{n} {w if n == 1 else (ws or w + "s")}'

def got(s):
    """What this step got, in plain words, from its `out`. Returns text."""
    o, n = s['out'], s['name']
    if s['state'] == 'not_attached':
        why = (s.get('why') or '').split(':', 1)[-1].strip()
        return 'Built or planned but not plugged into the chain.' + (' ' + why.split(';')[0][:150] if why else '')
    if s['state'] == 'deferred': return 'Computed after the window by the slow clock; shown provisional.'
    if not isinstance(o, dict): return s.get('why') or 'no output'
    try:
        if n == 'windows': return f"read {plural(o['windows'], 'window')}, {o['pct_body_read']}% of the body"
        if n == 'scan_dates': return f"found {plural(o['dates'], 'date')}, {o['dates_resolved']} resolved; {sum(o['spots'].values())} text spots marked"
        if n == 'facts': k = o['kinds']; return f"{plural(k.get('triple', 0), 'triple')}, {plural(k.get('name', 0), 'name')}, {plural(k.get('amount', 0), 'amount')}; {o['stated']} stated, {o['unbound']} not tied to a speaker"
        if n == 'independent_counter': return f"{plural(o.get('name', 0), 'name')}, {plural(o.get('date', 0), 'date')}, {plural(o.get('amount', 0), 'amount')} by the second count"
        if n == 'tags_bundles': return (s.get('why') or 'no change words found') if not o['hits'] else f"{plural(o['bundles'], 'change bundle')}, {plural(o['hits'], 'hit')}"
        if n == 'span_rules': k = o['kinds']; return f"{sum(k.values())} spans: " + ', '.join(f'{v} {nice(a)}' for a, v in sorted(k.items(), key=lambda x: -x[1])[:3])
        if n == 'place_linker':
            c = o.get('country') or {}
            return (f"country {c.get('iso2')} ({c.get('mentions')} mentions), " if c else 'no single country; ') + f"{plural(o['places'], 'place')} linked" + (f", region {o['region']}" if o.get('region') else '')
        if n == 'area_function':
            t, y = o['topic'][0], o['story_type'][0]
            return f"topic: {nice(t[0])} ({pc(t[1])}); story type: {nice(y[0])} ({pc(y[1])})"
        if n == 'domain_rollup': t = o['top'][0]; return f"domain: {t[0]} ({pc(t[1])})"
        if n == 'topic_landing':
            d = o['landing_decision']; return f"{'answered' if d.startswith('ANSWER') else 'abstained'} on the IPTC tree; best node scored {o['best']['score']}, margin {o['best']['margin']}; {plural(o['n_sent'], 'sentence')} voted"
        if n == 'condition': return f"condition {'present' if o['present'] else 'not present'} (confidence {pc(o['present_conf'])}), {o['status']}"
        if n == 'place_student': return f"region: {o['top1']} ({pc(o['top'][0][1])}), {'answered' if o['answered'] else 'abstained'}"
        if n == 'capability_list': return f"{plural(o['n_recurring'], 'recurring action')}" + (f" ({o['recurring'][0]})" if o['recurring'] else '') + f", {plural(o['n_candidate'], 'candidate')}, from {o['triples']} triples"
        if n == 'structure_pack': return f"{o['n_placed']} of {o['n_terms']} terms placed ({pc(1 - o['unplaced_share'])}); {o['in_topic']} in the topic"
        if n == 'decider':
            a = sum(1 for v in o.values() if v.startswith('ANSWER')); return f"{a} of {len(o)} fields answered, {len(o) - a} abstained"
        if n == 'journal_durable': return f"story seen {o['kind']}; {plural(o['publishers'], 'publisher')}; {'kept' if o['durable'] else 'not kept'}"
        if n == 'ner_fewnerd': k = o['by_coarse']; return f"{o['mentions']} names: " + ', '.join(f'{v} {a}' for a, v in sorted(k.items(), key=lambda x: -x[1])[:3])
    except Exception:
        pass
    return s.get('why') or 'output recorded (not summarised)'

# ---------- history across windows ----------
def nran(r): return sum(1 for v in r['stages'].values() if v['ran'] > 0)
hist = {n: dict(p50=run[n]['total_p50_ms'], p90=run[n]['total_p90_ms'], n=run[n]['counts']['traced'], over=run[n]['over_budget_n'], steps=nran(run[n]), nst=len(run[n]['stages'])) for n in run}
same_code = len({run[n]['code_hash'] for n in run}) == 1
same_models = all(run[104]['model_sha'] == run[n]['model_sha'] for n in run)
def hline(key, fmt='{:.0f}'):
    return ' vs '.join(f'window {n}: ' + fmt.format(hist[n][key]) for n in (104, 105, 107))

# ---------- traced item and 8 others ----------
mid = sorted(items, key=lambda i: abs(tot(i) - p50))[0]
rank = {i['seq']: k for k, i in enumerate(byms)}  # 0 = fastest
others_pool = [i for i in byms if i['seq'] not in (mid['seq'], fastest['seq'], slowest['seq'])]
step = len(others_pool) / 8
others = [others_pool[int(k * step + step / 2)] for k in range(8)]
shown = [mid] + [i for i in (fastest, slowest) if i['seq'] != mid['seq']] + others
_u = {}
for i in shown: _u.setdefault(i['seq'], i)
shown = list(_u.values())

def sourced_num(x, srcs): return S(x, srcs)

# ---------- render ----------
def bar(ms, mx, state):
    w = 0 if mx == 0 else max(1.5 if ms > 0 else 0, ms / mx * 100)
    return f'<span class="bar"><i class="b-{state}" style="width:{w:.1f}%"></i></span>'

def render_item(it, default=False):
    steps = it['stages']; mx = max(s['ms'] for s in steps); sm = sumsteps(it)
    r = rank[it['seq']] + 1
    tag = ' <span class="chip keep">fastest of the window</span>' if it is fastest else ' <span class="chip rem">slowest of the window</span>' if it is slowest else ''
    ok = abs(sm - tot(it)) / tot(it) <= 0.02
    o = [f'<section class="item{" def" if default else ""}" id="item-{it["seq"]}"><div class="lbl">Traced item: one real item run through the chain</div>'
         f'<h2 class="hl">{E(it["title"])}</h2>'
         f'<p class="muted">{E(it["source"])} · published {E(it["published"])} · item {it["seq"]} of {N} in window 107 · rank {r} of {N} by speed (1 = fastest){tag}</p>'
         f'<p class="job">It ran in <b class="num">{tot(it):.0f} ms</b> through {len(steps)} steps ({sum(1 for s in steps if s["state"] in ("ran", "empty", "abstain"))} ran, {sum(1 for s in steps if s["state"] == "deferred")} left for the slow clock, {sum(1 for s in steps if s["state"] == "not_attached")} not plugged in). '
         f'The budget for one item at the median is {b50} ms{", so this item is over it" if tot(it) > b50 else ", and this item is within it"}. Longest step: {E(STEPNAME.get(longest(it)["name"], longest(it)["name"]))} at {longest(it)["ms"]:.0f} ms.</p>'
         f'<p class="muted check {"okc" if ok else "badc"}">Check: the step times add up to {sm:.2f} ms; the item record field <code>total_ms</code> says {tot(it):.2f} ms; difference {abs(sm - tot(it)) / tot(it) * 100:.3f}% ({"within" if ok else "outside"} the 2% line).</p>']
    by = {k: [] for k, _ in RUN7}
    for s in steps: by[STEP_STAGE.get(s['name'], 'knowledge')].append(s)
    for k, lab in RUN7:
        ss = by[k]
        o.append(f'<div class="grp"><div class="gh"><b>{lab}</b><span class="muted">{len(ss)} step{"s" if len(ss) != 1 else ""} · {sum(s["ms"] for s in ss):.0f} ms</span></div>')
        if not ss: o.append('<div class="row none">No step is mapped to this stage in the draft map.</div>')
        for s in ss:
            o.append(f'<div class="row st-{s["state"]}"><div class="nm">{E(STEPNAME.get(s["name"], s["name"]))}<small>{E(s["name"])} · {E(s["kind"])}</small></div>'
                     f'{bar(s["ms"], mx, s["state"])}<div class="ms num">{s["ms"]:.1f} ms</div><div class="stt"><span class="pill p-{s["state"]}">{E(STATE.get(s["state"], s["state"]))}</span></div><div class="got">{E(got(s))}</div></div>')
        o.append('</div>')
    d = it['decider']
    o.append('<div class="grp"><div class="gh"><b>The decider\'s answers</b><span class="muted">answer or abstain, per field</span></div>')
    for f, v in d.items():
        oc = v['outcome']; ans = (v.get('answer_or_proposed') or '').strip()
        why = v.get('reason') or v.get('marker') or ''
        o.append(f'<div class="row dec"><div class="nm">{E(FIELD.get(f, f))}<small>{E(f)}</small></div><div class="stt"><span class="pill {"p-ran" if oc.startswith("ANSWER") else "p-abstain"}">{E(OUTCOME.get(oc, oc))}</span></div>'
                 f'<div class="got wide">{("proposed: " + E(nice(ans))) if ans and ans != "not run" else "no answer proposed"}. Why: {E(nice(why).lower()) if why else "no reason recorded"}; harvest: {E(nice(v.get("harvest", "")).lower())}.</div></div>')
    o.append('</div></section>')
    return '\n'.join(o)

longest = lambda it: max(it['stages'], key=lambda s: s['ms'])
# ---------- answer line ----------
def num(label, sheet, val): return f'<button class="numb" data-open="{sheet}" title="Open the evidence behind this number">{E(val)}</button>'
n_traced = S(traced, f'{RJ} counts.traced'); n_found = S(found, f'{RJ} counts.rows_found_since_start')
v_p50 = S(round(p50), f'{RJ} total_p50_ms = {p50}'); v_p90 = S(round(p90), f'{RJ} total_p90_ms = {p90}')
v_b50 = S(b50, f'{RJ} budget_ms.p50'); v_b90 = S(b90, f'{RJ} budget_ms.p90')
v_ran = S(len(ran_steps), f'{RJ} stages: count of steps with ran > 0'); v_nst = S(NSTEP, f'{RJ} stages: number of step entries')
answer = (f'The chain answered {num("", "sh-items", n_traced)} of {num("", "sh-items", n_found)} items in window {num("", "sh-window", "107")}: '
          f'median {num("", "sh-median", v_p50)} ms against a {num("", "sh-budget", v_b50)} ms budget, slowest tenth {num("", "sh-p90", v_p90)} ms against {num("", "sh-budget", v_b90)}: {both}. '
          f'{num("", "sh-steps", v_ran)} of {num("", "sh-steps", v_nst)} steps ran.')
S('window 107', f'{RJ} run_id {R["run_id"]}')
slow_steps = sorted(st.items(), key=lambda kv: -(kv[1]['p50_ms'] or 0))
ws_name, ws_ms = slow_steps[0][0], slow_steps[0][1]['p50_ms']
it_long = longest(mid)
pn = lambda k: STEPNAME.get(k, k)
v_itms = S(round(it_long['ms']), f'{CJ} item seq {mid["seq"]} longest stages[].ms'); v_wms = S(round(ws_ms), f'{RJ} stages.{ws_name}.p50_ms (highest step median)')
v_gap50, v_gap90 = S(round(p50), f'{RJ} total_p50_ms'), S(round(p90), f'{RJ} total_p90_ms')
nextmove = (f'<b>Next move:</b> look first at {E(pn(it_long["name"]))}, {num("", "sh-steps", v_itms)} ms, the slowest step in the item below; '
            f'across the window the slowest step by median is {E(pn(ws_name))}, {num("", "sh-steps", v_wms)} ms, so cutting or moving that step is the way to get under budget.')
success = (f'<b>Success looks like:</b> median under {num("", "sh-budget", S(b50, RJ + " budget_ms.p50"))} ms and slowest tenth under {num("", "sh-budget", S(b90, RJ + " budget_ms.p90"))} ms for the window; '
           f'today {num("", "sh-median", v_gap50)} and {num("", "sh-p90", v_gap90)}, a gap of {round(p50 - b50) if p50 > b50 else 0} ms and {round(p90 - b90) if p90 > b90 else 0} ms.')

# ---------- sheets ----------
def sheet(sid, title, definition, evidence, history, source):
    ev = ''.join(f'<tr><td>{r[0]}</td><td class="r">{r[1]}</td></tr>' for r in evidence)
    return (f'<details name="more" id="{sid}" class="sheet"><summary><b>{E(title)}</b></summary><div>'
            f'<p><span class="k">Definition</span> {E(definition)}</p>'
            f'<p class="k">Evidence</p><table><tbody>{ev}</tbody></table>'
            f'<p><span class="k">Source</span> <code>{E(source)}</code></p>'
            f'<p><span class="k">History</span> {history}</p></div></details>')

def itrow(it, extra=''): return (f'<a href="#item-{it["seq"]}">{E(it["title"])}</a>', f'{tot(it):.0f} ms{extra}')
sh = []
sh.append(sheet('sh-items', f'{traced} of {found} items answered',
    'An item is answered when it went through the whole chain and got a record with a decider verdict; the second number is how many items the news queue offered in this window.',
    [('Items traced', f'{traced}'), ('Items the queue offered since the window started', f'{found}'), ('Items skipped', f'{R["counts"]["skipped"]}'), ('Items never ready', f'{R["counts"]["never_ready_since_start"]}'),
     ('Item records in chain.jsonl', f'{N}'), ('Window size note', 'small window (under 100 items)' if N < 100 else '100 items or more')],
    hline('n') + '. ' + ('The three windows ran the same engine code.' if same_code else 'The engine code changed between windows.'), f'{RJ} counts; {CJ} line count'))
t0, t1 = R['start_epoch'], R['ends_epoch']
sh.append(sheet('sh-window', f'Window 107',
    'A window is one run of the chain over a batch of news items, from a start time to a stop time.',
    [('Run id', E(R['run_id'])), ('State', E(R['state'])), ('Started (UTC)', datetime.datetime.fromtimestamp(t0, datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')), ('Length', f'{(t1 - t0) / 60:.0f} min'),
     ('Engine code', 'same code in windows 104, 105 and 107' if same_code else 'code differs between windows'), ('Models', 'same model files in all three windows' if same_models else 'model files differ between windows')],
    f'windows 104, 105, 107 compared by code_hash and model_sha: {"no change" if same_code and same_models else "changed"}.', f'{RJ} run_id, state, start_epoch, ends_epoch, code_hash, model_sha (and the same in runs-e2e-104, -105)'))
mids = byms[N // 2 - 2: N // 2 + 2]
sh.append(sheet('sh-median', f'Median {round(p50)} ms',
    'The median is the middle item: half the items were faster than this, half slower.',
    [('Median in run.json (total_p50_ms)', f'{p50:.2f} ms'), (f'Median recomputed from the {N} item totals in chain.jsonl', f'{chain_med:.2f} ms (differs from run.json by {abs(chain_med - p50) / p50 * 100:.1f}%: run.json takes the lower of the two middle items, this is their average)'),
     ('Budget for the median', f'{b50} ms: {verdict(p50, b50)} by {abs(p50 - b50):.0f} ms')] + [itrow(i, ' (near the middle)') for i in mids],
    hline('p50', '{:.0f} ms') + f'. Window 107 is {"slower" if hist[107]["p50"] > hist[105]["p50"] else "faster"} than 105 at the median.', f'{RJ} total_p50_ms; {CJ} item field total_ms'))
five = byms[::-1][:5]
sh.append(sheet('sh-p90', f'Slowest tenth {round(p90)} ms',
    'The slowest tenth is the time that nine of ten items beat: 9 in 10 items finished faster than this.',
    [('Slowest tenth in run.json (total_p90_ms)', f'{p90:.2f} ms'), ('Budget for the slowest tenth', f'{b90} ms: {verdict(p90, b90)} by {abs(p90 - b90):.0f} ms'),
     ('Items over their budget (run.json over_budget_n)', f'{over_n} of {N}')] +
    [(f'<a href="#item-{i["seq"]}">{E(i["title"])}</a><br><small class="muted">longest step: {E(STEPNAME.get(longest(i)["name"], longest(i)["name"]))}, {longest(i)["ms"]:.0f} ms</small>', f'{tot(i):.0f} ms') for i in five],
    hline('p90', '{:.0f} ms') + '.', f'{RJ} total_p90_ms, over_budget_n; {CJ} total_ms, stages[].ms'))
sh.append(sheet('sh-budget', f'Budget {b50} ms and {b90} ms',
    'The budget is the time we said the chain should take: one limit for the middle item and one for the slowest tenth.',
    [('Budget at the median', f'{b50} ms; measured {p50:.0f} ms: {verdict(p50, b50)}'), ('Budget at the slowest tenth', f'{b90} ms; measured {p90:.0f} ms: {verdict(p90, b90)}'),
     ('Items that went over their budget', f'{over_n} of {N}')],
    'Budget the same in windows ' + ', '.join(str(n) for n in run if run[n]['budget_ms'] == R['budget_ms']) + '; set as run.json budget_ms.', f'{RJ} budget_ms'))
sh.append(sheet('sh-steps', f'{len(ran_steps)} of {NSTEP} steps ran',
    'A step is one tool or model in the chain. It "ran" if it produced a result on at least one item in this window; the rest are not plugged in or left for the slow clock.',
    [('Ran on at least one item', f'{len(ran_steps)}')] + [('Slowest by median: ' + E(pn(k)), f'{(v["p50_ms"] or 0):.0f} ms') for k, v in slow_steps[:3]] + [('Not plugged in: ' + E(STEPNAME.get(k, k)), f'0 of {st[k]["not_attached"]} items') for k in na_steps] +
    [('Left for the slow clock: ' + E(STEPNAME.get(k, k)), f'{st[k]["deferred"]} items deferred') for k in def_steps] +
    [('Draft stage map', 'the step-to-stage grouping on this page is a draft; 7 of its 24 steps are doubtful')],
    hline('steps', '{:.0f} steps ran') + '.', f'{RJ} stages[step].ran / not_attached / deferred; STEP_STAGE in knowledge_pipeline/.ledger/viewer.html line 428 (draft map)'))
S(len(ran_steps), f'also {len(na_steps)} not plugged in and {len(def_steps)} deferred = {len(ran_steps) + len(na_steps) + len(def_steps)} steps')

# ---------- other items list ----------
def li(i, lab=''): return f'<li><a href="#item-{i["seq"]}">{E(i["title"])}</a> <span class="ms2 num">{tot(i):.0f} ms</span>{lab}</li>'
pick = (f'<div class="lbl">Pick another item</div><p class="muted">Shortcuts: <a href="#item-{fastest["seq"]}">fastest item, {tot(fastest):.0f} ms</a> · <a href="#item-{slowest["seq"]}">slowest item, {tot(slowest):.0f} ms</a> · <a href="#item-{mid["seq"]}">the item shown first (closest to the median)</a></p><ul class="pick">'
        + ''.join(li(i) for i in others) + '</ul>')
S(f'{tot(mid):.2f}', f'{CJ} item seq {mid["seq"]} total_ms'); S(f'{sumsteps(mid):.2f}', f'sum of stages[].ms of item seq {mid["seq"]}')
S(f'{tot(fastest):.0f}', f'{CJ} fastest item total_ms'); S(f'{tot(slowest):.0f}', f'{CJ} slowest item total_ms')

# ---------- CSS from v4 engine.html + page additions ----------
css = re.search(r'<style>.*?</style>', open(V4).read(), re.S).group(0)
extra = '''<style>
.eyebrow{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--t3);padding:8px 0 0}
.answer{font-size:22px;line-height:1.45;margin:6px 0 10px;letter-spacing:-.01em;max-width:62ch}
.nx{font-size:15px;margin:4px 0;max-width:80ch}.numb{font:inherit;color:var(--accent);background:none;border:0;border-bottom:2px dotted var(--accent);padding:0 1px;cursor:pointer;font-weight:700}.numb:hover{background:#5ad1c422}
.sheets{margin-top:6px}.sheet{margin:6px 0}.sheet summary{padding:9px 14px;font-size:13.5px}.sheet .k{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--t3);margin-right:8px}p.k{margin:10px 0 4px}
.sheet table{table-layout:auto}.sheet td.r{text-align:right;white-space:nowrap;color:var(--t1)}code{font-size:12px;color:var(--t2)}
.item:not(.def){display:none}.item:target{display:block}.items:has(.item:target) .item.def:not(:target){display:none}
.hl{font-size:24px;line-height:1.3;margin:4px 0 4px;letter-spacing:-.01em}.num{font-variant-numeric:tabular-nums}.check.okc{color:var(--good)}.check.badc{color:var(--stop)}
.grp{margin:14px 0;border:1px solid var(--line);border-radius:var(--r);background:var(--panel);padding:4px 14px 8px}.gh{display:flex;gap:12px;align-items:baseline;padding:8px 0;border-bottom:1px solid var(--line)}.gh b{font-size:15px}
.row{display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1.6fr) 72px minmax(0,1.5fr);gap:6px 12px;align-items:center;padding:9px 0;border-bottom:1px solid var(--hair)}.row:last-child{border-bottom:0}
.row .nm small{display:block;color:var(--t3);font-size:11px}.row .ms{text-align:right;color:var(--t1)}.row .got{grid-column:1/-1;color:var(--t2);font-size:13px}.row .got.wide{grid-column:2/-1}.row.none{color:var(--t3);display:block}
.bar{display:block;height:9px;background:#ffffff0a;border-radius:5px;overflow:hidden}.bar i{display:block;height:100%;border-radius:5px;background:var(--live)}
.bar .b-empty{background:var(--quiet)}.bar .b-abstain{background:var(--warn)}.bar .b-deferred,.bar .b-not_attached{background:var(--quiet)}
.pill{font-size:12px;padding:2px 9px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}.p-ran{color:var(--good);border-color:var(--good)}.p-empty{color:var(--t2)}.p-abstain{color:var(--warn);border-color:var(--warn)}.p-deferred,.p-not_attached{color:var(--t3);border-style:dashed}
.row.dec{grid-template-columns:minmax(0,2fr) minmax(0,2.4fr) minmax(0,3fr)}
ul.pick{list-style:none;padding:0;margin:0}ul.pick li{padding:7px 0;border-bottom:1px solid var(--hair);display:flex;justify-content:space-between;gap:16px}.ms2{color:var(--t2);white-space:nowrap}
@media(max-width:700px){.row{grid-template-columns:1fr 70px}.row .bar{grid-column:1/-1}.row.dec{grid-template-columns:1fr}.row .got.wide{grid-column:1/-1}.answer{font-size:19px}}
</style>'''

body = f'''<div class="eyebrow">World news · mock-up v5 · static, built from window 107 files · this page holds one headline, keep it local</div>
<p class="answer" id="answer">{answer}</p>
<p class="nx">{nextmove}</p>
<p class="nx">{success}</p>
<p class="muted">Computed from run.json. Small window: {N} items, under 100. Click any number to see what it means, the evidence rows and the history.</p>
<div class="sheets">{''.join(sh)}</div>
<div class="items">{''.join(render_item(i, i is mid) for i in shown)}</div>
{pick}
<footer>Step-to-stage grouping is a <b>draft map</b> (STEP_STAGE in viewer.html, line 428); 7 of its 24 steps are doubtful, so a step may sit under the wrong stage. Windows read: <code>{E(RJ)}</code>, <code>{E(CJ)}</code> and the run.json files of windows 104 and 105. Only headlines are shown, never article text.</footer>'''

script = '''<script>
(function(){
  var app = document.getElementById('app');
  var snap = Array.prototype.map.call(app.childNodes, function(n){ return n.cloneNode(true); });
  var openIds = [];  // ids of open details, remembered across redraws
  function remember(){ openIds = Array.prototype.map.call(app.querySelectorAll('details[open]'), function(d){ return d.id; }).filter(Boolean); }
  function redraw(){
    remember();
    app.replaceChildren.apply(app, snap.map(function(n){ return n.cloneNode(true); }));
    openIds.forEach(function(id){ var d = document.getElementById(id); if (d) d.open = true; });
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('[data-open]');
    if (!b) return;
    var d = document.getElementById(b.getAttribute('data-open'));
    if (d) { d.open = true; d.scrollIntoView({block:'nearest'}); }
  });
  window.__redrawTest = function(){ redraw(); return Array.prototype.map.call(app.querySelectorAll('details[open]'), function(d){ return d.id; }); };
  window.redraw = redraw;
})();
</script>'''
page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>World news (mock-up v5)</title>'
        f'<link rel="stylesheet" href="common.css">{css}{extra}</head><body><div class="wrap"><div id="app">{body}</div></div>{script}</body></html>')
out = os.path.join(HERE, 'world-news.html')
open(out, 'w').write(page)

# ---------- checks and number-to-source table ----------
sm, tt = sumsteps(mid), tot(mid)
diff = abs(sm - tt) / tt * 100
plain = re.sub(r'<[^>]+>', '', answer)
print('ANSWER LINE:', plain)
print(f'TRACED ITEM seq {mid["seq"]}: item total_ms field = {tt:.2f}; sum of per-step ms = {sm:.2f}; difference {diff:.4f}% (method: total = chain.jsonl item field total_ms; sum = sum of stages[].ms)')
print('PASS within 2%:', diff <= 2)
print('Items shown:', len(shown), '| first 200px check: answer is the first element in #app')
print('\nNUMBER -> SOURCE')
for n, s in src: print(f'  {n:>10}  <- {s}')
print('wrote', out)
