# GO: current handoff (rewritten 2026-12-07 night by [S?]; owner words in the ledger up to L3575)

This file is the only handoff. Older ones are `knowledge_pipeline/GO-history-*.md` (do not read or act on them).

## Goal (CLAUDE.md "Goal" and "No legacy frame")
Bring the mature seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; claims and evidence; local CPU, real time, non-agentic) in as the new decision system, through contract v2.0 and the cut-over. Convert only: no new areas. BitMob model consolidation is round two, after the conversion.

## Where we are (2026-12-07 night)
- Contract v2.0 is RELEASED and cut over (shape A, no enforce, no refile; owner yes L3459; cut-over note L3475). Back-out: git tag `pre-contract-v2-2026-12-06` (9bab9c0), branch `contract-v2-release` (the work tree is on it), ledger backup `data/backups/ledger-20261207T002652Z`; rollback is runbook 6A in `integration-2026-12-03/plan/cut-over-runbook.md` or a v2.1. Code and ledger notes are committed locally (the owner said "check in the code" on 2026-12-07); nothing is pushed.
- Services: poller `kit/live/poll_live.py --every 180` running, queue switch `kit/live/backlog.enabled` in place, bench :18770 pid 2912166 untouched. No live window and no agent is running. Read the live counts from the page or `node cp.mjs check` (3575 lines, 200 tasks, 75 warnings at writing), not from this file.
- Built and scored this session, all with blind Haiku verdicts that read FAIL as worded (reasons in the ledger; the cut-over itself stands): g6 replay patch, T197 flags config, T195 sighting store, T196 known-before reader, T201 and T202 cut-over, T158 live walk-through (window runs-e2e-104, 43 items, scored L3563; latency missed: p50 458 ms vs the 300 ms budget, v4 is about 2.6 times slower than v3).
- Seven run-time stage tasks are filed under the Story tab: T203 Read, T204 Understand, T205 Extract, T206 Connect, T212 Knowledge (T207 dropped), T208 World state, T209 Decision, plus T210 (Q35), T211 (Q38), T213 (independence), T214 (Decision against outside truth), T215 (chain trace). Opus, Haiku and MM3-0014 judged them a correct start but short-sighted (L3554); draft v2.1 contract proposals are in L3562, NOT applied.
- First readings for run-time gates (L3566 to L3570): Q30 thin pass, Q36 thin pass, Q39 FAIL, Q40 FAIL (0.205 vs chance 0.206); Q05 fails (bar zero). 19 gates have no measuring script.
- Pipeline tab mock-up and `opkp.py` (report, dry run, run --go), committed in `knowledge_pipeline/integration-2026-12-05/pipeline-mock/` (README there). The sidebar name is settled: Pipeline (owner L3575); building it into the viewer still needs the owner yes. Median p50 by version: v1 127, v2 125, v3 126, v4 333 ms. Working copy /workspace/_remove/pipeline-one-page, viewing copy demo/mockups/pipeline-mock (untracked), http://localhost:8100/mockups/pipeline-mock/index.html. `opkp.py run --go` has NOT been run.
- Open items recorded at release: `window_hours` 48 and `ready_after` 3 provisional; capability `confirmed` empty; relevance ranking, meaning and projection, reader state stay `later`.
- COST: about 2M helper tokens used on 2026-12-07 against the 600k daily budget (my estimate). No new agent wave without the owner confirming scope and cost.

