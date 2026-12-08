# Engine crosswalk and training method (2026-12-08), task T227

Two read-only Sonnet reports (counts and file:line only). All claims are the reviewers', checked by a blind Haiku (section 4). Window 105 = 78 items (under the 100-item small-window line). Old scores are agreement with Sonnet, not accuracy.

## 1. Crosswalk: old Engine field against contract v2.0
| Old field | Owning capability | Live step today (window 105) | Gate | Verdict |
|---|---|---|---|---|
| Story type (fact, forecast, opinion) | item-classification (item-classification.yaml:3,20), factuality | decider story_type 69 provisional, 9 abstain; factuality_story not attached 78 | Q32 (none-PROVISIONAL) | RENAMED (function and factuality); same reader v6b-student |
| Topic (top 2 of 49) | item-classification | decider topic 53 prov, 25 abstain; topic_landing ran 38, abstain 40 | Q32 | SPLIT: two-guess topic versus landed topic node |
| Condition present | item-classification | condition ran 70, abstain 8; decider change 78 ABSTAIN_NOT_ADMITTED | Q32 | SAME THING, decider no longer lets it answer |
| Which condition | item-classification | the condition step (no separate decider field) | Q32 | MERGED |
| Direction | item-classification (direction_v1.py) | decider change 78 not admitted; direction waits for the slow clock | none | RENAMED to change; MISSING live |
| Size (stated amount) | structural-scan facts; decider size | facts ran 78; decider size 78 not admitted | Q34 only checks spans | SPLIT: extraction in Extract, answer in Decision |
| Traits (51 questions) | NONE | decider traits 78 not admitted (not run) | NONE | MISSING IN THE NEW PIPELINE |
| Macro / Pulse layer | item-classification (D10) | windows, domain_rollup 78 ran | Q32, Q33 | SPLIT across Understand, Extract, Decision |
| Area: things (entities, places) | entity-resolution, structural-scan | ner_fewnerd 78; place_linker 62 ran 16 empty; place_student 50 ran 28 abstain; area_function 78; identity_g4 deferred 78 | Q35, Q36 | SPLIT into Extract (typing) and Connect (identity) |
| Area: events and relations | assertion-extraction, evidence-alignment | claims_v1 and contradictions deferred 78; tags_bundles 30 ran | Q34 to Q36 | SPLIT, mostly not live |
| Understanding: consolidated knowledge | developments, concept-ladder | structure_pack 78 ran | Q39 | RENAMED to the Knowledge stage |
| Understanding: agree, contradict, gap | evidence-alignment | contradictions deferred 78; novelty not attached 78 | Q36, Q37 | RENAMED |
| Understanding: claim, evidence, source | assertion-extraction | claims_v1 deferred 78 | Q34, Q46 to Q48 | SAME THING, now measured |
| Consensus (4 voters) | gold-and-agreement, label-voting (tier later) | none at run time | Q04, Q16 | MOVED TO BUILD TIME |
| Fitness and fit tests | teacher-qualification, gate-scoring | none | Q12, Q25, Q26 | MOVED TO BUILD TIME |
| Speed and memory tiles | speed-measurement | per-step p50 and p90 in run.json | Q28, Q33 | SAME THING |
| Ready verdict (agreement with Sonnet at least 80 percent) | decide-or-abstain | decider outcome per field | Q25, Q41 | RENAMED: ANSWER, PROVISIONAL or ABSTAIN with a reason |

New contract promises the old Engine had no field for: source record and permission (Q30, Q43), character-span evidence (Q34, Q45), dated and placed facts, assertions with denial and forecast qualifiers, entity identity (Q36, Q38), evidence linking and conflicts, developments (Q39), resource state with freshness (Q40), answer render with sources, outcome reasons (Q41), reader state, relevance ranking.
Lost if the Engine tab is simply replaced: traits (51 questions, no home), the plain-words ready verdict and its agreement bar, the four-voter consensus table, fit tests and assumptions, the tried-instead record, reach (share of real cases found), the model card (the old card lists a 22.6M-parameter encoder, mdbr-leaf-mt, not v6b-student), the glossary.
Same word, different meaning: Domain (old: top-level article profile; contract: a bucket of work in a stage; contract wins, call the old one item reading); Area (old: drill-down on things and events; contract has none; area_function is a function reading); Understanding (old: downstream knowledge; contract: stage 2; contract wins); Consensus (old: voter agreement as proof; contract: build-time agreement, so call it agreement); Pulse and Macro (keep only as older consumer).
Future: v2.1 proposals (L3562, none applied) add an answered-precision and coverage gate on Decision, a claim-chain-resolves gate, independent-publisher count at Connect, producer version in Q49, Q40 relabelled outside-gold, Q33 for every stage, a Learn drift gate. A1 to A6 already sit in v2.0 as task practice rules; A7 to A13 are working rules only.

