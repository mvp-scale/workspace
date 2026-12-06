# Release brief for the owner: contract v2.0 and cut-over (plan step D.9, 2026-12-06, [S2])
One page. Nothing here has been done. Every step below that changes the real tree needs your yes (CLAUDE.md owner-only list).

## What releases
`draft/contract/` (the C2B draft) becomes `.ledger/contract/v2.0` in place (shape A): the 7 run-time stages first, domains D09 to D15, 27 capabilities (15 new, none marked proved), 49 gates (Q30 to Q49 new, every gate with a truth source), the method and toolchain files (350 + 397 rows), the 25 gap files and 17 page views named. The ledger itself is not rewritten. After release `cp.mjs` reads v2.0 on every request.

## Evidence it is ready (all on copies)
- `check_draft.py` PASS and `lint_draft.py` 49 of 49 gates, 15 capabilities, 3 of 3 controls rejected.
- Rehearsal on a copy, shape A, no enforce lines: 15 passed, 0 failed, real `.ledger` untouched (262 files identical).
- Ledger closes T184, T187, T191, T194 are recorded as not met as worded (criteria wrote the withdrawn shape B and enforce path); see the cut-over addendum.

## Your choices at release (each is yours, none is blocking the others)
1. North-star wording: `draft/contract/north-star.yaml` is an agent reading of your words D69 and D70.
2. Stage form (B4): (a) run-time stages in the journey, as built, no kit change; or (b) a `component` field, which needs the ledger kit patch dropped at L3294.
3. Who confirms capabilities (`confirmed` is empty on all, as in v1.0) and whether relevance ranking, meaning and projection, and reader state stay `later`.
4. Two thresholds in `rules/ledger.yaml` (`window_hours` 48, `ready_after` 3) have no measured basis; keep as provisional or change before release.

## What could break, and the undo
- A v1.0 id missing from v2.0 makes `check` refuse after release (checked: 27 of 27 present). A released version is never edited; the undo is the runbook's rollback 6A (restore the pre-release backup) or a v2.1 that fixes it. Nothing is truncated.
- Writers (poller, runner, round scripts) must be quiet during the cut: the runbook asks you to stop the poller by verified PID and move the queue switch, then restart them after verification. The bench :18770 stays up.
- Every agent session, this one included, writes no ledger line between quiesce start and end.

## Order after your yes
1. G6 patch on the four code files (separate yes, `g6-replay-fixes.patch`, undo with `patch -R`).
2. T197, T195 (repeat-sighting store), T196 rounds on the fixed replay.
3. Quiesce, backup, release, verify, resume (runbook sections 2, 3, 7 with `cut-over-addendum-2026-12-06.md`), then T202.
