# T294 blind check (Haiku, read-only, counts only)

Scope: recomputed from per-fold tp/fp/fn/groups/f1 in last-run.json, analysis.json, baselines-last-run.json and ../t290-grouping/last-run.json. Nothing run, nothing written except this file. Session effort level: not found (no `effortLevel` key in ~/.claude/settings.json), so the digit is unknown.

## Verdicts

1. Shared-matrix pooled micro F1: SUPPORTED. Model 2932/1039/382 gives 0.8049. Rule 2947/805/367 gives 0.8341. Headline 2950/1356/364 gives 0.7743. Gap model minus rule -0.0292 (reported -0.029).
2. Own-window pooled micro F1: SUPPORTED. Model 3006/1613/308 gives 0.7578. Rule 954/21/2360 gives 0.4449. Headline 1101/82/2213 gives 0.4897. Frozen 0.04 rule 2862/497/452 gives 0.8578. Gap model minus frozen -0.1000.
3. Folds below: SUPPORTED. Shared, model below headline in 5 folds (1, 11, 13, 14, 19). Own, model below headline in 1 fold (7). Own, model below rule in 0 folds. Note: 8 shared folds tie the headline exactly (4, 6, 7, 9, 10, 25, 26, 27) and are not counted as below.
4. Groups out: SUPPORTED. Shared: model 59, rule 64, headline 58, frozen 28. Own: model 42. True groups 50 in both designs. Pooled group sums from the per-fold rows agree.
5. Baselines versus T290: SUPPORTED. I compared all 25 folds for rule, dev_frozen, head and head_frozen in both designs (200 rows) on thr, groups, tp, fp, fn and f1, comparing baselines-last-run.json with ../t290-grouping/last-run.json. 0 rows differ. Note: analysis.json carries only a pooled equality flag (baselines_match_T290); the per-fold check here is my own.
6. Test split: PARTLY WRONG as worded. The test split is never scored or used: features.py execs only lines 1-92 of simulation/check-developments-ecb.py (line 93 is where test scoring starts, asserted), keeps only `split == "train"` (line 28, 574 asserted) and deletes `F["docs"]` (line 30). Grep for "test" in features.py finds only the docstring (line 1). analyze.py has no match. BUT the test docs are loaded into memory: simulation/check-developments-ecb.py line 35, `F = json.load(open(FIX))`, reads every doc including test before features.py filters them. So "never loads" is inaccurate; "never scored or used" is accurate.
7. `sorted(set(S))`: found at features.py line 46, inside `_cast` (entity matrix build). It changes the order in which entries are inserted into the sparse matrix, which changes column numbering (vocab.setdefault order) and float summation order. Each entry value is unchanged, and set elements are unique, so no duplicate sums are involved. The report says runs 3 and 4 match run 1 after the change. I did not re-run to confirm. The hash-order explanation for the earlier nondeterminism is INFERRED in the report.

Frozen 0.04 rule, SHARED design, pooled F1: 0.6790 (tp 3304, fp 3114, fn 10). Reported in analysis.json (baselines_match_T290.shared/dev_frozen) and in the T290 summary. Recomputed: 0.6790.
