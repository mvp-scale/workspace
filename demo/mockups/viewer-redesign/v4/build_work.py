#!/usr/bin/env python3
"""Builds v4/work.html from /data tasks. Prints a number-to-source table."""
import json, html, re, urllib.request
from datetime import datetime, timezone
E = html.escape
D = json.load(urllib.request.urlopen('http://localhost:18766/data'))
O = json.load(urllib.request.urlopen('http://localhost:18766/ops'))
css = re.search(r'<style>.*?</style>', open('engine.html').read(), re.S).group(0)
css = css.replace('</style>', '''.gt td{font-size:12.5px;vertical-align:top}.chip.unk{background:#ffffff14;color:var(--t2)}.srow summary{grid-template-columns:1.3fr 1fr 2.2fr 1.4fr}.gt details.sub{margin:0}.gt details.sub summary{cursor:pointer;color:var(--t2);font-size:12px;display:block}.gt details.sub div{font-size:12px;max-width:560px}.gt .bar{display:inline-block;width:60px;height:6px;background:#ffffff1a;border-radius:3px;vertical-align:middle;margin-right:6px}.gt .bar i{display:block;height:6px;border-radius:3px;background:var(--t2)}.old li{margin:6px 0}</style>''')
src = []
def S(n, s): src.append((str(n), s)); return str(n)
tasks = D['tasks']
BUILT = datetime.fromisoformat(D['built'].replace('Z', '+00:00'))
def age_h(t):
    return (BUILT - datetime.fromisoformat(t['last'].replace('Z', '+00:00'))).total_seconds() / 3600 if t.get('last') else None
def ages(t):
    a = age_h(t)
    if a is None: return 'no ledger line'
    return f'{round(a)} h ago' if a < 48 else f'{round(a/24)} d ago'
# same rule as viewer.html tone/grp/live
tone = lambda t: 'drop' if t['label'] == 'Dropped' else t['tone']
def grp(t):
    if t['status'] == 'completed': return 'done'
    if t['status'] == 'failed' or t['label'] == 'Parked': return 'parked'
    x = tone(t); return 'need' if x in ('stop', 'warn') else x
dropped = [t for t in tasks if tone(t) == 'drop']
live = [t for t in tasks if tone(t) != 'drop']
G = {k: [] for k in ('need', 'live', 'ready', 'quiet', 'parked', 'good', 'done')}
for t in live: G[grp(t)].append(t)
nid = lambda t: int(re.sub(r'\D', '', t['id']) or 0)
failed = [t for t in G['parked'] if t['status'] == 'failed']; parked = [t for t in G['parked'] if t['status'] != 'failed']
stuck = [t for t in G['live'] if t['steps'] and all(s['done'] for s in t['steps'])]
STALE_H = 48
stale = [t for t in G['live'] if (age_h(t) or 0) > STALE_H]
flagged = sorted({t['id']: t for t in stuck + stale}.values(), key=nid)
judged = G['good'] + failed
def crit(t):
    v = t.get('verdictCriteria') or []
    if v:
        p = sum(1 for c in v if c['result'] == 'pass')
        return (f'met: {p} of {len(v)} lines pass', 'same') if p == len(v) else (f'not met: {len(v)-p} of {len(v)} lines fail', 'mis')
    n = len(t.get('acceptance') or [])
    return (f'not judged ({n} line{"s" if n != 1 else ""} written)', 'unk') if n else ('no acceptance line written', 'unk')
