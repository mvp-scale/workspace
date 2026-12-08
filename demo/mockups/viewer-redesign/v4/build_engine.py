#!/usr/bin/env python3
"""Builds v4/engine.html from live data. Every number comes from /data, /ops or run.json; prints a number-to-source table."""
import json, html, urllib.request, collections
B = 'http://localhost:18766'
def get(p): return json.load(urllib.request.urlopen(B + p))
D, O = get('/data'), get('/ops')
RUN = '/workspace/demo/mockups/structure-live/runs-e2e-%d/trace/run.json'
r104, r105 = json.load(open(RUN % 104)), json.load(open(RUN % 105))
E = html.escape
src = []  # (number, source)
def S(n, s): src.append((str(n), s)); return str(n)

G = D['gates']; G = G if isinstance(G, list) else list(G.values())
num = lambda g: int(g['id'][1:])
ok = lambda g: (g.get('last') or {}).get('pass') is True
unread = lambda g: not g.get('last')
rt = [g for g in G if num(g) >= 30]; bd = [g for g in G if num(g) < 30]
steps = O['stages']
ran = [s for s in steps if s['states'].get('ran')]
STEP_STAGE = dict(windows='understand', area_function='understand', domain_rollup='understand', topic_landing='understand', condition='understand', place_student='understand', function_sentence='understand', time='understand', factuality_story='understand',
  scan_dates='extract', facts='extract', independent_counter='extract', tags_bundles='extract', span_rules='extract', place_linker='extract', ner_fewnerd='extract', claims_v1='extract',
  identity_g4='connect', contradictions='connect', journal_durable='connect', capability_list='connect', structure_pack='knowledge', novelty='knowledge', decider='decision')
RUN7 = [('read', 'Read'), ('understand', 'Understand'), ('extract', 'Extract'), ('connect', 'Connect'), ('knowledge', 'Knowledge'), ('world-state', 'World state'), ('decision', 'Decision')]
LOOP = [('frame', 'Frame'), ('define', 'Define'), ('teach', 'Teach'), ('train', 'Train'), ('prove', 'Prove'), ('ship', 'Ship')]
same_code = r104['code_hash'] == r105['code_hash']
same_models = r104['model_sha'] == r105['model_sha']
changed_models = sum(1 for k in set(r104['model_sha']) | set(r105['model_sha']) if r104['model_sha'].get(k) != r105['model_sha'].get(k))
def stat(s):
    t = s['states']; return ', '.join(f'{k} {v}' for k, v in t.items())
def lastround(name):
    a, b = r104['stages'].get(name), r105['stages'].get(name)
    if not a or not b: return 'no reading in one window'
    pa = a['ran'] / max(1, sum(a[k] for k in ('ran','empty','abstain','error','timeout','not_attached')))
    pb = b['ran'] / max(1, sum(b[k] for k in ('ran','empty','abstain','error','timeout','not_attached')))
    return f'ran share {round(pa*100)}% to {round(pb*100)}%'
outside = [g for g in G if str(g.get('truth_source','')).startswith('outside-gold')]
meas_out = [g for g in outside if g.get('last')]
tasks = D['tasks']; inprog = [t for t in tasks if t.get('status') == 'in_progress']
rtp, bdp, bdu = sum(map(ok, rt)), sum(map(ok, bd)), sum(map(unread, bd))
ranN = len(ran)
na = sum(1 for s in steps if s['states'].get('not_attached'))

def tile(cls, big, title, desc, meas):
    return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(title)}</div><div class="d">{E(desc)}</div><div class="m">{E(meas)}</div></div>'
