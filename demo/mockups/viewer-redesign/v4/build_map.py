#!/usr/bin/env python3
"""Builds v4/map.html (Map tab) from /data and /ops. Prints a number-to-source table."""
import json, html, re, urllib.request, collections
E = html.escape
D = json.load(urllib.request.urlopen('http://localhost:18766/data'))
O = json.load(urllib.request.urlopen('http://localhost:18766/ops'))
css = re.search(r'<style>.*?</style>', open('engine.html').read(), re.S).group(0)
css = css.replace('</style>', '''.sq{display:inline-flex;flex-wrap:wrap;gap:2px;vertical-align:middle}.sq i{width:10px;height:10px;border-radius:2px;display:inline-block;background:#666}
.k-good{background:#3fb950!important}.k-live{background:#4493f8!important}.k-warn{background:#d29922!important}.k-stop{background:#f85149!important}.k-ready{background:#a371f7!important}.k-quiet{background:#8b949e!important}.k-done{background:transparent!important;outline:1.5px solid #8b949e;outline-offset:-1.5px}.k-drop{background:transparent!important;outline:1px dashed #8b949e;outline-offset:-1px;opacity:.6}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-size:12.5px;margin:6px 0 10px}.legend span{display:inline-flex;gap:5px;align-items:center}
.gt td{font-size:12.5px;vertical-align:top}.srow summary{grid-template-columns:1.2fr 1.1fr 1.1fr 1.4fr}.cb{border-top:1px solid #ffffff14;padding:8px 0}.cb ul{margin:4px 0 4px 18px;padding:0}.dm{font-weight:600;margin-top:10px}.sub2{font-size:12.5px;color:var(--t2)}</style>''')
src = []
def S(n, s): src.append((str(n), s)); return str(n)

T = D['tasks']; J = D['journey']
tone = lambda t: 'drop' if t['label'] == 'Dropped' else t['tone']
def cat(t):
    if tone(t) == 'drop': return 'drop'
    if t['status'] == 'completed': return 'done'
    return tone(t)
