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
