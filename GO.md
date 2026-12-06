# GO: current handoff (written 2026-12-05 evening by [S2], owner D69 to D72)

This file is the only handoff. Older handoffs are in `knowledge_pipeline/GO-history-*.md`: do not read or act on them unless the owner asks.

## Goal
CLAUDE.md "Goal" and "No legacy frame". Owner words: research ledger D69, D70, D71, D72 (open the lines: `grep '"decision":"D72"' knowledge_pipeline/.ledger/ledger.jsonl`).
Bring the seven-stage knowledge pipeline (Read to Decision, claims and evidence) in as the new local CPU decision system, with all of its tools and techniques. Next milestone the owner named (D72): contract v2, the new method going forward.

## Next, in this order
1. C2A done 2026-12-05 (L3376, L3377): `knowledge_pipeline/integration-2026-12-05/contract-v2/inventory.md`. Read its first two sections; a blind check found 10 of 20 sampled rows only partly supported (labels and some citations), 0 wrong. Open sources before quoting a figure. Three Sonnet helpers used 825k tokens against a 450k plan (L3377), plus a Haiku check.
2. C2B done (L3378 and its score line): draft in `knowledge_pipeline/integration-2026-12-05/contract-v2/draft/` (README.md first). Rebuild `build_draft.py`, check `check_draft.py <empty scratch folder>`. Not released: owner ask below.
3. F6 done: 5 of 10 cases pass (`foundation/f6.md`; failed: T03, T04, T05, T09, T10).
4. F7 ran (queue: failed-stands): three windows; ids kept 92.0% and 90.9%; failed its written line by one skipped row (`foundation/f7.md`). Slow and consolidation time grow with the store. The foundation sequence F1 to F7 has been run; training events are in the f-files and need live pipeline code (owner).

