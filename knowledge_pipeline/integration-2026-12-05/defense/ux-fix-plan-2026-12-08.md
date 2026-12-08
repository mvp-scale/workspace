# UX fix plan for the nine pages: focus first, then value (2026-12-08)

Planner: Opus, current session, effort not set in ~/.claude/settings.json (level unknown). Task T242 (ledger L4043 to L4045). Read only; this file is the only output.
Inputs: owner words L4030 to L4042 (owner-feedback-2026-12-08.md), viewer.html (line numbers below are viewer.html lines), the gap files, tabs-redesign-brief and rail-wiring-plan, live `/data`, `/ops` and `/training`, and window run files under demo/mockups/structure-live/runs-e2e-10{4,5,7}/trace/.

## A. Bottom line

| Page | What the owner gets in two seconds (computed from data, never typed) |
|---|---|
| Story | The next stage to work on and why, in one human sentence |
| Engine | Is the engine ready: no, 0 of 11 models adopted; and the nearest one to ready |
| Live | Do I need to step in: yes or no, with names |
| Map | How much of the pipeline has been explored and how much conquered, and where the frontier is |
| Work | The Kanban board: Waiting, Ready, In progress, Needs you |
| Training | Does any model meet its bar, with a score-over-runs graph |
| Quality | How many checks pass against outside truth, and the one that matters most |
| Rules | What the rules caught this fortnight, and the one rule decision waiting on you |
| World news | One real item traced through the chain: which steps ran, how many ms each, what each found |

1. Where it broke: we built one template (sentence, tiles, an "Invite" fold, closed folds, an older-record fold) and put it on all nine pages. The checks we ran measured whether nothing was lost, not whether the page answers a question in two seconds.
2. Five things repeat on almost every page. The Health and Off the rails banners come first. The numbers cannot be clicked. Open sections close by themselves. Codes stand in for meaning. The views that worked (Kanban, Active and History, the trust check) were moved into closed folds.
3. Nothing shows history or before and after, even where the files hold them. For example, the run files for windows 104, 105 and 107 show the engine code and models did not change between them.
4. New principle: each page opens with its own answer sentence (what I need to know, what blocks me, the next move, what success looks like). Every number on it opens one shared side panel with four parts: definition, evidence rows, history, and before and after.
5. Rebuild order: World news and Work first, as static mocks made from live data by a script and shown in Chrome. Then Engine and Live, then Story and Training, then Quality, Rules and Map.
6. Nothing is wired until the owner has looked at the mocks.
7. Shell fix for all nine pages: Health and Off the rails shrink to one dot in the top right corner, which opens only when something is flagged. Open sections stay open through the background refresh.
8. Biggest risk: the Story and Engine answer sentences depend on a draft map of which step belongs to which stage, and 7 of its 24 steps are marked doubtful. The answer could point to the wrong stage. It must say "draft map" and show the evidence behind it.

Terms used below. A **fold** is a closed section that opens on click. A **tile** is a small card with one big number. A **gate** is a contract check with a bar (Q01 to Q49). A **window** is one run of the chain over a batch of news items. A **chain step** is one tool or model in that run. A **drill sheet** is the side panel that opens on a click.

## B. Root causes (each traced to owner words and to code)

