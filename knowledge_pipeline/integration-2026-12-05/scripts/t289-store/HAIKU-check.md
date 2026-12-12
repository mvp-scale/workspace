# HAIKU-check: read-only blind check of T289 report

Checker: current session [H1] (Haiku 5.5; effort digit is the low level this check asked for, not confirmed against settings.json). Read-only. No ledger write, no commit, no model run, no mm3, no replay into a window folder. Counts and hashes only, no article text printed. Commands: `python3 -I -B` inline (no files written).

Score: 6 of 8 SUPPORTED, 0 WRONG, 2 UNSURE.

| # | Claim | Verdict | Evidence (what was read, what was counted) |
|---|---|---|---|
| 1 | Window 107 text total 145,184 B | SUPPORTED | Sum of UTF-8 bytes of `text` over the 54 files `runs-e2e-107/trace/a/*.json` = 145,184. |
| 2 | Form sizes and ratios | SUPPORTED | `store-A.json` 579,706 B, 4,540 claims, 3.993. `store-B.json` 509,690 B, 3,582 claims (958 dropped), 3.511. `store-C.json` 286,150 B, 4,540 claims, 1.971. `store-D8.json` 69,365 B, 383 claims (4,157 dropped), 0.478. Ratios recomputed as size / 145,184. |
| 3 | Form D: at most 8 claims per article, 383 kept | SUPPORTED | `store-D8.json`: 54 articles, max 8 claims per article, min 2, total 383. The "by connectedness" ranking itself was not re-derived (not asked). |
| 4 | 4,540 claim quotes are literal substrings | SUPPORTED | `t288-claims-w107/claims.jsonl`: 54 rows mapped to `a/<seq>.json` (seq and text_bytes match). All 4,540 satisfy `text[qs:qe] == quote`. Random sample of 300: 300 of 300. Top three articles by claim count (362, 287, 260): 362, 287, 260 of 362, 287, 260 match. |
| 5 | Spans: 2,185 of 2,185 literal with `text`; baseline 5,468 of 6,002, 534 misses all in placed_spans | UNSURE | (a) `replay-spans.json` records pass 2,185 and fails [] (recorded count only). No span-level output was saved, and a re-run was not allowed, so the 2,185 literal check cannot be redone here. (b) From sealed `runs-e2e-107/trace/a/*.json`, `stages_full.structure_pack.placed_spans`: 2,185 spans, 1,651 match, 534 miss, no `text` field (old file). This reproduces the 534 misses. The q34 table (`q34-w107.txt`) sums to 5,468 of 6,002 with all 534 misses in structure_pack.exact 184 / side 113 / up 237, but the 3,817 non-structure quoted items were not recomputed from the sealed files. |
| 6 | 8 of 8 files equal across replays and to sealed Dec 8 | SUPPORTED | sha256 of consolidated, educate_index, evolved, knowledge, resource_snapshot, resource_state, truth, ticks.jsonl: rep1 = rep2 for 8 of 8; rep1 = sealed `runs-e2e-107/trace/slow_consolidate/` for 8 of 8. Sealed files have mtime 2026-12-08. |
| 7 | DEV answered topics: 744 at cut 551, 626 at cut 633, each cite a resolving span | UNSURE | `dev-topic-spans.jsonl` (1,084 rows, no cut field): 744 answered, 744 with ok_resolves, 744 with text_rebuilds. Answered without human interest = 661 (matches report). The cut-633 figure (626) is not in any output file present, so it cannot be recounted. |
| 8 | `live_trace.py` diff is exactly 2 lines (adds `text`); no other tracked file under projects/ or kit/ modified | SUPPORTED | `git diff --numstat`: 2 added, 2 removed (2 lines replaced). Both new lines add `"text"`. `git status` lists only `knowledge_pipeline/projects/world-state/live_trace.py` under projects/ and kit/. |

Notes
- Items 5 and 7 are UNSURE because the outputs needed for a full recount are not on disk (replay span values and the cut-633 DEV run were not saved as data). Nothing found contradicts the report.
- Not checked (not asked): the connectedness ranking in form D, the FTS5 numbers, the guard-test log, and the stale manifest state the report names.
