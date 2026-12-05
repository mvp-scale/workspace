# INV: files with all 328 engine questions answered (2026-12-05, [S2])

Script `scripts/inv_labels.py`. Dates are `items.published` in the news queue by id; ids not in the queue have no date. Other folders under `data/` were not searched.

| File | Rows | Ids | Not in the 1,736 | Dated | First | Last | Dated 10-20 or later | Teacher |
|---|---|---|---|---|---|---|---|---|
| data/clef-labels/c1.jsonl | 566 | 566 | 566 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/kaggle_pilot2_train.jsonl | 31 | 31 | 31 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/pilot50.jsonl | 50 | 50 | 50 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/pilot_w4.jsonl | 50 | 50 | 50 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/pilot_w8.jsonl | 50 | 50 | 50 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/pilots_train.jsonl | 100 | 100 | 100 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/r1_local.jsonl | 498 | 498 | 498 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/r1b.jsonl | 499 | 499 | 499 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/r3.jsonl | 2000 | 2000 | 2000 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/r5.jsonl | 2998 | 2998 | 2998 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/test.jsonl | 2000 | 2000 | 2000 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/test_2step300.jsonl | 294 | 294 | 294 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/test_2step300_metablocks.jsonl | 147 | 147 | 147 | 0 | - | - | 0 | clef-flash-q4km |
| data/clef-labels/test_fast300.jsonl | 300 | 300 | 300 | 0 | - | - | 0 | clef-nvfp4-two-step-v2 |
| data/clef-labels/test_noraw_partial.jsonl | 169 | 169 | 169 | 0 | - | - | 0 | clef-flash-q4km |
| data/newsreader/labels/clef-q4km-ext.jsonl | 752 | 752 | 752 | 752 | 2025-09-17 | 2026-11-05 | 750 | clef-flash-q4km |
| data/newsreader/labels/clef-q4km.jsonl | 1736 | 1736 | 0 | 1736 | 2025-12-02 | 2026-10-19 | 0 | clef-flash-q4km |
| data/trainset/jclef.jsonl | 500 | 500 | 500 | 0 | - | - | 0 | clef-flash-q4km |
| data/trainset/loop1.jsonl | 997 | 997 | 997 | 0 | - | - | 0 | jev |
| data/trainset/loop2.jsonl | 997 | 997 | 997 | 0 | - | - | 0 | jev |
| data/trainset/loop3.jsonl | 1002 | 1002 | 1002 | 0 | - | - | 0 | jev |
| data/trainset/loop4.jsonl | 899 | 899 | 899 | 0 | - | - | 0 | jev |
| data/trainset/loop5.jsonl | 420 | 420 | 420 | 0 | - | - | 0 | jev |
| data/trainset/night1.jsonl | 10000 | 10000 | 10000 | 0 | - | - | 0 | jev |
| data/trainset/pilot1.jsonl | 1000 | 1000 | 1000 | 0 | - | - | 0 | jev |
| data/trainset/round1.jsonl | 1000 | 1000 | 1000 | 0 | - | - | 0 | jev |
| data/trainset/round2.jsonl | 998 | 998 | 998 | 0 | - | - | 0 | jev |
| data/trainset/smoke2.jsonl | 25 | 25 | 25 | 0 | - | - | 0 | jev |
| data/trainset/testA.jsonl | 9997 | 9997 | 9997 | 0 | - | - | 0 | jev |

Searched, without a full 328-question row:

- data/clef-labels/c1_in.jsonl: 2000 lines, no row with all 328 questions
- data/clef-labels/country_in.jsonl: 1199 lines, no row with all 328 questions
- data/clef-labels/prelabelled2_in.jsonl: 13868 lines, no row with all 328 questions
- data/clef-labels/prelabelled_in.jsonl: 18906 lines, no row with all 328 questions
- data/clef-labels/r1_kaggle_in.jsonl: 500 lines, no row with all 328 questions
- data/clef-labels/r1_local_in.jsonl: 500 lines, no row with all 328 questions
- data/clef-labels/r3_in.jsonl: 2000 lines, no row with all 328 questions
- data/clef-labels/r5_in.jsonl: 3000 lines, no row with all 328 questions
- data/clef-labels/r5_in_v1.jsonl: 3000 lines, no row with all 328 questions
- data/clef-labels/test300_in.jsonl: 300 lines, no row with all 328 questions
- data/clef-labels/test_fast300_in.jsonl: 300 lines, no row with all 328 questions
- data/clef-labels/test_in.jsonl: 2000 lines, no row with all 328 questions
- data/clef-labels/train_in.jsonl: 6000 lines, no row with all 328 questions
- data/jury/J/select.jsonl: 500 lines, no row with all 328 questions
- data/jury/pilot50/country-script-v2.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/country-script.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/haiku-ids.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/haiku-open-topics.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/haiku.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/jev-impact.jsonl: 56 lines, no row with all 328 questions
- data/jury/pilot50/jev.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/significance.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/sonnet-ids.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/sonnet-impact.jsonl: 56 lines, no row with all 328 questions
- data/jury/pilot50/sonnet.jsonl: 50 lines, no row with all 328 questions
- data/jury/pilot50/stories.jsonl: 50 lines, no row with all 328 questions
- data/newsreader/labels/calibration-1000.jsonl: 1000 lines, no row with all 328 questions
- data/newsreader/labels/clef-q4km-w3.jsonl: 880 lines, no row with all 328 questions
- data/newsreader/labels/full-read-100.jsonl: 100 lines, no row with all 328 questions
- data/newsreader/labels/full-read-run1.jsonl: 70 lines, no row with all 328 questions
- data/newsreader/labels/full-read-run2-merged.jsonl: 100 lines, no row with all 328 questions
- data/newsreader/labels/jev-engine-stored.jsonl: 1736 lines, no row with all 328 questions
- data/newsreader/labels/mnds-gold-1352.jsonl: 1352 lines, no row with all 328 questions
- data/newsreader/labels/onepass-pilot-b.jsonl: 40 lines, no row with all 328 questions
- data/newsreader/labels/onepass-pilot.jsonl: 40 lines, no row with all 328 questions
- data/newsreader/labels/t135_ls_sample.jsonl: 60 lines, no row with all 328 questions
- data/newsreader/labels/t144_ids.jsonl: 1600 lines, no row with all 328 questions
- data/newsreader/labels/t144_read.jsonl: 1600 lines, no row with all 328 questions
- data/trainset/kt-wiki-fam2.jsonl: 50 lines, no row with all 328 questions
- data/trainset/kt-wiki.jsonl: 550 lines, no row with all 328 questions
- data/trainset/length-curve.jsonl: 300 lines, no row with all 328 questions
- data/trainset/length-long.jsonl: 300 lines, no row with all 328 questions
- data/trainset/length-test.jsonl: 300 lines, no row with all 328 questions
