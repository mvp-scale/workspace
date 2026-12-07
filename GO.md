# GO: current handoff (rewritten 2026-12-07 after the v2.0 cut-over by [S?]; owner words in the ledger up to L3459)

This file is the only handoff. Older ones are `knowledge_pipeline/GO-history-*.md` (do not read or act on them).

## Goal (CLAUDE.md "Goal" and "No legacy frame")
Bring the mature seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; claims and evidence; local CPU, real time, non-agentic) in as the new decision system, through contract v2.0 and the cut-over. Convert only: no new areas. BitMob model consolidation is round two, after the conversion.

## Where we are
- Contract v2.0 is RELEASED (2026-12-07 UTC, by corey, shape A: no enforce, no refile). Owner yes in the ledger at L3459. Cut-over note L3475, blind Haiku verify L3480, T202 V-rows L3482. 15 void markers L3460 to L3474. Ledger 3485 lines, 187 tasks, 75 warnings (same as before the cut).
- Back-out: git tag `pre-contract-v2-2026-12-06` (9bab9c0), branch `contract-v2-release` (commits 59e95a8, ba314b1; the work tree is on this branch), backup `data/backups/ledger-20261207T002652Z`. Rollback is runbook 6A (`integration-2026-12-03/plan/cut-over-runbook.md`) or a v2.1. Nothing pushed.
- Poller restarted (`kit/live/poll_live.py --every 180`), queue switch `kit/live/backlog.enabled` restored, bench :18770 pid 2912166 untouched.
- Open items recorded at release: `window_hours` 48 and `ready_after` 3 are provisional; capability `confirmed` is empty; relevance ranking, meaning and projection, reader state stay `later`; north-star is the agent reading of D69 and D70 (DRAFT line removed in the v2.0 copy).
- T201 and T202 have all steps closed; their verdicts must come from a different agent against every acceptance line (not yet recorded). T202 V6 (live jobs vs `ls runs-live`) was counted, not compared.
- Ledger closes recorded as not met as worded: T184, T187, T191, T194; older rounds T183, T193, T198, T200 stay failed as reference.

## Waiting on the owner (owner page :18766 needs you = 0)
1. Optional, outside the original plan (breaking-change B5): `contract-v2/g6-replay-fixes.patch` (tested on a copy, NOT applied; owner's separate yes). Only rounds T195 to T197 need it.
2. Older asks parked under D70/D72, not part of this migration: T152 to T155, T176, T179, T181.

## Next (startable without the owner)
- Independent verdicts on T201 and T202 (blind Haiku against the acceptance lines, transcribed by the main session).
- Compare T202 V6 job lists; then update amendments for the unrecorded process decisions listed by session_start (D55, D58, D59, D60, D61, D63, D64, D72) or say why not.
- Then pick the next conversion step from the plan section D; no new areas.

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
