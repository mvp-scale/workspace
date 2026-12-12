# T152 clean-slice check: MN-DS items never used in a scored run

Read-only, CPU only, counts and ids only, no ledger write, no hosted call.
Script: `clean_slice.py`, output `result.json`. Run:
`CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t152-clean-slice/clean_slice.py`
Marks: READ = read from a file or ledger line named; INFERRED = my reasoning or reproduction.

## Answer in one line
YES at the pooled level (about 1,200 answered expected per half). Per topic: 11 of 17 topics reach 30 answered per half, 6 do not. If the 20% publisher test split of `tools_to_training.py` is also treated as used, the counts are the same (11 of 17). A strictly publisher-clean slice does not exist (13 items).

## (1) Files and ledger lines that define each used set
Item id as the scorer defines it: READ `/workspace/data/anchors/mn_ds/items_*.jsonl` field `id`. Forms: `mn:<data_id>` (T28), `mn2:<rowpos>:<data_id>` (T28b, L755), `mn3:<data_id>` (fresh), `mn4:<data_id>` (fresh2). The last number is `data_id` in `train.jsonl` (READ: all 1700, 1600, 1569 and 1373 lines match a `train.jsonl` data_id; INFERRED: I use `data_id` as the join key). `train.jsonl` has 10,917 rows and 10,491 distinct data_id (READ).

| Set | Defined by | Distinct ids |
|---|---|---|
| T28 | `items_T28.jsonl`, `gold_T28.json`, `gold_T28_clean.json` (1,676 clean; landing_calibrate.py:1) | 1,688 |
| T28b | `items_T28b.jsonl`, `gold_T28b.json`; L755 (seed 20261105, 100 per other category, rows not in T28) | 1,600 |
| fresh | `items_fresh.jsonl`, `gold_fresh.json` (teacher_ceiling.py:6, m1_fresh_slice.py) | 1,545 |
| fresh2 | `items_fresh2.jsonl`, `gold_fresh2.json`; L1209 (1,352 distinct of 1,373 lines) | 1,352 |
| topic_loop_split_v1 | `projects/world-state/specs/topic_loop_split_v1.json` (train 4,103, select 880, confirm 872; L2754; ids are mn2 ids over T28 clean, T28b, fresh, fresh2) | 5,855 |
| seed 20261105 draw, 100 per category from filtered `train.jsonl` | fulltext_fixed.py, fulltext_topic.py, topic_gate_fulltext.py, sparse_topic_human.py, variants_build.py ("L995 sample") | 1,592 |
| analyze.py | seed 20261106, N from argv (default 100; run N not recorded, I took the union of 100 and 200) | 200 |
| golden_export.py | seed 20261107, N default 200 (`runs/pulse/golden/articles.jsonl` has 200 lines) | 200 |
| tools_to_training.py (scored held-out) | 20% of rows by publisher, seed 20261107 | 2,210 |

Reproduction of the seeded draws is INFERRED (same filters and seeds as the scripts, not their saved id lists, except golden N=200).
Union of all except tools_to_training: 6,689 data_id (INFERRED, `U_core`). With tools_to_training test: 7,507.
The T28/T28b/fresh/fresh2 and split sets overlap each other, so the union is smaller than the sum.
L2750 (READ) also says fresh2 repeats 18-25 T28 items by title/body prefix and was used to choose lines and wordings.
Not counted as scored: domain_feats.py, harvest_score.py, trackD_prep.py and the 80% fit side of tools_to_training.py read all or most of `train.jsonl` as features or training, with no MN-DS score on those rows (READ code). If you treat training-side use as disqualifying, the clean slice is much smaller, so decide that first.
Scorer definition of a duplicate, READ in split rule: id plus title60 plus body200 prefix. I applied "same title (first 60 chars, lowercase, spaces collapsed) or same first 200 chars of body as a used row" to the remainder (INFERRED normalisation).

