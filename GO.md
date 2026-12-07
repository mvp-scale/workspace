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

## Round done 2026-12-07 (owner O1 yes L3491): g6 patch, T197, T195, T196
- g6 patch applied (replay 8 of 8 equal on window 102). T197 flags config, T195 sighting store, T196 known-before reader built by Sonnet builders, run and scored by the main session on windows 101 and 102 (counts and hashes only). Blind Haiku verdicts all FAIL as worded: T197 (check-flow step A fails identically before and after, a pre-existing failure from the 7-day text purge), T195 (language is the literal unknown on every row: no language source in the code), T196 (windows 101 and 102 share no stories, so the story criterion has denominator 0). Cut-over verdicts T201, T202 also FAIL as worded. Same class as T184, T187, T191, T194. MM3-0011, 0012, 0013 recorded (0012 found two real defects, fixed).
- Code on branch `contract-v2-release`, local only. Gates 21 of 21 identical before and after; 13 of 21 fail in both states.

## Waiting on the owner (owner page needs you = 0)
1. T158 live walk-through (0 of 3 steps; needs the owner at the page for step 3). The runner `chain_windows.py` refuses because the check-flow gate step A fails (a fixture or code fix, owner-only). Option: a bare one-hour `live_trace.py` run with the code frozen and a prediction in the ledger first. Owner to say yes or choose the fix.
2. Batched, not blocking: do amendments A1 to A6 and the drafted A7 to A13 (ledger L3513) go into a v1.1 or v2.0? Older asks parked under D70/D72: T152 to T155, T176, T179, T181.

## Next (startable without the owner)
- Nothing. Round two candidates, not started: a language source for the sighting store; windows that share stories for T196; the check-flow fixtures; BitMob consolidation.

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
