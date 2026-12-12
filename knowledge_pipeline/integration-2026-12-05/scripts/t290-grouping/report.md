# T290 report: leave-one-topic-out of the one global same-event threshold, ECB+ TRAIN only

Files: leave_topic_out.py, last-run.json (all numbers, per fold), run.log. CPU only, 1095 s (about 18 min, heartbeat t290-loto, finished done), no hosted call, no ledger write, no commit, no mm3.
Exact command: `cd /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t290-grouping && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B leave_topic_out.py`
Reuse: the script executes lines 1-92 of simulation/check-developments-ecb.py unchanged (asserts line 93 starts "R = {"), which gives fixture load, window, sim_matrix, avg and developments_v0; line 93 onward (the test matrices and test scoring) is never run. The test split is not scored anywhere. Not rewritten: check-developments-ecb.py, developments_v0.py. New code: pair counts (tp, fp, fn; the original prf returns rounded P/R only), sweep per fold, bootstrap.

## Method (fixed in the script docstring before the run)
- 25 train topics, 574 docs, each topic = 14 to 39 docs and exactly 2 true groups (ecb and ecbplus sub-topic), 50 true groups in all (READ from the fixture).
- PRIMARY ("own window"): held-out topic is its own window (similarity matrix built on its docs only, like the test which is built on its own docs); tuning window = other 24 topics (matrix built on them); threshold = argmax of pooled pairwise F1 over SWEEP [0.01 ... 0.24], tie to smaller (same rule as check script line 109). Applied to the held-out window with the same average-link agglomeration.
- Baseline: headline-only at its own threshold chosen the same way on the same tuning window ("head"); also headline-only at 0.04 and developments at frozen 0.04 ("dev@0.04").
- SENSITIVITY ("shared window"): one 574-doc matrix, held-out and tuning docs are sub-matrices (idf/document frequency sees all train docs, no labels). Not the registered pass test.
- Pooled F1 = micro: sum tp, fp, fn over the 25 folds (pairs only inside the held-out topic), then P, R, F1. Mean of per-fold F1 also in last-run.json.
- Bytes ratio per fold = compact output bytes (T285 definition, INFERRED, title of lowest doc plus sorted person/place entities per group) over bytes of the fold's sentences.
- Paired comparison: per-fold difference d = F1(rule) - F1(head); 95% percentile bootstrap of mean(d) with scipy.stats.bootstrap(n_resamples=10000, method="percentile", random_state=290); second bootstrap of the pooled micro-F1 difference (resample folds with replacement, 10000 draws, numpy default_rng(290), sums counts); Wilcoxon signed-rank on non-zero d.

## Results (PRIMARY, own window)
| | pooled F1 | tp | fp | fn | mean fold F1 | groups out (true 50) |
|---|---|---|---|---|---|---|
| developments, train-chosen thr (the rule) | 0.4449 | 954 | 21 | 2360 | 0.4256 | 213 |
| developments, frozen 0.04 | 0.8578 | 2862 | 497 | 452 | 0.8514 | 63 |
| headline-only, train-chosen thr (=0.04 in all 25 folds) | 0.4897 | 1101 | 82 | 2213 | 0.4578 | 193 |

- Rule minus headline-only pooled: -0.0448. Rule minus frozen rule: -0.4129.
- Folds with rule F1 below headline-only: 14 of 25 (1 equal). Below frozen rule: 25 of 25.
- Thresholds chosen: 0.16 in 25 of 25 folds for developments, 0.04 in 25 of 25 for headline. Stable, but that is weak evidence: each tuning window shares 23 of 24 topics with the others.
- Paired fold difference (rule - head): mean -0.0322, 95% CI [-0.0752, +0.0107], SE 0.0223. Pooled difference -0.0448, 95% CI [-0.0949, +0.0067]. Wilcoxon p = 0.218 (24 non-zero). The interval includes zero and excludes +0.03.
- PASS LINE: FAIL on all three parts (gap >= 0.03: no; above frozen rule: no; at most 3 folds below headline: 14).
- Per-fold table (topic, docs, true groups, rule thr, rule groups, rule F1, dev@0.04 groups and F1, head thr, head groups and F1, bytes ratio rule / head) is in last-run.json and in the table at the end of this file.

