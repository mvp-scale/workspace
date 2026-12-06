# Stage code inventory: `projects/world-state/` (task C2A, [S2], 2026-12-05)

Read-only pass. No pipeline code run, no model loaded, no network. Scope: the 85 non-Lean `projects/world-state` rows of `integration-2026-12-05/contract-v2/parts/base-files.tsv`; each file appears once, except `decider.py` (Understand and Decision).

**Run path** was checked by following Python imports (including imports inside functions) from the runners, plus files loaded by path. Runners: **L** = `projects/world-state/live_trace.py`, **S** = `projects/world-state/slow_clock.py`, **C** = `projects/world-state/slow_consolidate.py` (all started by `kit/live/chain_windows.py`; the 12-05 foundation window ran the same three directly), **P** = built on page request by `simulation/server.py`. 41 of 85 listed files are on or imported by the run path (3 of them only on page request); the other 44 are build, test, score or page tools. The list's "reach" column is often only a text mention.

L numbers are line numbers in `.ledger/ledger.jsonl` (figures taken from the opening of each line, or from `integration-2026-12-05/foundation/f5.md`, which re-scored them). "Old frame" = depends on World Engine files, or uses Clef or model agreement as bar or labels; the note says which.

### Stage: Read

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/live_trace.py` | fast-chain runner (G0 and per-article stages) | reads queue rows by column allowlist, builds the text, runs every fast stage, hash-chained trace | **yes**: `kit/live/chain_windows.py` step 1 (L); also imported by S | queue `/workspace/data/newsreader/queue.sqlite` (read only); fast-chain model ids hard-coded at live_trace.py:69,78,298. Model ids `BAAI/bge-small-en-v1.5`, `intfloat/e5-small-v2` hard-coded | fast chain p50 335, p90 654 ms on 303 stories (`integration-2026-12-05/foundation/f1.md`); G0 accuracy never measured | no |
| `projects/world-state/journal.py` | story keys, duplicate class, durable journal (rules) | first / copy / republished per story; append-only record | **yes**: L (also C via consolidate) | no model; default dir `projects/world-state/runs/journal` | p90 541 ms with it on (L2898, `projects/world-state/live_trace_v4.py` comment); duplicate accuracy never measured | no |
| `projects/world-state/verify_trace.py` | trace checker | recomputes the hash chain and checks a trace folder against the schema | no (text mention only; run by hand) | none | never measured (structural check) | no |
| `projects/world-state/live_gaps.py` | gap codes (rules) | per-article gap codes and run.json totals; no accuracy columns | **yes**: L | none | never measured | no |

### Stage: Understand

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/expert1_runtime.py` | BitMob Domain v6b-student: ONNX encoder + sparse linear heads | story type, topic, condition present / which, direction, size | **yes**: L, S (class ExpertS) | `projects/world-state/runs/expert1/expert1_v6b_student.pkl`, `projects/world-state/runs/embeds/student_v6b-student.onnx`, `projects/world-state/runs/embeds/leaf_tokenizer.json`; static `minishlab/potion-base-8M` (id inside the pickle; loaded, not used by ExpertS.read) | MN-DS 1,600 human topics: top-1 0.676, top-2 0.799, p50 15.5 ms (`projects/world-state/runs/pulse/anchor_mnds_fresh_v6b-student.json`); CheckThat proxy for story type, balanced acc 0.684 (`projects/world-state/runs/pulse/anchor_checkthat_v6b-student.json`); condition parked (L758, `/workspace/demo/models.json`) | yes: trained on teacher labels; condition vocabulary is the engine's |
| `projects/world-state/analyze2.py` | whole-article windows reader + change bundles + Analyzer | averages the student over up to 12 windows of 64 pieces; builds change/size evidence bundles | **yes**: L (Reader, build_bundles); bench `simulation/server.py` (Analyzer) | student ONNX above; sparse heads `projects/world-state/runs/expert1/sparse_heads_v2.pkl` (bench only) | whole article within-two 0.825 vs title+teaser 0.794 (`projects/world-state/runs/pulse/fulltext_topic.json`, scored by fulltext_topic.py); bundles never measured | no (heads: as above) |
| `projects/world-state/pack_view.py` | topic landing: bge-small cosine to IPTC Media Topics cards; WordNet word family | places an article on 1,059 IPTC cards; sentence vote | **yes**: L (Landing); bench (section 8 view) | `BAAI/bge-small-en-v1.5` (hard-coded default), `/workspace/data/ontology_src/iptc/medtop.json`, WordNet; Wikidata alias slice only if alias=True (off in chain); GeoNames `/workspace/data/geo/` | landing alone top-1 0.523 on MN-DS confirm 872 (L2754, `integration-2026-12-05/foundation/f5.md` T4) | no |
| `projects/world-state/landing_calibrate.py` | logistic calibration of the landing | probability the level-1 code is right; abstain line | **yes**: L (load/features/prob); fit is offline | `projects/world-state/specs/landing_calibration_v1.json`; fit data `/workspace/data/anchors/mn_ds` | no separate re-run figure; superseded in the answer by the re-ranker | no |
| `projects/world-state/reranker.py` | topic re-ranker (scaler + logistic regression) | level-1 IPTC answer from the landing cosines, calibrated p, abstain | **yes**: L (topic_landing stage) | `projects/world-state/runs/pulse/topic_loop/r1/primary_reranker.pkl`, `projects/world-state/specs/rerank_calibration_v1.json` | MN-DS confirm top-1 0.696, macro recall 0.714, top-2 0.850 (L2754; F5 T1-T3) | no (MN-DS human labels) |
| `projects/world-state/mnds_codes.py` | label-name to IPTC code table | joins MN-DS names to codes | **yes**: L | `projects/world-state/specs/mnds_name_to_code_v1.json`, medtop.json | never measured (lookup) | no |
| `projects/world-state/decider.py` | decider rules (Python mirror of Lean) | outcome per field: answer / provisional / abstain; harvest route | **yes**: L, S (listed here as G3b; see Decision) | `projects/world-state/rust_decider/vectors.txt` (check cases) | replays 160/160 Lean cases (rule consistency, not accuracy) | no |
| `projects/world-state/direction_v1.py` | direction rules over claims + sentence extension | up / down / unknown per claim and story | **yes**: S (read_claims, read_story) | parses word lists from `projects/world-state/direction_gate.py`; `projects/world-state/specs/iptc_condition_v0.json`; `/workspace/probes/persona/rules_v2/resources.csv`; en_core_web_lg only in its own scoring path | SENTiVENT confirm all-items 0.859, answered 0.959, coverage 0.896, finance only (L2895); blind v1 0.567 (L2879) | yes: resource/condition links come from engine files |
| `projects/world-state/direction_gate.py` | change-word lexicon UP 62 / DOWN 55 | direction from story words | partly: its word lists are read as data by direction_v1 (S); script itself no | `projects/world-state/runs/pulse/queue_texts.jsonl`, label files (script) | coverage 0.389, precision when answered 0.799 against model labels (`projects/world-state/runs/pulse/direction_gate.json`) | no (labels are model labels) |
| `projects/world-state/dir_lexicon.py` | earlier direction lexicon | compares word counts with two-model agreement | no (solver page text mention) | `runs/p7*` label files | not read; agreement-based | yes: agreement bar (two Claude/model labellers) |
| `projects/world-state/saved-heads.py` | loader for saved sentence heads | Function (opinion/fact) and Factuality per sentence | **yes**: S (via raw_core, RAW_HEADS forced on); off in L | `projects/world-state/runs/pulse/function_head_v1/function_head.pkl`, `projects/world-state/runs/pulse/factuality_v1/factuality_head.pkl`; bge-small, e5-small (ids hard-coded), student ONNX | function AUC 0.791 on CheckThat 300 (bar 0.85 not met); factuality CV balanced acc 0.56-0.63 on MAVEN-FACT (bar 0.80) (L2795; F5 F1-M3) | yes: labels are hosted Jev copies |
| `projects/world-state/t210_save_function_head.py` | trainer for the Function head (logistic on 1,792 dims) | fits and saves the head | no (build time; named in chain text) | v6b + bge-small + e5-small embeddings; Jev labels | held-out CheckThat 300: head alone balanced acc 0.704, teacher 0.758 (`projects/world-state/runs/pulse/t210/t210_function_head.json`) | yes: Jev labels |
| `projects/world-state/t178_factuality_student.py` | trainer/scorer for Factuality head | logistic head on Jev "happened" | no (build time; named in chain text) | bge-small, MAVEN-FACT `/workspace/data/anchors/maven_fact/items_T33b.jsonl` | AUC vs gold 0.758 (bge_small), Jev 0.874 (`projects/world-state/runs/pulse/t178/t178_factuality_student.json`) | yes: Jev labels |
| `projects/world-state/t162_time_judge.py` | time judge from publish dates | scores Jev "recent" against date-resolution truth | no (named in chain text) | queue DB; stored Jev readings | 40 stories, AUROC 1.0 on 29 decidable (`projects/world-state/runs/pulse/t162/t162_time_judge.json`); overturned by the strict rule below | yes: scores a hosted teacher |
| `projects/world-state/t164_time_judge_strict.py` | stricter time judge | same with strict date evidence | no | queue DB; `/workspace/data/newsreader/labels/` | AUROC 0.607 on 836 (the result file does not name the model) (`projects/world-state/runs/pulse/t162/t164_strict.json`) | yes |
| `projects/world-state/t165_time_head.py` | CPU time head trial | logistic head on student embedding | no (no model saved) | student pickle | AUROC 0.517 vs strict truth (`projects/world-state/runs/pulse/t165/t165_time_head.json`) | yes: Jev labels |
| `projects/world-state/t135_full_read.py` | one-pass hosted read, every head (Jev) | reads 100 stories with all questions | no | **hosted**: URL `https://api.typesafe.ai/v1/systemone` and model `jev-1.14.0` hard-coded; API key read from file; reads `/workspace/data/newsreader/labels/clef-q4km.jsonl` | pilot read; no accuracy figure taken here | yes: engine stories and Clef readings |
| `projects/world-state/t149_domain_wording.py` | Domain question wording test (Jev) | three wordings of a 17-way choice | no | **hosted** Jev, URL and `jev-1.14.0` hard-coded; MN-DS fresh2 | pick-set accuracy 0.60 / 0.613 / 0.607 (`projects/world-state/runs/pulse/t149/t149_domain_wording.json`) | yes: imports the engine read of t135 |
| `projects/world-state/t169_novelty_pilot.py` | Novelty pilot (Jev) | known vs removed area list | no (named in chain text) | **hosted** Jev, URL and model hard-coded; `/workspace/exports/world-engine-ontology-rules_v2.json` | AUROC 0.508, fail (`projects/world-state/runs/pulse/t169/t169_novelty_pilot.json`) | yes |
| `projects/world-state/article_reader.py` | earlier whole-article topic reader | windows + averaged 49 topics | no (superseded by analyze2.Reader) | student pickle | see fulltext_topic row | no |
| `projects/world-state/analyze.py` | first consolidated one-article tool | reader + solver + decider | no (replaced by analyze2) | student pickle, field table | never measured on its own | no |
| `projects/world-state/check_analyze2.py` | parity check and timing | proves analyze2 against golden set | no (test) | student pickle, `projects/world-state/runs/pulse/golden/articles.jsonl` | parity check; timing file below | no |
| `projects/world-state/timing_analyze2.py` | timing run | saves analyze2 timings | no | same | 8 threads total median 77 ms, p95 165 (`projects/world-state/runs/pulse/timing_analyze2.json`) | no |
| `projects/world-state/trace_articles.py` | layer-by-layer trace for a page | records inputs and outputs of 8 articles | no | student pickle, field table | never measured | no |
| `projects/world-state/route.py` | field table builder + decider routing | writes `field_table.json` from result files | no at run time; **its output is loaded by L** | student pickle; Lean mirrors | mirrors checked against Lean cases; no accuracy | no (field_table cites agreement and outside sources) |
| `projects/world-state/fulltext_topic.py` | whole vs teaser test | MN-DS full articles | no | student pickle, MN-DS | whole 0.825, title+teaser 0.794, title 0.804 within two (`projects/world-state/runs/pulse/fulltext_topic.json`) | no |
| `projects/world-state/sparse_topic_human.py` | sparse word model on human labels | TF-IDF-type topic baseline on MN-DS | no | MN-DS | word12 top-1 0.778, top-2 0.917 on 1,600 (`projects/world-state/runs/pulse/sparse_topic_human.json`); beats the chain encoder figures, different training | no |
| `projects/world-state/sparse_leak_check.py` | leakage check of the sparse result | publisher hold-out, near-duplicates | no | MN-DS | publisher hold-out top-2 0.958 on 309 (`projects/world-state/runs/pulse/sparse_leak_check.json`) | no |
| `projects/world-state/sparse_topic_embed.py` | same split with student embeddings | head on v6b embeddings | no (imported pattern for t165) | student pickle, MN-DS | score file not opened | no |
| `projects/world-state/forward_test.py` | forward test of the frozen topic chain | scores only queue stories after a freeze | no (hand run) | re-ranker pickle; queue DB | re-ranker minus landing +10.7 points agreement with publisher section; no forward gain (L2850) | no |
| `projects/world-state/head_on_embeddings.py` | head trainer on cached vectors | kinds and size heads | no | `projects/world-state/runs/label_store/labels.jsonl`, `/workspace/data/hf` | not read | yes: engine condition kinds, teacher labels |

