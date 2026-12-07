# GO: current handoff (rewritten 2026-12-07 after the v2.0 cut-over by [S?]; owner words in the ledger up to L3459)

This file is the only handoff. Older ones are `knowledge_pipeline/GO-history-*.md` (do not read or act on them).

## Goal (CLAUDE.md "Goal" and "No legacy frame")
Bring the mature seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; claims and evidence; local CPU, real time, non-agentic) in as the new decision system, through contract v2.0 and the cut-over. Convert only: no new areas. BitMob model consolidation is round two, after the conversion.

## Where we are
- Contract v2.0 is RELEASED (2026-12-07 UTC, by corey, shape A: no enforce, no refile). Owner yes in the ledger at L3459. Cut-over note L3475, blind Haiku verify L3480, T202 V-rows L3482. 15 void markers L3460 to L3474. Ledger 3485 lines, 187 tasks, 75 warnings (same as before the cut).
- Back-out: git tag `pre-contract-v2-2026-12-06` (9bab9c0), branch `contract-v2-release` (commits 59e95a8, ba314b1; the work tree is on this branch), backup `data/backups/ledger-20261207T002652Z`. Rollback is runbook 6A (`integration-2026-12-03/plan/cut-over-runbook.md`) or a v2.1. Nothing pushed.
- Poller restarted (`kit/live/poll_live.py --every 180`), queue switch `kit/live/backlog.enabled` restored, bench :18770 pid 2912166 untouched.
- Open items recorded at release: `window_hours` 48 and `ready_after` 3 are provisional; capability `confirmed` is empty; relevance ranking, meaning and projection, reader state stay `later`; north-star is the agent reading of D69 and D70 (DRAFT line removed in the v2.0 copy).
- T201 and T202 are completed with blind Haiku verdicts FAIL as worded (L3489, L3490; note L3486): criteria wrote the refile path, 10 rows and an uncheckable sha list. The cut-over itself stands: 262 files to 296, only ledger.jsonl changed among old files, V6 matches. Same class as T184, T187, T191, T194.
- Ledger closes recorded as not met as worded: T184, T187, T191, T194; older rounds T183, T193, T198, T200 stay failed as reference.

## State 2026-12-07 night (after the O1 round, T158 and the stage tasks)
- Contract v2.0 released and cut over; g6 patch, T195 to T197, T158 run (window runs-e2e-104, 43 items, scored L3563) done; blind verdicts all FAIL as worded (reasons in the ledger). Ledger 3572 lines, 200 tasks, 75 warnings. Code and ledger committed locally on branch `contract-v2-release`; nothing pushed.
- Seven run-time stage tasks filed: T203 Read, T204 Understand, T205 Extract, T206 Connect, T208 World state, T209 Decision, T212 Knowledge (T207 dropped, replaced), plus T210 (Q35), T211 (Q38), T213 (independence), T214 (Decision vs outside truth), T215 (chain trace). Opus, Haiku and MM3-0014 reviewed them (L3554): a correct start, short-sighted; draft v2.1 contract proposals are in the ledger (L3562), NOT applied.
- First readings for run-time gates: Q30 thin pass, Q36 thin pass, Q39 FAIL, Q40 FAIL (0.205 vs chance 0.206); Q05 fails (bar zero). 19 gates have no measuring script.
- Mock-up of the one-page run-time pipeline, quality history by version (v1 to v4: median p50 127, 125, 126, 333 ms) and `opkp.py` (report, dry-run, run --go), committed in `knowledge_pipeline/integration-2026-12-05/pipeline-mock/` (README there). Working copy /workspace/_remove/pipeline-one-page, viewing copy demo/mockups/pipeline-mock (untracked), URL http://localhost:8100/mockups/pipeline-mock/index.html. `opkp.py run --go` has NOT been run. The new sidebar tab is named Pipeline (owner, L3575); Training stays the build-time side.
- Helper tokens used today about 2M against the 600k daily budget (my estimate): no new wave without the owner confirming cost.