## Sensitivity (shared window, same 25 folds)
| | pooled F1 | groups out (true 50) |
|---|---|---|
| rule (thr 0.16 in 25 of 25) | 0.8341 | 64 |
| frozen 0.04 | 0.6790 | 28 |
| headline-only (0.04 in 24 folds, 0.06 in 1) | 0.7743 (frozen 0.04: 0.7807) | 58 |
- Rule minus headline +0.0598 (pooled bootstrap CI [+0.0204, +0.1095]); mean fold diff +0.0726 CI [+0.025, +0.1257]; Wilcoxon p 0.0155; rule above frozen rule by +0.155. Folds below headline: 4 (9 equal). This variant would pass the first two parts and miss the third by one fold (4 > 3), so it also FAILs the registered line as written.

## What this means (INFERRED, from the two variants)
- The threshold is not a property of the data alone: it depends on the window size. 0.16 is the best value for a 550-doc window (the train sweep) and over-splits small single-topic windows (213 groups for 50 true; precision 0.98, recall 0.29). Frozen 0.04 does the opposite on a big window (28 groups for 50 true in the shared view, 3114 false pairs). In single-topic windows frozen 0.04 gives 0.858 and beats both the rule and headline (0.49). So a single global number tuned on train does not transfer across window sizes; the T285 test result (0.8537 at 0.16 on a 206-doc, 10-topic window) sits between the two regimes. Reason is likely the hub filter (df/n <= 0.4) and idf both depending on n (developments_v0.py lines 119-121; READ); the exact mechanism was not isolated.
- Which window the real pipeline sees is not decided by this run. The primary variant was registered as strict leave-one-topic-out and it fails; the shared-window variant is evidence that tuning can help when the window is big and mixed, but it misses the fold-count line.
- Pair-judge model (D77 trigger: rule fails the leave-topic-out dev run): triggered. It would need, per document pair: cosine/idf similarity of headline and of evidence separately (not one blended number), shared-entity count and idf-weighted overlap by type (person, place), window size n and the pair's rank among the doc's neighbours (so the decision is not scale-bound), and length. Training pairs: the 574 train docs give 164,451 pairs in total with a same-event label from the sub-topic (3,314 positive pairs inside topics, from the tp+fn counts above); split by topic for training and dev (the same 25 topic folds), calibrate on dev, no test. Compare it against both the rule and frozen 0.04 per window size.

## READ vs INFERRED
READ: 574 train docs, 25 topics, 2 sub-topics each (fixture, counted by the script); all F1, counts, thresholds, bootstrap intervals (last-run.json, run.log); check script line 109 tie rule; developments_v0 lines 119-121 (idf, hub filter, depend on n).
INFERRED: reading of window-size dependence; compact output and bytes ratio definitions (T285); the pair-judge feature list; 164,451 = 574*573/2 (arithmetic, not run).

## Library facts
- SciPy 1.18.1 (venv). Context7 id /scipy/scipy returned only release notes: stats.bootstrap exists, default method BCa, since 1.10 statistic vectorization is auto-detected from an `axis` parameter. It did not give the signature, so the signature was read by running inspect.signature in the venv: bootstrap(data, statistic, *, n_resamples=9999, batch=None, vectorized=None, paired=False, axis=0, confidence_level=0.95, alternative='two-sided', method='BCa', bootstrap_result=None, rng=None, random_state=None); wilcoxon(x, y=None, zero_method='wilcox', correction=False, alternative='two-sided', method='auto', ...). Used: data=(d,), np.mean, method="percentile", random_state=290 (data as a one-sample tuple of per-fold differences, so pairing is by construction, not by the paired flag). random_state still accepted in this version (signature) but I did not check its deprecation status.
- numpy 2.5.4 (venv): default_rng, percentile used as documented from memory-free basic use; not looked up.