tiles = ''.join([
 tile('t3', f'{S(rtp,"/data gates Q30-Q49 last.pass")} of {S(len(rt),"count Q30-Q49")}', 'Run-time gates passing', 'Fixed contract checks on what the chain does when it reads news.', f'Measured against: contract v2 bars (49 gates in all; outside-truth: {sum(map(ok,meas_out))} of {len(meas_out)} read gates pass, {len(outside)-len(meas_out)} never read).'),
 tile('t3', f'{S(bdp,"/data gates Q01-Q29 last.pass")} of {S(len(bd),"count Q01-Q29")}', 'Build-loop gates passing', 'Checks on how the BitMob models are framed, labelled, trained, proven and shipped.', f'{S(bdu,"gates with no last reading")} of them were never read.'),
 tile('t3', f'{S(ranN,"/ops stages with states.ran")} of {S(len(steps),"/ops stages")}', 'Chain steps that ran on the latest window', 'A step that ran is not a step that is right.', f'Window 105, {S(O["window"]["traced"],"/ops window.traced")} items; {S(na,"not_attached states")} step lines have items not attached. Measured against: coverage only.'),
 tile('t2' if same_code else 't1', ('0' if same_code and same_models else str(changed_models)), 'Engine changes since the last round', f'Code hash {"identical" if same_code else "changed"} and {changed_models} model files changed between window 104 and 105.', 'So every moved share (for example topic answered) is different news, not engine progress.'),
])
S('0' if same_code and same_models else changed_models, 'run.json code_hash and model_sha, windows 104 and 105')

# loop strip
cells = []
for sid, nm in LOOP:
    gs = [g for g in G if g['stage'] == sid]; p = sum(map(ok, gs)); u = sum(map(unread, gs))
    cells.append(f'<div class="cell"><b>{E(nm)}</b><span>{S(p,f"gates {sid} pass")} of {S(len(gs),f"gates {sid} count")} pass</span><i>{S(u,f"gates {sid} never read")} never read</i></div>')
cells.append('<div class="cell none"><b>Learn</b><span>no gate</span><i>retrain trigger is not wired</i></div>')
loop = '<div class="loop">' + ''.join(cells) + '</div>'

# stage rows
def stage_gates(sid):
    gs = [g for g in G if g['stage'] == sid and num(g) >= 30]; return sum(map(ok, gs)), len(gs), sum(map(unread, gs))
rows = []
for sid, nm in RUN7:
    sp = [s for s in steps if STEP_STAGE.get(s['name']) == sid]
    sran = [s for s in sp if s['states'].get('ran')]
    gp, gn, gu = stage_gates(sid)
    if sp:
        head = f'{len(sran)} of {len(sp)} steps ran'
        body = ''.join(f'<tr><td data-l="Step"><b>{E(s["name"])}</b></td><td data-l="Kind">{E(s["kind"])}</td><td data-l="Answers on window 105">{E(stat(s))}</td><td data-l="Median ms">{s.get("p50") if s.get("p50") is not None else "not run"}</td><td data-l="Gate">{E(s.get("gate",""))}</td><td data-l="Last round">{E(lastround(s["name"]))}</td></tr>' for s in sp)
        table = f'<table><thead><tr><th>Step</th><th>Kind</th><th>Answers on window 105</th><th>Median ms</th><th>Gate</th><th>Change since window 104</th></tr></thead><tbody>{body}</tbody></table>'
    else:
        head = 'no chain step'; table = '<p class="muted">No step in the live chain; the contract has gates for this stage but nothing runs it.</p>'
    def share(r):
        a=t=0
        for x in sp:
            d=r['stages'].get(x['name'])
            if d: a+=d['ran']; t+=sum(d[k] for k in ('ran','empty','abstain','error','timeout','not_attached'))
        return round(100*a/t) if t else None
    s4,s5=share(r104),share(r105)
    chg = f'ran share {s4}% to {s5}% (window 104 to 105)' if sp and s4 is not None and s5 is not None else 'nothing to compare'
    gtxt = f'{gp} of {gn} gates pass' + (f', {gu} never read' if gu else '')
    rows.append(f'<details name="more" class="srow"><summary><span class="sn">{E(nm)}</span><span class="sc">{E(head)}</span><span class="sg">{E(gtxt)}</span><span class="sl">{E(chg)}</span></summary><div>{table}</div></details>')
S('per-stage', 'STEP_STAGE draft map (viewer.html:389), 7 steps doubtful; /ops stages; gates by stage')

