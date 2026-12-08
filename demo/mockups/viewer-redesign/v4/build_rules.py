#!/usr/bin/env python3
"""Builds v4/rules.html from live /data. Prints a number-to-source table."""
import json, html, re, urllib.request
E = html.escape
D = json.load(urllib.request.urlopen('http://localhost:18766/data'))
O = json.load(urllib.request.urlopen('http://localhost:18766/ops'))
css = re.search(r'<style>.*?</style>', open('engine.html').read(), re.S).group(0)
css = css.replace('</style>', '''.gt td{font-size:12.5px;vertical-align:top}.chip.unk{background:#ffffff14;color:var(--t2)}.srow summary{grid-template-columns:1.1fr 1.3fr 1.6fr 1.4fr}.old h3{font-size:13px;margin:14px 0 4px}.old p{margin:2px 0}.old code{color:var(--t2)}</style>''')
src = []
def S(n, s): src.append((str(n), s)); return str(n)
W, R, T = D['warnings'], D['rules'], D['tasks']
TB = {t['id']: t for t in T}
KEEP = {'no-steps', 'no-acceptance'}          # viewer.html KEEP_WARN (owner decisions D63, D64)
isB = lambda i: re.fullmatch(r'B\d+', i) is not None
strict_set = set(R['enforced']) | set(R['dayOne'])
bonly = lambda w: bool(w['tasks']) and all(isB(i) for i in w['tasks'])
total = sum(w['count'] for w in W)
fromstrict = sum(w['count'] for w in W if w['rule'] in strict_set)
fromwarn = total - fromstrict
ready_flag = [w for w in W if w.get('ready')]
ready_old = [w for w in ready_flag if w['rule'] not in KEEP and not bonly(w)]   # the viewer's own tile
ready_b = [w for w in ready_flag if bonly(w)]
ready_keep = [w for w in ready_flag if w['rule'] in KEEP]
bugs = [t for t in T if isB(t['id'])]; sev = [t for t in T if t.get('severity')]
nostage = [t for t in T if not t.get('stage')]

def state(w):
    r = w['rule']
    if r in R['enforced']: return ('strict, promoted', 'same')
    if r in R['dayOne']: return ('strict from day one', 'same')
    if r in KEEP: return ('warning by owner decision (D63, D64)', 'unk')
    if bonly(w): return ('warning; only B1 to B3 trip it (kit-process, not a ready rule)', 'unk')
    if w.get('ready'): return ('could become strict', 'same')
    return ('warning', 'mis')
def tile(cls, big, t, d, m): return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(t)}</div><div class="d">{E(d)}</div><div class="m">{E(m)}</div></div>'
tiles = ''.join([
 tile('t2', f'{S(total,"sum of warnings[].count")} warnings', 'Writing warnings on the ledger', 'Times a task was written against a rule.', f'Counted over {S(len(W),"warnings[] rules")} rules: {S(fromstrict,"warnings from strict rules")} from rules already strict (blocked from now on), {S(fromwarn,"warnings from warning-only rules")} from warning-only rules.'),
 tile('t3', f'{S(len(strict_set),"rules.enforced + rules.dayOne")} rules strict', 'Rules that block a bad line', 'A strict rule rejects a bad ledger line instead of warning.', f'{S(len(R["dayOne"]),"rules.dayOne")} strict from day one, {S(len(R["enforced"]),"rules.enforced")} promoted later. Measured against: the rule list the engine reports.'),
 tile('t1' if not ready_old else 't3', f'{S(len(ready_old),"ready, not KEEP_WARN, not B-only")} could become strict', 'Rules ready to enforce, from real tasks', 'Rules the engine marks ready, leaving out the two kept as warnings and the ones tripped only by B-ids.', f'Engine marks {S(len(ready_flag),"warnings with ready=true")} ready; {S(len(ready_keep),"ready and in KEEP_WARN")} are kept as warnings by owner decision, {S(len(ready_b),"ready and tripped only by B-ids")} come only from B1 to B3.'),
 tile('t1' if not sev else 't3', f'{S(len(sev),"tasks with severity")} defects recorded', 'Tasks that carry a severity', 'A defect is a task that states a severity and a reach.', f'Out of {S(len(T),"tasks")} tasks. {S(len(bugs),"tasks with id B<digits>")} tasks have a B-id, which the engine reads as a bug (engine.mjs).'),
])
rule_rows = []
for w in sorted(W, key=lambda w: -w['count']):
    st = state(w)
    tl = '<br>'.join(f'<b>{E(i)}</b> {E(TB[i]["title"]) if i in TB else ""}' for i in w['tasks'])
    rule_rows.append(f'<tr><td data-l="Rule"><b>{E(w["rule"])}</b></td><td data-l="What was wrong (example)">{E(w.get("text",""))}</td><td data-l="Fix">{E(w.get("fix",""))}</td><td data-l="Warnings">{w["count"]}</td><td data-l="State"><span class="chip {st[1]}">{E(st[0])}</span></td><td data-l="Tasks">{tl}</td></tr>')