| # | Root cause | Owner words (ledger line) | Code that caused it | Status |
|---|---|---|---|---|
| R1 | **One template for nine pages.** Every new view returns the same parts in the same order: a "This page answers" sentence, a pointer to other tabs, an Invite fold, tiles, closed folds, then an older-record fold. | L4042 "You had a consistent approach and that consistency hurt you"; L4036, L4037, L4039, L4041 "same pattern problem" | liveView return L371-377, mapView L581-589, work L649-656, opsView L730-736, trainingView L823-827, rules L960-963, engineView L1166-1174, quality L1233-1238. The plan prescribed it: rail-wiring-plan section C step 5 ("Page job first ... then Stage 1 FOCUS (named tiles), then Stage 2 INVITE (one hook)") and the brief's fixed template (tabs-redesign-brief lines 15-35) | Confirmed by code |
| R2 | **The shell leads every page.** Before any answer, the eye meets a Health card, an Off the rails card, the shell subtitle and the "This page answers" line. That is three or four text blocks. | L4033 "You list the engine in the beginning of having a healthy check and off the rails ... unfocused kind of beginning, so I don't trust it"; L4037 "You started off with the health and off the rails on everything"; L4035 "Heartbeat ... probably should be in the top right" | draw() L1346 puts `healthLine()` (L1323) and `alarmStrip()` (L1328) above every page body. Subtitles at L1343. The voters at L3848 decided "replace both with ONE slim line ... that opens only when a flag exists", but this was never built | Confirmed by code and ledger |
| R3 | **Numbers that do not open.** Tiles and chips show a count with no definition, no evidence and no way in. | L4032 "Q46 ... I click on it, I get no drill down"; L4033 "frame 2 of 2 pass means nothing ... there's no definition of it, so it's fake ... 7 of 22 can't click on it"; L4040 "if I click on these, nothing, nothing, nothing" | `tile()` L475-477 is a plain div with no click. `chip()` L471-473 shows a hover title only. The Engine loop `cell()` L1137 is a plain div. On Story, clicking a row opens `stageSheet()` L1286-1289, which lists capabilities only: no gates, no steps, no reason for a colour. Today Frame reads 2 of 2 and run-time gates read 7 of 20 (live `/data`). I read the owner's "7 of 22" as that tile; this is my reading | Confirmed by code |
| R4 | **Open sections close by themselves.** | L4039 "I click on something, you shrink it back ... you collapse it back automatically. So frustration" | (a) Every fold has `name: 'more'` (20 uses). That makes all folds one exclusive group, so opening one closes the others. This was decided at L3848 ("ONE EXPANSION AT A TIME") and in rail-wiring-plan C.4. (b) `draw()` rebuilds the whole page with `set()` (L206 `replaceChildren`, L1346) and keeps no record of which folds were open. It runs when `/data` changes (pulse every 30 s, L193, L1365) and every 30 s from `ensureOps()` on Story, Engine, Live, World news and Quality (L432) | Confirmed by code |
| R5 | **Codes instead of meaning.** Gate ids, step names and gap codes fill the tables. Gaps are worded as technical counts. Text repeats. | L4032 "the entire table getting filled up with letters ... Your gaps ... seem to be technical framed ... you kind of repeat yourself in the stage description" | `stageRow()` L491-505 shows chips like "Q46 ✓" and step names, and its gap text counts steps not running (L499). Column 1 shows the name plus its question; column 2 shows capability names. The run file has ready-made gap codes (window 107: NOT_ATTACHED 54 of 54, UNPLACED_HIGH 43, TOPIC_DISAGREE 28; run.json `gaps`) that are never shown in plain words | Codes confirmed by code; "not human" is the owner's reading |
| R6 | **The working views were removed from the front.** | L4037 "I really challenge you why you change the Kanban board"; L4035 "The older record ... showing me what was active and the history. You remove that"; L4038 "I do like the trust check"; L4033 "the biggest value was this data trained score table" | The Kanban (`workOld()` columns L603-607) now sits in a closed older fold (L656). Active and History (`liveOld()` L322-342) sit in the older fold (L377). The trust check `gTrust` L817 is a closed exclusive fold. The data/trained/score rows are one exclusive fold each (L1149) | Confirmed by code |
| R7 | **No history, no before and after.** | L4042 "I want to see the history ... the changes from before and after where it matters"; L4033 "It doesn't feel like it's moving" | Engine tile "Engine changes since the last round" prints "not served yet" (L1129). Yet run.json for windows 104, 105 and 107 holds `code_hash` (cf5b8e74c8f56701 in all three) and `model_sha` (11 files, 0 changed 104 to 105 and 105 to 107; I compared them). Only `gateSheet()` (L1291) shows past readings, and only 14 of 49 gates have more than one | Confirmed by code and files |
| R8 | **The showcase shows tables, not a run.** | L4041 "This is the showcase ... give us a run and say, hey, it ran in 200 milliseconds and it got all of these ... watch it run" | `opsView()` L686-736 shows only totals per window and per step. `/ops` serves only `built, window, stages, history, by_version, health`. The per-item trace exists: runs-e2e-107/trace/chain.jsonl has 54 items, each with 24 steps carrying `ms`, `state` and `out`, plus `total_ms` and `decider` | Confirmed by code and files |
| R9 | **Our pass lines measured the wrong thing.** The gap check counted lost strings (341 old strings: found, moved, lost; v4/gap-check-final.md). The blind check counted correct numbers. No check asked "does the first screen answer the question?" So the pages passed our checks and failed the owner. | L4042 "That consistency did not create for a good value, scannable, two, three seconds on the page" | rail-wiring-plan C steps 6 and 8 | My reading, supported by the files |

