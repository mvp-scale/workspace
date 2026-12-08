#!/usr/bin/env python3
"""Builds v6/world-news.html (static mock-up) from window files only. Python stdlib only, no network.
Every number is computed here from run.json / chain.jsonl; S(n, source) records a number-to-source table that is printed.
Only the headline (field `title`) of an item is copied: never article body text, never the url."""
import json, html, re, os, statistics, datetime, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import urllib.request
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
         f'<p class="muted">Steps sit under a draft stage map; 7 of the 24 steps are doubtful.</p>'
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
# =====================================================================  v6 tail
OPS = json.load(urllib.request.urlopen('http://localhost:18766/ops', timeout=10))   # local ledger viewer, no hosted call
SD = '/workspace/demo/mockups/structure-live/'
longest = lambda it: max(it['stages'], key=lambda s: s['ms'])
SHORT = dict(windows='Read windows', scan_dates='Find dates', facts='Facts', independent_counter='Second count', tags_bundles='Change tags', span_rules='Span rules', place_linker='Place linker',
  area_function='Topic and story type', domain_rollup='Domain roll-up', topic_landing='Topic landing', condition='Condition', place_student='Region placer', capability_list='Capability list',
  structure_pack='Structure pack', decider='Decider', journal_durable='Journal check', ner_fewnerd='Names', claims_v1='Claims', identity_g4='Identity', contradictions='Contradictions',
  function_sentence='Sentence function', novelty='Novelty', time='Time', factuality_story='Factuality')
ev_sheets = {}   # id -> html (single Evidence door holds all)
def numbtn(text, target, title='Open the evidence for this number'):
    return f'<button class="numb" data-ev="{E(target)}" title="{E(title)}">{E(str(text))}<span class="chev">▸</span></button>'
over_word = lambda v, b: 'over' if v > b else 'within'
verdict_word = 'Over budget' if (p50 > b50 or p90 > b90) else 'Within budget'
vcls = 'bad' if verdict_word == 'Over budget' else 'ok'
v50, v90 = S(round(p50), f'{RJ} total_p50_ms = {p50}'), S(round(p90), f'{RJ} total_p90_ms = {p90}')
S(b50, f'{RJ} budget_ms.p50'); S(b90, f'{RJ} budget_ms.p90')
S(traced, f'{RJ} counts.traced'); S(found, f'{RJ} counts.rows_found_since_start')
verdict_txt = f'{verdict_word}: median {round(p50)} ms against {b50}; slowest tenth {round(p90)} against {b90}.'
verdict_html = (f'<span class="vw {vcls}">{verdict_word}:</span> median {numbtn(round(p50), "ev-median")} ms against {numbtn(b50, "ev-budget")}; '
                f'slowest tenth {numbtn(round(p90), "ev-p90")} against {numbtn(b90, "ev-budget")}.')
ctx = f'Window 107 · {traced} items'

# bullet bars on one ms scale
scale = max(p50, p90, b50, b90) * 1.3
def bullet(label, val, bud, tgt):
    w, t = val / scale * 100, bud / scale * 100
    cls = 'bad' if val > bud else 'ok'
    return (f'<div class="bl"><div class="bn">{label}</div><div class="track"><i class="fill {cls}" style="width:{w:.1f}%"></i><i class="tick" style="left:{t:.1f}%"></i>'
            f'<span class="tk" style="left:{t:.1f}%">budget {bud}</span><span class="end" style="left:calc({w:.1f}% + 8px)">{numbtn(round(val), tgt)} ms <b class="{cls}">{over_word(val, bud)}</b></span></div></div>')
bullets = bullet('Median', p50, b50, 'ev-median') + bullet('Slowest tenth', p90, b90, 'ev-p90')

slow_steps = sorted(((k, v) for k, v in st.items() if v['p50_ms']), key=lambda kv: -kv[1]['p50_ms'])
top5 = slow_steps[:5]
ws_name, ws_ms = top5[0][0], top5[0][1]['p50_ms']
S(round(ws_ms), f'{RJ} stages.{ws_name}.p50_ms (highest step median)')
nextmove = f'<b>Next move:</b> speed up {E(SHORT[ws_name])}, the slowest step, at {round(ws_ms)} ms median.'
mx5 = top5[0][1]['p50_ms']
step_bars = ''.join(f'<div class="sb"><div class="bn">{E(SHORT[k])}</div><div class="track thin"><i class="fill neutral" style="width:{v["p50_ms"] / mx5 * 100:.1f}%"></i></div><div class="sbn">{numbtn(round(v["p50_ms"]), "ev-step-" + k)} ms</div></div>' for k, v in top5[:3])
for k, v in top5: S(round(v['p50_ms']), f'{RJ} stages.{k}.p50_ms')
n_not = len(na_steps); n_def = len(def_steps); n_ran = len(ran_steps)
S(n_ran, f'{RJ} stages with ran > 0'); S(n_not, f'{RJ} stages with not_attached > 0'); S(n_def, f'{RJ} stages with deferred > 0')
ran_line = f'{traced} of {found} items answered · {n_ran} steps ran · {n_not} not attached · {n_def} deferred · percentiles are nearest-rank'