def tile(cls, big, t, d, m): return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(t)}</div><div class="d">{E(d)}</div><div class="m">{E(m)}</div></div>'
tiles = ''.join([
 tile('t2', f'{S(len(G["need"]),"tasks with label Needs you")}', 'Waiting on the owner', 'Tasks that only the owner can move, by their label in the ledger.', f'Measured against: ledger label. Same count as D.counts.needsYou = {S(D["counts"]["needsYou"],"/data counts.needsYou")}.'),
 tile('t3', f'{S(len(G["live"]),"tasks status in_progress")}', 'In progress', 'Started and not closed. Some may be done but never closed.', f'{S(len(stuck),"in progress, every step done")} have every step done but are still open; {S(len(stale),"in progress, no ledger line over 48 h")} had no ledger line for over {S(STALE_H,"stale threshold hours (brief 4.3)")} h before the data was built.'),
 tile('t2', f'{S(len(failed),"tasks status failed")} + {S(len(parked),"tasks labelled Parked")}', 'Stopped without passing: failed + blocked', 'Failed = the pre-written verdict lines were checked and missed. Blocked = parked, no verdict.', 'Measured against: each task\'s own acceptance lines. Blocked tasks are not finished.'),
 tile('t2', f'{S(len(G["quiet"]),"tasks Waiting (waiting + blocked)")}', 'Waiting on another task', 'Tasks that cannot start until the tasks they need are done.', f'{S(sum(1 for t in G["quiet"] if t["status"]=="blocked"),"Waiting label, status blocked")} of them are marked blocked, {S(sum(1 for t in G["quiet"] if t["status"]=="waiting"),"Waiting label, status waiting")} waiting. Ready to start: {S(len(G["ready"]),"tasks label Ready")}.'),
 tile('t3', f'{S(len(G["good"]),"tasks status passed")} of {S(len(judged),"tasks judged (passed + failed)")}', 'Judged tasks that passed', 'Tasks whose written acceptance lines were checked, and met.', f'{S(len(G["done"]),"tasks status completed")} more finished but were never judged (nothing to pass or fail). Not counted: {S(len(dropped),"tasks Dropped")} dropped.'),
])
HDR = ['Task', 'Title', 'Stage', 'Steps done', 'Held by', 'Last activity', 'Acceptance line']
def row(t):
    n = len(t['steps']); d = sum(1 for s in t['steps'] if s['done'])
    steps = f'<span class="bar"><i style="width:{round(100*d/n)}%"></i></span>{d} of {n}' if n else 'no steps written'
    c = crit(t)
    flag = ''
    if t in stuck: flag += ' <span class="chip unk">every step done, still open</span>'
    if t in stale: flag += f' <span class="chip mis">no ledger line for {round(age_h(t)/24)} d</span>'
    why = f'<p>{E(t["why"])}</p>' if t.get('why') else ''
    st = ''.join(f'<li>{"done" if s["done"] else "open"}: {E(s["text"])}</li>' for s in t['steps'])
    acc = ''
    vc = {x['criterion']: x['result'] for x in (t.get('verdictCriteria') or [])}
    for a in t.get('acceptance') or []: acc += f'<li>{E(vc.get(a, "not judged"))}: {E(a)}</li>'
    needs = ''.join(f'<li>{E(n["id"])} {E(n["title"])} ({E(n["label"])})</li>' for n in t.get('needs') or [])
    ev = ''.join(f'<li>{E(str(e.get("type")))}: {E(str(e.get("ref")))}</li>' for h in t['history'] for e in (h.get('evidence') or []))
    h = t['history'][-1] if t['history'] else None
    lastev = f'<p>Last line: {E(h["kind"])}, {E(str(h.get("who") or ""))}, {E(h["ts"][:16])}: {E(h.get("text","")[:220])}</p>' if h else ''
    det = f'{why}' + (f'<b>Steps</b><ul>{st}</ul>' if st else '') + (f'<b>Acceptance</b><ul>{acc}</ul>' if acc else '') + (f'<b>Needs</b><ul>{needs}</ul>' if needs else '') + (f'<b>Evidence</b><ul>{ev}</ul>' if ev else '') + (f'<p><b>Warnings</b>: {E(", ".join(t["warnings"]))}</p>' if t.get('warnings') else '') + lastev
    return f'<tr><td data-l="Task"><b>{E(t["id"])}</b></td><td data-l="Title">{E(t["title"])}{flag}<details class="sub"><summary>Why, steps, acceptance, evidence</summary><div>{det}</div></details></td><td data-l="Stage">{E(str(t["stage"] or "no stage"))}</td><td data-l="Steps done">{steps}</td><td data-l="Held by">{E(t["who"] or "no holder recorded")}</td><td data-l="Last activity">{E(t["last"][:16].replace("T"," ") if t.get("last") else "none")} ({ages(t)})</td><td data-l="Acceptance line"><span class="chip {c[1]}">{E(c[0])}</span></td></tr>'