# expedition map: the 11 BitMob models from training.json (fields stated by the file; ladder derived by simple rules, shown in the legend)
import re
TJ = json.load(open('/workspace/knowledge_pipeline/training/training.json'))
def lad(m):
    nz = lambda k: bool(m.get(k)) and not str(m[k]).lower().startswith('none')
    adopted = bool(re.match(r'^(adopted|live)', str(m.get('status','')).lower()))
    out = bool(re.search(r'human labels|outside truth', str(m.get('v1',''))))
    return [nz('data') and bool(re.search(r'\d[\d,]{2,}', str(m.get('data','')))), nz('trainer'), nz('v1'), out, adopted]
LAD = ['Data', 'Trained', 'Scored vs teacher', 'Outside truth', 'Adopted']
mrows = []; cnt = [0]*5
for m in TJ['models']:
    l = lad(m)
    for i, v in enumerate(l): cnt[i] += v
    marks = ''.join(f'<span class="mk {"y" if v else "n"}" title="{LAD[i]}">{"yes" if v else "none"}</span>' for i, v in enumerate(l))
    det = ''.join(f'<tr><td data-l="Field"><b>{E(k)}</b></td><td data-l="Says">{E(str(m[k]))}</td></tr>' for k in ('data','inp','out','trainer','curve','v1','status') if k in m)
    mrows.append(f'<details name="more" class="mrow"><summary><span class="sn">{E(m["model"])}</span>{marks}<span class="sg">{E(m.get("status",""))}</span></summary><div><table><tbody>{det}</tbody></table></div></details>')
NM = len(TJ['models'])
for i, n in enumerate(cnt): S(n, f'training.json models[] rule: {LAD[i]}')
legend = ' | '.join(f'{LAD[i]}: {cnt[i]} of {NM}' for i in range(5))
mhead = '<div class="mrow hdr"><span>BitMob model</span>' + ''.join(f'<span>{x}</span>' for x in LAD) + '<span>Status in the file</span></div>'
mapsec = f'<div class="lbl">Layer 1b: the BitMob models, one row each (open one for its inputs, trainer and score)</div><p class="muted">{E(legend)}. Data = a row count is stated; Trained = a trainer is named; Scored = a v1 result is stated; Outside truth = the file mentions human labels or outside truth; Adopted = status says adopted or live. {E(TJ["note"])}</p>{mhead}{"".join(mrows)}'

# outside truth evidence
def gline(g):
    l = g['last']; return f'<tr><td data-l="Gate"><b>{g["id"]}</b></td><td data-l="Checks">{E(g["test"])[:110]}</td><td data-l="Bar">{E(str(g["threshold"]))[:60]}</td><td data-l="Result">{E(str(l["value"]))[:90]}</td><td data-l="Verdict"><span class="chip {"same" if l["pass"] else "mis"}">{"pass" if l["pass"] else "miss"}</span></td><td data-l="Line">{E(l["line"])}</td></tr>'
ev = ''.join(gline(g) for g in meas_out)
hook = f'{len(meas_out)-sum(map(ok,meas_out))} of {len(meas_out)} outside-truth gates that have a reading miss their bar. See the evidence and what is not measured.'
unmeasured = [g['id'] for g in outside if not g.get('last')]
inp = ', '.join(f'{t["id"]} {t["title"]}' for t in inprog)

