# T294 report: same-event pair judge, leave-one-topic-out, ECB+ TRAIN only

Files here: features.py, pairjudge.py, baselines.py (verbatim copy of T290 leave_topic_out.py, only the output name changed), analyze.py; outputs last-run.json (= run 4), run2/run3-last-run.json, first-run.json, baselines-last-run.json, analysis.json, run.log, baselines.log, pairjudge-final.pkl (2.1 MB). CPU only, no hosted call, no ledger write, no commit, no mm3. The ECB+ test split is never loaded for scoring: features.py reads the fixture through lines 1-92 of simulation/check-developments-ecb.py (line 93 asserted, as T290), keeps `split=="train"` (574 asserted) and deletes the rest. Did not rewrite check-developments-ecb.py or developments_v0.py.

Commands (from this folder, `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B`): `pairjudge.py` (3 min) ; `baselines.py` (about 20 min, heartbeat t294-baselines, finished done) ; `analyze.py > analysis.json`.

## Method (fixed before the run, in the pairjudge.py docstring)
- Features per pair (9), computed with sparse matrices that replicate developments_v0._group lines 105-123; the blended rule similarity equals sim_matrix to 2e-16 on topics 1 and 3 (both designs) and on the 574-doc window.
  cos_title (headline similarity); cos_evt (evidence similarity); sh_person, sh_place (sum of idf of shared hub-filtered persons / places); n (window size); rank_min, rank_max (neighbour rank of j in i's list and i in j's, by the blended rule similarity, ties averaged); len_min, len_max (evidence token counts).
- Model: sklearn RandomForestClassifier(n_estimators=100, max_depth=8, min_samples_leaf=20, class_weight="balanced_subsample", random_state=294, n_jobs=-1). Imbalance (3,314 positive of 164,451 shared pairs) handled by class_weight: each tree re-weights classes by their frequency in its bootstrap sample.
- Training pool per fold (held-out topic excluded): pairs of the shared 574 window with both docs outside the held-out topic, plus the own-window pairs of the 24 other topics (n 14-39), so window size varies. One model per fold serves both designs. The shared 574 window uses document frequencies of all train docs, unlabeled (as T290 sensitivity).
- Cut-off: chosen on training topics only, inner grouped 4-fold (topic index mod 4) out-of-fold probabilities, each training topic clustered, pick p in 0.05..0.95 (step 0.05) maximising pooled micro F1, ties to higher p; a separate p per design. Grouping = developments_v0._agglo (same routine T290 used, average link, S = probability, merge while mean >= p; identical to average linkage on 1-p with cut 1-p). I did not use scikit-learn AgglomerativeClustering.
- Scoring identical to T290: pairs inside the held-out topic, pooled micro F1 over 25 folds, 50 true groups. Designs: own window (held-out topic features from its own docs), shared matrix (held-out features from the 574-doc window).
- Paired bootstrap: model minus best baseline (highest pooled of rule, frozen 0.04, headline-only), resampling the 25 folds with replacement 10,000 times (numpy default_rng(294)), pooled micro-F1 difference, percentile 95% interval; second interval for mean per-fold F1 difference with scipy.stats.bootstrap(method="percentile", random_state=294) (signature read by inspect in the venv; same call as T290); Wilcoxon on the non-zero fold differences. Gate uses the pooled interval.

## Results
Baselines recomputed once (baselines.py): all pooled F1, tp/fp/fn and every per-fold row equal T290 (analysis.json baselines_match_T290, all true).

| design | model | rule (thr 0.16) | headline-only | frozen 0.04 rule |
|--|--|--|--|--|
| shared matrix, pooled F1 | 0.8049 | 0.8341 | 0.7743 | 0.6790 |
| shared, groups out (true 50) | 59 | 64 | 58 | 28 |
| own window, pooled F1 | 0.7578 | 0.4449 | 0.4897 | 0.8578 |
| own window, groups out | 42 | 213 | 193 | 63 |

