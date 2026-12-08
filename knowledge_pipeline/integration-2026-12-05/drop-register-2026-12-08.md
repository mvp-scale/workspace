# Drop register (2026-12-08), task T229

Owner ask (L3857): trace every dropped, hidden, blocked or not-done item to evidence; lose nothing; a better replacement is a conversion or merge. Three blind Haiku tracers read the ledger (3,860 lines), the viewer before and after my edits (git ca67885 against HEAD), the contract and the mock-ups. Verdict words: CONVERTED (a better thing replaced it), FOLDED (kept, one click away), DROPPED BY DECISION (owner words or a decision line), NOT DONE YET (planned, nothing built), LOST (no decision and nothing replaces it), HELD (owner hold). Counts only. Corrections by me are marked CORRECTED.

## 1. Tasks (34 traced: 23 dropped, 8 blocked, 3 waiting)
- CONVERTED 10: T22 to T26 and T34 (same-title refiles into T27 to T31 and T35, L713 to L717, L797; an id change, not an upgrade); T90 (whole-pool pairs T95 and T97, L2196); T131 (the one-pass multi-head read D36, L2034); T182 (folded into T201 cut-over, L3536); T207 (refiled as T212, L3561).
- DROPPED BY DECISION 18: T2, T3, T4, T8, T9, T11, T12, T13 (L2188 to L2195, owner cleanup D44 L2327 "close out the tasks that are either answered or outdated"; these were the human-gold and old-frame phases); T180, T188, T199 (D65 L3292 "Close out T180, T188 and T199"); T189, T190 (closed as not needed, L3537, L3538, shape A released L3475). Parked, not closed, under the no-legacy decisions (L3344, L3345, L3360, tagged D70 to D72): T42, T148, T152, T176, T179.
- HELD BY OWNER 3, CORRECTED (tracer said UNKNOWN): T153, T154, T155 are held until one full migration works (owner answers, ledger L3699 item 3).
- OPEN OWNER ASKS 2, CORRECTED (tracer said LOST): T224 (approve one full-chain window run, L3812) and T225 (let the decider record source pointers, L3814) are pending, not lost.
- LOST 1: T181 outside judges for every head (L3311: waiting on truth for heads with no public judge; no decision, no replacement). Needs an owner call.
- Caveats from the tracer: the T2 to T13 drop text says the owner asked for the cleanup but no verbatim owner line exists, D44 L2327 is the nearest; T189 and T190 rest on L3475 as the owner yes.

## 2. Viewer elements (87 before-edit elements, nine tabs, by code path)
VISIBLE 55, FOLDED 18, REMOVED 11, HIDDEN 3. Nothing changed on Live, Map, Work, World news (visible), Engine (visible plus one note). Story lost most:
- CONVERTED 8: Where we are stage tiles (to the seven stage rows); Running now (to the Live tab); Next up (id and title, why is one click in the task sheet); Needs you (Work column and Story card, the four B-task rules filtered); bars lowered pill (Quality tile); wave chips (Work filter); Quality passing KPI (to passing of measured).
- FOLDED 18: Story truth strip and October roadmap; all ten Training blocks (one closed line: nothing lost but nothing visible); six Engine folds were already closed.
- LOST 6: (1) the Now stage marker; (2) per-stage need you counts; (3) the stage questions for the seven build stages (Map shows the goal text instead); (4) the Pulse ring tasks passed of total; (5) the 14-day ledger events sparkline; (6) the rolled yield number.
- My dispositions on the six, with evidence: Now marker DROPPED BY DECISION-LAYER Q3 (L3725) and findings S2 and S8 (always on Read, meant nothing); rolled yield DROPPED, findings A1 and Q-section (the number was 0 or NaN, L3725 top problem 1); sparkline DROPPED, findings S9 (counted task history, not ledger events); per-stage need you counts and build-stage questions: low value, kept in the old code (storyOld) and the task sheet, to restore on request; Pulse passed of total: RECOVERED, now on the Work subtitle (T229).
- Mock-ups not yet applied to the real viewer: Engine, Live, World news v3 (planned only). No Story mock exists; Story is already rebuilt.

## 3. Quality gates with no reading (12)
NOT DONE YET 10 (Q03 guideline examples, Q04 rater agreement, Q12 teacher against gold, Q13 judge independence, Q16 two-voter agreement, Q20 split by source and date, Q21 loss curve, Q22 int8 against fp32, Q27 replay equality, Q29 clean-environment release); UNKNOWN 2 (Q23 tokenizer parity, Q24 seeds). Cause (L267, L270): each gate is prose with no command; gates_auto.py covers only Q07, Q08, Q09, Q14, Q15, Q17, Q18. Note: L297 records an int8 top-2 drop of 0.019, above the 0.01 bar, so Q22 would fail if recorded.

## 4. Older Engine fields
CONVERTED 8: direction (to the decider field change, not admitted live), size (split Extract and Decision, not admitted), condition present, area (split Extract and Connect), understanding (to the Knowledge stage), Pulse and Macro (split), ready verdict (to ANSWER, PROVISIONAL, ABSTAIN with a reason; the plain-words 80 percent agreement bar is gone), fitness tests (Q25, Q26). NOT DONE YET 1: consensus (moved to build time, Q04 and Q16 unmeasured). DROPPED BY DECISION 1: the 328 questions (L3344, L3345, L3349). LOST 1: traits, the 51 questions: no owner line drops it by name; the decider traits field is not admitted on every item; needs an owner call.

## 5. Planned but not applied (13)
NOT DONE YET 11: contract amendments A7, A8, A9, A10, A11, A13 (drafted L3513, nothing applied; A7, A9, A11, A13 aligned, A8 unsure, A10 needs a merge call, L3704); v2.1 proposals P1 to P7 (L3562); the stage-less task refile (81 then 75 tasks, the figure 84 is not in the ledger); T215 decider pointers (0 of 98, L3659); the full-chain window run (L3812); the 10,000-article retrain trigger (stated in playbook/15-bitmob-stack.md lines 24, 123, 133, not in playbook 00; only lap_retrain.py, nothing schedules it). CONVERTED 2: A1 to A6 (already in v2.0 as task practice rules, L3704), A12 (no change needed).

## 6. Blind check and MM3
(Added after the checks.)
