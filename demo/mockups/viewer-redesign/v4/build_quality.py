#!/usr/bin/env python3
"""Builds v4/quality.html from /data gates. Prints a number-to-source table."""
import json, html, re, urllib.request
E = html.escape
D = json.load(urllib.request.urlopen('http://localhost:18766/data'))
G = D['gates']; G = G if isinstance(G, list) else list(G.values())
O = json.load(urllib.request.urlopen('http://localhost:18766/ops'))
css = re.search(r'<style>.*?</style>', open('engine.html').read(), re.S).group(0)
css = css.replace('</style>', '''.gt td{font-size:12.5px;vertical-align:top}.chip.unk{background:#ffffff14;color:var(--t2)}.srow summary{grid-template-columns:1.1fr 1.3fr 1.6fr 1.4fr}</style>''')
src = []
def S(n, s): src.append((str(n), s)); return str(n)
num = lambda g: int(g['id'][1:])
read = [g for g in G if g.get('last')]; unread = [g for g in G if not g.get('last')]
ok = lambda g: g['last'].get('pass') is True
passing = [g for g in read if ok(g) and g['id'] not in {'Q36'}]
UNSURE = {'Q36'}  # owner-recorded unsure (L3629), same as the viewer
outside = [g for g in G if str(g.get('truth_source', '')).startswith('outside-gold')]
out_read = [g for g in outside if g.get('last')]; out_pass = [g for g in out_read if ok(g)]
rt = [g for g in G if num(g) >= 30]
def verdict(g):
    if not g.get('last'): return ('never read', 'unk')
    if g['id'] in UNSURE: return ('unsure', 'unk')
    return ('pass', 'same') if ok(g) else ('miss', 'mis')
def tile(cls, big, t, d, m): return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(t)}</div><div class="d">{E(d)}</div><div class="m">{E(m)}</div></div>'
tiles = ''.join([
 tile('t3', f'{S(len(passing),"gates with last.pass true")} of {S(len(read),"gates with a last reading")}', 'Gates passing, of those measured', 'Gates that have been read and met their bar.', f'Measured against: each gate\'s own bar. {S(len(UNSURE),"Q36 recorded unsure")} gate (Q36) is shown as unsure, not counted as a clean pass.'),
 tile('t2', S(len(unread), 'gates with no last reading'), 'Gates never read', 'No result on record, so nothing to pass or fail.', f'Out of {S(len(G),"gate count")} gates in contract v2.'),
 tile('t3', f'{S(len(out_pass),"outside-truth gates passing")} of {S(len(out_read),"outside-truth gates read")}', 'Outside-truth gates passing, of those read', 'Compared with a trusted public dataset, not with our own models.', f'{len(outside)-len(out_read)} of {len(outside)} outside-truth gates were never read. A pass is a run-time or build-time result, see the gate.'),
 tile('t3', f'{S(sum(1 for g in rt if g.get("last") and ok(g)),"run-time gates passing Q30-Q49")} of {S(len(rt),"run-time gates")}', 'Run-time gates passing', 'Checks on what the chain does when it reads news.', f'Window {E(O["window"]["window"])}.'),
])
ORDER = ['frame','define','teach','train','prove','ship','read','understand','extract','connect','knowledge','world-state','decision']
NAME = {'world-state':'World state'}
rows = []
for sid in ORDER:
    gs = sorted([g for g in G if g['stage'] == sid], key=num)
    p = sum(1 for g in gs if g.get('last') and ok(g) and g['id'] not in UNSURE); u = sum(1 for g in gs if not g.get('last'))
    body = ''.join(f'<tr><td data-l="Gate"><b>{g["id"]}</b></td><td data-l="Checks">{E(g["test"])}</td><td data-l="Bar">{E(str(g["threshold"]))}</td><td data-l="Last result">{E(str(g["last"]["value"]))[:140] if g.get("last") else "never read"}</td><td data-l="Truth source">{E(str(g.get("truth_source","")))}</td><td data-l="Verdict"><span class="chip {verdict(g)[1]}">{verdict(g)[0]}</span></td><td data-l="Line">{E(g["last"]["line"]) if g.get("last") else ""}</td></tr>' for g in gs)
    rows.append(f'<details name="more" class="srow"><summary><span class="sn">{E(NAME.get(sid, sid.capitalize()))}</span><span class="sc">{len(gs)} gates</span><span class="sg">{p} pass</span><span class="sl">{u} never read</span></summary><div><table class="gt"><thead><tr><th>Gate</th><th>Checks</th><th>Bar</th><th>Last result</th><th>Truth source</th><th>Verdict</th><th>Line</th></tr></thead><tbody>{body}</tbody></table></div></details>')
S(sum(len([g for g in G if g['stage']==s]) for s in ORDER), 'gates shown in stage rows')
miss = [g for g in out_read if not ok(g)]
hook = f'{len(miss)} of {len(out_read)} outside-truth gates that were read miss their bar. See them and the {len(outside)-len(out_read)} never read.'
mt = ''.join(f'<tr><td data-l="Gate"><b>{g["id"]}</b></td><td data-l="Checks">{E(g["test"])}</td><td data-l="Bar">{E(str(g["threshold"]))}</td><td data-l="Result">{E(str(g["last"]["value"]))[:150]}</td><td data-l="Line">{E(g["last"]["line"])}</td></tr>' for g in miss)
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Quality (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Quality</h1>
<p class="job">This page answers: which contract checks have been read, which pass, and which were never measured.</p>
<p class="muted">How the engine works is on Engine. Speed per window is on World news.</p>
<div class="lbl">Focus: how much of the contract is proven?</div>
<div class="tiles">{tiles}</div>
<div class="lbl">All {len(G)} gates by stage, build loop first, then the chain (open one)</div>
{''.join(rows)}
<div class="lbl">Invite</div>
<details name="more"><summary class="hook">{E(hook)}</summary><div><table class="gt"><thead><tr><th>Gate</th><th>Checks</th><th>Bar</th><th>Result</th><th>Line</th></tr></thead><tbody>{mt}</tbody></table><p class="muted">Agreement between our own models is not accuracy. Only an outside dataset counts for these gates.</p></div></details>
<footer>Mock-up v4, built by build_quality.py from live data, nothing wired.</footer></div></body></html>'''
open('quality.html', 'w').write(page); print('wrote quality.html', len(page))
for n, s in src: print(f'{n:>10}  {s}')