CATS = [('good', 'Passed'), ('live', 'In progress'), ('warn', 'Needs review or stalled'), ('stop', 'Blocked or failed'), ('ready', 'Ready'), ('quiet', 'Waiting'), ('done', 'Done, not judged'), ('drop', 'Dropped')]
sq = lambda ts: '<span class="sq">' + (''.join(f'<i class="k-{cat(t)}" title="{E(t["id"])} {E(t["title"])}: {E(t["label"])}"></i>' for t in ts) or '<span class="muted">no tasks yet</span>') + '</span>'
liveT = [t for t in T if cat(t) != 'drop']
cnt = lambda ts: collections.Counter(cat(t) for t in ts)
CC = cnt(T)
RT = ['read','understand','extract','connect','knowledge','world-state','decision']
caps = [(s, d, c) for s in J for d in s['domains'] for c in d['capabilities']]
capT = {c['id']: [t for t in T if t['capability'] == c['id']] for _, _, c in caps}
explored = [c for _, _, c in caps if any(cat(t) != 'drop' for t in capT[c['id']])]
conquered = [c for _, _, c in caps if (lv := [t for t in capT[c['id']] if cat(t) != 'drop']) and all(cat(t) == 'good' for t in lv)]
nostage_nocap = [t for t in liveT if not t['stage'] and not t['capability']]
stage_only = [t for t in liveT if t['stage'] and not t['capability']]
cap_only = [t for t in T if t['capability'] and not t['stage']]
placed_cap = [t for t in liveT if t['capability']]
confirmed = [c for _, _, c in caps if c['confirmed']]
rt_caps = [c for s, _, c in caps if s['id'] in RT]; rt_exp = [c for c in rt_caps if c in explored]
rt_tasks = [t for t in liveT if t['stage'] in RT]
def tile(cls, big, t, d, m): return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(t)}</div><div class="d">{E(d)}</div><div class="m">{E(m)}</div></div>'
tiles = ''.join([
 tile('t3', f'{S(len(placed_cap),"live tasks with a capability")} of {S(len(liveT),"live tasks (not Dropped)")}', 'Live tasks filed to a capability', 'Tasks that sit on the map at capability level.', f'Measured against: the {S(len(liveT),"live tasks (not Dropped)")} live tasks in the ledger; {S(CC["drop"],"tasks labelled Dropped")} dropped tasks are not counted here.'),
 tile('t3', f'{S(len(explored),"capabilities with at least one live task")} of {S(len(caps),"capabilities in journey")}', 'Capabilities explored', 'A capability counts as explored when at least one live task is filed to it.', f'Measured against: the capability list in the journey file. Run time only: {S(len(rt_exp),"run-time capabilities explored")} of {S(len(rt_caps),"run-time capabilities")}.'),
 tile('t2', f'{S(len(conquered),"capabilities whose live tasks all passed")} of {S(len(caps),"capabilities in journey")}', 'Capabilities conquered', 'Conquered means every live task filed to it has passed its own acceptance.', f'Measured against: task status passed. {S(len(confirmed),"capabilities with confirmed true")} capabilities are marked confirmed in the journey file.'),
 tile('t3', f'{S(CC["good"],"live tasks passed")} of {S(len(liveT),"live tasks (not Dropped)")}', 'Tasks passed', 'Tasks whose status is passed.', f'Measured against: each task\'s own acceptance list. {S(CC["stop"],"live tasks tone stop")} are blocked or failed, {S(CC["live"],"live tasks in progress")} in progress.'),
 tile('t2', S(CC['done'], 'tasks with status completed'), 'Tasks done, not judged', 'Finished tasks that are waiting for the automatic review. This is not a pass.', f'Out of {S(len(liveT),"live tasks (not Dropped)")} live tasks; the Story tab calls these awaiting review.'),
])
# stage rows
def taskli(t): return f'<li><span class="sq"><i class="k-{cat(t)}"></i></span> <b>{E(t["id"])}</b> {E(t["title"])} <span class="muted">({E(t["label"])})</span></li>'
def capblock(c, d):
    ts = capT[c['id']]; byid = {t['id']: t for t in ts}; inGoal = set()
    g_html = ''
    for g in c['goals']:
        gt = [byid.get(i) or next((t for t in T if t['id'] == i), None) for i in g['tasks']]; gt = [t for t in gt if t]
        inGoal |= {t['id'] for t in gt}
        acc = ''.join(f'<li>{E(a)}</li>' for a in g['acceptance'])
        g_html += f'<div class="sub2"><b>Goal:</b> {E(g["title"])}</div>' + (f'<p class="sub2">{E(g["why"])}</p>' if g.get('why') else '') + (f'<ul>{acc}</ul>' if acc else '') + (f'<ul>{"".join(taskli(t) for t in gt)}</ul>' if gt else '<p class="muted">No tasks yet.</p>')
    nog = [t for t in ts if t['id'] not in inGoal]
    nog_h = (f'<div class="sub2"><b>Tasks filed to this capability with no goal ({S(len(nog),"tasks in capability not in any goal: "+c["id"])}):</b></div><ul>{"".join(taskli(t) for t in nog)}</ul>') if nog else ''
    lv = [t for t in ts if cat(t) != 'drop']; p = sum(cat(t) == 'good' for t in lv); dr = [t for t in ts if cat(t) == 'drop']
    ratio = f'{S(p,"passed tasks in "+c["id"])} of {S(len(lv),"live tasks in "+c["id"])} passed' if lv else 'no live tasks'
    dn = f', {S(len(dr),"dropped tasks in "+c["id"])} dropped' if dr else ''
    return f'<div class="cb"><b>{E(c["name"])}</b> {sq(ts)} <span class="muted">{ratio}{dn}. Tier: {E(c.get("tier") or "not set")}. {"Confirmed" if c["confirmed"] else "Not yet confirmed"}.</span><p class="sub2">{E(c["definition"])}</p>{g_html}{nog_h}</div>'
def stage_row(s):
    ts = [t for t in T if t['stage'] == s['id']]; lv = [t for t in ts if cat(t) != 'drop']; c = cnt(ts)
    scaps = [x for d in s['domains'] for x in d['capabilities']]; ex = [x for x in scaps if x in explored]
    body = f'<p><b>{E(s["question"])}</b></p><p class="muted">{E(s["goal"])}</p><div class="legend">' + ''.join(f'<span><span class="sq"><i class="k-{k}"></i></span>{E(n)} {S(c[k],"stage "+s["id"]+" tasks in "+k)}</span>' for k, n in CATS if c[k]) + '</div>'
    for d in s['domains']:
        body += f'<div class="dm">{E(d["name"])}</div><p class="sub2">{E(d["goal"])}</p>' + ''.join(capblock(x, d) for x in d['capabilities'])
    so = [t for t in ts if not t['capability']]
    body += f'<div class="dm">In this stage, no capability ({S(len(so),"tasks in stage "+s["id"]+" with no capability")})</div>' + (f'<ul>{"".join(taskli(t) for t in so)}</ul>' if so else '<p class="muted">None.</p>')
    summ = f'<span class="sn">{E(s["name"])}</span><span class="sc">{S(len(lv),"live tasks in stage "+s["id"])} live tasks, {S(c["good"],"passed in stage "+s["id"])} passed</span><span class="sg">{S(len(ex),"explored capabilities in "+s["id"])} of {S(len(scaps),"capabilities in "+s["id"])} capabilities explored</span><span class="sl">{S(c["done"],"done not judged in stage "+s["id"])} done, not judged; {S(c["drop"],"dropped in stage "+s["id"])} dropped</span>'
    return f'<details name="more" class="srow" id="st-{s["id"]}"><summary>{summ}</summary><div>{body}</div></details>'
