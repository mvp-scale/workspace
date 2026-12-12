# T285 report: ECB+ grouping harness

Files: harness.py (this folder), last-run.json (output of the last run). CPU only, 34 s, no hosted call, no ledger write, no commit.

## Exact run command
`cd /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t285-harness && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B harness.py`

Method reuse: harness.py executes simulation/check-developments-ecb.py unchanged (no flags, stdout swallowed, its final sys.exit caught) and takes its objects (split, S matrices, avg, single, prf, tuned thr). developments_v0.py is imported by that script from projects/world-state (note: it is not under simulation/). Nothing rewritten.

## Results (206 test docs, 20 true groups, raw 58,757 bytes, 2,398 slot values)
| method | groups out | pairwise F1 | bytes ratio | slot retention who / where / when / all |
|---|---|---|---|---|
| raw, every doc alone, full text | 206 | n/a (0.0000: no pairs grouped) | 1.0000 | 1.000 / 0.997 / 1.000 / 1.000 |
| developments, frozen thr 0.04 | 11 | 0.6357 | 0.1976 | 1.000 / 1.000 / 0.016 / 0.872 |
| headline-only, frozen thr 0.04 | 27 | 0.7776 | 0.2565 | 1.000 / 1.000 / 0.073 / 0.879 |
| developments, tuned thr 0.16 (tuned on train; test scored 4 times already (L3020, L3039, L3041, L3043)) | 29 | 0.8537 | 0.2543 | 1.000 / 1.000 / 0.070 / 0.879 |
| headline-only, train-tuned thr 0.04 (same caveat) | 27 | 0.7776 | 0.2565 | same as headline-only frozen |
| single-link developments, frozen thr (script baseline) | 1 | 0.0929 | 0.1703 | 1.000 / 1.000 / 0.016 / 0.872 |

PASS LINE: PASS. 0.6357 at 11 groups, 0.7776 at 27 groups, 0.8537 reproduced exactly (bar was within 0.005). Re-run once: last-run.json byte-identical.

## Definitions (INFERRED, no registered definition exists; set here)
- Compact output: per group, the title of its lowest-index doc plus the sorted union of the person:/place: entity strings of its member docs.
- Bytes ratio: utf-8 bytes of compact output over utf-8 bytes of all sentences of the same 206 docs.
- Slot retention: over (gold event, slot, distinct lowercase value) triples for who/where/when, the share whose value occurs as a lowercase substring of the compact output of a group that holds a doc with a mention of that event. Slot questions come from F5 (plan-pack-2026-12-12/frontrun/F5.md; ecbplus-join.json mentions fields who, where, when, gold).

## READ vs INFERRED
READ: the three F1/group figures (ledger L3020, L3039, L3041, L3043 and the script); slot counts are from F5; fixtures ecbplus-docs.json (206 test, split key) and ecbplus-join.json (all 1009 mentions inside the 206 docs, asserted in the harness).
INFERRED: the compact-output and retention definitions above; reading of the results below.
- who and where retention 1.000 is built in, not earned: the entity strings in the fixture (ents) come from the same gold mentions the slot values come from, so the union always contains them. when has no entity channel, so it is 0.016 to 0.073. Retention barely depends on the grouping (0.872 to 0.879); it measures the compact format, not the grouping. Do not read it as grouping quality.
- Bytes ratio mostly reflects group count (fewer groups, fewer titles). ECB+ docs are mention sentences (median 219 B), so this ratio does not transfer to full articles (MERGED-PATH corrections, F5 caveat).
- Raw where retention 0.997 (not 1.0): at least one value is not a substring of its doc's sentences (case/spacing); not investigated.
- Tuned developments gives 29 groups (not the 27 of headline-only); the ledger quotes no group count for it, so 29 is new, from this run.

## Library facts (Context7)
- Python standard library, id /websites/python_library: sys.exit raises SystemExit, which can be intercepted by an outer handler (docs.python.org sys page). Used to run the check script and keep its objects. That names defined by exec in a passed globals dict stay in it was confirmed by running the harness (G["split"] etc. are read), not by Context7.
- No third-party library is called by the harness (developments_v0 imports only stdlib plus local concepts_v0, lexicons). numpy/sklearn not used.

## Did not do
- No new threshold tuning, no new ECB+ test scoring beyond re-running the same fixed thresholds (this is a 5th and 6th look at test with unchanged thresholds; nothing was tuned).
- Did not investigate the 0.997 raw where figure, nor build a when channel.
- No mm3, no ledger write, no commit, no heartbeat (run under 5 min).
- check_register.py T285 printed a note that spend "ECB+ test (event grouping)" is already spent; row OK, exit 0.