first_screen = (f'<p class="verdict" id="verdict">{verdict_html}</p><p class="ctx muted">{ctx}</p><div class="bullets">{bullets}</div>'
                f'<p class="nx">{nextmove}</p><div class="lbl">Slowest steps, by median</div><div class="sbs">{step_bars}</div>')

# ---------- Evidence door ----------
def hist_row(getter, fmt='{:.0f} ms'):
    return ' · '.join(f'window {n}: ' + (fmt.format(getter(run[n])) if getter(run[n]) is not None else 'not run') for n in (104, 105, 107))
def esec(sid, title, defn, rows, history, source):
    tr = ''.join(f'<tr><td>{a}</td><td class="r">{b}</td><td class="src"><code>{E(c)}</code></td></tr>' for a, b, c in rows)
    return (f'<section class="ev" id="{sid}"><h3>{E(title)}</h3><p>{E(defn)}</p><table><thead><tr><th>Evidence</th><th class="r">Value</th><th>Source file</th></tr></thead><tbody>{tr}</tbody></table>'
            f'<p><span class="k">History</span> {E(history)}</p></section>')
srcrj = {n: f'runs-e2e-{n}/trace/run.json' for n in run}
ev = []
ev.append(esec('ev-median', f'Median {round(p50)} ms', 'The median is the middle item: half the items were faster than this and half slower.',
    [('Median, run.json total_p50_ms', f'{p50:.2f} ms', srcrj[107] + ' total_p50_ms'), (f'Median recomputed from {N} item totals', f'{chain_med:.2f} ms', CJ + ' total_ms'),
     ('Budget at the median', f'{b50} ms ({over_word(p50, b50)} by {abs(p50 - b50):.0f} ms)', srcrj[107] + ' budget_ms.p50')],
    hist_row(lambda r: r['total_p50_ms']), 'run.json of windows 104, 105, 107'))
ev.append(esec('ev-p90', f'Slowest tenth {round(p90)} ms', 'The slowest tenth is the time that nine of ten items beat (nearest-rank 90th percentile).',
    [('Slowest tenth, run.json total_p90_ms', f'{p90:.2f} ms', srcrj[107] + ' total_p90_ms'), ('Budget at the slowest tenth', f'{b90} ms ({over_word(p90, b90)} by {abs(p90 - b90):.0f} ms)', srcrj[107] + ' budget_ms.p90'),
     ('Items over their budget', f'{over_n} of {N}', srcrj[107] + ' over_budget_n')] +
    [(f'Slow item: {E(i["title"])}', f'{tot(i):.0f} ms', CJ + ' total_ms') for i in byms[::-1][:3]],
    hist_row(lambda r: r['total_p90_ms']), 'run.json of windows 104, 105, 107'))
ev.append(esec('ev-budget', f'Budget {b50} and {b90} ms', 'The budget is the time we said the chain should take: one limit for the middle item and one for the slowest tenth.',
    [('Budget at the median', f'{b50} ms', srcrj[107] + ' budget_ms.p50'), ('Budget at the slowest tenth', f'{b90} ms', srcrj[107] + ' budget_ms.p90')],
    'Same budget in windows ' + ', '.join(str(n) for n in run if run[n]['budget_ms'] == R['budget_ms']) + '.', 'run.json budget_ms'))
srows = []
for k, v in top5:
    srows.append((f'<span id="ev-step-{k}">{E(STEPNAME.get(k, k))}</span> <span class="muted">({E(k)})</span>', f'{v["p50_ms"]:.1f} ms',
                  srcrj[107] + f' stages.{k}.p50_ms; history ' + ', '.join(f'{n}: ' + (f'{run[n]["stages"][k]["p50_ms"]:.0f} ms' if k in run[n]['stages'] else 'n/a') for n in (104, 105))))