### Stage: Extract

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/scan_gate.py` | G1 regex scanner | one-pass spots (money, date, quote, attribution, change, entity ...) and sentences | **yes**: L, S | none | dates and spans never measured | no |
| `projects/world-state/size_quantity.py` | quantity rules and unit classes | number + unit + counted noun | **yes** (imported by scan_gate for units); script part no | label store (script) | coverage of any quantity 0.273 on 4,102 kinded items, not accuracy (`projects/world-state/runs/pulse/size_quantity.json`) | script yes (engine kinds); units no |
| `projects/world-state/span_rules.py` | regex spans | dates, years, durations, ages, number words | **yes**: L | none | never measured | no |
| `projects/world-state/facts_lib.py` | fact finder with literal validator (spaCy sm) | amounts, dates, names, triples, checked against text | **yes**: L, S (generated copy of stated_facts) | `en_core_web_sm` (hard-coded) | facts never measured against outside truth; internal validity amounts 0.975, dates 0.909 (`projects/world-state/runs/pulse/stated_facts.json`) | no |
| `projects/world-state/stated_facts.py` | source of facts_lib + its 4,102-story job | same rules, scoring job | no (text mention) | `en_core_web_sm`, label store | as above | job: no |
| `projects/world-state/extract.py` | extraction record: places alias table, GeoNames, boilerplate, sentence tags | tools into one record; init() supplies place data | **yes**: L (init, sentence_tags, ALIAS); batch job no | `en_core_web_sm`, `/workspace/data/geo/`, `projects/world-state/runs/harvest/boilerplate.json` | never measured as a whole | no |
| `projects/world-state/harvest.py` | label harvester (URL section rules + facts) | tool labels with evidence | imported by extract.init (L); its job not run | `projects/world-state/runs/harvest/sample.jsonl` | not read | no |
| `projects/world-state/structure_pack.py` | IPTC + WordNet + GeoNames placement and place linker | places unknown words; links place names to countries | **yes**: L (place_linker, structure_pack stages), C reads the same packs | `/workspace/data/ontology_src` (IPTC CC BY 4.0, WordNet 3.0), `projects/world-state/specs/demonyms_wordnet_v0.json` | GeoNames 125 names: mislinks 64 to 0 (L2852; F5 P1-P2 answered 122); 57% of entities placed only from article topic (L2796, map) | no |
| `projects/world-state/build-demonyms.py` | builds demonym list from WordNet | country adjectives and people nouns | no (build time; output loaded) | `/workspace/data/geo/countryInfo.txt`, WordNet | never measured | no |
| `projects/world-state/fewnerd_typing.py` | spaCy tok2vec+NER trained on Few-NERD (66 types) | entity types per article | **yes**: L (ner_fewnerd, default on), S | `projects/world-state/runs/pulse/names_fewnerd_v2/model` | Few-NERD test F1 0.713 coarse, 0.566 fine (L2883; F5 E1-E2) | no |
| `projects/world-state/spo_chains.py` | dependency-parse triples (open information extraction rules) | subject-predicate-object and chains | **yes**: S (base of claims v1) | spaCy parse passed in; `en_core_web_sm` in scripts | CaRB test base F1 0.402 (F5 C2) | no |
| `projects/world-state/claims_v1.py` | claims rules v1 | claims with negation, modality, attribution | **yes**: S (not in L: p90 676 over budget, L2898) | `en_core_web_lg`; `projects/world-state/lexicons.json` | CaRB test F1 0.563, in-house scorer (L2863; F5 C1 0.565) | no |
| `projects/world-state/claims_units.py` | claims as units | one lg parse per article | **yes**: S; flag in L off | `en_core_web_lg` (hard-coded) | as claims_v1 | no |
| `projects/world-state/claims-v1.py` | loader shim for claims_v1 | keeps old path imports working | only via direction_v1.v1(), not called by S functions used | none | as claims_v1 | no |
| `projects/world-state/claims-round.py` | CaRB scoring round | dev/test scoring of extractors | no (scorer) | `/workspace/data/anchors/carb`, en_core_web_sm/lg | produces the L2863 figures | no |
| `projects/world-state/claims-causes.py` | CaRB error cause table | miss reasons | no | saved predictions | diagnostic only | no |
| `projects/world-state/carb_score.py` | CaRB-style scorer (not official) | triple extractor scoring | no | `/workspace/data/anchors/carb` | `projects/world-state/runs/harvest/relations/carb_score.json` (results not re-read) | no |
| `projects/world-state/raw_core.py` | record builder: units, lg entity typing, claims funnel v0, saved heads | turns a traced line into units for identity | **yes**: S, P; in L only if identity flag on (off) | `en_core_web_lg`; saved heads; `projects/world-state/runs/journal` | claims v0 CaRB test F1 0.136 (in claims_units.py:10, T158; not in raw_core.py); rest never measured | no (loads ledger_split resources only if ledger on) |
| `projects/world-state/gates_v2.py` | earlier production-shaped G1-G3a for a mock-up | replaces mock-up gate outputs | no (scan_gate was split out of it) | student ONNX, label store, `en_core_web_sm` | not measured | yes: engine labels |

### Stage: Connect

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/live_trace_v4.py` | stage switchboard (flags) | journal, Few-NERD on; claims, identity, contradictions deferred to slow clock | **yes**: L, S | flags LT_V4_* | journal p90 541, Few-NERD 551, claims 676 ms (L2898) | no |
| `projects/world-state/g4_align.py` | G4/G5 v1 alignment (rules) | entity identity, assertions, hierarchy, contradiction edges, durable store | **yes**: S, P (L only if flag) | `projects/world-state/lexicons.json`; store in the window folder (g4) | marked unmeasured in its own header; 1 wrong merge in 61 internal review (L2900, map); contradictions never measured (0 contested on 303, F1) | no |
| `projects/world-state/fact_join.py` | fact join: gradient-boosted pair scorer + clustering (numpy) | says whether two event mentions are the same event | **yes**: C (via consolidate) | `projects/world-state/fact-join-model.json`, `intfloat/e5-small-v2`; ECB+ Apache-2.0. Silent fallback without numpy (map, replay isolation) | ECB+ F1 0.513 fixture, 0.506 full test (L2956; F5 J1-J2) | no |
| `projects/world-state/consolidate.py` | slow consolidation (rules) | merge assertions, independent publishers, IsA, contested | **yes**: C | journal, G4 stores, medtop.json, WordNet, fact_join | sealed replay: 7 of 8 files byte-equal (`integration-2026-12-05/foundation/f2.md`); merge quality only via fact join | no |
| `projects/world-state/evolve.py` | G5 ontology evolution v0 | residual clusters, promotion gates, versioned labels | **yes**: C | consolidate inputs | check 19/19, no promotion (L2881); quality never measured | no |
| `projects/world-state/lexicons.py` | word lists as data loader | classes of words, switchable off | **yes**: S, C inputs, P | `projects/world-state/lexicons.json` | gate script `simulation/check-lexicons.py`; no accuracy | no |
| `projects/world-state/wikidata_cache.py` | Wikidata name search cache | identity truth cache | imported by C (resource_truth) and P (concepts): cache read only; network only with --fetch | `/workspace/data/anchors/wikidata_cache`; **internet** `wikidata.org/w/api.php` in fetch mode | used by identity check: 85 of 94 conflict (L2885), check judged unable to settle short names | no |
| `projects/world-state/props_mirror.py` | property tests of evidence merge and no-cycle | Python mirror of Lean P1/P4 | no (test; named by status check) | imports consolidate | 0 mirror failures (L2878) | no |