## 2. Training method (how models are made and improved)
1. Pool: queue items, dedupe, sample (Q07 to Q10; build_label_store.py, last built 2026-11-04). Runs by hand.
2. Tools first: rule tools run on every item; a validated tool answer is never sent to a teacher (playbook 15). Designed; routing not shown today.
3. Teachers label the rest: label store holds 70,395 Haiku, 55,500 Sonnet, 47,513 Gemma, 1,596 Qwen, 5,885 other labels; Jev labels sentence-level fact-versus-opinion rows; a teacher must pass the gate on gold first. Runs per head.
4. Consensus: keep a label when at least two qualified voters agree (label-voting.yaml, tier later). Designed; consensus_rescore.py and i10b_teacher_check.py exist; plan is a soft weight 0.5, no labels dropped (L3084).
5. Student learns: v6b fine-tuned on about 16,000 Sonnet and Haiku labels (L479); condition and size are small heads on frozen vectors. Runs by hand.
6. Test: sealed set of 1,499 items, then outside truth (MN-DS topic, CheckThat fact versus opinion, Few-NERD entities), leakage checks; prediction and pass line first. Runs.
7. Adopt only if it beats the live head; keep rule fixed first; owner approves. Runs.
8. A miss becomes data: playbook 00 is said to say retrain every 10,000 articles (the checker could not find this in playbook 00: UNSURE); only lap_retrain.py (2026-11-08) matches and nothing schedules it; the Learn stage is a record, not an automated step. Designed, mostly manual.
No script runs the whole loop. No human raters (CLAUDE.md).

Live model steps (window 105): windows, area_function, condition share expert1_v6b_student.pkl (2026-11-02, held-out story 0.918, topic top-1 0.819; human MN-DS top-1 0.676, top-2 0.799 L2399; condition F1 0.66, no retrain loop); domain_rollup is a lookup table; topic_landing plus re-ranker (2026-11-20; publisher-section agreement 0.286 to 0.372 L2758; forward tests about +9 to +10 points L2767; the only partial loop, loop_round.py and forward_test.py); place_student (Jev labels, no retrain); ner_fewnerd (Few-NERD, fine F1 0.566 to 0.577, one-off retrain); capability_list (tiers, no loop); function_sentence (AUC 0.791 against bar 0.85, over budget at 669 ms, not attached); factuality_story (balanced accuracy 0.56 to 0.63 against 0.80, not attached); claims_v1 (spaCy tools, relation F1 0.563 final on an in-house token-overlap scorer, not the official CaRB matcher, first look 0.557; deferred).

## 3. What the Training tab should show first (five facts)
1. Where the training rows come from: counts per teacher and per outside dataset, with dates.
2. How labels are kept: pairs of teachers that agree, labels set aside, labels down-weighted.
3. The live model next to its latest candidate: trained on what, size, date.
4. The score on the frozen test and on outside truth, with the gap and the bar.
5. What changed last round and what the misses became (failure slice, rows added, before and after on the same test).
Missing today: no data-to-model lineage, no consensus rate, no link between live, tested and candidate rows, no holds-on-newer-data result for most heads, no view of the live-chain models.

## 4. Blind check (T227 bar: 90 percent of decided claims, not moved)
One blind Haiku [H2], 59 claims: 43 confirmed, 2 wrong, 14 unsure. Over decided claims 95.6 percent (43 of 45): PASSES the 90 percent line; over all claims 73 percent, and 14 unsure is a lot, so the unsure ones are leads, not facts. Prediction was 60 percent that placements pass: too cautious. Wrong claims corrected above (v6b-student model card size; claims_v1 relation F1 0.563). Unsure and unverified: Q32 truth source label, per-step p50 and p90 in run.json, A1 to A6 as rules versus pending, A7 to A13 as working rules, Jev labels sentence rows, the 10,000-article retrain trigger (likely not in playbook 00), no scheduler for lap_retrain.py, forward-test +9 to +10 (L2767 gives a baseline of 9.3 and a band; forward results.json gives 10.71), Few-NERD F1 0.566 to 0.577 (found on unrelated ledger lines), place_student, capability_list, domain_rollup, the size head, the 100-item small-window line.