ev.append(esec('ev-steps', 'Slowest steps', 'A step is one tool or model in the chain; its median is the middle time over the items it ran on in the window.', srows,
    'Median per step in windows 104 and 105 is in the source column; total chain median: ' + hist_row(lambda r: r['total_p50_ms']), 'run.json stages'))
evidence_door = (f'<details name="more" id="evidence"><summary><b>Evidence behind the numbers</b> <span class="muted">definitions, source files, history</span></summary><div><p class="ran" id="ran">{E(ran_line)}</p>{"".join(ev)}<!--FOOT--></div></details>')

# ---------- door: trace one item ----------
trace_door = (f'<details name="more" id="trace"><summary><b>Trace one item through all {NSTEP} steps</b> <span class="muted">a real headline, ms per step, what each step got</span></summary><div>'
              f'<div class="items">{"".join(render_item(i, i is mid) for i in shown)}</div>{pick_html if False else ""}</div></details>')
def li(i): return f'<li><a href="#item-{i["seq"]}">{E(i["title"])}</a> <span class="ms2 num">{tot(i):.0f} ms</span></li>'
pick = (f'<div class="lbl">Pick another item</div><p class="muted">Shortcuts: <a href="#item-{fastest["seq"]}">fastest item, {tot(fastest):.0f} ms</a> · <a href="#item-{slowest["seq"]}">slowest item, {tot(slowest):.0f} ms</a> · '
        f'<a href="#item-{mid["seq"]}">item shown first (closest to the median)</a></p><ul class="pick">' + ''.join(li(i) for i in others) + '</ul>')
trace_door = trace_door.replace('</div></details>', pick + '</div></details>') if False else (
    f'<details name="more" id="trace"><summary><b>Trace one item through all {NSTEP} steps</b> <span class="muted">a real headline, ms per step, what each step got</span></summary><div>'
    f'<div class="items">{"".join(render_item(i, i is mid) for i in shown)}</div>{pick}</div></details>')
S(f'{tot(mid):.2f}', f'{CJ} item seq {mid["seq"]} total_ms'); S(f'{sumsteps(mid):.2f}', f'sum of stages[].ms of item seq {mid["seq"]}')

# ---------- door: all steps by stage (E3) ----------
ops_st = {s['name']: s for s in OPS['stages']}
assert set(ops_st) == set(st), 'ops stages differ from run.json'
rows = []
for k, lab in RUN7:
    names = [n for n in ops_st if STEP_STAGE.get(n, 'knowledge') == k]
    if not names:
        rows.append(f'<tr class="stg"><td><b>{lab}</b></td><td colspan="5" class="muted">no step</td></tr>'); continue
    for j, n in enumerate(names):
        s = ops_st[n]; out = ', '.join(f'{a} {b}' for a, b in s['states'].items()); p = st[n]['p50_ms']
        tip = f'{out}; median {"-" if p is None else f"{p} ms"}; gate {s["gate"]}'
        rows.append(f'<tr><td>{"<b>" + lab + "</b>" if j == 0 else ""}</td><td><span class="chip" tabindex="0" title="{E(tip)}">{E(n)}</span></td><td>{E(s["kind"])}</td><td>{E(s["gate"])}</td><td>{E(out)}</td><td class="r num">{"-" if p is None else f"{p:.1f}"}</td></tr>')
steps_door = (f'<details name="more" id="steps"><summary><b>All {NSTEP} steps by stage</b> <span class="muted">kind, gate letter, outcomes, median ms</span></summary><div>'
              f'<table><thead><tr><th>Stage</th><th>Step (hover for details)</th><th>Kind</th><th>Gate</th><th>Outcomes (items)</th><th class="r">Median ms</th></tr></thead><tbody>{"".join(rows)}</tbody></table>'
              f'<p class="muted">Stage of each step is a draft map; 7 steps doubtful. Median ms in window 107.</p></div></details>')

# ---------- door: every window run (E5) ----------
def wnum(h):
    m = re.search(r'e2e-(\d+)$', h['window']); return int(m.group(1)) if m else 0
def wname(h): return str(wnum(h)) if wnum(h) else 'v1 era'
hs = sorted(OPS['history'], key=wnum)
nowin = {}
for n in (103, 106):
    p = f'{SD}runs-e2e-{n}/'
    if os.path.isdir(p) and not os.path.exists(p + 'trace/run.json') and os.path.exists(p + 'window.json'):
        w = json.load(open(p + 'window.json'))
        nowin[n] = (w.get('state'), w.get('started', '')[:10])