### Stage: Knowledge

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/knowledge_yield.py` | yield counts | share reinforced, contested, bridging per window | **yes**: C | none | counts only; F1 window 7,190 new, 100 reinforced, 0 contested, 72 bridging (`integration-2026-12-05/foundation/f1.md`) | no |
| `projects/world-state/slow_consolidate.py` | consolidation runner | writes consolidated, evolved, resource state, truth, answer index (sealed) | **yes**: `kit/live/chain_windows.py` step 3 (C) | calls venv python for ledger_split; default store runs/g4/store.jsonl is absent on disk; the window store is used | F1: rc 0; replay see F2 | no itself (pulls resource files) |
| `projects/world-state/slow_clock.py` | slow per-article pass runner | claims, direction, change proposal, saved heads, identity, contradictions | **yes**: `kit/live/chain_windows.py` step 2 (S) | Chain models + lg + saved heads | 303 of 303 records (F1); about 3.1 s a story on window 102 (map) | no |
| `projects/world-state/developments_v0.py` | TF-IDF agglomerative developments | groups articles into developments, projections | page request only: `simulation/server.py` (P) | reads window files; no model | ECB+ F1 0.636 / 0.705 vs headline-only 0.778: fail (L3020, L3043; F5 V1-V4) | no |
| `projects/world-state/ladder_v0.py` | ladder placement | all news to IPTC level 1, area, development | page request only (P) | none beyond developments | arithmetic verified (L3036); no placement truth | no |
| `projects/world-state/concepts_v0.py` | concept cards and links (rules) | concept graph, triage, time-boxed deep pass | page request only (P) | Wikidata cache, medtop.json, WordNet, `/workspace/probes/persona/rules_v2/resources.csv`, demonyms | never measured; fact coverage internal (L2991) | yes: seed resource definitions from engine file |

### Stage: World state

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/ledger_split.py` | resource ledger v0 / ResourceState (rules) | V, change, novelty, conflict, uncertainty per resource, country, day | **yes**: C (subprocess); imported by raw_core | `projects/world-state/specs/iptc_condition_v0.json`, `/workspace/probes/persona/rules_v2/resources.csv` | event peak 25/122 = 0.205, chance 0.206, bar 0.80 (L2885; F5 W1-W2); 0 of 26 resources earn a row (L3153) | yes: resources and condition map are the engine's |
| `projects/world-state/resource_truth.py` | outside-truth checks (Wikipedia Current Events, Wikidata) | event-peak and identity scores, reported not gating | **yes**: C | `/workspace/data/anchors/current_events` (CC BY-SA 4.0), `/workspace/data/anchors/truth`; no network | as above; identity conflict 0.904 (F5 I1) | yes: resource keyword map over engine resources |
| `projects/world-state/current-events-fetch.py` | Wikipedia Current Events fetcher | saves daily snapshots | no (manual fetch) | **internet**: en.wikipedia.org API | not a measure | no |

