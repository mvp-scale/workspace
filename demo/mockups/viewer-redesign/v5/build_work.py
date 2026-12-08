#!/usr/bin/env python3
"""Builds v5/work.html from live /data and ledger.jsonl. Static mock. Every number is computed here; prints a number-to-source table."""
import json, html, re, subprocess, urllib.request, datetime, collections
B = 'http://localhost:18766'
D = json.load(urllib.request.urlopen(B + '/data'))
LEDGER = '/workspace/knowledge_pipeline/.ledger/ledger.jsonl'
LG = [json.loads(l) for l in open(LEDGER)]
E = html.escape
src = []
def S(n, s): src.append((str(n), s)); return str(n)

# --- the viewer's own rules, copied from workOld/grp/live/tone ---
tone = lambda t: 'drop' if t.get('label') == 'Dropped' else t['tone']
def grp(t):
    if t['status'] == 'completed': return 'done'
    if t['status'] == 'failed' or t.get('label') == 'Parked': return 'parked'
    x = tone(t); return 'need' if x in ('stop', 'warn') else x
tasks = D['tasks']; liv = [t for t in tasks if tone(t) != 'drop']
G = collections.defaultdict(list)
for t in liv: G[grp(t)].append(t)
nid = lambda t: int(re.sub(r'\D', '', t['id']) or 0)
BUILT = datetime.datetime.fromisoformat(D['built'].replace('Z', '+00:00'))
def age_h(ts): return (BUILT - datetime.datetime.fromisoformat(ts.replace('Z', '+00:00'))).total_seconds() / 3600
def ago(ts):
    if not ts: return 'no ledger line'
    a = age_h(ts); return f'{round(a)} h ago' if a < 48 else f'{round(a/24)} d ago'

# cross-check: run the viewer's real functions in node on the same /data
viewer = {}
try:
    vs = open('/workspace/knowledge_pipeline/.ledger/viewer.html').read()
    pick = lambda n: re.search(r'^(const %s = .*)$' % n, vs, re.M).group(1)
    js = pick('tone') + '\n' + pick('grp') + '\n' + pick('live') + '\n' + "const c={};for(const t of live(D.tasks)){c[grp(t)]=(c[grp(t)]||0)+1}console.log(JSON.stringify(c))"
    open('/tmp/claude-0/s/889875467776/scratchpad/g.js', 'w').write('const D=' + json.dumps(D) + ';\n' + js)
    viewer = json.loads(subprocess.check_output(['node', '/tmp/claude-0/s/889875467776/scratchpad/g.js']))
except Exception as e:
    viewer = {'error': str(e)}

# ledger: last line per task, events per day
lastline = {}; first_ts = {}
for l in LG:
    k = l.get('task')
    if k: lastline[k] = l; first_ts.setdefault(k, l['ts'])
days = [(BUILT - datetime.timedelta(days=i)).strftime('%Y-%m-%d') for i in range(5)]
ev = collections.defaultdict(lambda: collections.Counter())
for l in LG:
    if l['kind'] in ('start', 'done'): ev[l['ts'][:10]][l['kind']] += 1
hist_rows = ''.join(f'<tr><td>{d}</td><td>{ev[d]["start"]}</td><td>{ev[d]["done"]}</td></tr>' for d in days)
for d in days: S(f'{ev[d]["start"]}/{ev[d]["done"]}', f'ledger.jsonl start/done events on {d}')
HIST = f'<table class="gt"><thead><tr><th>Day (UTC)</th><th>Started</th><th>Done</th></tr></thead><tbody>{hist_rows}</tbody></table><p class="muted">Source: ledger.jsonl, kind start and kind done, last 5 days counted back from the data build. The ledger records events, not daily snapshots of each column, so how many tasks sat in this column on an earlier day is not recorded.</p>'

def lid(t): l = lastline.get(t['id']); return l['id'] if l else 'none'
def steps(t): n = len(t['steps']); d = sum(1 for s in t['steps'] if s['done']); return d, n
def stxt(t): d, n = steps(t); return f'{d} of {n} steps' if n else 'no steps written'
def card(t):
    d, n = steps(t); pct = round(100 * d / n) if n else 0
    return (f'<div class="card"><div class="ci"><b>{E(t["id"])}</b> {E(t["title"])}</div>'
            f'<div class="bar"><i style="width:{pct}%"></i></div>'
            f'<div class="cm">{E(stxt(t))} · {E(t["who"] or "no holder recorded")}</div>'
            f'<div class="cm">Last activity {E(ago(t.get("last")))} · line {E(lid(t))}</div></div>')