## Did not do
- No test split scoring, no test rerun, no D77 exception spend.
- Did not re-run the 18-minute job a second time to confirm byte-identical output (rule 6); numbers are from one run. The algorithms are deterministic (no sampling except the bootstrap, seeded), but that is not verified.
- Did not isolate why the threshold depends on window size; no hub or idf ablation.
- Did not train or test a pair-judge model, and did not try a window-size-adjusted threshold (that would be tuning after seeing results; not done).
- Did not check whether the bootstrap with only 25 folds is wide in a way that matters for the 0.03 line beyond the intervals reported.
- No ledger write (rules); the caller should record the prediction score: FAIL on the primary line.

## Per-fold table (primary, own window)
| topic | docs | true | rule thr | rule groups | rule F1 | dev@0.04 groups | dev@0.04 F1 | head thr | head groups | head F1 | bytes rule | bytes head |
|--|--|--|--|--|--|--|--|--|--|--|--|--|
|1|39|2|0.16|12|0.4217|2|0.9479|0.04|10|0.4825|0.461|0.469|
|3|20|2|0.16|7|0.4706|2|1.0000|0.04|8|0.4202|0.364|0.372|
|4|24|2|0.16|13|0.2785|4|0.8122|0.04|10|0.3669|0.611|0.528|
|6|20|2|0.16|9|0.3894|3|0.9540|0.04|7|0.5669|0.418|0.312|
|7|21|2|0.16|6|0.6207|2|0.8155|0.04|5|0.6667|0.326|0.328|
|8|19|2|0.16|7|0.5179|2|1.0000|0.04|6|0.4909|0.589|0.559|
|9|23|2|0.16|7|0.4151|3|0.8608|0.04|10|0.3129|0.443|0.610|
|10|21|2|0.16|8|0.4748|4|0.6952|0.04|8|0.5070|0.431|0.406|
|11|16|2|0.16|9|0.2895|3|0.7156|0.04|8|0.2338|0.640|0.624|
|13|33|2|0.16|10|0.3933|2|1.0000|0.04|8|0.5065|0.359|0.304|
|14|21|2|0.16|6|0.5185|3|0.8235|0.04|7|0.6420|0.496|0.495|
|16|14|2|0.16|9|0.2154|2|0.7059|0.04|8|0.2154|0.736|0.688|
|19|25|2|0.16|10|0.3023|2|0.9189|0.04|9|0.4022|0.533|0.588|
|20|15|2|0.16|10|0.1967|4|0.5045|0.04|9|0.0645|0.627|0.629|
|22|23|2|0.16|10|0.3506|2|1.0000|0.04|8|0.4790|0.497|0.435|
|24|26|2|0.16|13|0.2486|2|0.7823|0.04|7|0.3828|0.591|0.453|
|25|26|2|0.16|6|0.6498|1|0.6598|0.04|8|0.5088|0.284|0.332|
|26|24|2|0.16|6|0.6218|2|1.0000|0.04|4|0.9098|0.379|0.359|
|27|28|2|0.16|11|0.2338|4|0.5306|0.04|9|0.3485|0.224|0.225|
|28|25|2|0.16|7|0.6321|2|0.9167|0.04|8|0.4870|0.409|0.439|
|29|24|2|0.16|8|0.5140|3|0.9528|0.04|7|0.4444|0.264|0.300|
|30|27|2|0.16|9|0.3478|3|0.7687|0.04|9|0.4934|0.253|0.263|
|31|25|2|0.16|6|0.7731|2|0.9189|0.04|7|0.6697|0.193|0.241|
|32|19|2|0.16|7|0.3883|2|1.0000|0.04|7|0.3725|0.470|0.483|
|33|16|2|0.16|7|0.3750|2|1.0000|0.04|6|0.4706|0.423|0.403|
