# Contract v2 inventory (queue item C2A, 2026-12-05, [S2] session and helpers)

## Result first
- All 117 playbook headings and all 170 listed code and proof files appear; 397 cited paths exist; every stage has a section (`python3 base.py --check inventory.md`, exit 0). This tests coverage, not correctness.
- Playbook: 163 rows; "runs" yes 129 (includes partial, offline-proof and one-off runs), unknown 18, no 16; 58 rows start "never measured"; 21 bullets of named items with no code found.
- Contract v1.0 (7 stages, 8 domains, 12 capabilities) is all model-build work. It has no id for any of the seven run-time stages. Contract v2 has to add them and keep the old ids so old ledger lines still replay.
- 12-03 v2 draft, 154 items: 122 keep, 22 rework, 10 old frame (helper judgement, no second reviewer). Not to be released as is (L3372).
- Faults found on the way: `kit/live/test_run_round.py` fails 3 of 4 (rerun by the main session); model names are hard-coded on the run path (bge, e5, spaCy); some resource, condition and seed files on the run path come from the World Engine; two stale statements (function head "never saved", Few-NERD v2 card "NOT wired").

## How far to trust it
Blind Haiku check of 20 randomly drawn rows (`parts/sample-20-check.md`): 10 supported, 10 partly, 0 wrong. Run-status cells were mostly not re-run. Of the 10 partly rows, S01, S05, S12 and S19 differ only in the inventory's own row label, which is not meant to be in the cited file (main-session reading). Real or unsettled citation defects, to fix when a row is used:
- S02: row pointer into 00.1 does not match.
- S04: a "Models" section pointer and one importer are not found.
- S08: ledger line L294 does not hold the figures it is cited for.
- S11: the mention of Jev is not shown by the cited result file or script.
- S15: "larger encoder" and "more positives" are not in the cited lines.
- S17: the 0.136 figure is in `projects/world-state/claims_units.py`, not the cited file.
So treat a figure as unverified until its source is opened. Corrected 2026-12-06 (G2): S02, S04, S08, S11, S15 and S17 now state what their sources do not support, or drop the claim; the other 14 sampled rows were not re-checked.

Sources: `parts/playbook.md`, `parts/stage-code.md`, `parts/kit-proofs-draft.md`, merged unchanged by `merge.py`. Each stage below has three blocks: what the playbook requires, the stage code, and the kit, checks and proofs. Row labels (R8, U22, X44) are this inventory's own.