def evtable(ts):
    rows = ''.join(f'<tr><td><b>{E(t["id"])}</b></td><td>{E(t["title"])}</td><td>{E(t["status"])}</td><td>{E(stxt(t))}</td><td>{E(lid(t))}</td><td>{E(str(t.get("last") or "none")[:16].replace("T"," "))}</td></tr>' for t in sorted(ts, key=nid))
    if not ts: rows = '<tr><td colspan="6">No task is counted here.</td></tr>'
    return ('<table class="gt"><thead><tr><th>Task</th><th>Title</th><th>Status</th><th>Steps</th><th>Last ledger line</th><th>Last event (UTC)</th></tr></thead><tbody>' + rows + '</tbody></table>')

def sheet(id_, summ, defin, ts, source='/data tasks (grp rule of the viewer), last event from ledger.jsonl'):
    return (f'<details class="sheet" name="more" id="{id_}"><summary>{summ}</summary><div>'
            f'<h4>Definition</h4><p>{E(defin)}</p>'
            f'<h4>Evidence: {len(ts)} task(s) counted</h4><p class="muted">Source: {E(source)}.</p>{evtable(ts)}'
            f'<h4>History</h4>{HIST}</div></details>')

nW, nR, nL, nN = (len(G[k]) for k in ('quiet', 'ready', 'live', 'need'))
nP, nF, nD, nG = len(G['parked']), len(G['parked']), len(G['done']), len(G['good'])
S(nW, '/data tasks, grp()=quiet (status waiting or blocked, not Parked)'); S(nR, '/data tasks, grp()=ready'); S(nL, '/data tasks, grp()=live'); S(nN, '/data tasks, grp()=need (tone stop or warn)')
S(nF, '/data tasks, grp()=parked (failed or Parked)'); S(nD, '/data tasks, grp()=done (completed, awaiting review)'); S(nG, '/data tasks, grp()=good (passed)')
openT = G['quiet'] + G['ready'] + G['live'] + G['need']
oldest = min(openT, key=lambda t: first_ts.get(t['id'], '9')) if openT else None
oldH = round(age_h(first_ts[oldest['id']])) if oldest and oldest['id'] in first_ts else None
if oldH is not None: S(oldH, f'hours from first ledger line of {oldest["id"]} to /data built')
oldtxt = (f'{oldH} hours ({oldest["id"]})' if oldH is not None else 'not measured')

def plural(n, w): return f'{n} {w}' if n == 1 else f'{n} {w}s'
need_clause = 'Nothing is waiting on you.' if nN == 0 else f'{plural(nN,"task")} need{"s" if nN==1 else ""} you.'
A = lambda tgt, txt: f'<a href="#{tgt}" data-open="{tgt}">{txt}</a>'
answer = (f'{A("s-need", need_clause)} {A("s-live", plural(nL,"task")+" "+("is" if nL==1 else "are")+" in progress")}, '
          f'{A("s-quiet", str(nW)+" wait on other tasks")}, {A("s-ready", str(nR)+" "+("is" if nR==1 else "are")+" ready")}; '
          f'the {A("s-oldest","oldest open task")} has been open {E(oldtxt)}.')
answer_plain = re.sub(r'<[^>]+>', '', answer)


# --- next move and success lines ---
stuck = sorted([t for t in G['live'] if t['steps'] and all(x['done'] for x in t['steps'])], key=nid)
nohold = sorted([t for t in G['quiet'] if not t['who']], key=nid)
if G['need']:
    t = sorted(G['need'], key=nid)[0]; nm = f'Decide {t["id"]}: {t["title"]}'; rule_hit = 'rule 1: Needs you is above 0'
elif stuck:
    t = stuck[0]; d_, n_ = steps(t); nm = f'Close {t["id"]}: every step is done ({d_} of {n_}), the task is still open'; rule_hit = 'rule 2: an in-progress task has every step done'
elif G['ready']:
    t = sorted(G['ready'], key=lambda x: (x['next'], nid(x)))[0]; nm = f'Start {t["id"]}: {t["title"]}'; rule_hit = 'rule 3: a task is ready'
elif nohold:
    t = nohold[0]; w = ', '.join(f'{x["id"]} ({x["label"]})' for x in t['needs']) or 'no needs written'; nm = f'Find a holder for {t["id"]}: it waits on {w}'; rule_hit = 'rule 4: the oldest waiting task without a holder'
else:
    t = None; nm = 'No move is computed: nothing needs you, is stuck, is ready or waits without a holder'; rule_hit = 'no rule matched'
nstuck, nnh = len(stuck), len(nohold)
S(nstuck, '/data in-progress tasks with every step done'); S(nnh, '/data waiting tasks with who empty')
nextline = f'<b>Next move:</b> <a href="#s-next" data-open="s-next">{E(nm)}</a>'
succ = (f'<b>Success looks like:</b> Needs you 0, every in-progress task closed with evidence, nothing waiting without a holder; today: '
        f'<a href="#s-need" data-open="s-need">{nN} needs you</a>, <a href="#s-live" data-open="s-live">{nL} in progress</a> (<a href="#s-stuck" data-open="s-stuck">{nstuck} with every step done</a>), '
        f'<a href="#s-nohold" data-open="s-nohold">{nnh} waiting without a holder</a>')
