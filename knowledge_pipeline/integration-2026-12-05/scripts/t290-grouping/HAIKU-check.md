# T290 blind check (Haiku, counts only)

Sources: last-run.json (25 folds, primary "own" window; "shared" sensitivity block), run.log (per-fold lines and the shared summary), report.md, leave_topic_out.py. Nothing re-run. Pooled F1 recomputed from per-fold tp, fp, fn summed over folds (micro).

## Checks

1. SUPPORTED. Recomputed pooled micro F1:
   - developments rule, thr 0.16: tp 954, fp 21, fn 2360, F1 0.4449.
   - headline-only, own thr 0.04: tp 1101, fp 82, fn 2213, F1 0.4897.
   - rule at frozen 0.04: tp 2862, fp 497, fn 452, F1 0.8578.
2. SUPPORTED. Folds with per-fold F1(rule) < F1(headline-only): 14 of 25 (one fold is an exact tie).
3. SUPPORTED. Rule thr is 0.16 in all 25 folds; headline-only thr is 0.04 in all 25 folds.
4. SUPPORTED. Groups summed over folds: rule 213, headline-only 193, frozen-0.04 rule 63. True groups summed over folds: 50 (2 per topic).
5. SUPPORTED (the block is in the file). The shared-window summary is in run.log line 52 and last-run.json has a "shared" key. Pooled F1: rule 0.8341, headline-only 0.7743. Rule is below headline-only in 4 folds (checked by hand from the per-fold lines: folds 5, 9, 10, 13).
6. Train-only, as far as the script goes. leave_topic_out.py filters `split == "train"` (line 21) and asserts 574 train docs with no other split (line 22). The only "test" mentions are in the docstring (line 1) and a guard on line 15 that checks line 93 is the start of test scoring and that the script stops before it. No test ids are read or scored. Caveat: the fixture file read by the exec'd lines 1-92 of check-developments-ecb.py is built from both train and test parquet (make_fixture, lines 17-18), so test docs are loaded into memory but not used.

## Window question (from the script)

- Own window: each fold builds a separate matrix for the held-out topic alone (`sim_matrix(hd, w)`, leave_topic_out.py line 56), and the tuning window is a separate matrix built on the other 24 topics (`sim_matrix(rd, w)`). Idf and the hub filter come from the docs passed in (sim_matrix calls DV._group on that doc set).
- Shared window: one 574-doc matrix (`FS`, line 50) and each fold takes sub-matrices of it (line 58), so idf and hub use all train docs.

Verdict on the brief: all six numbers and claims are SUPPORTED. No WRONG or UNSURE items.

Not written to the ledger, no models or mm3 run, no commit.