## C. The principle: FOCUS, then VALUE (a contract each page must meet)

1. **Two-second answer.** The first line under the page title is one sentence built from data. It answers up to four things: what I need to know, what is blocking me, the next move, and what success looks like (the bar). Every clause names its source field. If the data is missing, the sentence says so ("not measured yet"). It never falls back to a typed sentence.
2. **One drill path, the same on every page.** Every number, chip and named step on the first screen can be clicked. The click opens the shared drill sheet (section F) at **level 1**: what this number is, in plain words, with its bar. **Level 2** is the evidence rows behind it, each with its source file or ledger line. **Level 3** is the raw record (a run.json field, a ledger line, a chain.jsonl item) and its history over time, with before and after where it matters. "Where it matters" means where something changed: a new engine version, a bar change, a retrain, a rule made strict. It does not apply to every number.
3. **What must not lead.** Health and Off the rails become one dot in the top right corner, next to the heartbeat. Green means the dot is quiet; amber or red opens a one-line strip. The shell subtitle and the "This page answers" line go away; the answer sentence replaces both. The older-record folds move to the bottom, behind one link.
4. **Different first screen per page.** The contract fixes the answer line and the drill sheet, not the layout. Work opens on a board. World news opens on one traced item. Training opens on a graph. Map opens on the map itself. Quality opens on a ranked list. No page has to have tiles.
5. **Folds stay open.** Drop the exclusive `name` group. Keep a set of open fold ids and restore it after every `draw()`. Skip the redraw when `/data` and `/ops` have not changed. Details go in the side sheet, which already survives redraws (the `sheet` variable, L1350).
6. **Human words.** Every code shown (gate id, step name, gap code) has a plain name next to it, from one shared word list (extend `TERMS` and add a gap-code table). The id stays in small print for traceability.

## D. Page by page

**D1. Story.** Answer: "Next: <stage>, because <plain gap>. Success looks like <stage bar>." The stage is the first of the seven, in chain order, whose steps do not all run or whose measured gates do not all pass. Inputs: `OPS.stages[].states` through `STEP_STAGE`, `D.gates[].stage/last.pass/truth_source`, and run.json `gaps` translated into plain words. The answer also shows the queue's own next item (`next_item.py`, `D.next`, which is empty today, so Story shows "nothing ready" at L520) and flags any disagreement between the two.
- First screen: the answer line, then seven stage cards in a row (Read to Decision). Each card has a one-line plain definition and a real example from one item: Read "took 6,700 characters of the article" (chain.jsonl `input.body_chars`). Each card gets one colour, plus the human gap. No gate ids on the face.
- Drill: L1 stage card, giving its definition, why the colour, and the bar. L2 its steps and gates with plain names and sources. L3 its gate history (`gate.history`) and step outcomes per window (run.json `stages` for 104, 105 and 107).
- Remove: the "steps running" column (L4032: "doesn't really matter to us") and the name and description repeated across columns.
- Before and after: stage outcome counts from window 104 to 107.