nextplain = re.sub(r'<[^>]+>', '', nextline); succplain = re.sub(r'<[^>]+>', '', succ)
rules = ('Rule, tried in order: 1 if Needs you is above 0, name its first task; 2 else if an in-progress task has every step done but is still open, say Close that task; '
         '3 else the first Ready task; 4 else the oldest Waiting task with no holder, with what it waits on (its needs list). Matched today: ' + rule_hit + '.')
extra = ''.join([
 sheet('s-next', 'Next move: how it was chosen', rules, [t] if t else []),
 sheet('s-stuck', f'In progress with every step done: {nstuck}', 'Every step done = all written steps are ticked, yet the task is not closed; it needs a close with evidence, not more work.', stuck),
 sheet('s-nohold', f'Waiting without a holder: {nnh}', 'Without a holder = a waiting task whose holder field in the ledger is empty, so nobody has taken it.', nohold)])

cols = [('quiet', 'Waiting', 'Waiting = not started, or blocked on another task.', 's-quiet'), ('ready', 'Ready', 'Ready = nothing blocks it; it can start now.', 's-ready'),
        ('live', 'In progress', 'In progress = started and not closed.', 's-live'), ('need', 'Needs you', 'Needs you = only the owner can move it.', 's-need')]
board = ''
for k, name, _, sid in cols:
    ts = sorted(G[k], key=(lambda t: (t['next'], nid(t))) if k == 'ready' else nid)
    body = ''.join(card(t) for t in ts) or '<div class="empty">None</div>'
    board += f'<div class="col c-{k}"><h3>{name} <a class="num" href="#{sid}" data-open="{sid}">{len(ts)}</a></h3>{body}</div>'

fin = sorted([t for t in liv if t['status'] in ('passed', 'completed')], key=lambda t: str(t.get('last') or ''), reverse=True)
S(len(fin), '/data tasks passed or completed')
def finrow(t):
    ok = t['status'] == 'passed'
    p = (t.get('proof') or {}).get('ref') or ''
    evi = f'ledger line {lid(t)}' + (f'; {p[:90]}' if p else '')
    return (f'<tr><td><b>{E(t["id"])}</b></td><td>{E(t["title"])}</td><td>{E(str(t.get("last") or "")[:10])}</td>'
            f'<td><span class="pill {"p" if ok else "d"}">{"Passed: judged" if ok else "Done: no verdict yet"}</span></td><td>{E(evi)}</td></tr>')
finished = ('<table class="gt"><thead><tr><th>Task</th><th>Title</th><th>Date</th><th>Result</th><th>Evidence</th></tr></thead><tbody>'
            + ''.join(finrow(t) for t in fin[:10]) + '</tbody></table>')
lane = (f'<div class="lane"><h3>Finished, recent activity <span class="mt">last {min(10,len(fin))} of {len(fin)}, newest first</span></h3>{finished}'
        f'<p class="links">{A("s-parked", f"{nF} finished without passing")} · {A("s-done", f"{nD} done, not judged")} · {A("s-good", f"{nG} passed")}</p></div>')

sheets = ''.join([
 sheet('s-need', f'Needs you: {nN}', 'Needs you = a task only the owner can move, by its label in the ledger; failed and parked tasks are not counted here.', G['need']),
 sheet('s-live', f'In progress: {nL}', 'In progress = started and not closed; it does not mean someone is working on it now.', G['live']),
 sheet('s-quiet', f'Waiting: {nW}', 'Waiting = a task that is not started or is blocked on another task; it needs no action from you.', G['quiet']),
 sheet('s-ready', f'Ready: {nR}', 'Ready = a task nothing blocks, so it can be started now.', G['ready']),
 sheet('s-oldest', f'Oldest open task: {E(oldtxt)}', 'Oldest open = among tasks that are waiting, ready, in progress or needing you, the one whose first ledger line is earliest; age is measured to the data build time.', [oldest] if oldest else []),
 sheet('s-parked', f'Finished without passing: {nF}', 'Finished without passing = a task that failed or was parked; its acceptance lines were not met.', G['parked']),
 sheet('s-done', f'Done, not judged: {nD}', 'Done, not judged = every step is finished and the task is closed, but the automatic review has not yet given a verdict; nothing is asked of you.', G['done']),
 sheet('s-good', f'Passed: {nG}', 'Passed = a task closed with a verdict whose acceptance lines were judged met.', G['good']),
])

