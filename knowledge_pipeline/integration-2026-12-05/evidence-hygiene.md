# HYG: 39 changed evidence entries (audit 2026-12-05, [S2])

Result: 39 changed, 0 missing. Exact pinned bytes recovered for 27, not found for 12. All 18 proven items still hold on their numbers; one sentence in F-0016 is false.
Prediction "at least one proven Step 1 fact cannot be re-verified": WRONG. Limit: Step 1 numbers were re-derived from the unchanged .npz files, not by replaying stories.
Method: hash search over git blobs, files and log prefixes (append-only); JSON rebuilds; `sensitivity_report.py` re-run into scratch gave a byte-identical current budget.json. CPU only.

| File | Evidence | Items | Cause | Exact pinned version recoverable | Proof still holds |
|---|---|---|---|---|---|
| probes/world-engine/world_service2.py | E-0015, 0020, 0053 | F-0002, F-0005, C-0005 | later commits (read log, page "flow", to 10-22) | yes: git blob a378bc87ff | yes: apply_feed and reset identical; prepare_feed only adds logging/flow after the same arithmetic; reach 0.5 line now 231 |
| probes/world-engine/classify.py | E-0016, 0181 | F-0003, C-0013 | commit 33882160 (reader call hook, BitMob labels) | yes: blob 36bfd78c1f | yes: read() rule same (attribute label only); QS recount a 318, g 4, s 3, x 3 |
| data/newsreader/labels/clef-q4km.jsonl | E-0017 | F-0004 | more stories appended (now 1736) | yes: first 880 lines | yes: 880 unique ids, 328 answers each, no country field |
| data/step1/budget.json | E-0065, 0068, 0076, 0077, 0090, 0095, 0102, 0103 | F-0009, 0011, 0012, 0013, 0014, 0015, 0017, 0016 | each later sensitivity_report.py run rewrote it with more sections (last: limit_d) | yes, all 5 hashes: drop later keys from current file (below) | yes for every number re-read; F-0016 clause "only prices up and public_service_quality down in both top 10s" is FALSE: job_security up is in both |
| data/newsreader/labels/label.log | E-0107, 0148 | N-0002, N-0004 | appended | yes: first 48 / 63 lines | yes: 880 in 72.7 min; 12.9/min |
| data/clef-tune/tune.log | E-0231, 0232, 0233, 0240, 0241 | F-0040, 0041, 0042, 0044, 0045 | appended | yes: first 75 / 76 / 82 / 98 / 105 lines | yes: cited rates, tokens, errors match; the 7 srv-*-P.json answer files are identical |
| data/clef-tune/nvfp4.json | E-0237 | F-0043 | overwritten 02:16 by the third run (38.4 s, 31.2/min) | no (run-2 per-question answers lost) | yes, from other files: nvfp4-run2.log:154 and tune.log:90 give 38.3 s, 31.3/min, dP .0018/.089, 15/20 |
| newsreader/bitmob/source_country.json | E-0256 | D-0015 | edited 10-21 01:09, first committed after | no | cannot verify: now 126 sources, 0 marked check (note: 125, 9) |
| docs/research/2026-10-20 Acceptance criteria draft.md | E-0257 | T-0013 | edited 9 min after pin, first committed 10-22 | no | cannot verify pinned text (file reads "revision 2") |
| data/topic-test/conditions-features.json | E-0269 | T-0016 | rerun added post-hoc det*0.2 variant | yes: drop det*0.2 keys, json indent=1 | yes: AP .485/.447/.437, 10 and 6 keys, 0 up+down |
| newsreader/bitmob/scorecard.py | E-0287 | D-0018 | later edit (read newest suite round) | no | yes (rule): 0.90 grade in code; fingerprint 017dc4c3784a on later cards |
| newsreader/bitmob/suite.py, ensemble_suite.py | E-0317, 0321 | T-0025 | later edits (e.g. SUITE_TAG) | no | yes: CPU guard at suite.py:11; ensemble header still describes the builder |
| data/scorecard/models_r2.json | E-0359 | T-0025 | rewritten 12 min after pin | no | yes: ensemble .873/.795/.892/.461 (52 keys), e5ft topic .767, deltas vs r1 match |
| newsreader/bitmob/kaggle_score.py | E-0382 | F-0088 | new options (SUITE_OUT, MAXLEN, OUTLET_PREFIX) | no | yes for topic/type scores (compare.json unchanged); speed and weight-class numbers not re-checked |
| newsreader/bitmob/topic_prior.py | E-0415 | D-0035 | repointed from run 3 to run 7 | no | partly: .8295 reproduces (run3 + e5tfidf r3, full test); "TP-3 12->8 at -.001" cannot verify (nearest variant 11->8) |
| data/suite_final/final.json, final_candidates.py | E-0418, 0420 | F-0100 | rerun 04:54 with run-7 topic model (.8331) | yes: both rebuild exactly with suite_kaggle3 topic | yes: .8301, +.0292 [.0233,.0351] recomputed; country, type, conditions, K8 match; K2/K6 not re-checked |
| data/analysis/2026-10-22 morning report.md | E-0425 | F-0100 | updated to the run-7 topic result | no | (F-0100 holds without it; current report says .833) |
| data/kaggle/runs.jsonl | E-0432 | D-0037 | appended | yes: first 8 lines | yes: run8 line present |
| newsreader/bitmob/reader/engine_reader.py | E-0434 | D-0037 | later edit 10-22 | yes: engine_reader.pre-mh.py (blob dba4848404) | yes (the pinned service file exists) |
| data/diag/lever/ev4.py | E-0474 | F-0114 | edited 1 min after pin | yes: git blob 61a1468d9b | yes: numbers rest on ceiling_partial file (unchanged): 98.0/97.5, 84.0/62.5 |
| projects/world-state/runs/pulse/t151/head_table.json | E-0497 | T-0030 | hand edit 11-12 (overnight rows) | no | cannot verify "5 of 12 in admission table" (current markers differ); 12 rows yes |
| GO.md | E-0014 | F-0001 | handoff file rewritten many times | no | cannot verify (35-37% restated in the Fable method doc, not a results file; already unproven) |

