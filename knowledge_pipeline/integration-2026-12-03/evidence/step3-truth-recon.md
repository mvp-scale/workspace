# Step 3 recon: outside truth for the 16 priority keys (S-0003)

Session shortcode: [H?] (Haiku 5.5; effort digit unknown, settings.json effortLevel not found). No hosted calls, no GPU, no services, no ledger writes, no downloads. No MM3 run used.

## Key set
Keys in at least 2 of the 5 Step 1 rankings (source: /workspace/data/step1/budget.json, keys limit_b.top10, limit_c.top10, limit_d.top10, limit_c.morris_top10, limit_d.morris_top10). Counts of rankings each key appears in are in brackets.

## Sources checked
- Step 1 rankings: /workspace/data/step1/budget.json
- Question text: /workspace/probes/persona/rules_v2/dial_attributes.csv and dial_attributes_extra.csv (classify.py builds two wordings per attribute, question_1 and question_2, at classify.py:17-23)
- Crosswalk: /workspace/knowledge_pipeline/projects/world-state/specs/field_crosswalk_v1.csv (rows with key prefix a|)
- Outside-truth note: /workspace/knowledge_pipeline/integration-2026-12-03/evidence/outside-truth-candidates.md
- On disk: /workspace/data/anchors/ (carb, checkthat_subj, current_events, few_nerd, maven_fact, mn_ds, sentivent, truth, wikidata_cache), /workspace/data/external/news_category, /workspace/data/geo, /workspace/data/ccnews, /workspace/data/newsreader/labels

## Findings
- Crosswalk v1 has truth_source agreement:clef-q4km for 6 of the 16 keys (civil_liberties|down, prices|up, public_service_quality up and down, social_division|up, trust_institutions|down). That is Clef's own reading, not truth, so it is excluded.
- The other 10 keys are none-PROVISIONAL (no outside set for conditions, fable-migration-plan.md section 2 part F).
- Crosswalk v1 contains no outside-gold rows for any of the 16 keys. Outside-truth-candidates.md says SENTiVENT can score 64 condition rows (prices 6, housing_cost 8). v1 does not carry those rows, so the note and v1 disagree; v1 is used here.
- SENTiVENT (/workspace/data/anchors/sentivent) is CC BY 4.0 upstream, but /workspace/data/anchors/sentivent/LICENCE.txt says internal scoring only. It is financial/company business news with direction roles only (IncreaseAmount, DecreaseAmount). Its best fit is prices|up: a price-like amount rising. It still does not match "everyday goods cost more" for ordinary households.
- Nothing else on disk carries condition labels: MAVEN-FACT (factuality), MN-DS (topic, teacher-labelled locally), CheckThat (subjectivity, CC BY-NC-SA), current_events (dated, unlabelled), GeoNames (place), CC-News (time). None maps to any of the 16 keys.
- Not usable as truth on licence grounds: ACLED (restricted EULA; AI/ML use barred), GDELT (not local).

## Table of 16 keys

| # | key | rankings (of 5) | question wording 1 of each attribute (rules_v2) | on-disk dataset that could score it | match |
|---|---|---|---|---|---|
| 1 | civil_liberties\|down | 2 (Morris d, d) | "This story reports limits on free speech, voting or assembly."; "This story reports a crackdown on critics, media or opponents." | none (agreement:clef-q4km only) | none |
| 2 | health_risk\|down | 2 (c, Morris c) | "This story reports an outbreak ending or illness falling."; "This story reports a treatment, vaccine or health measure working." | none | none |
| 3 | health_risk\|up | 2 (c, d) | "This story reports an outbreak or spreading illness."; "This story reports more people falling ill or being injured." | none | none |
| 4 | inequality\|down | 2 (b, Morris d) | "This story reports the gap between rich and poor shrinking."; "This story reports taxes or transfers shifting income toward lower earners." | none | none |
| 5 | inequality\|up | 2 (b, Morris d) | "This story reports the gap between rich and poor growing."; "This story reports wealth or income concentrating among a few." | none | none |
| 6 | job_security\|down | 2 (c, Morris c) | "This story reports layoffs or job cuts."; "This story reports firms closing or freezing hiring." | none | none |
| 7 | job_security\|up | 3 (b, c, d) | "This story reports employers hiring more people."; "This story reports unemployment falling." | none | none |
| 8 | pay_growth\|down | 2 (c, Morris c) | "This story reports wages being cut or frozen."; "This story reports earnings growing more slowly." | none | none |
| 9 | pay_growth\|up | 2 (c, Morris c) | "This story reports wages or salaries going up."; "This story reports a deal that lifts pay." | none | none |
| 10 | prices\|up | 4 (b, c, d, Morris c) | "This story reports everyday goods or services costing more."; "This story reports inflation or a rising cost of living." | SENTiVENT /workspace/data/anchors/sentivent (direction roles, finance news, internal scoring only) | proxy (weak; excluded by v1 crosswalk) |
| 11 | private_debt\|down | 3 (c, d, Morris d) | "This story reports households or firms paying down or clearing debts."; "This story reports debts being forgiven, frozen or restructured." | none | none |
| 12 | private_debt\|up | 2 (d, Morris d) | "This story reports households or firms owing more relative to their income."; "This story reports more people or firms falling behind on repayments." | none | none |
| 13 | public_service_quality\|down | 4 (b, c, d, Morris d) | "This story reports schools, courts or public offices working worse."; "This story reports backlogs in permits, benefits or court cases." | none (agreement:clef-q4km only) | none |
| 14 | public_service_quality\|up | 3 (b, Morris c, Morris d) | "This story reports schools, courts or public offices working better."; "This story reports permits or benefits being delivered faster." | none (agreement:clef-q4km only) | none |
| 15 | social_division\|up | 2 (b, d) | "This story reports groups becoming more bitterly divided."; "This story reports unfair treatment of a group." | none (agreement:clef-q4km only) | none |
| 16 | trust_institutions\|down | 4 (c, d, Morris c, Morris d) | "This story reports a scandal involving an institution."; "This story reports an institution hiding or misleading the public." | none (agreement:clef-q4km only) | none |

Note: "a|key" wording pairs are question_1 and question_2 in the rule CSVs. Question_2 wordings are in the CSVs (dial_attributes.csv, dial_attributes_extra.csv), not repeated here.

## Counts
- exact: 0
- proxy: 1 (prices|up, SENTiVENT, weak)
- none: 15

## Caveats
- No key has an exact or accepted outside set. Every agreement figure is Clef agreement, not accuracy.
- Step 3 as written in S-0003 needs two human raters, which the project now forbids (no human raters, see memory feedback_no_human_labels). The S-0003 pass bar (Krippendorff alpha) therefore cannot run as written; a trusted-dataset basis has to be found or built for these keys.
- C-0011 (sample swaps student positives for Clef positives) is not addressed here.
