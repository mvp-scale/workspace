# Ledger index, Phase 2 (T238), 2026-12-08

Script: `scripts/ledger-index/build_index.py` (python3, stdlib only). Input: copy `/workspace/_remove/ledger-index/ledger-copy.jsonl`. Output: `/workspace/_remove/ledger-index/ledger-index.jsonl` (fields n, id, kind, task, who, rec, prev, prev_computed, sha). Nothing in `.ledger` was touched. The ledger had 3994 lines at run time (the prediction said 3991; it grows).

## Rule table (first match wins; notes only)
Non-note kinds keep their own kind (`task` becomes `task_def`; `warning` stays `warning`, it is not in the planned list). Notes: optional leading `[S2]`-style tag, then
decision_layer `DECISION-LAYER`; owner_words `OWNER` (upper case, at start) or `OWNER (verbatim` anywhere; correction `CORRECTION`; pass_line `PASS LINE`; prediction `PREDICT*`, `PRE-REGISTER*`, `PRE-REGISTRATION`; score `SCORE*`; receipt `RECEIPT(S)`; verdict `VERDICT` at start or in first 40 chars; exception `EXCEPTION`; decision `DECISION`; measure `RESULT*`, `MEASURE*`, `T<n> measured`; note_other `T<n> engine card:`; step `STEP`. No match: `untyped`.

## Counts per rec (3994 rows)
untyped 974, score 557, step 543, prediction 534, start 270, task_def 227, done 191, owner_words 114, measure 88, correction 87, warning 87, decision 76, block 72, verdict 59, note_other 58, decision_layer 31, drop 23, focus 2, receipt 1. pass_line 0, exception 0.

## Checks
1. Index rows 3994 = ledger lines 3994; ids L1..L3994 each once, row n equals the L number. PASS.
2. Original ledger before and after: 3994 lines, sha256 545cb5d4b558edb07d6d395d40d27edbaafb3f4425f96321000797e9a82dbda9 both times (copy identical). PASS.
3. Hash chain: `prev` equals sha256 of the raw previous line on 3993 of 3993 rows (line 1 has no prev). 
4. Sample: `/workspace/_remove/ledger-index/sample50.jsonl` (random.seed(11), 50 rows with first 300 chars and rec). Blind Haiku check (bar 45 of 50) is still open, run by the main session.

Caveat: 974 untyped (24 percent) is the honest cost of rules over free text; receipt is rare because few notes start with RECEIPT.

## Retry (T238, 2026-12-08)

Bar unchanged: 45 of 50. Method: sampled the untyped population (974 rows, 60 read by hand, plus first-word counts) and added rules per error class, not per reviewed row. No rule is a guess: no match still gives `untyped`. Script: `scripts/ledger-index/build_index.py` (RETRY_FIRST, HEAD_KEYS, RETRY_AFTER). Original rules keep their precedence; new ones run after them, except class 1.

New rule families:
1. `RESULT against Lnnn` is a score, not a measure (fixes measure/score mixups).
2. `Reading of Txx-Rn (score L.., prediction L..): HIT/MISS/HELD/FAILED` is a score.
3. Outcome word in the first 80 characters (parenthesised cross-references removed, earliest wins): SCORE/SCORED -> score; upper-case PREDICTION/PREDICT/PRE-REGISTER*, "I predict" -> prediction; CORRECTION/ERRATUM/CORRECTS -> correction; upper-case VERDICT -> verdict; RESULT (upper case, or `result` followed by ( : ,) -> measure; upper-case DECISION/ADOPTED -> decision. This also covers leading tags such as `agent [S?]`, `[S2] LOOP D59`, `FOUNDATION F3`.
4. `VOID MARKER` -> correction.
5. Mixed-case `Owner request/instruction/asked/feedback/review/<year>` -> owner_words.
6. Notes starting with (Opus/Fable/Independent) REVIEW or AUDIT, and `VERIFIED` in the first 25 characters -> verdict.

Counts (index of 4003 copy lines): untyped 974 of 3994 before (24 percent) -> 696 of 4003 after (17 percent). Note: the copy is a fresh snapshot, 4003 lines, so the denominators differ. Rec counts after: score 673, prediction 575, step 546, start 271, task_def 228, done 192, owner_words 136, measure 126, correction 116, verdict 92, warning 87, decision 78, block 72, note_other 58, decision_layer 31, drop 23, focus 2, receipt 1, untyped 696. Changes versus the first build: untyped -> score 109, measure 60 (some later re-ruled), prediction 53, verdict 34, correction 29, owner_words 21, measure -> score 6.

Checks:
1. Index rows equal copy lines: 4003 of 4003, ids unique.
2. sha256 of the original ledger unchanged by this work (nothing written to .ledger). The copy was taken at 4003 lines, sha256 ad2c9747c59082e5f9027898207d2bc066bdac8b55acf7279559f6598ed3c168; the first 4003 bytes-range of the live file hashes to the same value. The live file has since grown to 4008 lines through other sessions' appends, so its whole-file hash now differs; that is not from this work.
3. prev chain: prev equals sha256 of the previous raw line on 4002 of 4002 rows (line 1 has none).
4. New sample: `/workspace/_remove/ledger-index/sample50-b.jsonl` (random.seed(12), 50 rows, rec and first 300 chars). Blind review is run by the main session.

Known risk, stated before review: rule 3 types by an outcome word near the start, so a note that merely mentions such a word early (for example a map of tasks "with no VERDICT") can be mistyped.