## Waiting on the owner (six decisions; the page shows them as one NEEDS YOU task, T216)
1. T158 step 3: the owner reaction to the window page (http://localhost:8100/mockups/structure-live/index.html?base=trace-e2e104/), recorded as notes, not labels.
2. Build the Pipeline tab into the viewer (viewer.html and a data route in cp.mjs, both ledger kit files). The name is settled; the build needs the owner yes. About one Sonnet builder, git checkout undoes it.
3. One real `opkp.py run --minutes 45 --go` window, and whether to schedule it (standing job, owner only).
4. Unpark T153 to T155 as the next phase? T152, T176, T179, T181 stay parked under D70 and D72.
5. Cost: confirm a next wave (building the measuring scripts for the stage gates, about six Sonnet builders, roughly 600k tokens) or hold.
6. Batched, not blocking: amendments A1 to A6 and drafts A7 to A13 (L3513) and the v2.1 proposals (L3562): v1.1 or v2.0? Should a PROVISIONAL gate miss block a task?

## How to continue (owner words 2026-12-07: check in the code, /clear and /go, keep moving cleanly using MM3 and Haiku to guide)
- Every step: prediction and pass line in the ledger first; builders Sonnet (code only, no `/workspace/data`); a blind Haiku verdict from a different agent; MM3 `class` on the code files; measurements written with `node cp.mjs measure`; misses recorded as misses.
- MM3 tips learned: record in the ledger note which MM3 ran (the MCP tool is hosted Jev, tools/mm3local is local Clef); use the MCP tool with the `project` argument set to the folder that holds the code (a folder with its own .mm3, for example projects/world-state or /workspace/_remove/pipeline-one-page); `where` as a block list of file names; one line per question at most 160 characters; `loop` reads no files, use `class`; the severity scale drifts to `high` at 0.3 to 0.45 without naming a defect, so judge by the concern questions and read the code to resolve a flagged one.
- Ledger tips: `add` limits are titles 60 characters, each acceptance line 200, each step 60; test new tasks on a copy of `.ledger` first (`--project <copy>`); `drop <id> "text" --who`; a verdict is allowed only from completed; `done` needs every step closed and a full 40-character commit sha.
- Runs: register a heartbeat (kit/live/heartbeat.py `beat`, then `finish` right after the process ends) before any run over 5 minutes; a window needs a symlink trace-<name> to be viewable on the page. Helper tokens: about 2M used on 2026-12-07 against 600k a day, so state the estimate and get the owner yes before another wave.

## Next (startable without the owner)
- Nothing that avoids new cost. The ready tasks T203 to T206, T208 to T215 need measuring scripts built (about 19 gates have none); queue.yaml is the older queue and does not list them. After the owner answers the waiting items above: (1) Pipeline tab, (2) one `opkp.py --go` window, (3) the script-building wave in lanes by stage, each checked by Haiku and MM3.

## Loop rules (learned this session; the owner corrected each)
- Screen first: each tick read `http://localhost:18766/data` (counts live, needsYou) and report from it, never from memory. If your words and the page disagree, fix the ledger first.
- COST RULE FIRST (overrides the next line): while the day's helper tokens are over the 600k budget, do not launch an agent wave; state the estimate and wait for the owner's yes. Owner-only actions in CLAUDE.md need the yes too, and so does scheduling any recurring live job (the loop wake prompt only schedules session wakeups).
- Work every startable step in parallel lanes where files do not collide; end a turn only when nothing is startable or all lanes wait on running helpers; then wake in 5 to 10 minutes. With only owner steps left, wake hourly.
- Owner asks live in the ledger as blocked tasks whose text starts NEEDS YOU. Only the main session writes ledgers. A verdict comes from a different agent that really judged it; never record one under another identity without that agent's report (the auto-mode classifier stopped this once, L3445).
- Plan faults are reported directly as BREAKING CHANGE, not as drift. Predictions and pass lines go in the ledger before a run; bars are not moved after.
- Article text never goes to a hosted model: helpers read code and docs, not `/workspace/data`; run replays yourself and read hashes and counts.
- Label every model action `[S2]` style; builders Sonnet, checks blind Haiku plus MM3; Fable only when the owner names it. Helper budget is 600k tokens a day; 2026-12-06 used about 1.9M (an estimate) on owner direction; state the estimate before launching.
- Commit locally only when the owner has asked (2026-12-07: "check in the code"; earlier L3391 asked for frequent check-ins); keep article text, trace folders and `s04-proxy` rows out of commits; never push.

## Queue and checks
`python3 knowledge_pipeline/integration-2026-12-05/next_item.py --all` (reads queue.yaml, the older 12-05 queue: it reports nothing startable because it does not list T203 to T215; the ledger shows them as ready, so the ledger wins and queue.yaml is corrected in the next wave); `python3 knowledge_pipeline/kit/live/health.py`; ledger `cd knowledge_pipeline/.ledger && node cp.mjs check` (3575 lines, 200 tasks, 75 warnings at writing). Draft: `python3 integration-2026-12-05/contract-v2/build_draft.py`, then `check_draft.py <empty scratch folder>` and `lint_draft.py`.
Loop wake prompt: `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`.

## Do not pull in
World Engine / Clef work (`probes/world-engine`, `ledger/`, the 12-step Fable method, queue items S*, B*, ZMS, WHO, RCP, `fable-team/`), the 11-13 `next_steps.json`, playbook 16 main loop and round cards, older GO files, session_start's older tasks and page lines. The page row "improvement-loop running" is the older loop written by the poller (kit code, owner); ignore it.
