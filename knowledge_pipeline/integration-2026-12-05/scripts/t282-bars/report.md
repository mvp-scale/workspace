# T282 judge, baseline and bar per reader (builder report, no reader scored)
Builder session [S3] (digit not confirmed). All numbers come from one command (run from /workspace):
`CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t282-bars/build_bars.py` (writes bars.json; re-run once, md5 identical abbf554f...). Bar = p + 2 x sqrt(p(1-p)/n), p = share of the most common label in the judge's own labels.

| Reader (judges.tsv row) | Result | Judge and what it labels | n | Licence (as the table states) | Baseline p | SE | Bar |
|---|---|---|---|---|---|---|---|
| 1 condition dial head | REASON | SENTiVENT labels direction of change on finance text only | - | annotations CC BY 4.0; news text excluded; scoring only | - | - | - |
| 2 pulse kind heads | FULL for job_security only | SENTiVENT sentences (train+validation+test): does the sentence carry an Employment event | 6883 (5475+681+727) | annotations CC BY 4.0; scoring only | 0.9707 (no Employment event, 6681; 202 have one) | 0.0020 | 0.9747 |
| 3 biodiversity_loss direction head | REASON | no outside set | - | unknown | - | - | - |
| 4 condition presence head | REASON | MAVEN-FACT labels event factuality, not the conditions | - | unknown | - | - | - |
| 5 story type head | FULL for half | CheckThat subjectivity gold_T30.json: SUBJ (proxy for opinion) vs OBJ (proxy for happened) | 2076 | CC BY-NC-SA 4.0 (non-commercial) | 0.6411 (OBJ 1331; SUBJ 745) | 0.0105 | 0.6622 |
| 6 topic head | FULL | MN-DS IPTC level-1 topic, DEV slice of the T274 freeze | 1084 | labels CC BY 4.0 per kit/live/loop_permissions.json:53; article-text terms unconfirmed; scoring only | 0.1614 (society, 175) | 0.0112 | 0.1838 |
| 7 trait heads (51) | REASON | none named | - | unknown | - | - | - |

## Reasons (plain words)
- Dial head: the judge says only whether a change went up or down on finance text. It says nothing about which dial fires or whether a condition is present (judges.tsv row 1; field_crosswalk_v0.csv truth_caveat). Covered: direction of change, 14 v0 rows, 0 in v1. Never measured: the dial value, presence, non-finance text. Written reason: the dial reader outputs dial values, and the only judge on disk labels direction of change, so the dial has NO judge; no bar is written for it and it is never scored until a judge for dial values exists.
- Biodiversity direction: no outside set (judges.tsv row 3). Never measured.
- Condition presence: MAVEN-FACT says whether an event is factual; that is a different question from "is this condition present". valid.jsonl on disk has 710 documents (bars.json key n_of_judge_set_on_disk, printed by build_bars.py); NOT used, no baseline written. No licence file on disk. Never measured.
- Traits: judges.tsv row 7 names no judge. Never measured (all 51).

## Partial rows, what is and is not covered
- Pulse: only job_security is covered. Never measured: air_pollution, biodiversity_loss, civil_unrest, cyber_insecurity, disruption. The measure "any Employment event in the sentence" is MY WORKING DEFINITION (INFERRED from judges.tsv row 2 and s04p_proxy.py:76, which maps job_security up to Employment/Start). The owner should confirm or narrow it BEFORE any run. The bar is high (0.9747) because 97 percent of sentences have no Employment event, so a sentence-level score needs a better measure than plain accuracy (precision and recall on the 202). I did not choose that; flagged.
- Story type: SUBJ/OBJ covers happened and opinion as a proxy only. announced and forecast: never measured. Subjectivity is not story type. The 2076 equals the four TSV splits added (830+462+484+300), counts in bars.json. MAVEN-FACT not used.
- Topic: split used is DEV (dev.ids, 1084 lines), NOT SEAL-A and NOT SEAL-B; I opened only dev.ids and never the seal files. Label = category_level_1 of the first train.jsonl row with that data_id. Cross-check: n 1084 and society 0.1614 equal scripts/t274-freeze/report.md:17. The label rule (first row per data_id) follows freeze_t274.py:41. Thin DEV topics: economy 6, lifestyle 3, arts 3, weather 1 (t274-freeze/report.md:18). Text terms unconfirmed, 2019 only.

## Command per number
- n 6883 and 6681/202: build_bars.py, sentivent block; the 6883 equals release_row_counts.json sentivent_unified_sentence 5475+681+727.
- n 2076, OBJ 1331: `python3 -I -B -c "import json,collections;print(collections.Counter(json.load(open('/workspace/data/anchors/checkthat_subj/gold_T30.json')).values()))"` printed OBJ 1331, SUBJ 745 (re-run once, matches).
- n 1084, society 175: build_bars.py, MN-DS block (matches the freeze report).
- p, SE, bar: arithmetic in build_bars.py function base().

## NOT done
- No reader scored; no ledger write; no commit; no service; no hosted model; no MM3; no GPU.
- Context7 not called: no third-party library behaviour was claimed (standard library json, csv, collections, math only).
- seal-a.ids and seal-b.ids not opened. No article text copied or printed.
- Did not verify any licence beyond the table text (CheckThat licence file LICENSE_by-nc-sa-4.0.txt exists on disk; SENTiVENT LICENCE.txt read; MN-DS terms not checked).
- Pulse measure is my definition, not an owner-fixed one. No accuracy-vs-bar design for the 97 percent imbalance was decided.
- Not run through the ledger, so the baselines are not yet "in the ledger before any run" (acceptance step 2 stays with the main session).