### Stage: Decision

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/decider.py` | see Understand row (same file) | field outcomes | **yes**: L, S | field markers in `projects/world-state/runs/pulse/field_table.json` | F4: 0 plain answers; change, size, traits not admitted on 303 of 303 (`integration-2026-12-05/foundation/f4.md`) | no |
| `projects/world-state/educate.py` | template answers over stored edges | answers with pointers, or one abstain line | **yes**: C (answer index); P | consolidated + resource state; seed `/workspace/probes/persona/rules_v2/resources.csv` | 16 checks pass, fixture 5/5 resolve, structural (L2882); F3: 18/18 statements, 163/163 refs resolve (`integration-2026-12-05/foundation/f3.md`); answer quality never measured | yes: seed definitions from engine file |
| `projects/world-state/rust_pulse/src/main.rs` | Rust decider timing binary | 50M decide+harvest calls; build replays Lean vectors | no (Python decider is used) | `projects/world-state/rust_pulse/vectors.txt`, `projects/world-state/rust_pulse/src/decider.rs` | prints ns per call; no recorded figure read | no |
| `projects/world-state/rust_pulse/src/decider.rs` | Rust copy of the decider | same outcome rules; build fails on any Lean case mismatch | no (Python `projects/world-state/decider.py` is used) | `projects/world-state/rust_pulse/vectors.txt` | build-time replay of Lean cases (rule consistency) | no |

### Cross-stage

| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/learn_queue.py` | learn loop: queue weak items for a hosted teacher | Jev labels, then retrain | no (reached from funnel_view) | **hosted** Jev via registry `/workspace/demo/backends.py`; MN-DS, medtop.json; `projects/world-state/runs/pulse/learn` | not read | no (hosted teacher) |
| `projects/world-state/funnel_view.py` | funnel counts over a trace | Read to Learn counts | no (report) | journal, learn_queue, ledger_split | counts only | no |
| `projects/world-state/scoreboard.py` | one row per step against outside truth | reads result files | no (report) | result JSONs | is a collector | no |
| `projects/world-state/flow_audit.py` | trust matrix over BitMob models | rollout stage per model | no (Training tab) | result files, label store | collector | yes: Clef comparisons are columns/rows |
| `projects/world-state/build_training.py` | builds Training tab JSON | `training/training.json` | no (viewer) | result files | collector | yes: shows Clef bars |
| `projects/world-state/gates_heads.py` | head numbers for gates page | four numbers per head | no (monitoring page) | harvest result files, label store | collector | yes: mentions Clef/engine |
| `projects/world-state/head_coverage.py` | coverage per head | who settles, how often, how right | no (session start report) | result files | collector (`projects/world-state/runs/pulse/head_coverage.json`) | yes: teacher/Clef based |
| `projects/world-state/bitmob_map_page.py` | builds a BitMob map page | static page | no | result files, queue DB | page builder | no |
| `projects/world-state/learned_page_data.py` | data for a "learned" page | collects result files | no | result files | page builder | no |
| `projects/world-state/pulse_state_page.py` | story-of-Pulse page | static page | no | result files | page builder | yes: engine references |
| `projects/world-state/solver_shape_page.py` | six-step solver page | static page | no | result JSONs under `projects/world-state/runs/pulse` | page builder | no |