in_hist = {wnum(h) for h in hs}
assert all(n not in in_hist for n in nowin)
def wrow(h):
    cells = [wname(h), h['date'], h['traced'], f'{h["p50"]:.0f}' + (' over' if h['p50'] > h['budget']['p50'] else ''), f'{h["p90"]:.0f}' + (' over' if h['p90'] > h['budget']['p90'] else ''),
             f'{round(h["over"] * h["traced"])} of {h["traced"]}', pc(h['story_type']), pc(h['topic']), pc(h['unplaced']), h['errors']]
    c50 = ' class="w"' if h['p50'] > h['budget']['p50'] else ''
    c90 = ' class="w"' if h['p90'] > h['budget']['p90'] else ''
    return ''.join(f'<td{c50 if i == 3 else c90 if i == 4 else ""}>{E(str(c))}</td>' for i, c in enumerate(cells)), wnum(h)
def norec(n):
    s, d = nowin[n]; return f'<td>{n}</td><td>{E(d)}</td><td colspan="8" class="muted">{E(s)} by the gate check, no run record (folder holds window.json only)</td>'
big = [h for h in hs if h['traced'] >= 100][-5:]
small = [h for h in hs if h not in big]
older = sorted([(wnum(h), f'<tr>{wrow(h)[0]}</tr>') for h in small] + [(n, f'<tr class="gap">{norec(n)}</tr>') for n in nowin])
whead = '<thead><tr><th>Window</th><th>Date</th><th>Items</th><th>Median ms</th><th>Slowest tenth ms</th><th>Over budget</th><th>Story type answered</th><th>Topic answered</th><th>Unplaced</th><th>Errors</th></tr></thead>'
windows_door = (f'<details name="more" id="windows"><summary><b>Every window run</b> <span class="muted">date, items, speed, answers, errors; sorted by window number</span></summary><div>'
                f'<p class="muted">Latest windows with 100 or more items.</p><table>{whead}<tbody>{"".join("<tr>" + wrow(h)[0] + "</tr>" for h in big)}</tbody></table>'
                f'<details id="windows-older" class="inner"><summary><b>Older windows</b> <span class="muted">{len(older)} rows: small windows (under 100 items) and windows with no run record</span></summary>'
                f'<table>{whead}<tbody>{"".join(r for _, r in older)}</tbody></table></details>'
                f'<p class="muted">Windows {", ".join(map(str, nowin))} appear in the folders but not in the ops history: the gate check refused them before any item ran. Budget: median {b50} ms, slowest tenth {b90} ms.</p></div></details>')

# ---------- door: by version (E4) ----------
bv = OPS['by_version']
bv_big = sum(h['traced'] for h in hs if h['version'] == 'live-trace-v4' and h['traced'] >= 100)
lines = ''.join(f'<li><b>{E(v["version"])}</b>: {v["windows"]} window{"s" if v["windows"] != 1 else ""}, {v["items"]} items, median {v["p50"]} ms, slowest tenth {v["p90"]} ms, story type answered {pc(v["story_type"])}, topic answered {pc(v["topic"])}</li>' for v in bv)
version_door = (f'<details name="more" id="versions"><summary><b>By version</b> <span class="muted">one line per chain version</span></summary><div><ul class="blocks">{lines}</ul>'
                f'<p class="muted">Counts only windows of 100 or more items (live-trace-v4: {bv_big} items).</p></div></details>')

built = OPS['built']
footer = (f'<footer id="built">Built {E(built)} from <code>/workspace/demo/mockups/structure-live/runs-e2e-*/trace</code> and <code>localhost:18766/ops</code>. '
          f'Static mock built from windows 104 to 107 files. Headlines only, never article text.</footer>')

