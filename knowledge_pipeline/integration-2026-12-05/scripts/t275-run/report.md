# T275 DEV step report (2026-12-12)
CPU only, no ledger write, no hosted call, no service. Ids/counts/rates only. SEAL-A and SEAL-B were not opened or scored (sha256 of seal-a.ids is only checked inside run_seal_a.py, which was NOT run).

## Commands
- DEV step: `cd /workspace && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t275-run/dev_step.py` (about 50 s wall, encoder 14 s for 1,084 items). Writes `dev-choice.json`, `dev-curve.json` in the same folder.
- SEAL-A (NOT run; waits for the main session): same command with `run_seal_a.py`. Refuses unless sha256(seal-a.ids)=677b6847...3b2bee, `/workspace/data/probe-runs-v2/t274-freeze/SEAL-A-RUN-AUTHORISED` exists and `seal-a-SPENT` does not; writes `seal-a-SPENT` (at start, then updated at the end) and `seal-a-result.json`.
- Code: `t275_common.py` (shared reader and scoring), `dev_step.py`, `run_seal_a.py`.

## Which reader (STAND-IN)
Same stand-in as T214 (READ gates-t214/score_t214.py:1-3, 8-20; ledger L3675 text): bge-small landing cosines against the 1,059 cards, re-ranker r1 `primary_reranker.pkl` (sha16 e289945b3c9fcfe2), calibrated line `specs/rerank_calibration_v1.json` (file sha16 619c78e66059e6ac), line 633 permille, answer = pm >= line, top two = the two highest posterior classes. Not cached scores: DEV ids are not in cache_cpu.npz (0 of 1,084 overlap the 5,855 cached ids), so the CPU reader was run on DEV text only (encoder 13.9 s). Per L3675 the decider-level (ANSWER_PROVISIONAL) figure is UNMEASURED; every number here is the stand-in, not the decider.
Text fed = (title + ". " + content)[:500] (INFERRED form; checked equal to items_fresh2 text for 300 of 306 title matches; T214 used text[:2000] of items that were already 500 chars). Gold = `category_level_1` mapped via mnds_codes.gold_codes.
Leakage check: DEV data_ids vs the 5,855 ids the re-ranker/calibration were built from (topic_loop_split_v1.json): overlap 0 (READ by run). Title-duplicates in other items not checked (INFERRED clean).

## Rule applied (RULE.md items 1, 2, 5)
Right = top-1 or top-2 equals gold. Answered = pm >= cut. Human interest (140 DEV items) excluded from both denominators (944 scored items) and reported apart: answered share on human interest at the chosen cut 0.5929.

## Baseline without human interest (944 items)
Majority guess 0.1854; two-guess chance 0.3263 (top two classes by IPTC code: medtop:14000000 and medtop:11000000). With HI it was 0.2906 (RULE.md item 4). All-items (no abstention) two-guess right on the 944: 0.8305.

## DEV curve (bootstrap: 1,000 item resamples, seed 20261212, percentile 95%)
| cut-off (permille) | answered n | answered share (95% CI) | right on answered, two guesses (95% CI) |
|---|---|---|---|
| 0 | 944 | 1.000 (1.000-1.000) | 0.831 (0.806-0.854) |
| 50 | 944 | 1.000 (1.000-1.000) | 0.831 (0.806-0.854) |
| 100 | 944 | 1.000 (1.000-1.000) | 0.831 (0.806-0.854) |
| 150 | 944 | 1.000 (1.000-1.000) | 0.831 (0.806-0.854) |
| 200 | 940 | 0.996 (0.992-0.999) | 0.831 (0.807-0.855) |
| 250 | 929 | 0.984 (0.976-0.992) | 0.835 (0.811-0.859) |
| 300 | 904 | 0.958 (0.944-0.970) | 0.843 (0.819-0.866) |
| 350 | 852 | 0.902 (0.883-0.921) | 0.850 (0.825-0.874) |
| 400 | 808 | 0.856 (0.833-0.878) | 0.856 (0.832-0.880) |
| 450 | 757 | 0.802 (0.776-0.825) | 0.863 (0.838-0.885) |
| 497 (~0.75) | 708 | 0.750 (0.722-0.777) | 0.880 (0.856-0.903) |
| 500 | 704 | 0.746 (0.717-0.773) | 0.879 (0.856-0.903) |
| 550 | 662 | 0.701 (0.671-0.730) | 0.884 (0.860-0.908) |
| 551 (CHOSEN, ~0.70) | 661 | 0.700 (0.670-0.728) | 0.883 (0.860-0.908) |
| 584 (~0.65) | 614 | 0.650 (0.619-0.679) | 0.881 (0.857-0.905) |
| 600 | 591 | 0.626 (0.593-0.654) | 0.888 (0.864-0.913) |
| 633 (default) | 558 | 0.591 (0.558-0.621) | 0.889 (0.863-0.915) |
| 650 | 544 | 0.576 (0.544-0.608) | 0.888 (0.862-0.914) |
| 700 | 487 | 0.516 (0.483-0.547) | 0.897 (0.870-0.923) |
| 750 | 432 | 0.458 (0.425-0.491) | 0.910 (0.881-0.935) |
| 800 | 352 | 0.373 (0.340-0.404) | 0.926 (0.896-0.952) |
| 850 | 250 | 0.265 (0.235-0.293) | 0.936 (0.902-0.965) |
| 900 | 0 | 0.000 (0.000-0.000) | n/a |
| 950 | 0 | 0.000 (0.000-0.000) | n/a |
| 1000 | 0 | 0.000 (0.000-0.000) | n/a |

## Chosen cut-off
Rule: closest answered share to 0.70, ties to the higher cut (not tuned to the 0.80 bar). Default 633: answered 0.5911, right 0.8889. 0.65 -> cut 584; 0.75 -> cut 497.
**Chosen cut-off 551: answered share 0.7002 (CI 0.6705-0.7282), right on answered 0.8835 (CI 0.8599-0.9081).** DEV only, in-sample for the choice: SEAL-A is the honest test. Note the DEV answered share is flat-to-sensitive: the curve is steep, so SEAL-A share may drift from 0.70.

## READ vs INFERRED
- READ: score_t214.py (reader construction), L3675 (stand-in and UNMEASURED decider), RULE.md items 1-6, specs/rerank_calibration_v1.json line 633, run outputs above (dev-choice.json, dev-curve.json).
- INFERRED: that the 500-char text form is the right input; that excluding human interest follows L755 (RULE.md item 5 flags the same); no leakage beyond the id check.
- Caveat: DEV right-on-answered (0.88) is above the T214 held-out top-1 figure (0.79) because it is a two-guess figure; they are not comparable.