rule_tbl = f'<table class="gt"><thead><tr><th>Rule</th><th>What was wrong (example)</th><th>Fix</th><th>Warnings</th><th>State</th><th>Tasks</th></tr></thead><tbody>{"".join(rule_rows)}</tbody></table>'
S(sum(len(w['tasks']) for w in W), 'task ids listed across rule rows')

strict_html = ('<p><b>Promoted to strict</b> (' + S(len(R['enforced']), 'rules.enforced') + '): ' + ', '.join(E(r) for r in R['enforced']) + '</p>'
  '<p><b>Strict from day one</b> (' + str(len(R['dayOne'])) + '): ' + ', '.join(E(r) for r in R['dayOne']) + '</p>'
  '<p><b>The five ledger principles</b> (' + S(len(R['five']), 'rules.five') + '): </p><ol>' + ''.join(f'<li>{E(x)}</li>' for x in R['five']) + '</ol>')
bug_html = (f'<p>{len(sev)} tasks carry a severity, so there is no severity-by-reach matrix to draw. It returns when any task has one.</p>'
  f'<p>{len(bugs)} tasks have a B-id: ' + ', '.join(f'<b>{E(t["id"])}</b> {E(t["title"])}' for t in bugs) + '. The engine counts every task id of the form B plus digits as a bug, so they trip the four bug rules (no-severity, no-blast, no-area, bug-no-evidence) and make those rules look ready.</p>')
S(len(nostage), 'tasks with no stage')