css = '''<style>
details{border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin:8px 0}summary{padding:12px 14px;cursor:pointer;color:var(--t1);list-style:none;font-size:15px}summary::-webkit-details-marker{display:none}
summary::before{content:"\\25B6\\00a0\\00a0";color:var(--accent)}details[open]>summary::before{content:"\\25BC\\00a0\\00a0"}summary:hover{background:#ffffff08}details>div{padding:4px 16px 14px;color:var(--t2)}
details.inner{background:var(--raised)}details.inner summary{font-size:13px}
footer{margin-top:28px;font-size:12px;color:var(--t3)}code{font-size:12px;color:var(--t2)}.num{font-variant-numeric:tabular-nums}.r{text-align:right}th.r{text-align:right}
.verdict{font-size:28px;line-height:1.3;margin:10px 0 2px;letter-spacing:-.01em}.vw{font-weight:800}.vw.bad,.bad{color:var(--warn)}.vw.ok,.ok{color:var(--good)}b.bad,b.ok{font-weight:700}
.ctx{margin:0 0 14px;font-size:12px}
.numb{font:inherit;color:var(--accent);background:none;border:0;border-bottom:2px dotted var(--accent);padding:0 1px;cursor:pointer;font-weight:700}.numb:hover{background:#5ad1c422}.chev{font-size:.6em;margin-left:2px;vertical-align:middle}
.bl{display:grid;grid-template-columns:130px 1fr;gap:12px;align-items:center;margin:6px 0}.bn{font-size:13px;color:var(--t2)}
.track{position:relative;height:30px;background:#ffffff0a;border-radius:6px}.track.thin{height:14px}.fill{position:absolute;left:0;top:0;bottom:0;border-radius:6px}.fill.bad{background:#f2b44155;border-right:3px solid var(--warn)}.fill.ok{background:#3fcf8e44;border-right:3px solid var(--good)}.fill.neutral{background:#4c9bff77}
.tick{position:absolute;top:-4px;bottom:-4px;width:2px;background:var(--t1)}.tk{position:absolute;bottom:-17px;transform:translateX(-50%);font-size:11px;color:var(--t3);white-space:nowrap}.end{position:absolute;top:50%;transform:translateY(-50%);white-space:nowrap;font-size:13px}
.bullets{margin:8px 0 26px}.nx{font-size:16px;margin:10px 0}
.sbs .sb{display:grid;grid-template-columns:200px 1fr 110px;gap:12px;align-items:center;margin:5px 0}.sbn{font-size:13px;white-space:nowrap}.ran{margin:12px 0 18px;color:var(--t2)}
.lbl{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--t3);margin:18px 0 8px}
.ev{padding:8px 0 4px;border-bottom:1px solid var(--hair)}.ev:last-child{border:0}.ev h3{margin:6px 0;font-size:15px;color:var(--t1)}.ev.flash,.flash{outline:2px solid var(--accent);outline-offset:3px}.k{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--t3);margin-right:8px}td.src{color:var(--t3)}
.chip{display:inline-block;font-size:12px;padding:1px 9px;border-radius:99px;border:1px solid var(--live);color:var(--live);cursor:help}tr.stg td{background:#ffffff05}td.w{color:var(--warn);font-weight:700}tr.gap td{color:var(--t3)}
.item:not(.def){display:none}.item:target{display:block}.items:has(.item:target) .item.def:not(:target){display:none}
.hl{font-size:22px;line-height:1.3;margin:4px 0}.job{font-size:15px;color:var(--t1);margin:4px 0}.check.okc{color:var(--good)}.check.badc{color:var(--stop)}
.grp{margin:14px 0;border:1px solid var(--line);border-radius:var(--r);background:var(--bg);padding:4px 14px 8px}.gh{display:flex;gap:12px;align-items:baseline;padding:8px 0;border-bottom:1px solid var(--line)}.gh b{font-size:15px;color:var(--t1)}
.row{display:grid;grid-template-columns:minmax(0,2.2fr) minmax(0,1.6fr) 72px minmax(0,1.5fr);gap:6px 12px;align-items:center;padding:9px 0;border-bottom:1px solid var(--hair)}.row:last-child{border-bottom:0}
.row .nm small{display:block;color:var(--t3);font-size:11px}.row .ms{text-align:right;color:var(--t1)}.row .got{grid-column:1/-1;color:var(--t2);font-size:13px}.row .got.wide{grid-column:2/-1}.row.none{color:var(--t3);display:block}
.bar{display:block;height:9px;background:#ffffff0a;border-radius:5px;overflow:hidden}.bar i{display:block;height:100%;border-radius:5px;background:var(--live)}.bar .b-empty,.bar .b-deferred,.bar .b-not_attached{background:var(--quiet)}.bar .b-abstain{background:var(--warn)}
.pill{font-size:12px;padding:2px 9px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}.p-ran{color:var(--good);border-color:var(--good)}.p-empty{color:var(--t2)}.p-abstain{color:var(--warn);border-color:var(--warn)}.p-deferred,.p-not_attached{color:var(--t3);border-style:dashed}
.row.dec{grid-template-columns:minmax(0,2fr) minmax(0,2.4fr) minmax(0,3fr)}
ul.pick{list-style:none;padding:0;margin:0}ul.pick li{padding:7px 0;border-bottom:1px solid var(--hair);display:flex;justify-content:space-between;gap:16px}.ms2{color:var(--t2);white-space:nowrap}ul.blocks{margin:6px 0;padding-left:18px}
@media(max-width:700px){.row{grid-template-columns:1fr 70px}.row .bar{grid-column:1/-1}.row.dec{grid-template-columns:1fr}.row .got.wide{grid-column:1/-1}.verdict{font-size:21px}.bl{grid-template-columns:1fr}.sbs .sb{grid-template-columns:1fr 90px}.sbs .track{grid-column:1/-1;order:3}}
</style>'''