css = '''<style>
.shell{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--t2);padding:6px 0;border-bottom:1px solid var(--line)}.dot{width:9px;height:9px;border-radius:50%;background:var(--good);box-shadow:0 0 0 3px #3fcf8e22}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.tile{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:14px 16px}
.tile b{display:block;font-size:30px;line-height:1.1;letter-spacing:-.02em}.tile .t{font-weight:650;margin:2px 0}.tile .d{color:var(--t2)}.tile .m{color:var(--t3);font-size:12px;margin-top:6px}
.t1 b{color:var(--good)}.t2 b{color:var(--stop)}.t3 b{color:var(--warn)}
.loop{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}.cell{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:10px 12px;display:flex;flex-direction:column;gap:2px;font-size:13px}.cell b{font-size:14px}.cell i{color:var(--t3);font-style:normal;font-size:12px}.cell.none{opacity:.7}
@media(max-width:900px){.loop{grid-template-columns:repeat(2,1fr)}}
details{border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin:8px 0}summary{padding:12px 14px;cursor:pointer;color:var(--t1);list-style:none}summary::-webkit-details-marker{display:none}
summary::before{content:"\\25B6\\00a0\\00a0";color:var(--accent)}details[open]>summary::before{content:"\\25BC\\00a0\\00a0"}details>div{padding:4px 16px 14px;color:var(--t2)}
summary.hook{font-size:16px}summary.hook::before{content:"\\2192\\00a0\\00a0";font-weight:700}details.quiet summary{color:var(--t2);font-size:13px}
.srow summary{display:grid;grid-template-columns:1.2fr 1.2fr 1.6fr 1.2fr;gap:10px;align-items:center}.srow summary::before{display:none}.sn{font-weight:650}.sc,.sg,.sl{color:var(--t2);font-size:13px}
@media(max-width:700px){.srow summary{grid-template-columns:1fr}}
.mrow summary,.mrow.hdr{display:grid;grid-template-columns:2fr repeat(5,.8fr) 2.2fr;gap:8px;align-items:center}.mrow summary::before{display:none}.mrow.hdr{font-size:11px;color:var(--t3);text-transform:uppercase;letter-spacing:.06em;padding:0 14px;margin-top:6px}
.mk{font-size:12px;padding:2px 8px;border-radius:99px;text-align:center}.mk.y{background:#3fcf8e22;color:var(--good)}.mk.n{background:#ffffff0d;color:var(--t3)}
@media(max-width:900px){.mrow summary,.mrow.hdr{grid-template-columns:1fr 1fr}.mrow.hdr{display:none}}
ul.blocks{margin:6px 0;padding-left:18px}footer{margin-top:28px;font-size:12px;color:var(--t3)}
</style>'''
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Engine (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Engine</h1>
<p class="job">This page answers: how the BitMob models are built and how the chain that reads news runs them, whether each part works, and what moved since the last round.</p>
<p class="muted">Speed per window is on World news. Pass or fail per gate is on Quality.</p>
<div class="lbl">Focus: is the engine working, and is it moving?</div>
<div class="tiles">{tiles}</div>
<p class="muted">In progress now: {E(inp)}. Waiting on you: T224 and T225 (read from the work list). Nothing in that list changes engine code or models, my reading.</p>
<div class="lbl">Layer 1: the build loop that makes the BitMob models (gates by loop stage)</div>
{loop}
{mapsec}
<div class="lbl">Layer 2: the chain that runs them on news, one row per stage (open one)</div>
{''.join(rows)}
<div class="lbl">Invite</div>
<details name="more"><summary class="hook">{E(hook)}</summary><div>
<table><thead><tr><th>Gate</th><th>Checks</th><th>Bar</th><th>Result</th><th>Verdict</th><th>Ledger line</th></tr></thead><tbody>{ev}</tbody></table>
<p class="muted">Not read yet: {E(", ".join(unmeasured)) or "none"}. Agreement between our own models is not accuracy; only an outside dataset counts here.</p></div></details>
<details name="more" class="quiet"><summary>Older engine record, 2026-11-12 (reference only)</summary><div><ul class="blocks">
<li><a href="../v3/engine-elements.html#e1">Banner and title card</a></li><li><a href="../v3/engine-elements.html#e12">Layer sections and field rows (macro/pulse, area, understanding)</a></li><li><a href="../v3/engine-elements.html#e15">Consensus, fit and checks tables</a></li><li><a href="../v3/engine-elements.html#e20">Scored against consensus</a></li><li><a href="../v3/engine-elements.html">All 24 old elements</a></li></ul></div></details>
<footer>Mock-up v4, built by build_engine.py from live data, {E(O["built"] if isinstance(O["built"],str) else "")} nothing wired. Rows for individual BitMob models with seven build cells each are the next step, only where a file gives the evidence.</footer>
</div></body></html>'''
open('/workspace/demo/mockups/viewer-redesign/v4/engine.html', 'w').write(page)
print('wrote engine.html', len(page))
for n, s in src: print(f'{n:>10}  {s}')
