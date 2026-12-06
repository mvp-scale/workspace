# GO: current handoff (rewritten 2026-12-06 evening by [S2]; owner words in the ledger up to L3452)

This file is the only handoff. Older ones are `knowledge_pipeline/GO-history-*.md` (do not read or act on them).

## Goal (CLAUDE.md "Goal" and "No legacy frame")
Bring the mature seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; claims and evidence; local CPU, real time, non-agentic) in as the new decision system, through contract v2.0 and the cut-over. Convert only: no new areas. BitMob model consolidation is round two, after the conversion.

## Where we are
- The Fable integration plan is `knowledge_pipeline/integration-2026-12-05/contract-v2/integration-plan-2026-12-06.md` (section D is the order). Steps G1 to G5 are DONE and each was checked by a blind Haiku and MM3: class table of the 395 unnamed stage-code files, all 596 stage-code files named in the draft, 17 of 17 page labels, a draft lint with 3 negative controls and truth sources on 49 gates, a cut-over addendum and a no-enforce rehearsal on a copy (15 passed, 0 failed). Details: `contract-v2/gaps.md`, `cut-over-addendum-2026-12-06.md`, ledger L3398 to L3452.
- The contract v2.0 draft (`contract-v2/draft/`) is built and passes `check_draft.py` and `lint_draft.py`. NOT released.
- Ledger closes recorded as not met as worded: T184, T187, T191, T194 (their criteria wrote the withdrawn shape B and enforce path); older rounds T183, T193, T198, T200 stay failed as reference.
- Code is checked in locally (last commits on branch `pipeline-integration`); nothing pushed.

## Waiting on the owner (the owner page :18766 shows needs you = 1)
1. T201: release contract v2.0 and cut over, then T202 verify. One page for the owner: `contract-v2/release-brief.md` (what releases, four choices, risks, undo). Runbook steps with corrections: `contract-v2/cut-over-addendum-2026-12-06.md`. Releasing is owner-only (CLAUDE.md).
2. Optional and OUTSIDE the original plan (breaking-change B5): the replay patch `contract-v2/g6-replay-fixes.patch` (tested on a copy on the F1 window; NOT applied; apply only on the owner's word). Only rounds T195 to T197 need it. T195 to T197 show as waiting, not needs you.
3. Older asks parked under D70/D72, not part of this migration and not to be re-asked: T152 to T155, T176, T179, T181 (T182 is folded into T201).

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