rt_rows = ''.join(stage_row(s) for s in J if s['id'] in RT); bd_rows = ''.join(stage_row(s) for s in J if s['id'] not in RT)
bd_stages = [s for s in J if s['id'] not in RT]
unp = [t for t in T if not t['stage']]
unp_row = f'<details name="more" class="srow" id="unplaced"><summary><span class="sn">Not on any stage</span><span class="sc">{S(len(unp),"tasks with no stage (incl. dropped)")} tasks</span><span class="sg">{S(len(nostage_nocap),"live tasks no stage no capability")} live, no capability</span><span class="sl">{S(len(cap_only),"tasks with capability but no stage")} with a capability only</span></summary><div><table class="gt"><thead><tr><th>Task</th><th>Title</th><th>Label</th><th>Capability</th></tr></thead><tbody>' + ''.join(f'<tr><td><b>{E(t["id"])}</b></td><td>{E(t["title"])}</td><td><span class="sq"><i class="k-{cat(t)}"></i></span> {E(t["label"])}</td><td>{E(t["capability"] or "none")}</td></tr>' for t in unp) + '</tbody></table></div></details>'
legend = '<div class="legend">' + ''.join(f'<span><span class="sq"><i class="k-{k}"></i></span>{E(n)} {S(CC[k],"all tasks in "+k)}</span>' for k, n in CATS) + '</div>'
# old record
old = [
 ('unplaced', f'Not in any row: {len(nostage_nocap)} live tasks with no stage and no capability, and {len(stage_only)} with a stage only.', 'Old subtitle. Now the Not on any stage row (no stage) and the In this stage, no capability line inside each stage row (stage only).'),
 ('legend', 'Passed · In progress · Needs review or stalled · Blocked or failed · Ready · Waiting', 'Old colour legend. Kept above the stage rows, with Done, not judged and Dropped added and a count for each.'),
 ('st-read', 'Stage header (14, collapsible): chevron, name, goal, colour bar, passed/total', 'Each stage row summary: name, live and passed tasks, capabilities explored, done-not-judged and dropped counts. Goal and question are inside the fold. The 14 stage names: ' + ', '.join(s['name'] for s in J) + '.'),
 ('st-read', 'Domain heading', 'Domain name and goal, inside each stage fold.'),
 ('st-read', 'Capability row: name, one square per task, heat bar, passed/total or tier', 'One block per capability inside the stage fold: name, a square per task (hover for id, title, label), passed of live, tier.'),
 ('st-read', 'Capability sheet: crumb, name, tier, confirmed / not yet confirmed, definition, Goal, acceptance, tasks, No tasks yet.', 'Whole sheet shown in the capability block, plus tasks with no goal and dropped tasks.'),
 ('st-read', 'Stage sheet: name, question, goal, per-domain goal and capability rows', 'Shown at the top of each stage fold.'),
 ('unplaced', 'Tasks on no stage', 'Every task with no stage, including the capability-only ones and dropped ones, listed in one table.'),
]
old_li = ''.join(f'<li><a href="#{a}">{E(h)}</a> <span class="muted">{E(d)}</span></li>' for a, h, d in old)
hook = f'{S(len(nostage_nocap),"live tasks no stage no capability")} live tasks sit on no stage and no capability, and {S(len(cap_only),"tasks capability but no stage")} have a capability but no stage. See them all.'
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Map (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Map</h1>
<p class="job">This page answers: where has the work explored the pipeline, stage by stage and capability by capability, and where has it been conquered?</p>
<p class="muted">Task progress lives here. What the chain produces is on Engine. Gate results are on Quality. Data built {E(D["built"][:16].replace("T"," "))} UTC.</p>
<div class="lbl">Focus: how much of the map is explored, and how much is won?</div>
<div class="tiles">{tiles}</div>
<div class="lbl" id="legend">Colours (one square is one task)</div>{legend}
<div class="lbl">Run time: the {S(len(RT),"run-time stages")} stages the chain runs on news (open one)</div>{rt_rows}
<div class="lbl">Build time: the {S(len(bd_stages),"build-time stages")} stages that build and prove the models (open one)</div>{bd_rows}
<div class="lbl">Tasks with no stage</div>{unp_row}
<div class="lbl">Invite</div>
<details name="more"><summary class="hook">{E(hook)}</summary><div><p>Capability-only tasks: {E(", ".join(t["id"] for t in cap_only))}. Live tasks with a stage but no capability: {S(len(stage_only),"live tasks stage only")}. They are listed inside their stage row and in the Not on any stage row.</p></div></details>
<details name="more" id="old"><summary>Older Map record (reference only): {len(old)} old blocks, each still reachable</summary><div><ul>{old_li}</ul><p class="muted">Nothing from the old Map tab was removed. Blocks are moved into the stage folds above.</p></div></details>
<footer>Mock-up v4, built by build_map.py from live data, nothing wired.</footer></div></body></html>'''
open('map.html', 'w').write(page); print('wrote map.html', len(page))
seen = {}
for n, s in src: seen.setdefault(s, n)
for s, n in seen.items(): print(f'{n:>6}  {s}')