## Files not in the list (grouped)

596 `.py` files sit directly in `projects/world-state/`; 83 are listed above, 513 are not. Grouping is by file name prefix (not each file opened). None of the unlisted files is reached by an import from L, S, C or P.

| family | count |
|---|---|
| Numbered experiments `t<NNN>_*` (one-off rounds: same-event pairs, teacher labelling, student curves, Area/Capability lanes, SENTiVENT/MAVEN scoring) | 151 |
| Self-improvement and lap rounds (`loop*`, `lap*`, `round*`, `run*`, `topic_loop`, `learn_loop`, `waves`, `queue*`, `select*`, `active*`) | 48 |
| Labelling with hosted or local teachers (`label_*`, `jev_*`, `clef_*`, `teacher*`, `tag_*`, `gold_*`, `revote*`, `llm_*`, `nothink*`, `ask_*`, `span_quotes`) | 32 |
| Trainers and exporters (`build_*`, `train*`, `finetune*`, `presence*`, `traits*`, `perkind*`, `dial*`, `ceiling*`, `export*`, `head*`, `r6*`, `l2*`, `pulse*`, `trunk*`, `granite*`, `embed*`, `onnx*`, `int8*`, `gpu*`) | 75 |
| Scorers, checks, replays, statistics (`score*`, `compare*`, `m1*`, `m4*`, `d*`, `p<N>*`, `audit*`, `check*`, `verify*`, `test*`, `parity*`, `calibrate*`, `latency*`, `consensus*`, `agreement*`) | 50 |
| Extraction, triples, topic shape, article views, other probes and utilities | 157 |