## Waiting on the owner (owner page needs you = 0)
1. T158 step 3: the owner reaction to the window page (http://localhost:8100/mockups/structure-live/index.html?base=trace-e2e104/), recorded as notes, not labels.
2. Build the Pipeline tab into the viewer (viewer.html and a data route in cp.mjs, both ledger kit files: owner yes), about one Sonnet builder, git checkout undoes it.
3. One real `opkp.py run --minutes 45 --go` window, and whether to schedule it (standing job, owner only).
4. Unpark T153 to T155 as the next phase? T152, T176, T179, T181 stay parked under D70 and D72.
5. Cost: confirm a next wave (building the measuring scripts for the stage gates, about six Sonnet builders, roughly 600k tokens) or hold.
6. Batched, not blocking: amendments A1 to A6 and drafts A7 to A13 (L3513) and the v2.1 proposals (L3562): v1.1 or v2.0? Should a PROVISIONAL gate miss block a task?

## How to continue (owner words 2026-12-07: check in the code, /clear and /go, keep moving cleanly using MM3 and Haiku to guide)
- Every step: prediction and pass line in the ledger first; builders Sonnet (code only, no `/workspace/data`); a blind Haiku verdict from a different agent; MM3 `class` on the code files; measurements written with `node cp.mjs measure`; misses recorded as misses.
- MM3 tips learned: use the MCP tool with the `project` argument set to the folder that holds the code (a folder with its own .mm3, for example projects/world-state or /workspace/_remove/pipeline-one-page); `where` as a block list of file names; one line per question at most 160 characters; `loop` reads no files, use `class`; the severity scale drifts to `high` at 0.3 to 0.45 without naming a defect, so judge by the concern questions and read the code to resolve a flagged one.
- Ledger tips: `add` limits are titles 60 characters, each acceptance line 200, each step 60; test new tasks on a copy of `.ledger` first (`--project <copy>`); `drop <id> "text" --who`; a verdict is allowed only from completed; `done` needs every step closed and a full 40-character commit sha.
- Runs: register a heartbeat (kit/live/heartbeat.py `beat`, then `finish` right after the process ends) before any run over 5 minutes; a window needs a symlink trace-<name> to be viewable on the page. Helper tokens: about 2M used on 2026-12-07 against 600k a day, so state the estimate and get the owner yes before another wave.

## Next (startable without the owner)
- Nothing that avoids new cost. The ready tasks T203 to T206, T208 to T215 need measuring scripts built (about 19 gates have none); queue.yaml is the older queue and does not list them. After the owner answers the waiting items above: (1) Pipeline tab, (2) one `opkp.py --go` window, (3) the script-building wave in lanes by stage, each checked by Haiku and MM3.

## Loop rules (learned this session; the owner corrected each)
- Screen first: each tick read `http://localhost:18766/data` (counts live, needsYou) and report from it, never from memory. If your words and the page disagree, fix the ledger first.
- Work every startable step in parallel lanes where files do not collide; end a turn only when nothing is startable or all lanes wait on running helpers; then wake in 5 to 10 minutes. With only owner steps left, wake hourly.
- Owner asks live in the ledger as blocked tasks whose text starts NEEDS YOU. Only the main session writes ledgers. A verdict comes from a different agent that really judged it; never record one under another identity without that agent's report (the auto-mode classifier stopped this once, L3445).
- Plan faults are reported directly as BREAKING CHANGE, not as drift. Predictions and pass lines go in the ledger before a run; bars are not moved after.
- Article text never goes to a hosted model: helpers read code and docs, not `/workspace/data`; run replays yourself and read hashes and counts.
- Label every model action `[S2]` style; builders Sonnet, checks blind Haiku plus MM3; Fable only when the owner names it. Helper budget is 600k tokens a day; 2026-12-06 used about 1.9M (an estimate) on owner direction; state the estimate before launching.
- Commit locally in small commits when work lands (the owner asked for frequent check-ins); never push.

## Queue and checks
`python3 knowledge_pipeline/integration-2026-12-05/next_item.py --all` (nothing startable now); `python3 knowledge_pipeline/kit/live/health.py`; ledger `cd knowledge_pipeline/.ledger && node cp.mjs check` (3456 lines, 75 warnings at writing). Draft: `python3 integration-2026-12-05/contract-v2/build_draft.py`, then `check_draft.py <empty scratch folder>` and `lint_draft.py`.
Loop wake prompt: `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`.

## Do not pull in
World Engine / Clef work (`probes/world-engine`, `ledger/`, the 12-step Fable method, queue items S*, B*, ZMS, WHO, RCP, `fable-team/`), the 11-13 `next_steps.json`, playbook 16 main loop and round cards, older GO files, session_start's older tasks and page lines. The page row "improvement-loop running" is the older loop written by the poller (kit code, owner); ignore it.
