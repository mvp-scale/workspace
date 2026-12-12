# T287 pilot: independent check (HAIKU-check)

Checker: Haiku 5.5, read-only. Effort: `[H?]`, the configured default in `~/.claude/settings.json` has no `effortLevel` key, so the level is unknown (inherited). Numbers recomputed from the raw files in `data/probe-runs-v2/t287-pilot/` and `window/trace/`. No article text is copied here. `report.md` was not read. Scratch scripts: `/tmp/claude-0/s/350354876350/scratchpad/t287-check.py` and `/tmp/claude-0/s/350354876350/scratchpad/t287-check2.py`.

## Acceptance lines

1. **PASS**: the 300 stories were saved as a locked file before reading. Yes, with one caveat. `stories.jsonl` and `queue_rows.sqlite` are mode 444 (read-only, owner root). The "lock" is file permissions only, with no lock file or other mechanism. The manifest `frozen_at` is 2026-12-12T16:23:56Z. The first read (`read_at`) is 16:24:37Z, 41.6 s after the freeze. The run start (`run-log.json`) is 16:24:20Z, 24.6 s after the freeze. The sha256 of `stories.jsonl` and `queue_rows.sqlite` both match `manifest.json`. The 300 ids in `stories.jsonl` match the manifest's 300 ids exactly.

2. **PASS**: 300 of 300 stories were read within 40 minutes. Number: 300 of 300. All 300 article records are `state: traced` (`a/*.json`). All 300 slow-pass records are present (`slow.jsonl`). The last read is 2.29 minutes after the freeze. Wall time from `run-log.json` is 667.2 s (11.12 min).

3. **PASS**: 3 of 300 stories took longer than 5.59 s. Worst block of 100 has 2 (so no more than 10 per 100). Seconds field used: `total_ms / 1000` from each `a/*.json` `article_line` (chain pass), plus `ms.total / 1000` from each `slow.jsonl` record (slow pass), summed per story. Slow pass alone: 2 over 5.59 s, blocks [0, 1, 1]. Chain pass alone: 0 over 5.59 s. Per-100 blocks, combined: [0, 2, 1].

4. **PASS** (re-judged after running `analyse.py` on the coordinator's request): yes, the pilot's printed output gives the count. Running `analyse.py` prints JSON including `"multi_publisher_stories": 201` and `"multi_publisher_keys": 99` (the same values as the on-disk `last-run.json`). The count is printed by the pilot's own analysis step. `run.py` alone prints only the run-log JSON, so the first verdict (FAIL) was a strict reading that treated the live run as the only "run". The card's wording covers the pilot's reported result, so PASS. Verified in a copy of `analyse.py` with its output path redirected to the scratchpad (`/tmp/claude-0/s/350354876350/scratchpad/last-run-copy.json`), because my brief forbids writing `last-run.json`. The original `analyse.py` was not run.

## Recomputed numbers and comparison with last-run.json

| Item | Recomputed | last-run.json | Result |
|---|---|---|---|
| frozen ids | 300 | `frozen_ids` 300 | equal |
| chain traced / in chain | 300 / 300 | `chain_traced` 300, `in_chain` 300 | equal |
| read in both passes | 300 | `read_both` 300 | equal |
| chain-only median / p90 / max (s) | 0.251 / 0.612 / 1.804 | 0.25 / 0.609 / 1.804 | equal except p90 (0.612 vs 0.609, quantile method) |
| chain-only over 5.59 s | 0 | 0 | equal |
| slow-only median / p90 / max (s) | 1.617 / 3.172 (nearest-rank) / 6.568 | 1.617 / 3.172 / 6.568 | equal (p90 by nearest-rank) |
| slow-only over 5.59 s | 2 | 2 | equal |
| combined median (s) | 1.78 (nearest-rank), 1.799 (index) | 1.79 | equal within quantile method |
| combined p90 / max (s) | 3.714 (nearest-rank) / 7.483 | 3.714 / 7.483 | equal |
| combined over 5.59 s | 3 | 3 | equal |
| combined blocks of 100 over 5.59 s | [0, 2, 1] | [0, 2, 1] | equal |
| slow-only blocks of 100 | [0, 1, 1] | [0, 1, 1] | equal |
| multi-publisher stories | 201 | `multi_publisher_stories` 201 | equal |
| multi-publisher keys | 99 | `multi_publisher_keys` 99 | equal |
| wall total / chain / slow (s) | 667.2 / 114.1 / 548.0 | 667.2 / 114.1 / 548.0 | equal |
| wall total (min) | 11.12 | `wall_total_minutes` 11.12 | equal |

Differences are quantile-method only (index vs nearest-rank). No count differs.

## Final verdict

- Line 1: PASS. Line 2: PASS. Line 3: PASS. Line 4: PASS (re-judged, see above).
- All four counts match `last-run.json`; no count differs.

## Not verified

- `chain_journal_publishers_ge2_stories` (83 in last-run.json) and `sum_story_minutes_combined` (10.27) were not recomputed.
- The chain-line `NNN ms` tokens are identical on all 300 lines (`669 ms`, `669 ms`, `676 ms`, `600 ms`, `760 ms`), so they are not per-story times. I did not use them.
- The slow pass is marked `PROVISIONAL` on all 300 records. Its `ms` timings are used as recorded.
- The original `analyse.py` was not run (it writes `last-run.json`, which my brief forbids). A copy with the output path redirected printed the publisher count (201) as described in line 4.
- I did not check the "locked" wording beyond file permissions (mode 444) and the sha256 match.
- The `prev.json` file also contains the word "publisher"; I did not open it.