Subfolders: `projects/world-state/kaggle_ner/` 2, `projects/world-state/kaggle_voter/` 5, `projects/world-state/lean/` 25, `projects/world-state/local_voter/` 12, `projects/world-state/runs/` 7, `projects/world-state/specs/` 7, `projects/world-state/tools_test/` 4, `projects/world-state/validate/` 7 `.py` files (Lean helpers, spec builders, local and Kaggle GPU voters, NER bake-off, MinIE trials, contract validators).

## Models

Every model or weight file the run path loads. Paths without a leading slash are under `projects/world-state/`. "On disk" was checked by file existence only.

| model / weight | loaded by (stage) | where | on disk | licence if recorded | note |
|---|---|---|---|---|---|
| BitMob Domain v6b-student (pickle + ONNX + tokenizer) | L, S (Understand) | `projects/world-state/runs/expert1/expert1_v6b_student.pkl`, `projects/world-state/runs/embeds/student_v6b-student.onnx`, `projects/world-state/runs/embeds/leaf_tokenizer.json` | yes (78M, 88M) | registry `licence: null` (`/workspace/demo/models.json`); base `MongoDB/mdbr-leaf-mt` card says apache-2.0 | paths held in code and inside the pickle |
| potion-base-8M static embeddings | L, S (loaded by Expert init) | Hugging Face caches `/root/.cache/huggingface/hub` and `/workspace/data/hf/hub` | yes | mit (model card) | id stored in the pickle |
| bge-small-en-v1.5 | L landing, S heads | Hugging Face cache (both) | yes | mit (model card) | id hard-coded in `live_trace.py`, `pack_view.py`, `saved-heads.py` |
| e5-small-v2 | L place student, S heads, C fact join | Hugging Face cache (both) | yes | mit (model card) | id hard-coded in `live_trace.py`, `fact_join.py`, `saved-heads.py` |
| Place student (linear on e5-small) | L | `projects/world-state/runs/pulse/t200/place_student.pkl` | yes | none recorded | built by `projects/world-state/t200_place_student.py` on Jev labels. Fresh check: 0.935 on 260 answered decidable stories against a place-name proxy, 0.645 answered (`projects/world-state/runs/pulse/t223/t223_place_fresh.json`) |
| Topic re-ranker | L | `projects/world-state/runs/pulse/topic_loop/r1/primary_reranker.pkl` | yes | MN-DS licence decision L2753 (not re-read) | built by `projects/world-state/topic_loop.py` |
| Few-NERD NER v2 | L, S | `projects/world-state/runs/pulse/names_fewnerd_v2/model` | yes (413M) | training data CC BY-SA 4.0, share-alike (`projects/world-state/runs/pulse/names_fewnerd_v2/model-card.json`) | model card says "NOT wired" but `fewnerd_typing.py` loads it |
| spaCy en_core_web_sm 3.8.0 | L (facts, places) | venv `/workspace/models/embed-zs/.venv` | yes | MIT (package metadata) | name hard-coded |
| spaCy en_core_web_lg 3.8.0 | S (claims, entity typing) | same venv | yes | MIT | name hard-coded; en_core_web_md also installed |
| Function sentence head | S | `projects/world-state/runs/pulse/function_head_v1/function_head.pkl` (copy of `projects/world-state/runs/pulse/t210/function_head.pkl`) | yes | none recorded; Jev-copy labels | `raw_core.py` HEAD_WHY text still says it was never saved: stale |
| Factuality head | S | `projects/world-state/runs/pulse/factuality_v1/factuality_head.pkl` | yes | none recorded; Jev labels, MAVEN-FACT scoring only | |
| Fact-join model (JSON trees) | C | `projects/world-state/fact-join-model.json` | yes | ECB+ Apache-2.0 (in file) | |
| Calibration and rule data | L, S, C | `projects/world-state/specs/landing_calibration_v1.json`, `projects/world-state/specs/rerank_calibration_v1.json`, `projects/world-state/specs/topic_to_iptc_v1.json`, `projects/world-state/specs/mnds_name_to_code_v1.json`, `projects/world-state/specs/demonyms_wordnet_v0.json`, `projects/world-state/specs/iptc_condition_v0.json`, `projects/world-state/lexicons.json`, `projects/world-state/runs/pulse/field_table.json`, `projects/world-state/runs/harvest/boilerplate.json` | yes | | `iptc_condition_v0.json` is derived from the engine ontology (`projects/world-state/iptc_condition.py`) |
| Capability lists | L | `projects/world-state/runs/pulse/t230/capability_tiers.json` (26 recurring pairs), `projects/world-state/runs/pulse/t222/capability_candidates.jsonl` | yes | none recorded | built by `t230_tiers.py`, `t222_capability_rows.py`; never measured |
| IPTC Media Topics, WordNet 3.0 | L, C, P | `/workspace/data/ontology_src/iptc/medtop.json`, `/workspace/data/ontology_src/wordnet/wordnet` | yes | IPTC CC BY 4.0, Princeton WordNet 3.0 (`structure_pack.py` header) | |
| GeoNames tables | L | `/workspace/data/geo/countryInfo.txt`, `cities15000.txt`, `admin1CodesASCII.txt` | yes | not recorded in the files read | |
| Engine resource seed | S, C, P | `/workspace/probes/persona/rules_v2/resources.csv` | yes | n/a | old-frame dependency, 26 rows all "guess" |
| Wikidata and Current Events snapshots | C, P (cache read) | `/workspace/data/anchors/wikidata_cache`, `/workspace/data/anchors/current_events`, `/workspace/data/anchors/truth` | yes | CC0; CC BY-SA 4.0 | |

