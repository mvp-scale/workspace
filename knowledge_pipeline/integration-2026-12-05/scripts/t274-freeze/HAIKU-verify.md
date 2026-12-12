# T274 freeze: independent read-only verification (Haiku, 2026-12-12)

Model/effort: [H1] (Haiku 5.5; effort as assigned). Read-only: no ledger write, no commit, no model run, no hosted call. Counts and ids only.
Check script (kept outside the repo): `/tmp/claude-0/s/350354876350/scratchpad/verify_t274.py`, run with `python3 -I -B`.

Overall: **PASS** (all five claims pass; claim 5 has one caveat, see below).

## 1. Read-only and hashes: PASS
- Modes: dev.ids, seal-a.ids, seal-b.ids are all `0o444`.
- sha256 match: DEV `fc27ac06...eae40`, SEAL-A `677b6847...3bee`, SEAL-B `49914989...c1`. All three equal the brief.

## 2. Counts and uniqueness: PASS
- Lines: DEV 1,084; SEAL-A 1,257; SEAL-B 1,328; total 3,669 (matches).
- Distinct ids inside each file: 1,084 / 1,257 / 1,328 (no repeats). No blank lines.
- Distinct across all files: 3,669. Ids shared between files: 0.
- Id format note: data_ids are numeric strings of 2 to 7 digits (most are 6), not all 7 digits.

## 3. Split re-derived: PASS
- Rule tested: `int(sha256(data_id.encode()).hexdigest(), 16) % 100`. DEV 0-29, SEAL-A 30-64, SEAL-B 65-99, as stated in `report.md`.
- Ids in the wrong file: DEV 0 of 1,084; SEAL-A 0 of 1,257; SEAL-B 0 of 1,328.

## 4. RULE.md statements: PASS
- Right = top two guesses: "either of the reader's top two guesses equals" (RULE.md item 2, cites L4247 and L4259).
- Bar: "answered >= 0.80 AND answered share >= 0.70" (RULE.md item 3, cites L4247, L4259).
- "SEAL-A is scored once, by T275" (item 6). "SEAL-B is scored once, by T277" (item 7).
- Ledger line ids cited in RULE.md: L755, L3675, L4247, L4258, L4259, L4261, L4276. I did not open the ledger; these are cited as written.

## 5. Overlap with item, gold and split files: PASS (one caveat)
Compared ids (the id after the last colon, and the bare value) against:
- `/workspace/data/anchors/mn_ds/items_T28.jsonl` (1,700 records), `items_T28b.jsonl` (1,600), `items_fresh.jsonl` (1,569), `items_fresh2.jsonl` (1,373). Overlap DEV 0, SEAL-A 0, SEAL-B 0 for each file.
- `/workspace/data/anchors/mn_ds/gold_T28.json`, `gold_T28_clean.json`, `gold_T28b.json`, `gold_fresh.json`, `gold_fresh2.json`. Overlap 0 / 0 / 0 for each.
- `/workspace/knowledge_pipeline/projects/world-state/specs/gold_q_haiku.json`, `gold_q_sonnet.json`: 0 / 0 / 0.
- `/workspace/knowledge_pipeline/projects/world-state/specs/topic_loop_split_v1.json`: its `ids` lists (train, select, confirm; 5,855 entries) overlap 0 / 0 / 0.

Caveat: a loose scan of every string value in `topic_loop_split_v1.json` found one hit. It is the bare number `53` used as an integer count at `class_counts/confirm/medtop:05000000`, and DEV contains the line `53` (line 645). That value is a count, not an item id; no item file contains an item id `...:53`. Strict id overlap is 0, so I count claim 5 as PASS, but the coincidence is worth knowing about if anyone scans spec numbers.

Summary: the freeze files are read-only, hashes and counts match, the split is exact, RULE.md states the stated rule, and no item id overlaps the item, gold or split-id files.
