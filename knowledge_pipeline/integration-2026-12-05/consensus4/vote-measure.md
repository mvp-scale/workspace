# Vote 2 of 3 (lens: measurement and evidence), 2026-12-08. Session [S3] read-only, no hosted call, no run.

CHOICE: C, narrowed to a measurement-first order (names a first action). Rejects A and B.

## Evidence (counted by me)
- Viewer /data: 49 gates, 12 never read (Q03 Q04 Q12 Q13 Q16 Q20 Q21 Q22 Q23 Q24 Q27 Q29), 16 with last.pass=false (Q05 Q07 Q08 Q09 Q32 Q33 Q34 Q35 Q37 Q38 Q39 Q40 Q41 Q42 Q43 Q48). Counts: 12 tasks passed, 165 awaiting review of 224.
- Truth sources of the 49 gates: validator 35, none-PROVISIONAL 4, replay-equality 3, frozen-gold 3, agreement 2, outside-gold 2 (Q35 Few-NERD, Q39 ECB+). Both outside-truth gates MISS (Q35 F1 0.5957 vs 0.6126, L3664; Q39 -0.1419 vs +0.05, L3639).
- T152 to T155 chain (ledger L2540-L2543 'needs'): T155<-T154<-T153<-T152. Viewer status: T152 blocked, T153/T154/T155 waiting. T152 is not passed.
- T152 block: L3306 (D60/D61, 3 of 3 wait: no truth supports the 0.90 bar), L3308 (head agrees 0.424 with MN-DS human labels vs bar 0.90). T214 stand-in on MN-DS fresh2 (L3670-L3675): precision 0.790, coverage 64%, bar 0.90 not met, line 1 UNSURE.
- Dependency notes: T153 needs T152 gate + Wikidata download not authorised (L2549); T154 needs the journal, "not built" (L2550); T155 needs 10,000 articles, we have 54 per window / 230 bench, and the owner promotion rule (L2551).
- Window 107 (T224 L3971): 54 of 54 slow keys, 27.7 min, total p50 368 ms and p90 882 ms (budgets 300/600, both over); ratchet regression knowledge 'Who-did-it correctness' 0.9306 to 0.9296, not judged. T225 (L3979): 110 of 110 pointers resolve.
- Section G of engine-bitmob-breakdown: 7 aspects of the 28 sit on never-read gates (3, 6, 7, 8, 11, 12, 13, 16 rows) and 4 aspects have no gate at all (4, 9, 10, 15).

## Why C and not A or B
- B: the set of tasks with all dependencies met is EMPTY. T153 needs T152 passed; T152 is blocked on the truth question. T154 needs the journal (not built), which is not a P4 output. T155 needs 10,000 articles. So B reduces to "unpark nothing".
- A: unparking T153 to T155 now would add three tasks whose pass lines are against MN-DS (precision +0.03 at equal coverage; split-half stability; 10,000 articles). The only truth on disk for Domain is MN-DS, which already says 0.424 / 0.790 against a bar of 0.90 (L3308, L3675). A +0.03 gain measured on a 0.79 base with a stand-in scorer gives a number that cannot be checked against an outside truth we trust. It would move no gate: none of Q01 to Q49 names P4, P5 or P6.
- C moves gates: the 12 never-read gates have validators or replay checks that run on disk files; reading them changes 'not read' to pass or miss (count facts, not quality).

## What C unblocks
12 unread gates get a reading (a coverage fact: 37 of 49 measured to up to 49 of 49); the ratchet regression is judged noise or real; the timing miss (Q33, p50 368 vs 300) gets a cause; the consolidation (T230 phase 1+) removes the 21 prediction-without-score tasks that make 165 'awaiting review' unreadable.

## How it is undone
Reading gates adds ledger lines only (append-only; a wrong reading is superseded by a correction line). No code, contract or model changes; contract amendments A7-A13 and v2.1 are prepared as text only (release is owner-only). Ledger merge only after owner OK (cp.mjs/engine.mjs change is owner-only).

## Check that would prove me wrong
If the 12 readings come back with 8 or more 'cannot run: no input on disk' (n_in 0), then C is paper work and A-style data building (T152 truth) is the better block. Also wrong if the Q-knowledge drop of 0.001 reproduces exactly on a second replay of window 107 (then it is a real regression, a code fix block first).

## FIRST concrete step and pass line
Step: write a prediction line in the ledger, then run the existing checks for Q22, Q23, Q27, Q29, Q13, Q20 (the six most mechanical, using saved models, tokenizers and replay outputs already on disk), CPU only. Prediction before the run: at least 4 of 6 can be read with n_in > 0; Q22 and Q23 pass; Q27 passes (T225 had two identical replays 54 of 54).
PASS LINE (can fail): at least 4 of the 6 gates get a reading with n_in > 0 and a recorded value in the gate-reading format, and the ratchet drop is reproduced or not on a second replay (either result is recorded; not judged by me). FAIL if fewer than 4 can be read; then stop and report which inputs are missing.

## Also in C, in order
2. ratchet drop: replay twice, compare to 0.9306 / 0.9296 (noise test, 2 replays). 3. slow.jsonl timing cause for Q33 (which stage owns p50 368 ms). 4. LOST 41 items: retire or restore by rule per item. 5. Phase 1 of T230 only after the owner OKs the cp.mjs change.

## Rule my option could break
Gate readings and the ledger merge touch the contract view: a "contract release" and "cp.mjs/engine.mjs change" are owner-only, so C must stay at prepare-only and Phase 0 no-code checks. I found no recorded rule against reading gates. A would break the T152-needs chain (L2540-L2543) and the MN-DS 'scoring only with owner yes' line in each task's why-field.