css = r'''<style>
.shell{display:flex;justify-content:flex-end;padding:6px 0}.dot{width:9px;height:9px;border-radius:50%;background:var(--good);box-shadow:0 0 0 3px #3fcf8e22}
.answer{font-size:22px;line-height:1.35;margin:10px 0 18px;color:var(--t1);letter-spacing:-.01em}.answer a{color:var(--accent);text-decoration:underline dotted;text-underline-offset:4px}
.two{margin:4px 0;font-size:15px;color:var(--t2)}.two a{color:var(--accent)}.two b{color:var(--t1)}
.board{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;align-items:start}.col{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:10px}
.col h3{margin:0 0 8px;font-size:14px;display:flex;justify-content:space-between}.num{font-size:18px;font-weight:700;text-decoration:none}
.c-quiet h3 .num{color:var(--quiet)}.c-ready h3 .num{color:var(--accent)}.c-live h3 .num{color:var(--live)}.c-need h3 .num{color:var(--warn)}
.card{background:var(--raised);border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin-bottom:8px;font-size:13px}.ci{margin-bottom:6px}.cm{color:var(--t3);font-size:12px}
.bar{height:4px;background:#ffffff12;border-radius:3px;margin-bottom:5px}.bar i{display:block;height:100%;background:var(--live);border-radius:3px}.empty{color:var(--t3);font-size:13px;padding:6px}
.lane{margin:18px 0}.lane h3{margin:0 0 8px}.mt{color:var(--t3);font-weight:400;font-size:12px;margin-left:8px}.links a{margin-right:4px}
.gt{width:100%;border-collapse:collapse;font-size:13px}.gt th{text-align:left;color:var(--t3);font-size:11px;text-transform:uppercase;letter-spacing:.05em;padding:4px 8px;border-bottom:1px solid var(--line)}.gt td{padding:5px 8px;border-bottom:1px solid var(--hair);vertical-align:top}
.pill{font-size:12px;padding:2px 8px;border-radius:99px}.pill.p{background:#3fcf8e22;color:var(--good)}.pill.d{background:#ffffff0d;color:var(--t2)}
details{border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin:8px 0}summary{padding:12px 14px;cursor:pointer;color:var(--t1);list-style:none}summary::-webkit-details-marker{display:none}
summary::before{content:"\25B6\00a0\00a0";color:var(--accent)}details[open]>summary::before{content:"\25BC\00a0\00a0"}details>div{padding:4px 16px 14px;color:var(--t2)}h4{margin:12px 0 4px;color:var(--t1);font-size:13px}
@media(max-width:900px){.board{grid-template-columns:1fr}}footer{margin-top:28px;font-size:12px;color:var(--t3)}
</style>'''
body = f'''<div class="shell"><span class="dot" title="quiet: nothing flagged"></span></div>
<h1>Work</h1>
<p class="answer" id="answer">{answer}</p>
<p class="two">{nextline}</p>
<p class="two">{succ}</p>
<div class="board">{board}</div>
{lane}
<div class="lbl">Open a number to see its definition, evidence and history</div>
{sheets}{extra}
<footer>Mock-up v5, built by build_work.py from /data (built {E(D["built"][:16].replace("T"," "))} UTC) and ledger.jsonl. Static; nothing wired.</footer>'''
script = '''<script>
(function(){
var app=document.getElementById('app'),tpl=document.getElementById('tpl');
function openIds(){return Array.prototype.map.call(app.querySelectorAll('details[open]'),function(d){return d.id;});}
function draw(){var keep=openIds();app.replaceChildren(tpl.content.cloneNode(true));keep.forEach(function(id){var d=document.getElementById(id);if(d)d.open=true;});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-open]');if(!a)return;e.preventDefault();var d=document.getElementById(a.getAttribute('data-open'));if(d){d.open=true;d.scrollIntoView({block:'start'});}});
window.__redrawTest=function(){draw();return openIds();};
draw();
})();
</script>'''
page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Work (mock-up v5)</title>'
        f'<link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap"><div id="app"></div><template id="tpl">{body}</template></div>{script}</body></html>')
open('/workspace/demo/mockups/viewer-redesign/v5/work.html', 'w').write(page)
print('wrote work.html', len(page))
print('ANSWER:', answer_plain);print('NEXT:', nextplain);print('SUCCESS:', succplain)
mine = {k: len(G[k]) for k in ('quiet', 'ready', 'live', 'need')}
print('script counts (waiting, ready, live, need):', mine)
print('viewer grp() in node on /data:', viewer, '| /data counts:', D['counts'])
print('MATCH:', all(viewer.get(k, 0) == v for k, v in mine.items()))
for n, s in src: print(f'{n:>16}  {s}')