No model server and no hosted call is made by L, S, C or P as read (search of the main run-path files for ports and `backends`: no hit). Model ids are written in code rather than taken from the registry (`/workspace/demo/models.json`) at the places noted.

## Not on run path but should be considered

Unlisted files are named from their docstrings only; none was run.

| file or folder | why consider it | stage |
|---|---|---|
| `projects/world-state/source_adapters.py` | the one place a source type may differ (round C, 00.1); second adapter | Read |
| `projects/world-state/normalize.py` | G0 NormalizedItem contract | Read |
| `projects/world-state/leakage_check.py` | near-duplicate leakage test (playbook 00 section 13, T07) | Cross-stage |
| `projects/world-state/boilerplate_learn.py` | builds the boilerplate file the chain data uses | Read |
| `projects/world-state/build_v6_student.py`, `projects/world-state/finetune_cpu2.py`, `projects/world-state/export_student.py` | rebuild path of the main encoder | Understand |
| `projects/world-state/topic_loop.py`, `projects/world-state/rerank_calibrate.py` | rebuild path of the re-ranker and its abstain line | Understand |
| `projects/world-state/t200_place_student.py`, `projects/world-state/t222_capability_rows.py`, `projects/world-state/t230_tiers.py` | produce run-path artefacts | Understand / Connect |
| `projects/world-state/build_sparse_heads.py` | sparse-first cascade of playbook 00 (bench only today) | Understand |
| `projects/world-state/t73_gliner.py` | GLiNER medium v2.1 (`urchade/gliner_medium-v2.1`, in cache; separate venv) as entity technique | Extract |
| `projects/world-state/t82_rerank.py` | zero-shot reranker `MoritzLaurer/deberta-v3-base-zeroshot-v2.0` (in cache) | Understand |
| `projects/world-state/claim_test.py` | cross-encoder NLI `cross-encoder/nli-deberta-v3-xsmall` (in cache) on cross-article claim pairs; candidate for contradiction/support (script compares with Clef) | Connect |
| `projects/world-state/train_trigger.py`, `projects/world-state/event_trigger_cv.py` | CPU event trigger tagger; its docstring gives 5-fold F1 0.76 as the only measure | Extract |
| `projects/world-state/factuality_head_cv.py` | supervised factuality head on human MAVEN-FACT labels (no Jev) | Understand |
| `projects/world-state/structure.py` | deterministic layer: attribution, realis, negation, hedging, evidence markers | Extract |
| `projects/world-state/tools_test/` | MinIE (Java) open information extraction trials | Extract |
| `projects/world-state/identity_audit.py` | corrected identity measure replacing the 0.904 conflict rate | Connect |
| `projects/world-state/developments_history.py` | append-only developments across cuts (level 6) | Knowledge |
| `projects/world-state/repeat_census.py` | repeat census on sealed windows | Knowledge |
| `projects/world-state/resource_rule.py`, `projects/world-state/weight_grid.py`, `projects/world-state/event_diag.py` | earn-a-row rule, weight grid, event-peak diagnosis | World state |
| `projects/world-state/iptc_condition.py` | builds the condition map; the point where the engine frame enters World state | World state |
| `projects/world-state/i10b_teacher_check.py` | deterministic check of teacher labels | Cross-stage |

## Gaps and cautions

- Measures marked "not read" or "never measured" mean no figure was opened in this pass; the whole ledger was not read.
- Ledger lines were read in part (opening text).
- Score files quoted from `projects/world-state/runs/pulse` are from their own date and were not re-run here, except where F5 is cited.
- Licences are listed only where a card, package record or file header showed one.
