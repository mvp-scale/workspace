# Blind check: HAIKU path check (2026-12-12)

Read-only. No ledger writes, no commits, no model runs, no MM3 calls. Counts and ids only.
Session: [H1] (Haiku 5.5). Digit from the task label; `~/.claude/settings.json` has no `effortLevel` key, so the configured default is unconfirmed.

## Claims

1. **SUPPORTED, with one detail.** `simulation/fixtures/knowledge/ecbplus-docs.json`: 780 documents (574 train, 206 test). Test has 10 topics and 20 sub-topics; all documents have 70 sub-topics. Median 2 sentences per document (mean 1.92). Median text bytes 219, mean 247 (sentence text only; the file's JSON wrapper makes it about 545 / 581 bytes per record). The claim of "about 285 bytes" is not reproduced: the figure is 219 median / 247 mean, so the claim is WRONG on the number (the rest holds: each document is mention sentences, not a full article).

2. **SUPPORTED on the text, numbers not re-run.** L3020 reports developments F1 0.6357 at 11 clusters and headline-only 0.7776 at 27 clusters (frozen thr 0.04). Train-tuned thr 0.16 gives 0.8537 on test. The script (`simulation/check-developments-ecb.py`, line 109) picks the threshold as the argmax of the train sweep over [0.01 ... 0.24] on the train split only, and the test is scored once at that value. L3043 gives the headline-only 0.7776 as the frozen baseline for B3. I did not re-run the script (it reads a scratch parquet path and writes output).

3. **4 scorings, nearer 4 than 5.** Distinct developments-vs-ECB+ scoring notes: L3020 (B1), L3039 (B2-run), L3041 (B3 try 1), L3043 (B3 try 2). The predictions (L3018, L3024, L3038, L3040, L3042) are not scores. A separate fact-join run on the ECB+ test split is at L2953 and L2956 (fact-join, not developments); if counted, the total is 5 or 6. Note: L3043 says "ECB+ test scored once" for its own try, but each try is a separate score of the test.

4. **WRONG (not reproduced in window 107).** `demo/mockups/structure-live/runs-e2e-107/` contains only `trace/` (72 files, 32.8 MB). It has 54 article files `trace/a/0..53.json`. Summed `article_line` + `text` bytes = 145,184 (not 159,835). The claims stage `claims_v1` in `trace/run.json` shows `ran: 0, deferred: 54`, so window 107 holds no claims output. The figure 1,282 does not appear as a claim count in any file I opened; the only "1282" hit is the file name `runs-v7/trace/a/1282.json`. Bytes of derived files are the rest of `a/*.json` (2,413,809 total minus the text fields, which also include `stages_full`).

5. **SUPPORTED for bullets and days; UNSURE for stories.** `data/anchors/current_events/`: 23 date files (2025-01-12 to 2026-11-19), 737 bullets total. "39 stories spanning 2+ days" cannot be checked: the files have no story id, and I did not define a grouping rule.

6. **SUPPORTED.** `newsreader/nr/serve.py` line 14: `KEEP_DAYS = float(os.environ.get("NR_KEEP_DAYS", "7"))`. Documented in `newsreader/README.md` lines 12 and 38.

7. **PARTLY SUPPORTED, partly UNSURE.** The sealed window 107 files `trace/slow_consolidate/consolidated.json` and `truth.json` contain the literal placeholder text `"<out>/ticks.jsonl"`, not a real folder path. The claim that 908 resource edges carry the output path is about the window 102 replay scratch folders (`/tmp/.../scratchpad/sc102*`), which I did not open, so it is UNSURE. The foundation-map text also says `knowledge.json`, `resource_state.json` and `ticks.jsonl` were equal between runs 1 and 2, while 6 of 8 files differed, which needs a check of which 8 files are compared.

## Summary (4 lines)
1. Fixture: 780 docs (206 test, 10 topics, 20 test sub-topics); median text 219 bytes, 2 sentences, so mention sentences, not articles; the "285 bytes" figure is wrong.
2. L3020/L3043 figures and the train-tuned threshold 0.16 (argmax on train only) are supported by the script; numbers not re-run.
3. Developments scored on ECB+ test 4 times (L3020, L3039, L3041, L3043); 5 to 6 if the fact-join run is counted.
4. Window 107: article text 145,184 bytes (not 159,835); claims stage ran 0 of 54; the 1,282 claims figure is not found there. Wikipedia bullets 737 / 23 days supported; "39 multi-day stories" UNSURE; NR_KEEP_DAYS default 7 confirmed in `newsreader/nr/serve.py`.