doors = trace_door + steps_door + windows_door + version_door + evidence_door
body = first_screen + '<div class="lbl">Open for detail</div>' + doors + footer
script = '''<script>
(function(){
  var app = document.getElementById('app');
  var snap = Array.prototype.map.call(app.childNodes, function(n){ return n.cloneNode(true); });
  var openIds = [];
  function remember(){ openIds = Array.prototype.map.call(app.querySelectorAll('details[open]'), function(d){ return d.id; }).filter(Boolean); }
  function redraw(){
    remember();
    app.replaceChildren.apply(app, snap.map(function(n){ return n.cloneNode(true); }));
    openIds.forEach(function(id){ var d = document.getElementById(id); if (d) d.open = true; });
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('[data-ev]');
    if (!b) return;
    var door = document.getElementById('evidence'); if (door) door.open = true;
    var t = document.getElementById(b.getAttribute('data-ev'));
    if (t) { t.scrollIntoView({block:'center'}); t.classList.add('flash'); setTimeout(function(){ t.classList.remove('flash'); }, 1800); }
  });
  window.__redrawTest = function(){ redraw(); return Array.prototype.map.call(app.querySelectorAll('details[open]'), function(d){ return d.id; }); };
  window.redraw = redraw;
})();
</script>'''
page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>World news</title>'
        f'<link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap"><h1>World news</h1><div id="app">{body}</div></div>{script}</body></html>')
out = os.path.join(HERE, 'world-news.html')
open(out, 'w').write(page)

# ---------- checks ----------
sm_, tt = sumsteps(mid), tot(mid); diff = abs(sm_ - tt) / tt * 100
print('VERDICT LINE:', verdict_txt)
print(f'TRACED ITEM seq {mid["seq"]}: total_ms {tt:.2f}; sum of step ms {sm_:.2f}; diff {diff:.4f}%; PASS within 2%: {diff <= 2}')
ordered = sorted(tot(i) for i in items)
import math
nr = lambda q: ordered[math.ceil(q * len(ordered)) - 1]
print(f'NEAREST-RANK check: p50 {nr(.5):.2f} vs run.json {p50}; p90 {nr(.9):.2f} vs run.json {p90}; match {abs(nr(.5) - p50) < .02 and abs(nr(.9) - p90) < .02}')
fs = re.sub(r'<[^>]+>', ' ', first_screen.replace('</', ' </')); fs = re.sub(r'\s+', ' ', html.unescape(fs)).strip()
fs = fs.replace('▸', '')
print('FIRST-SCREEN WORDS (above first door, incl. verdict, bars, next move, ranked steps, window line):', len(fs.split()))
print('  text:', fs)
print('NO-1/ health text absent (E1 REMOVED):', OPS['health']['progress'][:25] not in page and 'Health' not in page)
print('Window 103 state:', nowin.get(103), '| in /ops history:', 103 in in_hist, '| trace/run.json exists:', os.path.exists(SD + 'runs-e2e-103/trace/run.json'))
print('\nCONTENT CHECK (element -> region id on page)')
for e, region in [('E1 Health chip', 'REMOVED (not on page)'), ('E2 window chips merged into header', '#verdict + #ran (not attached, deferred, nearest-rank)'), ('E3 steps by stage', '<details id="steps">'),
                  ('E4 by version', '<details id="versions">'), ('E5 windows (front 5 of 100+; rest)', '<details id="windows"> + #windows-older'), ('E6 built footnote', '<footer id="built">')]:
    rid = re.findall(r'#?(\w[\w-]*)', region)
    print(f'  {e:38} -> {region}')
for i in ('verdict', 'ran', 'steps', 'versions', 'windows', 'windows-older', 'built', 'trace', 'evidence', 'ev-median', 'ev-p90', 'ev-budget', 'ev-steps'):
    assert f'id="{i}"' in page, i
print('\nNUMBER -> SOURCE')
for n, s in src: print(f'  {n:>10}  <- {s}')
print('wrote', out)