## Side finding
`sensitivity.py load_stories()` reads the whole label file. Re-running any Step 1 replay today would use 1736 stories, not 880. Point LABELS at the 880-line copy before any rerun.

## Proposed commands (NOT run)
Tool limit: no verb retires an evidence row, and `prove` refuses while any row is CHANGED. So do NOT unprove a proven item to re-pin it (it could never be re-proven); `check` will keep listing the old rows. No unprove or retract is proposed.

Step A, save exact copies (file writes, need approval) under data/ledger-pins/ (L = data/ledger-pins):
- `git cat-file blob a378bc87ff > L/world_service2.E-0015.py`; same for 36bfd78c1f (classify), dba4848404 (engine_reader), 61a1468d9b (ev4)
- `head -n 880 data/newsreader/labels/clef-q4km.jsonl > L/clef-q4km.880.jsonl`; likewise tune.log 75,76,82,98,105; label.log 48,63; runs.jsonl 8
- budget.json: `json.dumps(obj, indent=1)` of current minus, per_key subkeys and top keys: E-0102: limit_d; d. E-0095: + limit_c; c. E-0090: + morris. E-0076: + limit_b, per_key_b, bootstrap_rank, bootstrap_rank_b, bootstrap_b_summary. E-0065: + clef_self, budget_stories; tolerated_missed_stories, tolerated_false_stories. Check each sha against the ledger.
- final.json: topic final .8301, diff [.0292,.0233,.0351]; final_candidates.py: suite_kaggle7 -> suite_kaggle3; conditions-features.json: remove det*0.2 keys.

Step B, `node tools/ledger.mjs evidence <ID> --file <copy> --note "exact bytes of <old E-id>, recovered; HYG audit"`:
| IDs | copy | reason |
|---|---|---|
| F-0002, F-0005, C-0005 | world_service2.E-0015.py | restore the cited line numbers |
| F-0003, C-0013 | classify copy | same |
| F-0004 | clef-q4km.880.jsonl (--cmd "wc -l") | the 880 are an exact prefix |
| F-0009, F-0011 / F-0012, F-0013 / F-0014 / F-0015 / F-0016, F-0017 | matching budget copy | exact rebuild |
| F-0040, 0041, 0042, 0044, 0045 / N-0002, N-0004 / D-0037 / F-0114 / T-0016 / F-0100 | matching log, script or JSON copy | exact recovery |
| F-0043 | data/clef-tune/nvfp4-run2.log (note: not E-0237 bytes) | surviving receipt of the cited run |
| D-0018, T-0025, F-0088 | current file (note: later version, claim re-read) | pinned version lost |

Step C, corrections:
- `ledger edit F-0016 --body "<current body, with the overlap sentence replaced by: prices|up, public_service_quality|down and job_security|up appear in both top 10s.>" --why "HYG: re-read of limit_b.top10 and limit_c.top10"`
- `ledger evidence D-0035 --text "HYG 2026-12-05: 0.8295 reproduces; TP-3 12->8 not reproduced from surviving script" --contradicts`
- D-0015, T-0013, T-0030, F-0001: one `--text` evidence each, "pinned version not recoverable (HYG 2026-12-05)"; all stay unproven.
