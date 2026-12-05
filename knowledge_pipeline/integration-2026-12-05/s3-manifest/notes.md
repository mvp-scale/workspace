# S3M: step-3 sample manifest (S-0003, C-0011). Ids and numbers only; no labels claimed, no rater.
Command: `cd knowledge_pipeline/integration-2026-12-05/s3-manifest && python3 -I build.py` (seed 20261205). Files: manifest.tsv, counts.json.
Rows: 826 on 596 stories. student-positive 151, clef-positive (both rules) 244, rule-disagreement 131 (these two split "Clef-positive under either rule"), negative-sample 300 (one row per story, key `*`).
Certainty stories 296 (269 Clef-positive on any of 16 keys + 27 student-only), prob 1. Negative pool 584; 300 drawn in 4 bands of max student p (taken/size: 59/59, 80/87, 80/146, 81/292).
Per key, stories as student-pos / Clef either / disagree / student-or-Clef:
civil_liberties|down 5/29/11/29; health_risk|down -/4/4/4; health_risk|up 14/32/16/35; inequality|down -/4/0/4
inequality|up 4/25/8/28; job_security|down 0/15/2/15; job_security|up -/2/2/2; pay_growth|down -/7/1/7
pay_growth|up -/3/1/3; prices|up 43/66/11/80; private_debt|down -/0/0/0; private_debt|up -/3/2/3
public_service_quality|down 19/42/20/50; public_service_quality|up -/6/6/6; social_division|up 52/79/31/100; trust_institutions|down 14/58/16/65
Keys at >=100 student-or-Clef: 1 of 16 (social_division|up, exactly 100).
R-0237 depends on the "student-positive" definition: if it were each key's top 100 by score instead, 8 keys pass 100 by construction (531 stories before negatives). The p>=0.5 cut is the default, but it was chosen after an exploratory count had shown its per-key student counts: not blind.
Deviations:
1. ~100 student positives per key is not met: student covers 8 of 16 keys; at its untuned p>=0.5 cut it gives 0-52. No operating threshold is on record. Column student_rank_in_key allows a top-100 redraw.
2. Pool is the 880 with both label rules and student scores, not 880 + 1,262. clef-q4km.jsonl now has 1,736 (856 lack the definition wording and student scores); engine-rule positives there: prices|up 124, trust_institutions|down 101, social_division|up 96.
3. Student scores are 5-fold out-of-fold, trained on Clef majority labels (not independent of Clef).
4. Negatives stratified by max student p over 8 keys (method row 3), not highest Clef key probability (S-0003 text); the latter is column clef_engine_p on `*` rows.
5. story_weight is per story, for the whole design; per-key estimates reuse it (shared pool). "Negative" means: no Clef positive on any of the 16 keys and student below 0.5 on all 8.
6. Band 4 is taken whole (weight 1).