def table(ts, extra=''):
    if not ts: return '<p class="muted">None.</p>'
    return f'<table class="gt"><thead><tr>{"".join(f"<th>{h}</th>" for h in HDR)}</tr></thead><tbody>{"".join(row(t) for t in ts)}</tbody></table>'
byid = lambda ts: sorted(ts, key=nid)
bynew = lambda ts: sorted(ts, key=lambda t: t.get('last') or '', reverse=True)
def grpfold(gid, name, ts, note, flagtxt, order=byid):
    nf = sum(1 for t in ts if t in flagged)
    return f'<details name="more" class="srow" id="{gid}"><summary><span class="sn">{E(name)}</span><span class="sc">{S(len(ts), name + " count")} tasks</span><span class="sg">{E(flagtxt)}</span><span class="sl">{E(note)}</span></summary><div>{table(order(ts))}</div></details>'
nh = lambda ts: sum(1 for t in ts if not t.get('who'))
groups = ''.join([
 grpfold('g-need', 'Needs you', G['need'], 'owner only', f'{S(sum(1 for t in G["need"] if t["status"]=="blocked"),"Needs you, status blocked")} blocked until you act'),
 grpfold('g-live', 'In progress', G['live'], 'started, not closed', f'{len(stuck)} every step done, {len(stale)} idle over {STALE_H} h'),
 grpfold('g-ready', 'Ready', G['ready'], 'can start now', 'none ready' if not G['ready'] else ''),
 grpfold('g-wait', 'Waiting', G['quiet'], 'waits on other tasks', f'{S(sum(1 for t in G["quiet"] if t.get("needs")),"Waiting tasks that name a needed task")} name the task they wait for'),
 grpfold('g-failed', 'Stopped: failed', failed, 'verdict lines checked and missed', f'{S(sum(1 for t in failed if crit(t)[1]=="mis"),"failed with verdict lines that fail")} have verdict lines on record'),
 grpfold('g-blocked', 'Stopped: blocked (parked)', parked, 'not finished, no verdict', 'parked by label'),
 grpfold('g-passed', 'Finished and judged: passed', G['good'], 'newest first', f'{S(sum(1 for t in G["good"] if crit(t)[1]=="same"),"passed with all verdict lines pass")} with every verdict line passing', bynew),
 grpfold('g-done', 'Finished, never judged', G['done'], 'newest first, nothing for you', 'no verdict yet, so neither pass nor fail', bynew),
 grpfold('g-drop', 'Dropped (never on the old board)', dropped, 'kept so nothing is lost', 'withdrawn tasks', byid),
])
nstage = len({t['stage'] for t in live if t['stage']}); nostage = sum(1 for t in live if not t['stage'])
nwave = len(D['waves'])
old = [
 ('Subtitle', 'g-need', f'{len(live)} live tasks in {nstage} stages; {nostage} have no stage yet. {len(G["good"])} of {len(live)} passed.', 'The old one-line summary of the tab. The page now splits it into the tiles above; the stage of each task is a column in every table.'),
 ('All', 'g-need', f'Phase filter chips: All plus one per wave; {nwave} waves in the data', 'Empty today. It is not drawn here, and would return only when waves exist in the data (brief 4.3).'),
 ('Waiting', 'g-wait', f'{len(G["quiet"])} tasks', 'Old board column. Kept as the Waiting fold.'),
 ('Ready', 'g-ready', f'{len(G["ready"])} tasks', 'Old board column. Kept as the Ready fold.'),
 ('In progress', 'g-live', f'{len(G["live"])} tasks', 'Old board column. Kept, with flags for every step done and idle over 48 h.'),
 ('Needs you', 'g-need', f'{len(G["need"])} tasks', 'Old board column. Kept as the first fold.'),
 ('Finished without passing', 'g-failed', f'{len(G["parked"])} tasks', 'Old board column that mixed failed and blocked tasks. Split into the two folds Stopped: failed and Stopped: blocked.'),
 ('id  title (task card)', 'g-live', 'capability tag, steps bar, who', 'Each card is a table row: id, title, stage, steps done with a bar, who holds it. The capability tag is not shown; it stays in the viewer task sheet.'),
 ('Finished, newest first (%d)' % (len(G['good']) + len(G['done'])), 'g-passed', f'{len(G["good"])} judged and passed · {len(G["done"])} finished with no verdict yet (nothing for you)', 'Old history strip with ten rows and Show all. Kept in full as two folds, Finished and judged: passed, and Finished, never judged.'),
 ('Show all %d' % (len(G['good']) + len(G['done'])), 'g-done', 'link under the history strip', 'Not needed: both Finished folds list every task.'),
 ('Task sheet (click)', 'g-live', 'crumb, pill, id, phase, why, steps, acceptance, needs, evidence, warnings, history', 'Here each row opens Why, steps, acceptance, evidence, warnings and the last ledger line. The full twelve-line history and the capability crumb stay in the viewer sheet.'),
 ('Off the rails? (alarm strip)', 'g-live', f'{len(stuck)} tasks have every step done but are not closed', 'Shown on the old Work tab under the health line. Its stuck-task test is the first flag on In progress.'),
]
oldli = ''.join(f'<li><a href="#{a}"><b>{E(h)}</b></a>: {E(c)}. {E(d)}</li>' for h, a, c, d in old)
hook = f'{S(len(flagged),"in-progress tasks flagged")} of {len(G["live"])} in-progress tasks look stuck: {len(stuck)} with every step done and {len(stale)} with no ledger line for over {STALE_H} h. See why.'
ft = ''.join(f'<tr><td data-l="Task"><b>{E(t["id"])}</b></td><td data-l="Title">{E(t["title"])}</td><td data-l="Held by">{E(t["who"] or "no holder recorded")}</td><td data-l="Last activity">{E(ages(t))}</td><td data-l="Why flagged">{"every step done, still open" if t in stuck else ""}{"; " if t in stuck and t in stale else ""}{f"no ledger line for {round(age_h(t)/24)} d" if t in stale else ""}</td></tr>' for t in flagged)
S(len(tasks), 'tasks in /data')
S(D['built'], '/data built')
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Work (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Work</h1>
<p class="job">This page answers: which tasks are moving, which wait on the owner, which stopped without passing, and which finished with their acceptance line met.</p>
<p class="muted">{len(live)} live tasks (data built {E(D["built"][:16].replace("T"," "))} UTC); {len(dropped)} dropped are listed apart. In progress means started and not closed; it does not mean someone is working on it now. The measures behind the Passed count are on Quality; the engine itself is on Engine.</p>
<div class="lbl">Focus: what is moving, what is stuck, what needs you?</div>
<div class="tiles">{tiles}</div>
<div class="lbl">All {len(tasks)} tasks by state (open one)</div>
{groups}
<div class="lbl">Invite</div>
<details name="more"><summary class="hook">{E(hook)}</summary><div><table class="gt"><thead><tr><th>Task</th><th>Title</th><th>Held by</th><th>Last activity</th><th>Why flagged</th></tr></thead><tbody>{ft}</tbody></table><p class="muted">Idle is measured against the data build time, not the clock now. A task finished by evidence but not closed (for example because a different holder wrote its start) stays in progress until closed; the ledger cannot edit lines.</p></div></details>
<details name="more"><summary>Older Work record (reference only): every block of the old Work tab, {len(old)} blocks</summary><div><ul class="old">{oldli}</ul></div></details>
<footer>Mock-up v4, built by build_work.py from live data, nothing wired.</footer></div></body></html>'''
open('work.html', 'w').write(page); print('wrote work.html', len(page))
for n, s in src: print(f'{n:>28}  {s}')