## (2) Never-used remainder, per IPTC level-1 topic
Eligible row: non-empty title and content. Column A = item-clean remainder after removing U_core and its title/body duplicates (3,741 items). Column B = also removing the tools_to_training test publishers (2,949 items).

| Topic | A | B |
|---|---|---|
| society | 594 | 461 |
| human interest | 481 | 331 |
| politics | 412 | 348 |
| sport | 388 | 274 |
| conflict, war and peace | 328 | 301 |
| science and technology | 312 | 255 |
| religion and belief | 311 | 250 |
| health | 244 | 195 |
| labour | 178 | 152 |
| environment | 147 | 113 |
| education | 145 | 119 |
| crime, law and justice | 74 | 61 |
| disaster, accident and emergency incident | 73 | 48 |
| economy, business and finance | 18 | 15 |
| arts, culture, entertainment and media | 14 | 11 |
| weather | 12 | 9 |
| lifestyle and leisure | 10 | 6 |

## (3) Expected answered per half
Answered rate used: 238 answered of 372 held-out = 0.640 (READ L3675, the registered reader = re-ranker plus calibrated line 633, `scripts/gates-t214/results_t214.json`; same coverage 64.4% out of fold in L3670). Answered = `pm >= line` in score_t214.py, where pm = floor(1000 x calibrated p) (READ score_t214.py; the older landing line is 757 in `landing_calibration_v1.json`, not the one used here). Split 50/50 gives n/2 per half, answered = n/2 x 0.64 (INFERRED; the rate is a pooled figure, per-topic rates differ and are not on disk for these items; the confirm half was 104 answered at 0.750 precision, L3675).
Expected answered per half (column A / column B), for topics at or above 30 in both columns: society 190/147, human interest 154/106, politics 132/111, sport 124/88, science and technology 100/81, conflict 105/96, religion 99/80, health 78/62, labour 57/49, environment 47/36, education 46/38.
Below 30 in A: crime 24, disaster 23, economy 6, arts 5, weather 4, lifestyle 3.
Pooled: about 1,870 items per half in A, about 1,200 expected answered.

## (4) Yes or no
- Pooled across topics: YES (about 1,200 answered per half).
- Every topic: NO. 11 of 17 topics reach 30 expected answered per half (A and B); 6 topics fall short: crime (24/19), disaster (23/15), economy, arts, weather, lifestyle (all under 6).
- Strict publisher-clean variant (drop any publisher in the 200 split publishers): 13 items in 7 topics, 0 topics reach 30. So cleanliness here is item-level only: the remainder shares publishers with the re-ranker's training split (INFERRED: the split train covers 144 of 200 publishers, `topic_loop_split_v1.json`).
- A precision-0.90 cut-off with at least 30 answered per half needs the answered count after the cut-off is raised. At the 0.64 rate, the cut-off will answer fewer than that, so the 11-topic result is a ceiling (INFERRED).

## (5) Licence and label origin on disk
- `/workspace/data/anchors/mn_ds/` holds 10 files (gold_*, items_*, train.jsonl). No README, LICENSE, manifest or notice: licence text on disk is NOT ON DISK there. Other anchors have them (checkthat_subj/LICENSE_by-nc-sa-4.0.txt, carb/LICENSE, sentivent/LICENSE; current_events and wikidata_cache have a MANIFEST.json), not MN-DS.
- Human-assigned labels: NOT ON DISK. `train.jsonl` has fields `category_level_1` and `category_level_2` with no annotator field. The ledger says "human labels" (L1209) and "public CC BY 4.0 labels" (L2753: Zenodo record 7394851, DOI 10.5281/zenodo.7394850, MaRDI mirror says CC-BY 4.0, LICENSE_DATA.txt), from a Haiku read of the primary source. READ only in the ledger, not in a file next to the data. L2753 also says the origin and terms of the article texts are NOT CONFIRMED (paper data statement unreadable: MDPI 403).
