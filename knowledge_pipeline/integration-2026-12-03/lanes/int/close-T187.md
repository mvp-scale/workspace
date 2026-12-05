# Close packet T187 (I2, carry-over dry run on a copy). Prepared by lane INT [S?], no new dry run (team doc section 6 item 7).

State: blocked (L3182), held S2; 0 of 4 steps closed.

| Criterion (as filed, L3072) | Verdict now | Lines |
|---|---|---|
| 1. Shape A: 7 of 7 stepless tasks dropped and refiled; verify PASSED | MET on copies | L3174, L3181, L3186 (dry run 4) |
| 2. Shape B: 100% of carry list with v1:L refs | MET in dry run 4 by the builder's check only; verify does not test the reference; no independent check | L3185, L3186 |
| 3. Status words survive verbatim | MET on copies (2,921 status words checked, dry run 2) | L3174 |
| 4. Replay 0 refusals, 0 new warnings against 69; first new id above D58, T182 | Shape A met; shape B NOT MET as worded (empty sibling has 0 warnings, no baseline; D58/T182 stale) | L3174, L3181 |
| Plan step: list regenerated after I-pre | NOT DONE | L3181, L3182 |

Owner must say: the open decisions asked in T182 (four listed at L3142), shape (decision 1) among them. I-pre records the answers first.
Before any close: an independent check of L3186 (86 structured lines carry a v1 reference).

Command on a yes, after I-pre is recorded (from /workspace/knowledge_pipeline/integration-2026-12-03; NEWDIR = a new empty folder outside /workspace; DRYRUN, ledger writes frozen). gen_carry_list.py overwrites plan/carry-over/carry_list.json and .csv, so the main session decides that overwrite; dry_run_cutover.sh makes its own copy of the list in NEWDIR.

    timeout 2400 plan/cutover/dry_run_cutover.sh plan/contract-v2.0-draft NEWDIR

Pass line: "RESULT: N passed, 0 failed" (dry run 4: 19 passed, evidence/conversion-monitor/i2-i3d-dryrun4.log).
Then (from .ledger; L = main session label): node cp.mjs start T187 --who L; step T187 1..4 in order; done --evidence file:<new log>. Criterion 4 shape B still needs a verdict "fail" or a reworded successor task.
