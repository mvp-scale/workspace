# Cut-over runbook addendum, 2026-12-06 ([S2], plan step G5)
The runbook `integration-2026-12-03/plan/cut-over-runbook.md` is NOT edited. Each item below replaces a stale line with what is true now. RB = runbook line.

| item | stale line | now (evidence) |
|---|---|---|
| P1, P2 | RB:24-25 five owner decisions signed; HOLD scope written | HOLD was lifted by D58 (L3092). Decision 3 and the two-ledger rule are older-consumer bars and are not carried (plan B2). What is left is the north-star sentence and layer names, asked once inside the release ask (T201, shown as NEEDS YOU on the owner page). GO.md line 1 is the current handoff |
| P3 | RB:26 lint is `plan/lint/lint.py` on `contract-v2.0-draft` | `python3 integration-2026-12-05/contract-v2/lint_draft.py` and `lint_draft.py --controls` on `contract-v2/draft/contract` (49 of 49 gates carry truth_source, 15 run-time capabilities, 3 of 3 controls rejected, L3415), plus `check_draft.py <empty scratch folder>` (PASS). The 12-03 crosswalk check K01 is not used (B1) |
| P4 | RB:28 north-star signed, `decision-switches.yaml` | `draft/contract/north-star.yaml` is an agent reading and carries a DRAFT comment; the owner edits it and removes the marker at release. There is no `decision-switches.yaml` in the C2B draft (the 12-03 switches were left out, L3372) |
| P8 | RB:32 baseline `3066 lines, 166 tasks, 69 warnings` | read at run time. On 2026-12-06 evening: `ledger replays: 3416 lines, 187 tasks, 75 warnings` (`node cp.mjs check`) |
| P9 | RB:33 bench pid 2912166 and viewer pid 540433 written down | re-read at run time: `ss -ltnp` shows bench :18770 pid 2912166 (up 10 days) and viewer :18766 pid 1444485 on 2026-12-06. The script copy reads the bench pid from the listener |
| P10 | RB:34 dry run on `$PLAN/contract-v2.0-draft` | `bash integration-2026-12-05/contract-v2/cutover/dry_run_cutover_a.sh integration-2026-12-05/contract-v2/draft/contract <empty scratch folder outside /workspace>` with `SKIP_CARRY_B=1` |
| P12 | RB:27 carry list highest ids `D62` | read at run time. The list regenerated on 2026-12-06: 1,799 rows, highest decision D73, highest task T202 (the dry run prints the counts) |
| section 3 | RB:88 `cp -r $PLAN/contract-v2.0-draft contract/v2.0` | `cp -r integration-2026-12-05/contract-v2/draft/contract contract/v2.0` (owner-only, at release) |
| section 4 | RB:115-119 `--with-enforce --refile all` | neither flag. D63 and D64 (L3290, L3291) keep both rules as warnings. `carry_apply.py` expects no enforce lines when the flag is absent (`want_modes` is empty without it, carry_apply.py:412) |
| V3 | RB:209 `tasks 166 + refiled` | tasks 187 today, none refiled in shape A without `--refile`; counts at least the same as before |
| V5 | RB:211 re-asked items under new ids | nothing is refiled, so no re-asked items under new ids; open asks stay under their own task ids (T195 and T201 show as NEEDS YOU) |

## Rehearsal on a copy (2026-12-06)
`cutover/dry_run_cutover_a.sh` is a copy of the plan's script with `--with-enforce` and `--refile all` removed, the carry-over folder as an absolute path, the bench pid read at run time, and the two enforce-only checks replaced by "0 decision lines with mode enforce written". Run on `draft/contract`, shape A, `SKIP_CARRY_B=1`, scratch outside /workspace: **RESULT: 15 passed, 0 failed**; verify A PASSED; real `.ledger` 262 files with identical sha lists before and after; bench pid unchanged. The original script is untouched.

## Voids (RB:123)
The regenerated carry list holds 73 voided rows, 15 reviewed as confirmed (the 15 voids of the runbook). 58 are not reviewed. Seven of them are voided by L3093 and are listed here for the main session to confirm, none added by the script: L2442, L2457, L2566, L2568 (withdrawn) and L3031, L3035, L3059 (superseded). The generator did not list L3348 as corrected by L3353 (L3353 is a note, not a field-marked void); confirm it by hand.