**D2. Engine.** Answer: "Ready to adopt today: none. 0 of 11 BitMob models adopted. Engine code and models unchanged since window 104. Nearest to ready: <model>, missing <step>." Inputs: `TR.models[]` with `modelMarks()` (L1111), `TR.audit.rows`, and run.json `code_hash` and `model_sha` for 104, 105 and 107.
- First screen: two clearly separate columns. **BitMob MODELS** has 11 rows (`TR.models`; `/ops` steps with `kind: model`). **BitMob TOOLS** has 12 tools plus 1 pack (`/ops` steps with `kind: tool` or `pack`; counted live). Each model row keeps the ladder the owner valued (Data, Trained, Scored against the teacher, Outside truth, Adopted) as clickable dots. This brings the "data trained score table" back to the front.
- Build loop: seven named steps (Frame, Define, Teach, Train, Prove, Ship, Learn). Each has a plain definition and a clickable count ("Frame 2 of 2" opens the 2 gates, their bars and their evidence lines).
- Drill: L1 model, giving what it reads and decides. L2 its audit row of 14 method steps with source files. L3 its training runs (curve) and status history.
- Before and after: code and model hashes per window. Today that shows 0 changes, which is itself the finding.

**D3. Live.** Answer: "Step in: no. 0 work jobs running; 3 background services healthy (poller, sweep, improvement loop); 0 failures not retried." Inputs: `D.live` (job, state, every_s, updated, why, success), with always-on services kept apart from work jobs, and `/history` plus runs-history.jsonl (1191 rows).
- First screen: bring back **Active** (the `liveOld` table: job, where, why, succeeds if, last beat) and **History** (filters for where and outcome, a 14-day bar strip from `D.byDay`, day groups, Load more), as consolidated in liveOld L322-342. The heartbeat goes to the top right dot.
- Drill: L1 job row, giving why, succeeds if and next. L2 its runs over time (runs-history.jsonl by `job`). L3 the failure's `last` text and its task sheet. "Failures not retried" lists names with links, not just a count.
- Before and after: runs per day, done against failed (byDay).

**D4. Map.** Answer: "Explored <x> of <y> capabilities, conquered <z>. Frontier: <stage>, explored but not conquered." Owner L3892: "a map of what's been explored ... what's been conquered". Inputs: `D.journey` capabilities and `D.tasks[].capability/status`, as `mapView()` already computes (L552-560).
- First screen: the map itself. Stage rows with capability squares (the `mapOld` layout, L529-550), coloured explored, conquered or untouched. The tiles go.
- Drill: L1 capability (`capSheet`, giving definition, goals and acceptance). L2 its tasks with status. L3 task history.
- History: explored and conquered counts over time from each task's first ledger line and pass line (`task.history`).

**D5. Work.** Answer: "Needs you: <n>. In progress: <n> (<k> look stuck). Ready: <n>."
- First screen: the **Kanban board** as before, with the columns Waiting, Ready, In progress and Needs you (`GROUPS` L209, `grp()` L218, `workOld` L603-607). It is restyled, not replaced. Under it, one strip of **Finished and recent activity**: passed, done-not-judged and failed together, newest first, 10 rows, then show all (workOld L608-615). The stuck flags (every step done, idle over 48 h; work L626-627) become badges on cards.
- Drill: L1 card, which opens the existing `taskSheet` (L1262: steps, acceptance, evidence, history). L2 is the evidence. L3 is the ledger lines.
- History: tasks finished per day from `task.history` `done` and `verdict` events.

**D6. Training.** Answer: "Models meeting their bar: <n> of 11 at v1. Best sealed topic score <v> against <bar> (agreement with Sonnet, not outside truth)." Inputs: `TR.audit.v1_count`, `TR.runs[].sealed`, and `TR.baseline_sparse_sealed`.
- First screen: (1) a **quality graph over runs**: x is the run date (`updated`), y is the sealed score per head, a dashed line marks the bar or old baseline, and every dot is a run (TR.runs, kinds_runs, area_runs). (2) The **trust check** grid in the open: 15 models by 14 steps from `TR.audit`, each cell clickable to its `src` and `ts`. (3) A **training pipeline view**: the 8 steps (Pool, Tools first, Teachers, Consensus, Student, Test, Adopt, Miss becomes data; trainingView L777-784), each marked built, run by hand, or designed only.
- Drill: L1 run, giving its curve (`trCurve`). L2 the result file. L3 the record row with timestamps.
- Before and after: per head, the score of the run before against the current run.

