# Shared brief for every v2 page agent (2026-12-14)

GOAL: a very clean, very light v2 of one left-hand page of the knowledge pipeline viewer (contract v2.0, seven stages Read, Understand, Extract, Connect, Knowledge, World state, Decision). It sits next to the old page in the rail as "<Page> v2". The old page stays untouched. Owner words: ledger L4865; plan: /workspace/knowledge_pipeline/integration-2026-12-05/plan-pack-2026-12-12/PAGES-PLAN.md (read your page's row).

THE TEST (2 seconds, first screen, no scrolling at 1424x771): (1) state now, one line + tone; (2) last 3 events, each ending 'x min/h/d ago'; (3) one link to more (detail ONE click away, never two); (4) data age with stale flag. Little prose: any text block 25 words or fewer; rows, not paragraphs. No raw dates or 'UTC' on screen; exact times only in title= hover text. Plain words, no invented terms.

HOW:
- Write ONLY your own file /workspace/knowledge_pipeline/.ledger/v2/<page>.js. It defines `V2.<page> = () => node` and returns `V2.page(V2.strip({...}), ...optional rows)`. Do NOT edit viewer.html, shared.js, harness.mjs, build_v2.py, or any other file. Do not run build_v2.py (the lead does).
- Read shared.js first (V2.strip, V2.asOf, V2.taskEvents, V2.page). In scope inside viewer.html: h(tag, attrs, ...kids) (attrs: text, class, onclick, style, title), ago(ts), D (the /data object: tasks[] with .history[{ts,kind}], .notes, .steps, .capability, .stage; live[], history[], gates[], engine, ratchet, rules, warnings, built), go(viewName), open('task', id), tone(), grp(), live(). Look up how the OLD page for your key computes its numbers in /workspace/knowledge_pipeline/.ledger/viewer.html (read only the function you need, with grep -n and a narrow sed range) and reuse that logic so the numbers agree.
- Safety rules: build nodes with h() and text only (never innerHTML). Guard against missing data (code must not throw if a field is absent). Keep the file under about 80 lines.
- Test with the no-browser harness: `cd /workspace/knowledge_pipeline/.ledger && node v2/harness.mjs <page>` (uses real data saved at /tmp/claude-0/s/793160988371/scratchpad/data.json). It prints strip, events, eventsEndingAgo, link, asof, stripWords, pageWords, rawDates. Fix until your pass line holds. Do not weaken the pass line.
- No services, no browser, no GPU, no hosted calls, no network except reading http://localhost:18766/data if you need fresh data. Article text never appears.
REPORT (max 6 lines): the harness output, whether the pass line held, any number you could not make agree with the old page, and anything you could not verify.

## ROUND 2 (refine; owner said the first draft was too bare and the text too small/dim)
shared.js now has bigger text, a pill for data age, and V2.rows([{text, right, tone, rtone, onclick}], title) for lists. Your file V2.<page> exists; REFINE it, same rules (only your own file). Targets:
1. State line: 12 words or fewer, a number first, plain words. Each event: 10 words or fewer, 'what' first, no ids unless they are the point (task ids are fine).
2. Under the strip add at most ONE short list built with V2.rows (max 5 rows, title in 3 words) that answers 'what do I look at next?' for this page. Every row is a button that goes straight to the detail (open('task', id), open('gate', id) if it exists in viewer.html, or go(view)): detail in ONE click.
3. Tone: use good/warn/stop honestly; stale data is shown by the pill, do not repeat it in words.
4. Whole page 100 words or fewer (strip 40 or fewer). Re-run the harness; also run `node --check` is not needed. Report the harness line and the before/after word counts. Do not touch viewer.html, shared.js, build_v2.py.