| | shared | own |
|--|--|--|
| best baseline | rule 0.8341 | frozen 0.8578 |
| model minus best, pooled | -0.0292 | -0.1000 |
| pooled bootstrap 95% | [-0.0640, +0.0007] | [-0.1675, -0.0274] |
| mean fold difference 95% | [-0.0594, +0.0185] (mean -0.0168) | [-0.1043, -0.0004] (mean -0.0509) |
| Wilcoxon p | 0.685 | 0.099 |
| folds model below headline-only | 5 | 1 |
| folds model below best baseline | 6 | 12 |
| folds below rule / frozen | 6 / 3 | 0 / 12 |
| chosen p (counts) | 0.8 x8, 0.7 x9, 0.75 x6, 0.6, 0.65 | 0.85 x22, 0.9 x3 |

GATE (card acceptance, shared matrix: model >= rule + 0.03 with paired interval above 0): FAIL (gap -0.029, interval includes 0 and sits below +0.03). Own window is reported, not gating: the model (0.7578) beats the rule (0.4449) and headline-only (0.4897) by wide margins with 0 folds below the rule, but stays 0.10 under the frozen 0.04 rule (0.8578). Per-fold F1 for both designs: last-run.json rows.
Prediction L4366: shared line MISS (predicted +0.03 or more; got -0.029). Own window: predicted tie within 0.03 with the frozen rule; got -0.10, also below the prediction (model clearly worse than frozen).
Cost: final model on all 25 topics, 100 trees, 26,164 nodes, 2,125,455 bytes pickled; inference 1.15 microseconds per pair (20 cores) and 2.15 microseconds per pair (1 thread) for predict_proba over 20,000 pairs, features excluded; fit about 2.6 s per fold. Feature building for the 574-doc window took about 1-2 s (sparse).
Feature importances (impurity, mean over 25 fold models; final-model values in last-run.json): rank_min 0.354, rank_max 0.323, cos_evt 0.132, n 0.074, cos_title 0.058, sh_person 0.052, len_max 0.004, len_min 0.003, sh_place 0.001. INFERRED: the model relies mostly on neighbour rank (a window-relative signal) and evidence similarity; place overlap and length add almost nothing.

## Determinism note (a defect I found and fixed, disclosed)
First two runs differed in 3 shared folds (pooled shared 0.8049 vs 0.8017; own identical 0.7578). Cause INFERRED: iterating a Python set of strings (hash-randomised) when building the entity matrix changed float summation order at 1e-16, which flipped ties. Fix: `sorted(set(S))` in features.py `_cast`. Runs 3 and 4 are byte-identical in all rows (checked) and equal run 1 for own and shared pooled values (0.7578, 0.8049). No model, feature, grid or gate changed after seeing results. Run 2 (0.8017) is kept as run2-last-run.json; it does not change the verdict.

## READ vs INFERRED
READ: all numbers above (last-run.json, baselines-last-run.json, analysis.json); T290 baselines (L4360); D77 (L4304); prediction (L4366); 164,451 pairs and 3,314 positives asserted in the script.
INFERRED: reading of feature importances; hash-order cause of the nondeterminism (fix removed it, mechanism not isolated); why the shared-matrix model trails the rule (rank and window-size features are partly learned from the 574 window; a single model has to serve both window shapes).

## Library facts
- scikit-learn 1.9.1 in the venv. Context7 /websites/scikit-learn_stable (one query): RandomForestClassifier has n_estimators, class_weight ({"balanced","balanced_subsample"}, dict), n_jobs, random_state, feature_importances_ (impurity-based). Version served by Context7 not stated; max_depth and min_samples_leaf and the defaults were confirmed by running inspect.signature and constructing the model with these arguments in the venv.
- AgglomerativeClustering not used (T290 earlier Context7 check: metric='precomputed', affinity= raises TypeError); developments_v0._agglo used instead.
- scipy 1.18.1 stats.bootstrap signature by inspect (analysis.json); percentile method and random_state as T290. Context7 gave only release notes for it in T290; not re-queried.

## Did not do
- No ECB+ test scoring or loading of its labels. No cut-off or hyper-parameter search beyond the registered grid; no other model class (gradient boosting, logistic). No separate models per window design (one model serves both, with n as feature). No calibration step beyond the cut-off. No window-shape-aware rule (L4366 says that is the next move after a miss). No ledger write (caller records the score of L4366: shared line MISS). Per-pair inference time excludes feature computation.