# old record: every old block, old heading verbatim as anchor
live = T
passed = sum(1 for t in live if t['tone'] == 'good'); failed = sum(1 for t in live if re.match(r'Failed', t.get('label') or ''))
pct = round(100 * passed / (passed + failed)) if passed + failed else 0
S(pct, 'tasks tone good / (good + label Failed*)'); S(passed, 'tasks with tone good'); S(failed, 'tasks with label Failed*')
S(len(W), 'D.warnings.length (old rail badge)')
old = f'''<div class="old">
<h3>Ledger process rules, kit v1.0. These check how tasks are written, not the seven-stage pipeline. Tasks with no stage are not counted by stage.</h3>
<p>Old banner (top of the old Rules tab). Now the job line and the Focus band above. {len(nostage)} tasks have no stage and are checked like any other.</p>
<h3>pass rate</h3><p>{pct}% ({passed} passed, {failed} failed): outcomes of tasks, not a rules question. The brief moves it to Work; kept here so it is not lost.</p>
<h3>warnings</h3><p>{total} warnings over {len(W)} rules. Now the first Focus tile, split by strict and warning-only.</p>
<h3>rules strict</h3><p>{len(strict_set)} rules strict, {len(R["dayOne"])} from day one. Now the second Focus tile and the group &quot;Strict rules&quot;.</p>
<h3>ready to enforce</h3><p>{len(ready_old)} by the old tab rule (after {R["readyAfter"]} tasks; no-steps and no-acceptance stay warnings by owner decision). Without the B-id exclusion it would be {len([w for w in ready_flag if w["rule"] not in KEEP])}.</p>
<h3>Warnings by rule</h3><p>Now the group &quot;The {len(W)} rules&quot; (sorted by warning count; ready rules were drawn in the accent colour, now in the State column).</p>
<h3>Defects: severity by reach</h3><p>Old empty text: &quot;No defects recorded.&quot; {len(sev)} tasks carry severity. Now the group &quot;Defects&quot;.</p>
<h3>Promoted to strict</h3><p>{', '.join(E(r) for r in R['enforced'])}. Old empty text: &quot;Only the day-one rules are strict.&quot; Now in &quot;Strict rules&quot;.</p>
<h3>Rule sheet (opened by clicking a bar; heading = the rule name)</h3><p>Parts: &quot;{len(W)} rules&quot; list of: <code>N warnings</code> tag, <code>ready to enforce</code> pill, <b>What was wrong</b>, <b>Fix</b>, <b>Tasks</b>. All now columns of the rule table.</p>
<h3>Rail badge</h3><p>Old badge number {len(W)}: counted rules with warnings. The brief says it should count rules that could become strict ({len(ready_old)} today).</p>
<h3>Old tab subtitle</h3><p>What the ledger rules caught, and what is still defective.</p>
</div>'''
hook = f'The old tab shows {len(ready_flag)} rules the engine calls ready; {len(ready_old)} of them hold up. See why.'
rows_hook = ''.join(f'<tr><td data-l="Rule"><b>{E(w["rule"])}</b></td><td data-l="Warnings">{w["count"]}</td><td data-l="Why it does or does not count">{"kept as warning by owner decision" if w["rule"] in KEEP else ("tripped only by task ids " + ", ".join(w["tasks"]) + ", which the engine reads as bugs" if bonly(w) else "counts: could become strict")}</td></tr>' for w in ready_flag)
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rules (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Rules</h1>
<p class="job">This page answers: is the ledger being written properly, and which writing rules could become strict?</p>
<p class="muted">Ledger process rules, kit v1.0. They check how tasks are written, not the seven stages of the pipeline. A warning is a flag that does not block; a strict rule blocks the bad line. Task pass rate is a Work question.</p>
<div class="lbl">Focus: how well are tasks being written?</div>
<div class="tiles">{tiles}</div>
<div class="lbl">Invite</div>
<details name="more"><summary class="hook">{E(hook)}</summary><div><table class="gt"><thead><tr><th>Rule</th><th>Warnings</th><th>Why it does or does not count</th></tr></thead><tbody>{rows_hook}</tbody></table><p class="muted">Two kit-process rules (no-steps, no-acceptance) stay warnings by owner decision. The viewer leaves them out of its ready tile, and so does this page.</p></div></details>
<div class="lbl">Groups (open one)</div>
<details name="more" class="srow"><summary><span class="sn">The {len(W)} rules</span><span class="sc">{total} warnings</span><span class="sg">{len(ready_old)} could become strict</span><span class="sl">most warnings first</span></summary><div>{rule_tbl}</div></details>
<details name="more" class="srow"><summary><span class="sn">Strict rules</span><span class="sc">{len(strict_set)} strict</span><span class="sg">{len(R["enforced"])} promoted</span><span class="sl">{len(R["dayOne"])} from day one</span></summary><div>{strict_html}</div></details>
<details name="more" class="srow"><summary><span class="sn">Defects</span><span class="sc">{len(sev)} with severity</span><span class="sg">{len(bugs)} B-id tasks</span><span class="sl">matrix hidden while empty</span></summary><div>{bug_html}</div></details>
<details name="more" class="srow"><summary><span class="sn">Older Rules record (reference only)</span><span class="sc">{len(re.findall("<h3>", old))} old blocks</span><span class="sg">every heading kept</span><span class="sl">where each went</span></summary><div>{old}</div></details>
<footer>Mock-up v4, built by build_rules.py from live data, nothing wired.</footer></div></body></html>'''
open('rules.html', 'w').write(page); print('wrote rules.html', len(page))
for n, s in src: print(f'{n:>10}  {s}')