5. Plan alignment 2026-12-06 (owner: finish the Fable plan, order is mine, report plan faults as BREAKING CHANGE; L3385, L3387; Opus review [O3], Haiku audit, MM3-0914). Order, no new work: (a) queue housekeeping, T188 fixed to done per L3294; T184, T189, T190, T194 to close by consensus (ledger close needs a holder; not done yet); (b) T187 rehearsal on a copy; (c) T191 rehearsal on the C2B draft: DONE, 16 passed 0 failed (L3388, L3389); (d) one owner step at the end: T182 north star, T195 to T197 live code (order T197, T195, T196), "fix those three" first, T201 release, then T202. Breaking changes to the plan, stated plainly: B1 the 12-03 contract draft (engine keys, K01 K04) must not be released and the cut-over checks still point at it; B2 decision 3, I1b, I4, I5, I10a judge by Clef agreement or engine tolerance (forbidden bar; rounds already ran, results stand as reference); B3 runbook shape A writes enforce rules against recorded D63 and D64; B4 the C2B draft adds run-time stages to the journey, which the plan withdrew because `stage` would mean two things; B5 I7 and I8 measure on windows 101 and 102 whose replay does not reproduce; B6 "nothing downstream before I-pre" is out of date because the north star is now asked at release. Detail: Opus report in this session's transcript, summarised in ledger L3390.
6. Gap check 2026-12-06 (owner L3391: bring everything over, no gaps; L3393, L3394): `knowledge_pipeline/integration-2026-12-05/contract-v2/gaps.md`. 25 stage-code files and the page views Graph, Relations, Table, Entities, Claims, Who said what, Change signals, Events, Expect are in neither the contract v2 draft nor the inventory; 395 of 596 stage-code files are named nowhere (many are experiments; run-path status undecided). Next: classify run path vs experiment for the 395 (helpers plus MM3), then add the run-path gaps to the draft (draft change only, owner releases). Code is checked in locally in small commits (owner L3391); no push.
7. THE PLAN NOW: `knowledge_pipeline/integration-2026-12-05/contract-v2/integration-plan-2026-12-06.md` ([F2] planner on owner words L3395; checked by blind Haiku and MM3-0915; scored L3397; committed 7ec2e03). It keeps the original migration (T182 to T202), applies breaking changes B1 to B6, adds G1 to G5 (no owner needed: classify the 395 files, add the 26 gaps and page-view rows to the draft, a draft lint that can fail, runbook addendum with a no-enforce rehearsal) and G6 (three replay fixes, live code, owner). Loop order: section D of that file. Helper budget for 2026-12-06 is spent (about 780k against 600k, Fable run was the owner's ask): do G1 and G3 with deterministic scripts and the main session until 2026-12-07; no new helper launches today without a reason stated to the owner.
8. Screen versus words (owner 2026-12-06, L3402): the owner's page (:18766) is the truth the owner sees; what I say must match it. Owner asks live in the ledger as blocked tasks whose text starts NEEDS YOU (now T201 release, T195 live code); T42 and T148 are parked as older-consumer reference. Known mismatch I cannot fix: the page row improvement-loop shows the older playbook-16 loop as running (task T195, written by the poller from runs-live/improvement-loop.json); health.json says no job running. Fixing it is kit code (owner). Each report to the owner starts from the page's counts (live, needs you), then adds anything the page cannot show.
9. Queue state 2026-12-05 20:30: nothing startable. Open owner questions listed once to the owner then; loop kept armed.

## Done today (details and scores in `knowledge_pipeline/integration-2026-12-05/foundation/`)
- Map of what exists per stage and the build order: `foundation-map.md`. Claims with their files: `evidence-summary.md`.
- F1 ran (303 stories, no network; gate part A not evaluable). F2 failed narrowly (folder path and build time written into sealed files). F3 done at sentence level (7,507 of 7,507; 288 stray term spans). F4 failed (change, size, traits never admitted; abstentions without reasons). F5 done (52 of 52 public-truth figures reproduce; `python3 knowledge_pipeline/integration-2026-12-05/foundation/f5/f5_run.py`). Developments lose to headline-only; world state at chance; identity conflict rate 0.904 on the old merge list.
- Window with its text: `/workspace/data/foundation/step1/` (git-ignored).
- Runs and fixtures keep their own article text (L3353). The gate refuses only because replay reads the live queue, which deletes text after 7 days.

## Waiting on the owner (do not block other work on these)
- Release of contract v2.0 (asked 2026-12-05 evening): north-star wording, stage names and order, who confirms capabilities, which stay `later`. Unnumbered bars stay provisional (draft README table).
- "fix those three": replay reads saved text; no build time or folder path in sealed files; stop loudly when a model cannot load. All are live pipeline code.
- Commit: today's later work is not committed (last commits 9e9ebae, 4c9a856; nothing pushed).
- Five older owner asks (T152, T176, T179, T182, T195) are parked as WAITING under D70/D72, unanswered. T182 (north-star sentence, layer names) comes back with the contract v2 draft.

## Loop tick (each wake)
Read this file, check running jobs and new owner words, work every startable item, in parallel lanes where files do not collide, and end a turn only when nothing is startable or all lanes wait on running helpers (then wake in 5 to 10 minutes) (`python3 knowledge_pipeline/integration-2026-12-05/next_item.py --all`): predict, run, check, score, record. Wake prompt: `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`. A side question never becomes the loop's waiting state. The 2026-12-05 evening loop was stopped on purpose for the new session.

## Cadence
- Label every model action ([S2] style, ~/.claude/CLAUDE.md). Builders Sonnet, checks blind Haiku plus MM3 (MCP tool = hosted Jev, `tools/mm3local` = local Clef; never article text to hosted; D73). Fable only when the owner names it.
- At most 3 builders, one CPU-heavy. Helper budget 600k tokens a day from 2026-12-06; state the estimate before launching (builders have run well over estimates).
- Only the main session writes ledgers. CPU only (`CUDA_VISIBLE_DEVICES=`). No unattended job over 1 hour.
- Replies to the owner: short, plain, result first, with the context behind any ask.

## Do not pull in
World Engine / Clef work (`probes/world-engine`, `ledger/`, the 12-step Fable method, queue items S*, B*, ZMS, WHO, RCP, S05*, S08*, S10f, `fable-team/`), the 11-13 `next_steps.json`, playbook 16 main loop and round cards as the way work is picked, older GO files, session_start's older tasks and page lines.