**D7. Quality.** Answer: "<p> of <m> measured checks pass. Against outside truth: <a> of <b> read pass. Biggest miss: <plain gate name>." Inputs: `D.gates` (test, threshold, basis, truth_source, last, history) and `D.ratchet.relaxations`.
- First screen: a ranked list, not 13 folds. Outside-truth checks come first, then misses, then never read. Each row gives a plain name, its definition (`basis`), its bar, its result, and a sparkline of `gate.history`. Nothing collapses on its own (R4 fix).
- Drill: L1 gate (`gateSheet`, which already has bar, basis and runs). L2 evidence lines. L3 bar changes, shown before and after.

**D8. Rules.** Answer: "Rules caught <n> bad ledger lines in 14 days. <k> strict. One decision waits on you: make 4 rules strict." The last part is `D.attention` today.
- First screen: each rule as a row with **why it exists** (the reason text in engine.mjs `soft()`, for example "a bug states its severity first", engine.mjs:148), **is it used** (catches over time from the 87 `kind: warning` ledger lines), **what it prevented** (example task), and **the action** (make strict or keep as a warning, with the owner's past decisions D63 and D64).
- Self-improvement: show each promoted rule's warnings before and after it became strict.
- Drill: L1 rule (`ruleSheet` plus why). L2 the tasks it caught. L3 the ledger lines.
- Industry alignment: not in any file today, so it is listed as an owner question (G).

**D9. World news (the showcase).** Answer: "Window 107: 54 items, median 368 ms against a 300 ms budget, slowest tenth 882 ms against 600. 15 of 24 steps ran; 4 are built but not plugged in. Small window (under 100)." Inputs: `/ops` window plus run.json.
- First screen: **one real item traced step by step**, replayed from runs-e2e-107/trace/chain.jsonl. The 24 steps in order, each with its ms (a bar), its state (ran, empty, abstain, not attached, deferred) and what it found (`out`, for example dates found and places linked), then the decider's answers. Example: item seq 0 took 1,670 ms, of which structure_pack took 1,052 ms; the step ms values add up to its `total_ms`. Default to the median item (seq 44, 381 ms), with a picker for fastest, median and slowest. A "play" button reveals the steps in time order.
- Under it: **is it fast enough** (median and slowest tenth against the budget, per window over 12 windows from `/ops` history) and **does it work** (decider answered against abstained; window 107 gaps in plain words).
- Drill: L1 step, giving what it is and whether it is a tool or a model. L2 its ms and outcome across all 54 items. L3 the item's raw trace line.
- Before and after: windows 104, 105 and 107 per step.
- Article text: the headline only, in the local page. The body is never shown (a/ files hold text).

## E. What the owner sees first: build order and mock rules

1. **World news and Work first.** World news is the page the owner called "the showcase", and all its data already exists (chain.jsonl), so it proves the new storytelling. Work proves the other half: bring back what worked (Kanban) under the new shell, with the existing `taskSheet` as the drill. Both are cheap and low risk.
2. Then Engine and Live (the owner said "I wouldn't be able to use engine"). Then Story and Training. Then Quality, Rules and Map.
3. **Static mocks, made from live data by script.** Copy the v4 `build_*.py` pattern (`S(n, source)` prints a number-to-source table). Output to demo/mockups/viewer-redesign/v5/. The World news mock holds one headline, so it goes to /workspace/_remove/v5/ and is never committed. The mocks are shown to the owner in Chrome (the plugin only shows them, L3906); the checks run in headless Chrome.
4. **Pass line, written in the ledger before building. Fail if any part misses:**
 - (a) **Two-second test.** A blind Haiku sees only the first-screen text at 1300 px (above the fold) and answers four questions: what to know, what blocks, the next move, what success looks like. Its answers must match the script's computed answers on 4 of 4 for both pages.
 - (b) **Drill test.** A headless script clicks every number on the first screen. 100% must open a sheet that has a definition, at least one evidence row with a source, and either a history or the words "no history recorded".
 - (c) The first 200 px hold the answer line, not Health or Off the rails text.
 - (d) Work: the column counts equal the `grp()` counts on `/data`.
 - (e) World news: the step ms values add up to within 2% of `total_ms` for the traced item.
 - (f) A fold opened before a forced redraw is still open after it.
 - Blind number check: Haiku plus `tools/mm3local`, splits recorded.
5. **No wiring until the owner looks.** Then wire with `h()` only (innerHTML stays 0), local commits only.

## F. Evidence and history spine: one shared drill sheet

One function `drill(kind, id)` renders four fixed parts in the existing side sheet (`open()` L253, sheet render L1347-1350). (1) **Definition**: plain words and the bar. (2) **Evidence**: rows with source path or ledger line. (3) **History**: a sparkline drawn from real files. (4) **Before and after**: shown only when a change event exists.

| Sheet | Reuse | Has today | Needs |
|---|---|---|---|
| taskSheet L1262 | yes | steps, acceptance, evidence, history | finished-per-day context |
| gateSheet L1291 | yes | bar, basis, truth, runs, bar changes | plain name, sparkline |
| ruleSheet L1302 | yes | what was wrong, fix, tasks | why, catches over time (ledger warning lines), before and after strict |
| stageSheet L1286 | extend | capabilities only | gates, steps, outcome per window (run.json 104, 105, 107) |
| capSheet L1277 | yes | definition, goals, tasks | explored or conquered dates |
| new stepSheet | new | none | `/ops` stages plus run.json `stages` per window, tool or model kind |
| new modelSheet | new | none | `TR.models`, `TR.audit` row, run curves |
| new runSheet | new | none | runs-history.jsonl rows by job |
| new itemSheet | new | none | one chain.jsonl item (needs a read-only route; see G) |

History sources: `gate.history` (14 of 49 gates have more than 1 reading), runs-history.jsonl (1191 rows), `/ops` history (12 windows), run.json for 104, 105 and 107 (`code_hash`, `model_sha`, `stages`, `gaps`), training.json runs and recent_results, ledger task history, and 87 ledger warning lines.

## G. Risks, cost, owner questions

**Risks, and what would prove this plan wrong:**
- The two-second answers could come out wrong.
  - Story and Engine depend on the draft step-to-stage map, where 7 of 24 steps are doubtful (`DOUBTFUL` L684). The answer must carry "draft map" and drill to the evidence.
  - The Story "next" rule could disagree with queue.yaml. If so, both are shown.
- The owner looks at the two mocks and still finds no focus. That is the test that proves the plan wrong. It also proves wrong a mock that passes (a) to (f) but fails the owner's look, which would mean our pass lines still measure the wrong thing (R9).
- Window 107 is small (54 items), so the showcase must say so.
- Article text could leak from a/ files. Only the headline is used, and it stays local.
- Changing redraw behaviour could break the live refresh. Test (f) and before and after renders guard this.

**Cost:**
- Mocks first, two pages at a time, no hosted calls, no GPU, CPU only.
- Per pair: 2 Sonnet builders (S, effort inherited), plus 1 Haiku blind checker (H), plus local MM3 (Clef, mm3local).
- Nine pages is about 5 rounds of that. Wiring later: 1 Sonnet builder per page.
- Opus is not needed again unless the owner rejects the first two mocks.

**Owner questions (yes or no):**
1. Is this correct: World news and Work are mocked first?
2. Is this correct: Health and Off the rails become one dot in the top right that opens only when something is flagged?
3. Is this correct: the World news showcase may show one real headline in the local page, never committed?
4. Is this correct: a read-only route in cp.mjs may serve run.json fields and one chain.jsonl item (step names, ms, outcomes; no body text)?
5. Is this correct: once Kanban, Active and History, and the trust check are back on the front, the "Older <tab> record" folds can move behind one link at the bottom?
6. Is this correct: for "aligned with industry", each rule should cite an outside source where one exists, and be marked "our own" where none does?
