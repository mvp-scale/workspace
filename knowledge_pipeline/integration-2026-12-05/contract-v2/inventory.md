# Contract v2 inventory (queue item C2A, 2026-12-05, [S2] session and helpers)

## Result first
- All 117 playbook headings and all 170 listed code and proof files appear; 397 cited paths exist; every stage has a section (`python3 base.py --check inventory.md`, exit 0). This tests coverage, not correctness.
- Playbook: 163 rows; "runs" yes 129 (includes partial, offline-proof and one-off runs), unknown 18, no 16; 58 rows start "never measured"; 21 bullets of named items with no code found.
- Contract v1.0 (7 stages, 8 domains, 12 capabilities) is all model-build work. It has no id for any of the seven run-time stages. Contract v2 has to add them and keep the old ids so old ledger lines still replay.
- 12-03 v2 draft, 154 items: 122 keep, 22 rework, 10 old frame (helper judgement, no second reviewer). Not to be released as is (L3372).
- Faults found on the way: `kit/live/test_run_round.py` fails 3 of 4 (rerun by the main session); model names are hard-coded on the run path (bge, e5, spaCy); some resource, condition and seed files on the run path come from the World Engine; two stale statements (function head "never saved", Few-NERD v2 card "NOT wired").

## How far to trust it
Blind Haiku check of 20 randomly drawn rows (`parts/sample-20-check.md`): 10 supported, 10 partly, 0 wrong. Run-status cells were mostly not re-run. Of the 10 partly rows, S01, S05, S12 and S19 differ only in the inventory's own row label, which is not meant to be in the cited file (main-session reading). Real or unsettled citation defects, to fix when a row is used:
- S02: row pointer into 00.1 does not match.
- S04: a "Models" section pointer and one importer are not found.
- S08: ledger line L294 does not hold the figures it is cited for.
- S11: the mention of Jev is not shown by the cited result file or script.
- S15: "larger encoder" and "more positives" are not in the cited lines.
- S17: the 0.136 figure is in `projects/world-state/claims_units.py`, not the cited file.
So treat a figure as unverified until its source is opened. Corrected 2026-12-06 (G2): S02, S04, S08, S11, S15 and S17 now state what their sources do not support, or drop the claim; the other 14 sampled rows were not re-checked.

Sources: `parts/playbook.md`, `parts/stage-code.md`, `parts/kit-proofs-draft.md`, merged unchanged by `merge.py`. Each stage below has three blocks: what the playbook requires, the stage code, and the kit, checks and proofs. Row labels (R8, U22, X44) are this inventory's own.

## Stage: Read

### Read: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| R1 Private input envelope; source adapters (news, RSS, web/Markdown, email, chat, docs, transcripts) | technique | 00-knowledge-pipeline-v1.md:23; 00-knowledge-pipeline-v1.md:50; 00.1-knowledge-enhancement-v1.md:35 | any authorized online or offline source; a new source adds levels 0-1 only | `projects/world-state/source_adapters.py` `projects/world-state/live_trace.py` (news and Wikipedia current events only; other adapters not found) | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (news) | structural pass on 64 current-events items, L3021 |
| R2 G0 Normalize and identify: hash, language heuristic, tenant, source, permissions, time | gate | 00-knowledge-pipeline-v1.md:24; 00-knowledge-pipeline-v1.md:50; 15-bitmob-stack.md:34 | resident text plus validated provenance; escalate unsupported format/language | `projects/world-state/live_trace.py` `projects/world-state/journal.py`; permission is one fixed value (live_trace.py:278); language check not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| R3 Provenance record and source envelope (owner, URL, times, hash, policy, language, transform history, extraction version) | rule | 00-knowledge-pipeline-v1.md:170; 15-bitmob-stack.md:44 | separate record; identity, accuracy and authorization kept apart | partial: `projects/world-state/live_trace.py` `projects/world-state/extract.py` `projects/world-state/live_trace_schema.json`; 15:75 lists unfilled fields | unknown (which fields the live chain fills was not read) | never measured |
| R4 Private envelopes / tenant scoping of observations, indexes and answers | rule | 00-knowledge-pipeline-v1.md:44; 00-knowledge-pipeline-v1.md:261; 00-knowledge-pipeline-v1.md:529; 00-knowledge-pipeline-v1.md:530 | derived data scoped to authorized principals; no private evidence in public answers | not found (only `projects/world-state/g3_spec.py` mentions tenant_id) | no | never measured; L782 put tenant isolation out of Pulse scope |
| R5 Source and link capture | tool | 15-bitmob-stack.md:44 | keep publisher, title, times, language, hash, blocks and every link with its place | partial: `projects/world-state/extract.py`; 'not wired anywhere' per L1118 | unknown (harvest record only) | links in 32 of 300 CC articles, 25 of 2,000 queue bodies (`projects/world-state/runs/harvest/link_reach.json`) |
| R6 Boilerplate strip | tool | 15-bitmob-stack.md:45 | drop a line one publisher repeats in 5+ of its articles; record removed spans | `projects/world-state/boilerplate_learn.py` `projects/world-state/extract.py` | yes: harvest run, L1043; not seen in live chain | touches 13.38% of 20,000 articles, removes 0.53% of characters (L1043); MN-DS top-2 unchanged 0.755 (`projects/world-state/runs/harvest/toolchain_measure/bp_measure.json`) |
| R7 Clean text with stable offsets | tool | 15-bitmob-stack.md:46 | collapse white space; all later tools report offsets into it | `projects/world-state/live_trace.py` `projects/world-state/extract.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | span offsets inside story text 7,507 of 7,507 (`integration-2026-12-05/foundation/f3.md`) |
| R8 Windows (slices) | tool | 15-bitmob-stack.md:47 | 64 word pieces, headline first, up to 12 slices | `projects/world-state/analyze2.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| R9 Long text by windows / chunk first | technique | 04-student-model.md:15; 11-model-selection.md:13 | 254 tokens + CLS/SEP, stride 192; chunk long articles, long-context stays a branch | `projects/world-state/long_context_test.py` `projects/world-state/trunk_compare.py` `projects/world-state/analyze2.py` | yes: L373-L374 test, L381 | late-passage recall@1: truncated 0.503, chunked best 0.867 (11-model-selection.md:170; L373) |
| R10 Text-first scope (voice/video transcribed first; images out) | rule | 00-knowledge-pipeline-v1.md:529 | core pipeline reads text | n/a | unknown (scope rule) | never measured |
| R11 Intake tool candidates: language ID, simhash/minhash, Presidio/regex PII, trafilatura | technique | 08-compute-and-runs.md:93; 08-compute-and-runs.md:94; 08-compute-and-runs.md:95; 08-compute-and-runs.md:96 | route non-English, near-duplicates, keep private text local, clean bodies | not found as named tools; near-duplicate checks exist (`projects/world-state/leakage_check.py` `projects/world-state/neardup_check.py` `projects/world-state/journal.py`) | no (playbook: not tested) | never measured |


### Read: Stage code (projects/world-state)
| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/live_trace.py` | fast-chain runner (G0 and per-article stages) | reads queue rows by column allowlist, builds the text, runs every fast stage, hash-chained trace | **yes**: `kit/live/chain_windows.py` step 1 (L); also imported by S | queue `/workspace/data/newsreader/queue.sqlite` (read only); fast-chain model ids hard-coded at live_trace.py:69,78,298. Model ids `BAAI/bge-small-en-v1.5`, `intfloat/e5-small-v2` hard-coded | fast chain p50 335, p90 654 ms on 303 stories (`integration-2026-12-05/foundation/f1.md`); G0 accuracy never measured | no |
| `projects/world-state/journal.py` | story keys, duplicate class, durable journal (rules) | first / copy / republished per story; append-only record | **yes**: L (also C via consolidate) | no model; default dir `projects/world-state/runs/journal` | p90 541 ms with it on (L2898, `projects/world-state/live_trace_v4.py` comment); duplicate accuracy never measured | no |
| `projects/world-state/verify_trace.py` | trace checker | recomputes the hash chain and checks a trace folder against the schema | no (text mention only; run by hand) | none | never measured (structural check) | no |
| `projects/world-state/live_gaps.py` | gap codes (rules) | per-article gap codes and run.json totals; no accuracy columns | **yes**: L | none | never measured | no |


### Read: Kit, simulation checks, Lean proofs, ledger rules
No `kit/` file and no Lean proof is specific to Read. Intake, journal and dedupe checks sit in Cross-stage (`simulation/check-durable.py`, `simulation/check-flow.py`).

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/build-ce-fixture.py` | tool (second source) | Builds the staged window from the Wikipedia current-events adapter (`projects/world-state/source_adapters.py`) | standalone fixture builder | ran 11-24 (L3021) | round C passed its registered items: 64 of 64 traced, 27 outlets (L3021); structural, not outside truth |
| `simulation/fetch-ce-articles.py` | tool (public page fetch) | Saves the first cited page of each bullet, obeys robots.txt; uses the public internet at build time | standalone, not in the chain | not run today (network) | round C2 predicted in L3023; its score was not read |

## Stage: Understand

### Understand: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| U1 G3a sparse classify: hashed char/word n-grams + logistic / fastText-like | gate | 00-knowledge-pipeline-v1.md:53; 00-knowledge-pipeline-v1.md:65; 00-knowledge-pipeline-v1.md:122; 00-knowledge-pipeline-v1.md:521; 04-student-model.md:23 | multilabel Domain, Area, function, conditions; benchmark first | partial: `projects/world-state/build_sparse_heads.py` `projects/world-state/kind_cascade.py` `projects/world-state/sparse_topic_human.py`; hashed model not in the chain (foundation-map G3a) | yes offline (`projects/world-state/runs/pulse/kind_cascade.json`); no in live chain | per kind F1 in `projects/world-state/runs/pulse/kind_cascade.json`; sparse word+char n-grams +0.03 AUC over static embedding (L211) |
| U2 G3b compact quantized encoder on unresolved heads; abstain | gate | 00-knowledge-pipeline-v1.md:54; 00-knowledge-pipeline-v1.md:59; 00-knowledge-pipeline-v1.md:95; 04-student-model.md:23 | invoke per unresolved head, not per document | `projects/world-state/expert1_runtime.py` `projects/world-state/live_trace.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (encoder heads); selective escalation per head not shown | heads on vs off MN-DS top-2 0.795 vs 0.793, encoder skipped 17.7% (`projects/world-state/runs/pulse/lap1_exit.json`); cascade 9.3 ms mean (04-student-model.md:23) |
| U3 Classification cascade: rules, sparse, calibration gate, encoder, abstain, journal | technique | 00-knowledge-pipeline-v1.md:89; 00-knowledge-pipeline-v1.md:100 | accept per head; keep uncertainty; journal provenance | partial: `projects/world-state/kind_cascade.py` `projects/world-state/route.py` `projects/world-state/decider.py` `projects/world-state/live_trace.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (rules/heads/decider; not the full sparse-first order) | rules/sparse/encoder compared per kind (`projects/world-state/runs/pulse/kind_cascade.json`) |
| U4 Calibrated confidence and per-head thresholds on held-out data; recheck under drift | rule | 00-knowledge-pipeline-v1.md:120; 14-routing-and-anchors.md:13 | raw scores are not confidence; cut-off set on dev, applied once | `projects/world-state/selective_check.py` `projects/world-state/landing_calibrate.py` `projects/world-state/calibrate_topic.py` | yes (`projects/world-state/runs/pulse/selective_check.json`) | sealed story type 0.950 at coverage 0.921; topic top-2 0.955 at 0.870 (14-routing-and-anchors.md:13); topic calibration error about 0.09. Agreement with Sonnet for story type |
| U5 Sparse-first escalation versus encoder-on-every-item experiment | proof | 00-knowledge-pipeline-v1.md:122; 00-knowledge-pipeline-v1.md:453; 00-knowledge-pipeline-v1.md:542 | equal data and hardware; per-head accuracy and throughput | `projects/world-state/round1_cascade.py` `projects/world-state/kind_cascade.py`; card `kit/live/round_cards/R1_sparse_first.json` | unknown (prediction L1117; score line not opened) | never measured as a registered live-chain comparison |
| U6 BitMob Domain (topic) | model | 15-bitmob-stack.md:91; README.md:43; 08-compute-and-runs.md:103 | two best topic guesses; judged on public human labels | `projects/world-state/expert1_runtime.py` `projects/world-state/reranker.py` `projects/world-state/sparse_topic_human.py` `projects/world-state/runs/expert1/expert1_v6b_student.pkl` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | MN-DS fresh top-2 0.799, n=1,600 (`projects/world-state/runs/pulse/anchor_mnds_fresh_v6b-student.json`); re-ranker top-1 0.696, top-2 0.850 (`integration-2026-12-05/foundation/f5.md`) |
| U7 BitMob Function (story type / content function) | model | 00-knowledge-pipeline-v1.md:109; 15-bitmob-stack.md:92 | fact, opinion, forecast, unclear; outside fact-vs-opinion judge | `projects/world-state/runs/expert1/expert1_v6b_student.pkl` `projects/world-state/runs/pulse/function_head_v1/function_head.pkl` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (story head; sentence head on slow clock, `integration-2026-12-05/foundation/f4.md`) | CheckThat balanced accuracy 0.684 story type (`projects/world-state/runs/pulse/anchor_checkthat_v6b-student.json`); sentence head AUC 0.791, bar 0.85 not met (L2795) |
| U8 BitMob Condition (change type and direction; Conditions head) | model | 00-knowledge-pipeline-v1.md:110; 15-bitmob-stack.md:93; 00-knowledge-pipeline-v1.md:553 | rising/falling/delayed/disrupted/expanded with direction, multilabel | `projects/world-state/expert1_runtime.py` `projects/world-state/direction_v1.py` `projects/world-state/build_pulse_kind_heads_v2.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (direction abstains often) | SENTiVENT finance direction all-items 0.859 (`integration-2026-12-05/foundation/f5.md`); presence: no outside score (15:93 'none found') |
| U9 BitMob Area (seeded or accepted Areas) | model | 00-knowledge-pipeline-v1.md:108; 15-bitmob-stack.md:94 | one or more Areas from anchors + evidence record | partial: `projects/world-state/t84_area_head.py` `projects/world-state/live_trace.py` (chain 'area_function' stage is topic+story heads); judge not defined | yes offline (T84); Area model not in chain | never measured against human Areas (topic roll-up only); L1846 outside accuracy 0.58 level-1 |
| U10 BitMob Capability (known ids or candidates; reusable across Areas) | model | 00-knowledge-pipeline-v1.md:111; 00-knowledge-pipeline-v1.md:257; 15-bitmob-stack.md:95 | recurring verb-object phrases across Areas | `projects/world-state/t99_capability.py` `projects/world-state/t222_capability_rows.py` `projects/world-state/concepts_v0.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (capability_list stage per status.json 11-26) | never measured |
| U11 BitMob Novelty (known/emerging/unsupported; routing only) | model | 00-knowledge-pipeline-v1.md:112; 00-knowledge-pipeline-v1.md:554; 15-bitmob-stack.md:96 | never invents ontology; unknowns to a review queue | partial: `projects/world-state/t85_novelty.py` `projects/world-state/t169_novelty_pilot.py` `projects/world-state/journal.py`; no model | no model (`integration-2026-12-05/foundation/f4.md`: duplicate-key proxy only) | pilot AUROC 0.51, rejected (L2791) |
| U12 One question per head; output shape fits question; abstain cases stated | rule | 01-frame-the-task.md:8; 01-frame-the-task.md:10; 01-frame-the-task.md:23 | task card lists questions, shapes, budget, floors, owner sign-off | `templates/task-card.md` | unknown | never measured |
| U13 Shared encoder, many heads; one read per article | technique | 04-student-model.md:10; 11-model-selection.md:12 | one forward pass; extra heads cheap | `projects/world-state/expert1_runtime.py` `projects/world-state/build_v6_student.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | reads 95% under 22.6 ms, 643 MB (11-model-selection.md:168) |
| U14 Trunk mdbr-leaf-mt (adopted); bge-small and granite retired | model | 11-model-selection.md:36; 11-model-selection.md:168; 11-model-selection.md:174 | shared encoder, 512 tokens | `projects/world-state/build_expert_trunk.py` `projects/world-state/trunk_compare.py` | yes (L381; inside v6b student) | topic top-2 0.883, story 0.911 vs Sonnet (L381); joining 0.683 vs 0.648 |
| U15 Field-scan encoder shortlist (F2LLM-v2, harrier, gte, GIST, nomic, e5, UltraBERT and others) | model | 11-model-selection.md:34; 11-model-selection.md:48; 11-model-selection.md:60; 11-model-selection.md:82 | screen only; decide on our own items; custom code needs yes | `projects/world-state/mteb_field.py` `projects/world-state/stack_field.py` | yes scan (L376-L377); most models not run | leaderboard figures only (11-model-selection.md:28); no own measure for unrun models |
| U16 Tags and spans: trunk token head vs GLiNER2.5-small / GLiNER family; free-form tags merged to canonical tag | model | 11-model-selection.md:22; 11-model-selection.md:89; 11-model-selection.md:112; 11-model-selection.md:175 | tags naming capabilities, concepts, entities on full articles | `projects/world-state/tag_pilot.py` `projects/world-state/tag_head2.py` `projects/world-state/t73_gliner.py`; GLiNER2.5 not found | yes pilots (L384, L389); not in chain | Clef-verified acceptance only (agreement); never measured against outside truth |
| U17 Long-context / Matryoshka / prefix features | technique | 11-model-selection.md:156; 11-model-selection.md:157; 11-model-selection.md:176 | use only if coarse clustering or long input needs it | `projects/world-state/long_context_test.py` | yes test (L373) | Granite 8k late recall@1 0.643 (11-model-selection.md:170) |
| U18 Local cheap-tool registry: TF-IDF+LR, potion static embeddings, HDBSCAN, Qwen2.5-0.5B next-token | technique | 08-compute-and-runs.md:56; 08-compute-and-runs.md:62; 08-compute-and-runs.md:63; 08-compute-and-runs.md:64; 08-compute-and-runs.md:65 | print majority baseline and per-class scores | `projects/world-state/ontology_probe.py` `projects/world-state/compare_tools.py` `projects/world-state/density_probe.py` `projects/world-state/calibrate_probe.py` | yes (08 table, 2026-10-30) | topic 0.54/0.62; HDBSCAN purity 0.5-0.6; 0.5B story 0.72 below baseline 0.89 (agreement with Sonnet) |
| U19 Candidate tools by position: spaCy, compromise, wink, GLiNER, dateparser, quantulum, e5/bge, GLiClass, NLI zero-shot, SetFit, fastText, LightGBM, calibration, lexicons, VADER, YAKE/KeyBERT, tiny LLM | technique | 08-compute-and-runs.md:87; 08-compute-and-runs.md:97; 08-compute-and-runs.md:109; 08-compute-and-runs.md:119 | survey; prove each on a test before use; data stays private | spaCy and e5 used (`projects/world-state/live_trace.py`); KeyBERT in `projects/world-state/article_techniques.py`; compromise, wink, dateparser, quantulum, SetFit, LightGBM, GLiClass, VADER, YAKE not found | yes (partly): mixed: spaCy/e5 yes; rest unknown or no | only rows marked measured in 08:103-08:117 |
| U20 Whole-contract cheap probe (ontology_probe) incl. any-change gate and short Haiku gate | technique | 08-compute-and-runs.md:70; 08-compute-and-runs.md:74; 08-compute-and-runs.md:115 | gate in front of the expensive question | `projects/world-state/ontology_probe.py` `projects/world-state/pregate_test.py` `projects/world-state/specs/world_state_gate_v1.json` | yes (2026-10-30) | AUC 0.88 any condition moving; Haiku gate finds 25 of 27 Sonnet yeses (08:74, 08:115). Agreement |
| U21 Encoder recipe: small student 4 layers/384, backbone variants, new-head learning rate, class weights | technique | 04-student-model.md:7; 04-student-model.md:12; 04-student-model.md:26 | stop growing when dev stops; heads 2e-3 vs 4e-5 | `kit/student/train.py` `projects/world-state/finetune_cpu3.py` `projects/world-state/build_v6_student.py` | yes (students exist `projects/world-state/runs/expert1/expert1_v6b_student.pkl`) | Ettin-17M 44 ms vs own 77 ms per window (04:13); encoder cascade topic +0.054 (10-lessons.md:101) |
| U22 What did not help (more rows, static distil, joint softmax, third voters; "larger encoder" and "more positives" are not in the cited lines) | rule | 04-student-model.md:31; 10-lessons.md:40; 10-lessons.md:41; 10-lessons.md:42; 10-lessons.md:43 | do not repeat without a new reason | `projects/world-state/runs/pulse/` | yes (L624-L662, L233-L297) | presence alpha within +-0.03 (04:32) |
| U23 Function and factuality heads attached to chain | gate | 00-knowledge-pipeline-v1.md:109; 15-bitmob-stack.md:56 | trained heads answer per sentence | `projects/world-state/runs/pulse/function_head_v1/function_head.pkl` `projects/world-state/runs/pulse/factuality_v1/factuality_head.pkl` | yes: slow clock yes (303 of 303, `integration-2026-12-05/foundation/f4.md`); fast chain no | factuality balanced acc 0.56-0.63, bar 0.80 not met (L2795) |


### Understand: Stage code (projects/world-state)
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


### Understand: Kit, simulation checks, Lean proofs, ledger rules
The teacher and student kit is the build side of playbook 00 section 13. It does not run on a story.

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/BitMobFlow.lean` | Lean proof | Six theorems on a rule model: a settled and validated tool answer never calls the teacher; teacher and model are reached only when open; only a tools answer has strength "proved"; no model means no model call; unvalidated is never "proved". Plus 10 decided examples (retrain trigger and others). Says nothing about the Python or accuracy | standalone; no Python mirror found by search | compiled today, Lean 4.35.0, network removed, exit 0 | never measured |
| `projects/world-state/lean/Routing.lean` | Lean proof | One theorem, `route_total`, is trivial (the function returns some value). The real content is 4 decidable examples: unanimous votes accept, 2-2 split keeps a soft target, soft counts sum to 4. General sum identity stated as NOT proved | standalone (labelling rule) | compiled today, Lean 4.35.0, network removed, exit 0 | never measured |
| `projects/world-state/lean/TopicMap.lean` | Lean proof | Six `decide` theorems on the 49-row topic table: 49 rows, every topic but `other` has a category, `other` maps to none, ids under 17, at most 3 per topic, no category unreachable | mirrors `projects/world-state/specs/topic_to_iptc_v1.json`, which `projects/world-state/live_trace.py` loads | compiled today, Lean 4.35.0, network removed, exit 0 | table equals the spec today: 49 of 49 rows (my compare). Coverage only, no accuracy |
| `projects/world-state/lean/FieldGate.lean` | Lean proof | Three theorems on the go / revise / park rule (fail of check 1 or 5 parks; go needs the checks; no third revise round) and 2 examples | mirrored by `projects/world-state/traits_gate_outcomes.py`; offline | compiled today, Lean 4.35.0, network removed, exit 0 | never measured (logic only) |
| `projects/world-state/lean/TraitsGate.lean` | Lean proof | No theorems: 4 decidable examples applying a copy of FieldGate to four traits (generated) | standalone record | compiled today, Lean 4.35.0, network removed, exit 0 | record of T40, not a measure |
| `projects/world-state/lean/TraitsGateV1.lean` | Lean proof | No theorems: 7 decidable examples, same copied rule, two revised trait wordings | standalone record | compiled today, Lean 4.35.0, network removed, exit 0 | record of T41; its reliability inputs were model raters |
| `projects/world-state/lean/TrainReady.lean` | Lean proof | Three theorems (Claude agreement is never trainable; a rising curve is never trainable; "trainable" implies the low end clears the bar, beats the guess, plateaued, admissible judge) plus 22 decidable examples: 6 synthetic and 16 recorded target rows | generated rows via `projects/world-state/train_ready_gen.py`; offline | compiled today, Lean 4.35.0, network removed, exit 0 | recorded rows are old measurements, not re-measured |
| `projects/world-state/lean/PairStats.lean` | Lean proof | Two theorems, `balanced_case` and `skewed_case`: exact fractions for two worked 2x2 tables only (concrete cases) | reference for agreement statistics; offline | compiled today, Lean 4.35.0, network removed, exit 0 | never measured |
| `projects/world-state/lean/FitChecks.lean` | Lean proof | Six theorems: vote status rule on four votes; binary alpha is at most 1 and equals 1 exactly under its stated condition; one worked alpha case. Proves the maths model, not the fitness screen script (file header) | listed as a step in `projects/world-state/field_check_run.py`; offline | compiled today, Lean 4.35.0, network removed, exit 0 | never measured |
| `projects/world-state/lean/Verdict.lean` | Lean proof | Six theorems on alpha bands (clear at 800, tentative 667 to 799, reject below), total, monotone, edge values | model of `projects/world-state/qualify.py` bands; offline | compiled today, Lean 4.35.0, network removed, exit 0 | never measured; band source is secondary (file header) |
| `projects/world-state/lean/MavenFactFit.lean` | Lean proof | Seven theorems on one outside paper's counts: "yes" needs a certain event, certain is not enough, class totals, sample sizes needed, rare classes too small. Fixes what the check can show; proves no accuracy | standalone | compiled today, Lean 4.35.0, network removed, exit 0 | never measured here (counts copied from the paper) |
| `projects/world-state/lean/PresenceReady.lean` | Lean proof | Six theorems: with 1997 items the low end beats always-"no" only from 1804 correct; error budget at minimum recall; none of 45 listed ROC points of one head meets the rule (`head_never_ready`) | standalone record of an older pulse reader | compiled today, Lean 4.35.0, network removed, exit 0 | negative result; truth is Sonnet labels (file header), so agreement, not accuracy |
| `projects/world-state/lean/PresenceWhy.lean` | Lean proof | 17 `decide` theorems counting what four raters (Sonnet, Qwen, Gemma, Jev) said on a 144-item suite and 151 positives; no theorem about why | standalone record, generated by `projects/world-state/lean/gen_presence_why.py` | compiled today, Lean 4.35.0, network removed, exit 0 | rater counts only; no outside truth |
| `kit/teacher/task_spec.py` | tool / provenance rule | Spec for one labelling request: prompt version, model, spend cap, layers, guideline | standalone build-side tool | unit tests today: 14 of 14 OK, mocked clients, no network (`kit/teacher/tests/test_teacher.py`) | no accuracy measure |
| `kit/teacher/candidates.py` | tool | CPU proposers find candidate spans; teacher only labels candidate ids | standalone build-side tool | unit tests today: 14 of 14 OK, mocked clients, no network (`kit/teacher/tests/test_teacher.py`) | never run on real data: no research-ledger line naming it was found |
| `kit/teacher/claude_batch.py` | tool (hosted teacher) | Claude batch labelling with provenance and cost cap | standalone build-side tool | unit tests today: 14 of 14 OK, mocked clients, no network (`kit/teacher/tests/test_teacher.py`); hosted path not run today | two paid batches recorded with its price file: 399 and 390 labels, 0.69 USD (L549) |
| `kit/teacher/open_model.py` | tool (GPU teacher) | Same spec against an OpenAI-compatible endpoint | standalone build-side tool | unit tests today: 14 of 14 OK, mocked clients, no network (`kit/teacher/tests/test_teacher.py`); endpoint path not run | never run on real data: no research-ledger line naming it was found |
| `kit/teacher/qualify.py` | gate D4 | Teacher pilot against gold; pass if lower bound at least 0.8 x rater agreement | standalone build-side tool | unit tests today: 14 of 14 OK, mocked clients, no network (`kit/teacher/tests/test_teacher.py`) | no result from this kit file found |
| `kit/student/core.py` | library | Windows, span encode and decode shared by train, export, runtime, bench | standalone build-side tool | unit tests today on `kit/student/core.py` only: 14 run, 1 skipped, OK (`kit/student/tests/test_core.py`) | no accuracy measure |
| `kit/student/train.py` | tool (GPU) | Shared encoder with span and sequence heads | standalone build-side tool | not run (needs GPU) | never run on real data: no research-ledger line naming it was found |
| `kit/student/export.py` | gate M3/M4 | ONNX export, parity, int8 pick by a rule written first | standalone build-side tool | not run today | never run on real data: no research-ledger line naming it was found |
| `kit/student/runtime.py` | tool | CPU inference: text to spans and labels | standalone build-side tool | not run today | never run on real data: no research-ledger line naming it was found; the article chain does not import it |
| `kit/student/bench.py` | gate M5 | Speed on one machine | standalone build-side tool | not run today | never run on real data: no research-ledger line naming it was found |
| `kit/student/ship_check.py` | gate M7 | Clean environment reproduces harness output byte for byte | standalone build-side tool | not run today | never run on real data: no research-ledger line naming it was found |
| `kit/student/tokenizer_parity.py` | gate M6 | Runtime tokenizer equals training tokenizer on every item | standalone build-side tool | not run today | never run on real data: no research-ledger line naming it was found |

## Stage: Extract

### Extract: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| E1 G1 fused structural scan (SIMD/bit masks, precompiled FSMs; spot map; clause cues; entity candidates) | gate | 00-knowledge-pipeline-v1.md:25; 00-knowledge-pipeline-v1.md:51; 00-knowledge-pipeline-v1.md:183; 00-knowledge-pipeline-v1.md:531 | word/span offsets; preserve raw source on unsupported structure | Python only: `projects/world-state/scan_gate.py` `projects/world-state/span_rules.py`; Rust/SIMD scan not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (Python) | never measured for Rust; Python span rules median 2.3 ms (`projects/world-state/runs/pulse/parity_span.json`) |
| E2 Scan tool (11 spot classes) | tool | 15-bitmob-stack.md:48 | one pass of fixed patterns | `projects/world-state/scan_gate.py` `projects/world-state/span_rules.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| E3 Date resolver | tool | 15-bitmob-stack.md:49 | calendar date or relation to article date | `projects/world-state/scan_gate.py` `projects/world-state/span_rules.py` `projects/world-state/lean/SpanDates.lean` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured against truth; date recall 0.335 vs spaCy NER (`projects/world-state/runs/harvest/recall_audit.json`, agreement) |
| E4 Sentence splitter | tool | 15-bitmob-stack.md:50 | end at . ! ? before capital, digit, quote | `projects/world-state/facts_lib.py` `projects/world-state/extract.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| E5 G2 semantic constraint solver: bounded predicate-role templates; entities, roles, actions, negation, time, attribution | gate | 00-knowledge-pipeline-v1.md:26; 00-knowledge-pipeline-v1.md:52; 00-knowledge-pipeline-v1.md:71; 00-knowledge-pipeline-v1.md:17 | subject/predicate/object with qualifiers; escalate ambiguous roles; never skipped because Area is confident (0:59) | `projects/world-state/facts_lib.py` `projects/world-state/spo_chains.py` `projects/world-state/claims_v1.py` `projects/world-state/claims_units.py`; Rust solver not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (claims on slow clock) | CaRB test F1 0.565, in-house scorer (L2863; `integration-2026-12-05/foundation/f5.md`) |
| E6 Parse (spaCy POS, dependency, entity types); replace glue with heads over time | tool | 15-bitmob-stack.md:51; 04-student-model.md:21 | external parser; POS head planned | `projects/world-state/extract.py` `projects/world-state/live_trace.py`; POS head not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | spaCy 57 of 228 ms per article (04:21) |
| E7 Fact extractors (amount, date, name, triple) | tool | 15-bitmob-stack.md:52 | facts as observation/event-time/anchor candidates | `projects/world-state/facts_lib.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | verb-of-triple recall on MAVEN-FACT triggers 0.609 (`projects/world-state/runs/harvest/toolchain_measure/toolchain_measure.json`); amount recall 0.911 vs spaCy (agreement) |
| E8 Binder | tool | 15-bitmob-stack.md:53 | attach fact to counted noun and governing verb | `projects/world-state/facts_lib.py` `projects/world-state/binder_rules.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | rule binder agrees 0.854 with spaCy binder on amounts (`projects/world-state/runs/pulse/binder_rules.json`, agreement) |
| E9 Validator (literal, reads back, bound, one sentence) | gate | 15-bitmob-stack.md:54; 15-bitmob-stack.md:20 | stated/unbound/invalid; only all-four = proved | `projects/world-state/facts_lib.py` `projects/world-state/stated_facts.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | newer mechanical validator on 100 drawn claims: 56 pass literal+binding, bar 0.80 not met (L3283) |
| E10 Independent counter | tool | 15-bitmob-stack.md:55 | separate rule to measure extractor coverage | `projects/world-state/facts_lib.py` | yes (status.json 11-26: ran 463 of 464) | never measured |
| E11 Factuality tagger and mapping to six factuality values | tool | 15-bitmob-stack.md:56; 15-bitmob-stack.md:73; 00-knowledge-pipeline-v1.md:139 | first-match rules per sentence; keep Planned/Predicted/Denied | `projects/world-state/analyze2.py` `projects/world-state/extract.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (tags_bundles stage) | MAVEN-FACT acc3 0.878, balanced 0.47, below constant 0.948 (`projects/world-state/runs/harvest/toolchain_measure/factuality_maven.json`); v2 0.920 / 0.54 (`projects/world-state/runs/harvest/toolchain_measure/factuality_v2.json`) |
| E12 Change lexicon (condition, direction, changing thing, negated) | tool | 15-bitmob-stack.md:57; 03-teacher-labels.md:45; 08-compute-and-runs.md:112 | predicate cue tied through parse tree | `projects/world-state/analyze2.py` `projects/world-state/extract.py` `projects/world-state/dir_lexicon.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (tags_bundles stage) | direction balanced accuracy 0.69 vs model consensus (03-teacher-labels.md:45) |
| E13 Place linker | tool | 15-bitmob-stack.md:58; 00-knowledge-pipeline-v1.md:552 | ordered match rules to a country | `projects/world-state/structure_pack.py` `projects/world-state/extract.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | GeoNames 125 names: mislinks 64 to 0, answered 122 (`integration-2026-12-05/foundation/f5.md`); country share 0.743 on 300 (`projects/world-state/runs/harvest/extract_score.json`, coverage) |
| E14 Entity types / unseen-entity extraction | model | 00-knowledge-pipeline-v1.md:206; 00-knowledge-pipeline-v1.md:465 | never require a catalog name; strict entity and relation F1 incl. unseen names | `projects/world-state/fewnerd_typing.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | Few-NERD test F1 0.713 coarse, 0.566 fine (L2883); unseen-name split never measured |
| E15 Semantic data contract: SemanticFragment / ClassifiedObservation (spans, predicate, factuality, polarity, ids, model and ontology version) | rule | 00-knowledge-pipeline-v1.md:124; 00-knowledge-pipeline-v1.md:143; 00-knowledge-pipeline-v1.md:156; 00-knowledge-pipeline-v1.md:520; 15-bitmob-stack.md:61 | compact observations with evidence offsets and versions | partial: `projects/world-state/live_trace_schema.json` `projects/world-state/live_trace_schema_v4.json` `projects/world-state/facts_lib.py`; ids, polarity, tenant, hash unfilled (15:75) | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (Python records, not the Rust types) | fragments with sentence found in story 7,507 of 7,507; term spans outside sentence 288 (L3355) |
| E16 Evidence record and label strength (proved / rule / weak) | rule | 15-bitmob-stack.md:14; 15-bitmob-stack.md:15; 15-bitmob-stack.md:19; 15-bitmob-stack.md:21; 15-bitmob-stack.md:23 | tools first on every article; each item tool+version+span; model never 'proved' | `projects/world-state/extract.py` | yes harvest (L1043-L1044); live chain keeps its own trace rows | 5,000 records, 92.6 per second without reader (`projects/world-state/runs/harvest/extract_score.json`) |
| E17 Toolchain rules: each tool has a point, a measured value test, live if it adds value, add/retire by test | rule | 15-bitmob-stack.md:77; 15-bitmob-stack.md:79; 15-bitmob-stack.md:80; 15-bitmob-stack.md:81; 15-bitmob-stack.md:82 | unmeasured tools listed as unmeasured on Solver page | `projects/world-state/solver_shape_page.py` `projects/world-state/toolchain_measure.py` | yes (partly): partly: L1118 12 of 22 tools in live chain, source capture not wired | many tools never measured (rows above) |
| E18 Rust compiled tool rules with Python as differential reference | rule | 15-bitmob-stack.md:26; 15-bitmob-stack.md:133; 00-knowledge-pipeline-v1.md:168; 00-knowledge-pipeline-v1.md:174 | Rust target, packed ids, bounded buffers, Lean rule holds | only the decider: `projects/world-state/rust_pulse/src/decider.rs`; other tools not found | yes (partly): decider only (L1013) | 6.01 ns per decide (`projects/world-state/runs/pulse/rust_decider_flat.json`) |
| E19 No full AMR on intake | rule | 00-knowledge-pipeline-v1.md:17; 00-knowledge-pipeline-v1.md:532 | minimal roles/predicates/context | `projects/world-state/facts_lib.py` | yes (none in chain; read from F1 stage list) | never measured |
| E20 Structure layer and claim pattern (NER, reporting verbs, claimer, quotes, modals, hedges, negation, realis, entity linking) | technique | 03-teacher-labels.md:44; 03-teacher-labels.md:51 | sentence split to claim and claimer | `projects/world-state/structure.py` `projects/world-state/claims_v1.py` `projects/world-state/span_quotes.py` | yes (partly): partly (claims on slow clock, T) | story type balanced accuracy 0.64 (03:44, agreement) |


### Extract: Stage code (projects/world-state)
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


### Extract: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/SpanDates.lean` | Lean proof | Five theorems on day numbers: a bare or "last" weekday lands on that weekday inside the window; a valid day is at most 31. Plus 6 decidable calendar examples (leap years, month 13) | spec of `projects/world-state/scan_gate.py` date resolve (run path); no differential test against the Python found | compiled today, Lean 4.35.0, network removed, exit 0 | date accuracy never measured (foundation map, G1) |
| `projects/world-state/lean/GistSelect.lean` | Lean proof | Seven theorems on greedy sentence selection for any similarity table: indices in range, no repeat, word budget kept, at most `fuel` pieces, adding a piece never lowers coverage. One example uses `native_decide` (trusts the compiler) | reference for `projects/world-state/gist.py`; offline experiments, not in the chain runners | compiled today, Lean 4.35.0, network removed, exit 0 | selection quality is not proved |
| `simulation/check-lexicons.py` | gate (00.1 round E) | Word lists load from data, are WordNet-consistent, no literals left in code, on/off switch works | standalone gate over run-path modules | 5 of 5 recorded (L3016); not run today | equivalence passed: same outputs before and after the move, CaRB F1 0.565 unchanged (L3013) |

## Stage: Connect

### Connect: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| C1 G4 Align: stable ids, inverted indexes, typed relation matching; linked observations, evidence sets, conflicts | gate | 00-knowledge-pipeline-v1.md:28; 00-knowledge-pipeline-v1.md:55; 00-knowledge-pipeline-v1.md:523 | async journal consumer; escalate unresolved identity/contradiction | `projects/world-state/g4_align.py` `projects/world-state/fact_join.py` `projects/world-state/consolidate.py` `simulation/g4-align.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (consolidation) | ECB+ fact join F1 0.513 fixture, 0.506 full (`integration-2026-12-05/foundation/f5.md`) |
| C2 Candidate lookup (entity, predicate, area indexes, tenant-scoped) | technique | 00-knowledge-pipeline-v1.md:265; 00-knowledge-pipeline-v1.md:268 | indexed candidates, bounded search (0:476) | `projects/world-state/g4_align.py`; tenant scoping not found | yes (alignment ran); tenant no | never measured |
| C3 Match score w_e E + w_p P + w_r R + w_t T + w_c C; weights evaluated on labeled pairs | technique | 00-knowledge-pipeline-v1.md:274; 00-knowledge-pipeline-v1.md:277 | design, to be evaluated on same/nonmatch pairs | formula not found as written; learned pair scorer `projects/world-state/fact_join.py` `projects/world-state/fact-join-model.json` | yes: substitute yes | ECB+ F1 0.513 (L2956) |
| C4 Contradictions kept as explicit conflict edges, never overwritten | rule | 00-knowledge-pipeline-v1.md:277; 00-knowledge-pipeline-v1.md:324 | preserve both claims | `projects/world-state/g4_align.py` `projects/world-state/consolidate.py` `simulation/check-contradictions.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (0 contested on 303) | synthetic 6 of 6 pairs (L2857); never measured on outside truth |
| C5 Cross-document identity: same name vs same entity; same_as needs strong evidence | rule | 00-knowledge-pipeline-v1.md:248; 00-knowledge-pipeline-v1.md:322 | identity resolution | `projects/world-state/g4_align.py` `projects/world-state/wikidata_cache.py` `projects/world-state/identity_audit.py`; same_as relation name not found | yes (T) | Wikidata name check conflict 0.90, 85 of 94 (L2885); 1 wrong merge in 61 internal (L2900) |
| C6 Entity linking / canonical identity (ReFinED, entity-linkings) | model | 11-model-selection.md:24; 11-model-selection.md:114; 11-model-selection.md:178 | one stable entity per mention, after tags | not found (only named in `projects/world-state/build_chapter11.py`) | no | never measured |
| C7 Claim comparison: NLI cross-encoder (nli-deberta-v3 xsmall/small, ModernCE, EttinX) and rerankers | model | 11-model-selection.md:25; 11-model-selection.md:118; 11-model-selection.md:130; 11-model-selection.md:140; 11-model-selection.md:177 | agree/contradict/extend/gap | `projects/world-state/claim_pairs.py` `projects/world-state/claim_test.py` `projects/world-state/run_claim.py` `projects/world-state/run_pairs.py`; not in chain | yes pilot (L419, L1420 snapshot `projects/world-state/runs/snapshots/claim_test_nli-deberta-v3-small.json`) | never measured against a passed outside bar; L1420 closes without stating one |
| C8 Joining and clustering articles and tag variants | technique | 11-model-selection.md:23; 11-model-selection.md:176 | trunk embeddings + chunking, joined at tag level | `projects/world-state/trunk_compare.py` `projects/world-state/developments_v0.py` | yes | neighbour topic agreement 0.683 (11-model-selection.md:168, agreement) |
| C9 Duplicates are counts; syndication detected; independent publishers = strength | rule | 00-knowledge-pipeline-v1.md:304; 00-knowledge-pipeline-v1.md:551; 00-knowledge-pipeline-v1.md:385 | merged edge keeps fragments; copies not independent | `projects/world-state/consolidate.py` `projects/world-state/repeat_census.py` `projects/world-state/journal.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 22 of 22 structural checks (L2859); syndication never scored against truth; AP copies found undetected earlier (L2952) |
| C10 Knowledge layer check of each new article: confirm, contradict, extend, gap, traced to source | technique | 11-model-selection.md:19 | per-article comparison with what is known | partial: `projects/world-state/consolidate.py` `projects/world-state/concepts_v0.py` (new/reinforced/contested/bridging) | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 7,190 new, 100 reinforced, 0 contested, 72 bridging (`integration-2026-12-05/foundation/f1.md`); accuracy never measured |
| C11 Seeded versioned ontology Domains-Areas-Subareas-Capabilities, typed graph not tree | rule | 00-knowledge-pipeline-v1.md:281; 00-knowledge-pipeline-v1.md:534; 00-knowledge-pipeline-v1.md:555; 15-bitmob-stack.md:25 | versioned; split children inherit label, items re-map by id | `projects/world-state/structure_pack.py` `projects/world-state/evolve.py` `projects/world-state/consolidate.py`; reviewed Area seed not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (IPTC/WordNet linking) | 57% of entities get IPTC place only from article topic (L2796); structure never measured |
| C12 Typed relations and invariants: is_a acyclic, part_of, enables, requires, related_to, same_as, supported_by, contradicts | rule | 00-knowledge-pipeline-v1.md:317; 00-knowledge-pipeline-v1.md:319; 00-knowledge-pipeline-v1.md:326 | typed edges with rules | is_a/part_of/contradict in `projects/world-state/consolidate.py` `projects/world-state/structure_pack.py` `projects/world-state/g4_align.py`; enables, requires, related_to, same_as, supported_by not found by name | yes: is_a yes | is_a acyclicity proved on model (`projects/world-state/lean/Props.lean`, L2878) |
| C13 G5 Evolve: residual micro-clusters, novelty and promotion checks (diversity, coherence, distinctiveness, reuse, explanatory gain, valid relations) | gate | 00-knowledge-pipeline-v1.md:29; 00-knowledge-pipeline-v1.md:56; 00-knowledge-pipeline-v1.md:300; 00-knowledge-pipeline-v1.md:302; 00-knowledge-pipeline-v1.md:524 | candidate or approved revisions; human-reviewed regime before automatic promotion; never block intake (0:477) | `projects/world-state/evolve.py`; coherence, explanatory gain and promote step not found | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 0 promotions, 0 candidates on real stores (L2881); promotion precision never measured; 19 of 19 checks (L2881) |
| C14 DenStream-style stream clustering compared with bounded micro-cluster baseline | technique | 00-knowledge-pipeline-v1.md:67; 00-knowledge-pipeline-v1.md:300 | comparison before choosing | not found (evolve.py:6 says no DenStream) | no | never measured |
| C15 Concept lifecycle states Unaligned-Accumulating-Candidate-Validated-Promoted-Archived | rule | 00-knowledge-pipeline-v1.md:290 | retain history | partial: `projects/world-state/evolve.py` (accumulating, candidate, archived; no validated/promoted) | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| C16 Novelty is routing only; frequent unsupported claim may be a topic, never asserted true | rule | 00-knowledge-pipeline-v1.md:112; 00-knowledge-pipeline-v1.md:311; 00-knowledge-pipeline-v1.md:554 | review queue | `projects/world-state/evolve.py` `projects/world-state/queue_unsure.py`; novelty review queue not found as such | unknown | never measured |
| C17 Domain/Area/Capability as one graph, Capability shared across Areas | technique | 00-knowledge-pipeline-v1.md:250; 00-knowledge-pipeline-v1.md:552 | reuse without duplication; roll-up | partial: `projects/world-state/consolidate.py` `projects/world-state/concepts_v0.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 72 bridging (f1.md) count only; accuracy never measured |


### Connect: Stage code (projects/world-state)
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


### Connect: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/Props.lean` | Lean proof | 19 theorems, no examples: evidence-set merge is idempotent, commutative, associative, replay-safe (as sets) and adds no duplicate key (P1); an is_a insert that would close a cycle is refused and an accepted one keeps the graph acyclic (P4) | spec of `projects/world-state/consolidate.py` (run path); mirror `projects/world-state/props_mirror.py` | compiled today, Lean 4.35.0, network removed, exit 0 | mirror: 0 failures, planted mutant caught (L2878); mirror not rerun today. Keys modelled as numbers; merge commutes modulo the source field |
| `simulation/g4-align.py` | shim | Re-exports `projects/world-state/g4_align.py` (G4/G5 align) | not the run path: `projects/world-state/slow_clock.py` imports the underscore module; this name serves the page loader | not run today | G4/G5 labelled unmeasured in its own header |
| `simulation/check-contradictions.py` | gate (G4) | Synthetic opposite pairs keep both with one edge; non-contradictions give none | standalone | ALL PASS recorded (L2948); not run today | synthetic only; real contradictions never scored against truth (foundation map, G4) |
| `simulation/check-consolidate.py` | gate (00 s18) | Replay hash, independence counting, graph and lineage on consolidation | standalone | 22 of 22 (L2859); ALL PASS again (L2955) | structural only |
| `simulation/check-evolve.py` | gate (G5) | Promotion gates (windows, publishers), no-cycle, lineage, determinism | standalone | 19 of 19 (L2881) | structural; 0 promotion candidates on real stores (L2881) |
| `simulation/check-reinforced-precision.py` | heuristic measure | Flags likely wrong merges among sampled reinforced edges | reached from `simulation/check-alignment.py` | L2962 | unflagged 94.7% (c1) and 87.5% (mix), bar 80%; heuristic, not truth |
| `simulation/check-agent-grounding.py` | automatic measure (who did it) | Stored subject must appear in the sentence subject span | reached from `simulation/check-alignment.py` | L2962 | 94.1% and 93.0%; 7 wrong-agent statements on c1 against a bar of 0: PROVISIONAL (status file 11-26); not outside truth |

## Stage: Knowledge

### Knowledge: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| K1 Durable observation journal (persist before graph work) | gate | 00-knowledge-pipeline-v1.md:27; 00-knowledge-pipeline-v1.md:43; 00-knowledge-pipeline-v1.md:206; 00-knowledge-pipeline-v1.md:537; 15-bitmob-stack.md:38 | versioned batch; replay-safe asynchronous consumers | `projects/world-state/journal.py` `projects/world-state/live_trace.py` `simulation/check-durable.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | replay adds 0 duplicate ticks (L2848) |
| K2 Observation / assertion / concept kept as three layers | rule | 00-knowledge-pipeline-v1.md:240; 00-knowledge-pipeline-v1.md:244 | observation immutable; assertion supported; concept reusable; an event is not automatically a node | `projects/world-state/slow_consolidate.py` `projects/world-state/consolidate.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |
| K3 Two clocks: per-article cascade plus checkpoint consolidation (example every 10k) | technique | 00-knowledge-pipeline-v1.md:42; 00-knowledge-pipeline-v1.md:550 | slow pass merges and promotes/splits | `projects/world-state/slow_clock.py` `projects/world-state/slow_consolidate.py` `projects/world-state/consolidate.py` `kit/live/chain_windows.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`); gated runner refused 12-05 (L3347) | whole window 1,214 s for 303 stories (f1.md); 10k checkpoint never run |
| K4 Level 5 developments | technique | 00.1-knowledge-enhancement-v1.md:48; 00.1-knowledge-enhancement-v1.md:124 | stable groups; beat headline-only by >= 0.05 | `projects/world-state/developments_v0.py` | yes (11-26 pages; re-scored 12-05) | ECB+ F1 0.636 / 0.705 vs headline 0.740-0.778 FAIL (`integration-2026-12-05/foundation/f5.md`) |
| K5 Level 6 change over time: stable development ids and history (round D) | technique | 00.1-knowledge-enhancement-v1.md:49; 00.1-knowledge-enhancement-v1.md:77; 00.1-knowledge-enhancement-v1.md:136 | at least 90% ids survive, 0 collisions, seeded reorder control | `projects/world-state/developments_history.py` `projects/world-state/developments_v0.py` `simulation/check-developments.py` | yes (L3016) | stream survival 97.5%, real rebuild 83% (0.1:77); PASS L3016 |
| K6 Ladder over the window and concept layer (breakdown view in code, not named in playbook text) | technique | 00.1-knowledge-enhancement-v1.md:41 | levels shown as gaps when missing (0.1:64) | `projects/world-state/ladder_v0.py` `projects/world-state/concepts_v0.py` | yes (L3036); not in the 303-story F1 run list | placement ties 45 of 96 (L3036); concepts never measured against truth |
| K7 Round A: unseen window, frozen parameters | gate | 00.1-knowledge-enhancement-v1.md:68; 00.1-knowledge-enhancement-v1.md:75 | gates pass with 0 code edits on unseen | `simulation/check-developments.py` `projects/world-state/developments_v0.py` | yes (L3014) | PASS, 34 articles single event (0.1:75) |
| K8 Round E and standing rule 2: lexicons as data with provenance and lexicons-off test | rule | 00.1-knowledge-enhancement-v1.md:69; 00.1-knowledge-enhancement-v1.md:78 | no area/story/publisher words in code | `projects/world-state/lexicons.py` `projects/world-state/lexicons.json` `simulation/check-lexicons.py` | yes (L3013) | outputs identical on; off: contested 7 to 0 (0.1:78) |
| K9 Round B: ECB+ document groups as outside truth for developments | gate | 00.1-knowledge-enhancement-v1.md:84 | F1 beats headline-only by >= 0.05; gap <= 0.05 | `simulation/check-developments-ecb.py` | yes (`integration-2026-12-05/foundation/f5.md`) | FAIL (L3020, L3039, L3043) |
| K10 Round C: second source adapter (Wikipedia current events) | gate | 00.1-knowledge-enhancement-v1.md:85 | levels 2-11 with 0 edits outside adapter; 0 ungrounded | `projects/world-state/source_adapters.py` `simulation/build-ce-fixture.py` | yes (L3021) | PASS bar items, 64 items (L3021) |
| K11 Round S: 10k items/day replay in <=60 min chunks; identity index (goal S3) | gate | 00.1-knowledge-enhancement-v1.md:38; 00.1-knowledge-enhancement-v1.md:88; 00.1-knowledge-enhancement-v1.md:138 | throughput and identity latency flat in store size | not found | no (not started) | never measured |
| K12 Levels 2 to 4 confidence and promotion bars (assertions, entities, corroboration) | gate | 00.1-knowledge-enhancement-v1.md:121; 00.1-knowledge-enhancement-v1.md:122; 00.1-knowledge-enhancement-v1.md:123 | holds on unseen window; type error rate; at-or-better | `projects/world-state/claims_v1.py` `projects/world-state/fewnerd_typing.py` `projects/world-state/consolidate.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | who-did-it 94/93% automatic (L2962); reinforced precision 95/88% internal (0.1:123) |
| K13 Fingerprint store (parts per item to outcomes, log-odds, repeat on independent sample) | technique | 03-teacher-labels.md:53; 03-teacher-labels.md:55; 03-teacher-labels.md:56; 03-teacher-labels.md:57 | test statistic on an ever-present part; promote only after repeat | `projects/world-state/fingerprint_store.py` | yes (store runs, git-ignored) | top-50 parts repeat 12%/42%/52% at 1k/5k/12k (03:56) |
| K14 Knowledge depth vs ontology refinement; shared core, knowledge view of same edges | rule | 00-knowledge-pipeline-v1.md:283; 00-knowledge-pipeline-v1.md:549 | independent support and change over time; new use = configuration | `projects/world-state/consolidate.py` `projects/world-state/ledger_split.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | never measured |


### Knowledge: Stage code (projects/world-state)
| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/knowledge_yield.py` | yield counts | share reinforced, contested, bridging per window | **yes**: C | none | counts only; F1 window 7,190 new, 100 reinforced, 0 contested, 72 bridging (`integration-2026-12-05/foundation/f1.md`) | no |
| `projects/world-state/slow_consolidate.py` | consolidation runner | writes consolidated, evolved, resource state, truth, answer index (sealed) | **yes**: `kit/live/chain_windows.py` step 3 (C) | calls venv python for ledger_split; default store runs/g4/store.jsonl is absent on disk; the window store is used | F1: rc 0; replay see F2 | no itself (pulls resource files) |
| `projects/world-state/slow_clock.py` | slow per-article pass runner | claims, direction, change proposal, saved heads, identity, contradictions | **yes**: `kit/live/chain_windows.py` step 2 (S) | Chain models + lg + saved heads | 303 of 303 records (F1); about 3.1 s a story on window 102 (map) | no |
| `projects/world-state/developments_v0.py` | TF-IDF agglomerative developments | groups articles into developments, projections | page request only: `simulation/server.py` (P) | reads window files; no model | ECB+ F1 0.636 / 0.705 vs headline-only 0.778: fail (L3020, L3043; F5 V1-V4) | no |
| `projects/world-state/ladder_v0.py` | ladder placement | all news to IPTC level 1, area, development | page request only (P) | none beyond developments | arithmetic verified (L3036); no placement truth | no |
| `projects/world-state/concepts_v0.py` | concept cards and links (rules) | concept graph, triage, time-boxed deep pass | page request only (P) | Wikidata cache, medtop.json, WordNet, `/workspace/probes/persona/rules_v2/resources.csv`, demonyms | never measured; fact coverage internal (L2991) | yes: seed resource definitions from engine file |


### Knowledge: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/check-knowledge.py` | gate (K1 to K8) | Slow pass, consolidation and knowledge file checks on fixed areas | standalone | 24 of 24 on three areas (L3016); 8 of 8 on ce1 (L3021) | structural, except K8 fact-join F1 0.5133, bar 0.49, on ECB+ (L2956) |
| `simulation/check-developments.py` | gate (Level 5, 6) | Developments are grounded quotes, certainty words, stable ids | standalone | 25 of 25 (L3016) | structural |
| `simulation/check-developments-ecb.py` | outside-truth score | Developments grouping against ECB+ document groups | standalone | ran 11-24 to 12-03; figures reproduce today (foundation F5, L3359) | FAIL: F1 0.636, 0.636, 0.705 against headline-only 0.778 (L3020, L3039, L3043); documents are about 2 sentences |
| `simulation/check-ladder.py` | gate (ladder) | Ladder numbers re-derived from the trace; page word and layout bars | standalone, needs a page server | 15 of 15 on two piles (L3036) | shows exact and short only; placement ties 45 of 96 and 61 of 147, no placement bar (L3059) |
| `simulation/check-concepts.py` | gate (concepts) | Contract fields and evidence resolution of the concept layer | standalone | 43 of 43 (L3016) | structural; concepts never measured against truth |
| `simulation/check-coverage-per-word.py` | measure with bars | First ladder screen against a headline list at equal words | standalone | ran 12-03 (L3066) | FAIL: 0.76x and 0.73x of baseline, bar 1.5x (L3066) |
| `simulation/check-triage-stream.py` | observational measure | What is new since last look, on a real window; seeded changes | standalone | ran (L2987) | 8 of 9; compression 1.0 to 1 against bar 10 to 1: FAIL (L2987) |

## Stage: World state

### World state: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| W1 Macro Pulse dimensions V, dV, N, C, U; coverage and freshness reported apart | technique | 00-knowledge-pipeline-v1.md:337; 00-knowledge-pipeline-v1.md:340; 00-knowledge-pipeline-v1.md:343; 00-knowledge-pipeline-v1.md:538 | never one certainty number | `projects/world-state/ledger_split.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (505 states, 43 countries, 2 days) | event-peak 0.205 vs chance 0.206 (L2885; `integration-2026-12-05/foundation/f5.md`) |
| W2 Domain as top-level profile with place and time | rule | 00-knowledge-pipeline-v1.md:552 | Pulse characteristics plus place and time; grow by roll-up | partial: `projects/world-state/ledger_split.py` `projects/world-state/live_trace.py` `projects/world-state/specs/topic_to_iptc_v1.json` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (domain_rollup) | never measured |
| W3 Resources as anchor kind with Conditions head and direction | technique | 00-knowledge-pipeline-v1.md:553 | seed list is an open owner decision | `projects/world-state/ledger_split.py` `projects/world-state/resource_truth.py` `projects/world-state/resource_rule.py` `projects/world-state/specs/resource_status_v1.json` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 0 of 26 resources meet 4 of 4 conditions (L3153) |
| W4 Level 9 relevance and rank / round F ranking truth | gate | 00.1-knowledge-enhancement-v1.md:52; 00.1-knowledge-enhancement-v1.md:86; 00.1-knowledge-enhancement-v1.md:128; 00.1-knowledge-enhancement-v1.md:137 | persistence after freeze must beat recency and random on two windows | `simulation/check-ranking-hindsight.py` | yes: script ran (L3119) | no ranking signal (L3119) |
| W5 ADWIN-style drift detection on class distributions | technique | 00-knowledge-pipeline-v1.md:68; 00-knowledge-pipeline-v1.md:80 | monitor changes | not found | no | never measured; gap noted L782 |


### World state: Stage code (projects/world-state)
| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/ledger_split.py` | resource ledger v0 / ResourceState (rules) | V, change, novelty, conflict, uncertainty per resource, country, day | **yes**: C (subprocess); imported by raw_core | `projects/world-state/specs/iptc_condition_v0.json`, `/workspace/probes/persona/rules_v2/resources.csv` | event peak 25/122 = 0.205, chance 0.206, bar 0.80 (L2885; F5 W1-W2); 0 of 26 resources earn a row (L3153) | yes: resources and condition map are the engine's |
| `projects/world-state/resource_truth.py` | outside-truth checks (Wikipedia Current Events, Wikidata) | event-peak and identity scores, reported not gating | **yes**: C | `/workspace/data/anchors/current_events` (CC BY-SA 4.0), `/workspace/data/anchors/truth`; no network | as above; identity conflict 0.904 (F5 I1) | yes: resource keyword map over engine resources |
| `projects/world-state/current-events-fetch.py` | Wikipedia Current Events fetcher | saves daily snapshots | no (manual fetch) | **internet**: en.wikipedia.org API | not a measure | no |


### World state: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/check-truth.py` | gate + outside truth | Structure of saved Wikipedia current-events and Wikidata snapshots; prints the truth results; network blocked | reached from `projects/world-state/wikidata_cache.py`; standalone | ALL PASS (L2948); not run today | event peak 20.5% against chance 20.6%, bar 80%: FAIL; identity alias conflicts 85 of 94 (L2885, reproduced L3359) |
| `simulation/check-ranking-hindsight.py` | outside-free truth (persistence) | Which ranking rule predicts growth after a freeze | standalone | ran 12-04 (L3119); output `integration-2026-12-03/evidence/conversion-monitor/i6-ranking-output.txt` | no ranking signal: no rule beats both recency and random (L3119) |

## Stage: Decision

### Decision: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| D1 G6 Educate: indexed retrieval, claim/evidence selection, templates; six-part answer (what, changing, why, known, uncertain, adjacent) | gate | 00-knowledge-pipeline-v1.md:31; 00-knowledge-pipeline-v1.md:57; 00-knowledge-pipeline-v1.md:326; 00-knowledge-pipeline-v1.md:330; 00-knowledge-pipeline-v1.md:525 | short sourced answers; no unsupported statement (0:345) | `projects/world-state/educate.py` `simulation/check-educate.py` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) (answer index) | 16 checks pass, pointers 100% on fixtures (L2882); 18 of 18 statements resolve (L3355); answer quality never measured |
| D2 Local non-frontier AI exception path: hard arbitration, narration; budgeted | technique | 00-knowledge-pipeline-v1.md:9; 00-knowledge-pipeline-v1.md:32; 00-knowledge-pipeline-v1.md:225; 00-knowledge-pipeline-v1.md:345; 00-knowledge-pipeline-v1.md:533 | only select cases; proposals validated (cited lines are in 00, not 00.1; label D2 is this inventory's own) | not found in chain (educate is templates) | no | never measured |
| D3 BitMob Router: tools, then admitted model, then teacher | gate | 15-bitmob-stack.md:100; 15-bitmob-stack.md:102; 15-bitmob-stack.md:104; 15-bitmob-stack.md:117 | per head; teacher labels the queue and uncovered heads | partial: `projects/world-state/route.py` `projects/world-state/decider.py` `projects/world-state/jev_wire.py`; call-or-not half open (L1059) | yes: decider yes; live router no | never measured end to end on outside truth |
| D4 Decider outcomes (7) and training-data codes | gate | 15-bitmob-stack.md:105; 15-bitmob-stack.md:107 | one outcome from source, validation, confidence, gate marker | `projects/world-state/decider.py` `projects/world-state/lean/Decide.lean` `projects/world-state/rust_decider/vectors.txt` | yes: 303-story window 12-05, no network (`integration-2026-12-05/foundation/f1.md`) | 0 plain answers; 666 provisional, 909 not admitted, 243 low confidence on 303 (f1.md); 160 of 160 Lean cases (`projects/world-state/runs/pulse/decider_replay.json`); its test passed=false: acc 0.823, low end 0.793 |
| D5 Level 7 meaning / round G entailment harness with shuffled-citation control; owner D1 | gate | 00.1-knowledge-enhancement-v1.md:50; 00.1-knowledge-enhancement-v1.md:70; 00.1-knowledge-enhancement-v1.md:87; 00.1-knowledge-enhancement-v1.md:126; 00.1-knowledge-enhancement-v1.md:133 | no model text in render without D1 | not found | no (blocked D1) | never measured |
| D6 Level 8 projection (forward statements) | technique | 00.1-knowledge-enhancement-v1.md:51; 00.1-knowledge-enhancement-v1.md:127 | precision stated on unseen | `projects/world-state/developments_v0.py` | yes (11-26) | speaker named 8 of 17 (0.1:127) |
| D7 Level 10 reader state (remember since last look) | technique | 00.1-knowledge-enhancement-v1.md:32; 00.1-knowledge-enhancement-v1.md:53; 00.1-knowledge-enhancement-v1.md:129 | deterministic test | partial: across-cuts view (L3022); stored per-reader state not found | yes: view yes | PASS 72 checks (L3022) |
| D8 Level 11 render: views = reader state x knowledge state x scale; type-to-encoding rules; never invent a level | technique | 00.1-knowledge-enhancement-v1.md:54; 00.1-knowledge-enhancement-v1.md:58; 00.1-knowledge-enhancement-v1.md:60; 00.1-knowledge-enhancement-v1.md:63; 00.1-knowledge-enhancement-v1.md:130 | grounding gate plus owner timed check | `playbook/design/presentation-process/type-encoding-rules.json` `simulation/check-agent-grounding.py` `simulation/server.py` | yes: page server running (ps today); owner timed check unknown | grounding c1 0.941, mix 0.930, u1 0.919 (L3022) |
| D9 Round V: view shows changes since last look across days with gaps | gate | 00.1-knowledge-enhancement-v1.md:79 | check-raw-complete passes; 0 ungrounded | `simulation/check-raw-complete.py` | yes (L3022) | 72 ok 0 fail (L3022); pre-existing ungrounded edges 4/3/12 |
| D10 Reader goals G1-G6 and system goals S1-S4 | rule | 00.1-knowledge-enhancement-v1.md:27; 00.1-knowledge-enhancement-v1.md:36 | know changed, meaning, trust, connections, next, keep | goals; partial coverage via rows K4-K5, D1, D5-D8 | unknown | never measured; presentation test 24/24 and 22/22 by Jev (0.1:143, model judge) |


### Decision: Stage code (projects/world-state)
| file | tool / technique / model | what it does | on the run path? (runner) | models or data it loads | measure (source) | old frame? |
|---|---|---|---|---|---|---|
| `projects/world-state/decider.py` | see Understand row (same file) | field outcomes | **yes**: L, S | field markers in `projects/world-state/runs/pulse/field_table.json` | F4: 0 plain answers; change, size, traits not admitted on 303 of 303 (`integration-2026-12-05/foundation/f4.md`) | no |
| `projects/world-state/educate.py` | template answers over stored edges | answers with pointers, or one abstain line | **yes**: C (answer index); P | consolidated + resource state; seed `/workspace/probes/persona/rules_v2/resources.csv` | 16 checks pass, fixture 5/5 resolve, structural (L2882); F3: 18/18 statements, 163/163 refs resolve (`integration-2026-12-05/foundation/f3.md`); answer quality never measured | yes: seed definitions from engine file |
| `projects/world-state/rust_pulse/src/main.rs` | Rust decider timing binary | 50M decide+harvest calls; build replays Lean vectors | no (Python decider is used) | `projects/world-state/rust_pulse/vectors.txt`, `projects/world-state/rust_pulse/src/decider.rs` | prints ns per call; no recorded figure read | no |
| `projects/world-state/rust_pulse/src/decider.rs` | Rust copy of the decider | same outcome rules; build fails on any Lean case mismatch | no (Python `projects/world-state/decider.py` is used) | `projects/world-state/rust_pulse/vectors.txt` | build-time replay of Lean cases (rule consistency) | no |


### Decision: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/Decide.lean` | Lean proof | Nine theorems: not admitted and too few items abstain; an answer needs admission; a full answer needs "meets"; a head answer needs confidence at or above threshold; a head output never becomes a training label; a training label needs a full answer from a stated fact. No examples; prints 160 cases | run path: spec of `projects/world-state/decider.py`; `projects/world-state/slow_clock.py` refuses to start unless all 160 replay | compiled today, Lean 4.35.0, network removed, exit 0 | today: `lean --run` output is byte-equal to `projects/world-state/rust_decider/vectors.txt`; Python replay 160. Rule consistency, not accuracy; window F1 gave 0 plain answers (L3350) |
| `projects/world-state/lean/Admit.lean` | Lean proof | Four theorems (Claude agreement and no judge are never admissible; "meets" implies low end at bar, above guess, rare cases at bar; unconfirmed contract never meets) and 8 decidable examples, 4 on old recorded results | offline: mirrors `projects/world-state/admit_mirror.py` and `projects/world-state/route.py`, which feed `projects/world-state/runs/pulse/field_table.json` read by `projects/world-state/live_trace.py` | compiled today, Lean 4.35.0, network removed, exit 0 | recorded examples: topic below bar (MN-DS low end 0.779, L761); story type and direction not admissible |
| `projects/world-state/lean/PulseDone.lean` | Lean proof | Four theorems (agreement or no judge is not done; done needs every field; any blocker means not done) and 8 decidable examples on five fields as read on 2026-11-05 | standalone; definition for an older five-field pulse | compiled today, Lean 4.35.0, network removed, exit 0 | status rows are a reading of the ledger, now dated |
| `simulation/check-educate.py` | gate (G6) | Every answer statement has a pointer and comes from a template | standalone | ALL PASS, 16 checks (L2882) | pointers 100% of 82 fixture and 3345 sweep statements; structural; answer truth never measured |

## Cross-stage

### Cross-stage: From the playbook (what is required)
| item | kind | source (file:line) | what it requires (short) | code or file where it lives | runs? | measure |
|---|---|---|---|---|---|---|
| X1 Task framing numbers: items/min, hardware, $/million, quality floor; vCPU-ms budget; reuse vocabularies and check licences | rule | 01-frame-the-task.md:19; 01-frame-the-task.md:24 | written before data; owner sign-off | `templates/task-card.md` | unknown | never measured for the current seven-stage goal |
| X2 Guideline v1 before labels; IAA on 30-50 items; kappa<0.4 rewrite; staged gold; freeze and hash; hold out by cluster; private text | gate | 02-guidelines-and-gold.md:10; 02-guidelines-and-gold.md:12; 02-guidelines-and-gold.md:15; 02-guidelines-and-gold.md:19; 02-guidelines-and-gold.md:22; 02-guidelines-and-gold.md:24; 02-guidelines-and-gold.md:26; 02-guidelines-and-gold.md:29 | gate per layer 0.8 x IAA | `kit/eval/agreement.py` `templates/task-card.md` | yes for first project (cited ledger line L294 does not hold this; source not found) | span gates: entity .739, event verb .754 (02:33) |
| X3 Field qualifier: pilot 50-100, five checks, GO/REVISE/PARK | gate | 13-field-qualifier.md:7; 13-field-qualifier.md:11; 13-field-qualifier.md:15; 13-field-qualifier.md:17; 02-guidelines-and-gold.md:6; 03-teacher-labels.md:5 | no scale labelling without GO | `projects/world-state/qualify.py` `projects/world-state/field_check_run.py` `projects/world-state/lean/FieldGate.lean` | yes (L546, L742) | presence NOT VALID AS DEFINED, panel alpha 0.575 (`projects/world-state/runs/pulse/presence_validity.json`) |
| X4 Teacher label rules: CPU candidates then LLM verify; constrained JSON; two families; Batch+caching, spend cap; short per-layer calls; weak labels; licence | rule | 03-teacher-labels.md:9; 03-teacher-labels.md:13; 03-teacher-labels.md:15; 03-teacher-labels.md:18; 03-teacher-labels.md:20; 03-teacher-labels.md:23; 03-teacher-labels.md:25; 03-teacher-labels.md:26; 03-teacher-labels.md:29 | provenance, agreement, spend recorded | `kit/teacher/candidates.py` `kit/teacher/claude_batch.py` `kit/teacher/open_model.py` `kit/teacher/task_spec.py` | yes (L284-L294) | 6/6 gates at $0.75 per 1,000 (03:12) |
| X5 Active learning only against random comparison | rule | 03-teacher-labels.md:20 | random or stratified by default | `projects/world-state/active_sim.py` | yes | ENT +.009, interval crosses zero (03:21); later sim `projects/world-state/runs/pulse/active_sim.json` (agreement) |
| X6 CPU-first cascade and learned fusion: probe library, short probes, structure, change words, claim re-score; guards | technique | 03-teacher-labels.md:34; 03-teacher-labels.md:42; 03-teacher-labels.md:47; 03-teacher-labels.md:50 | stack signals, report majority baseline | `projects/world-state/gen_probe_library.py` `projects/world-state/gen_probe_library_short.py` `projects/world-state/embed_probe.py` `projects/world-state/cosine_lib.py` `projects/world-state/fusion.py` | yes (runs/embedprobe, cosinelib) | fusion AUC 0.905 vs 0.889 (03:47, agreement) |
| X7 Label store, pool only agreeing versions, yield pilot, batch sizing | rule | 03-teacher-labels.md:60; 03-teacher-labels.md:61; 03-teacher-labels.md:62; 03-teacher-labels.md:63; 03-teacher-labels.md:65; 15-bitmob-stack.md:23 | one store with labeller/model/prompt version | `projects/world-state/build_label_store.py` | yes (`projects/world-state/runs/label_store/labels.jsonl`) | 180,889 rows, 50,354 items (03:61) |
| X8 Weak supervision (Snorkel-style) and weak-label reconciliation; leakage-safe split by source/event/time | technique | 00-knowledge-pipeline-v1.md:66; 00-knowledge-pipeline-v1.md:439; 00-knowledge-pipeline-v1.md:453 | weak and LLM labels are not truth | Snorkel not found; `projects/world-state/leakage_check.py` | yes: split check yes | sealed near-duplicate 0.0053 (`projects/world-state/runs/pulse/leakage_check.json`) |
| X9 Training and rollout loop: train sparse heads, calibrate, gates, deploy versioned, monitor drift, hard examples | technique | 00-knowledge-pipeline-v1.md:433; 00-knowledge-pipeline-v1.md:442; 00-knowledge-pipeline-v1.md:449; 00-knowledge-pipeline-v1.md:522 | retrain on collected hard cases | `projects/world-state/learn_loop.py` `projects/world-state/lap_retrain.py` `projects/world-state/t144_loop.py` `projects/world-state/forward_test.py` | yes build-time (L2850); drift monitor no | forward re-ranker +10.7 points publisher-section agreement (L2850) |
| X10 Retrain every 10,000 articles; definitions change by version | rule | 15-bitmob-stack.md:24; 15-bitmob-stack.md:25; 15-bitmob-stack.md:133 | stored labels reach retrain job automatically | order proved `projects/world-state/lean/BitMobFlow.lean`; job not found (L1059 open) | no | never measured |
| X11 Student recipe: distillation from consensus, pick on dev by prior rule, linear heads on GPU | rule | 04-student-model.md:17; 04-student-model.md:19; 04-student-model.md:28 | score pick once | `kit/student/train.py` `projects/world-state/gpu_lr.py` `projects/world-state/finetune_distill.py` | yes | GPU linear 1.1 s vs 703 s (04:28) |
| X12 Export fp32 ONNX, int8 pick on dev, fused graph, pinned tokenizer, drift across hosts, CPU flags, sha | gate | 05-quantize-and-export.md:7; 05-quantize-and-export.md:8; 05-quantize-and-export.md:16; 05-quantize-and-export.md:19; 05-quantize-and-export.md:21; 05-quantize-and-export.md:23; 05-quantize-and-export.md:25; 05-quantize-and-export.md:27 | dev agreement with fp32 recorded | `kit/student/export.py` `kit/student/tokenizer_parity.py` `templates/model-card.md` `projects/world-state/int8_check.py` `projects/world-state/export_student.py` | yes (L291-L297) | QA int8 max dev drop .0007, 29.8 ms (05:10) |
| X13 Evaluation gate: 0.8 x IAA on bootstrap lower bound; exact+overlap F1; consensus ruler; baselines; score once; harness self-check; stream weighting | gate | 06-evaluate-and-gate.md:7; 06-evaluate-and-gate.md:8; 06-evaluate-and-gate.md:10; 06-evaluate-and-gate.md:12; 06-evaluate-and-gate.md:16; 06-evaluate-and-gate.md:17; 06-evaluate-and-gate.md:19; 06-evaluate-and-gate.md:22 | gate report with scorer sha | `kit/eval/score_spans.py` `kit/eval/gate.py` `kit/eval/consensus.py` `kit/eval/compare.py` `templates/gate-report.md` | yes (first project) | ruler intervals 5.6x narrower (10-lessons.md:97) |
| X14 Never score on training teacher; export check on 200 items; pre-register replacement; named baseline; noise floor +-0.03 | rule | 06-evaluate-and-gate.md:24; 06-evaluate-and-gate.md:25; 06-evaluate-and-gate.md:26; 06-evaluate-and-gate.md:31; 06-evaluate-and-gate.md:35 | name score file; post-training-cutoff items | `projects/world-state/compare_voters.py` `projects/world-state/score_version.py` `projects/world-state/score_end2end.py` | yes (L587-L600) | registered story 0.919, topic 0.79 vs Sonnet (`projects/world-state/runs/pulse/end2end_v6b-student_devq.json`, agreement) |
| X15 Ceiling before training; bar 0.80 x ceiling (Sonnet vs itself) | rule | 06-evaluate-and-gate.md:32; README.md:35; README.md:72 | written before scoring; agreement bar, see old-frame note | `projects/world-state/run_ceiling_sonnet.py` | yes (L619) | ceiling story 0.99, topic 0.98, presence alpha 0.94 (06:32, self-agreement) |
| X16 Rare fields: curves; Lean check for counted rules with planted bugs | rule | 06-evaluate-and-gate.md:33; 06-evaluate-and-gate.md:34 | AUC and recall at fixed precision | `projects/world-state/lean/PresenceReady.lean` | yes (L662) | AUC 0.928 vs 0.927 (06:33) |
| X17 Routing teacher disagreement: accept unanimous, soft target for splits, agreement not a gate | rule | 14-routing-and-anchors.md:7; 14-routing-and-anchors.md:8; 15-bitmob-stack.md:22 | never drop split silently | `projects/world-state/lean/Routing.lean` `projects/world-state/t27_soft.py` `projects/world-state/consensus_rescore.py`; consensus_rescore.py still skips splits | yes: soft-target test yes; fix in rescore unknown | soft vs hard: agreement 0.91 both, recall lower (`projects/world-state/runs/pulse/t27_soft.json`; 14:18) |
| X18 Outside anchors (MN-DS, MAVEN-FACT one-sided), anchor guards, aggregation limits, change control | rule | 14-routing-and-anchors.md:9; 14-routing-and-anchors.md:10; 14-routing-and-anchors.md:11; 14-routing-and-anchors.md:12; 14-routing-and-anchors.md:15; 00-knowledge-pipeline-v1.md:431 | agreement is not accuracy; anchor or written reason | `projects/world-state/mnds_codes.py` `projects/world-state/lean/MavenFactFit.lean` | yes | Clef/Gemma agreed answers match MN-DS 0.689 (14:9; L748) |
| X19 Cross-family test: frozen bundle, adapters, fairness F1-F10, verdict alpha bands | gate | 12-cross-family-test.md:5; 12-cross-family-test.md:12; 12-cross-family-test.md:21; 12-cross-family-test.md:33; 12-cross-family-test.md:36 | same content and decoding for every rater | `xtest/run.py` `xtest/bundle.py` `projects/world-state/presence_fair.py` `projects/world-state/build_suite_m.py` `projects/world-state/suite_m_analyze.py`; OpenAI/Google runs not done (12:16) | yes partial (12:37) | presence panel alpha 0.575 (`projects/world-state/runs/pulse/presence_validity.json`) |
| X20 Model selection rules: scan from data, stack as one design, measured fit under 50 ms one thread, decide on own items, flags, test quantization | rule | 11-model-selection.md:7; 11-model-selection.md:12; 11-model-selection.md:14; 11-model-selection.md:15; 11-model-selection.md:16; 11-model-selection.md:20 | tie keeps incumbent; reports are leads | `projects/world-state/stack_field.py` `projects/world-state/mteb_field.py` `projects/world-state/score_version.py` `projects/world-state/footprint.py` | yes (L376-L381) | see U14 |
| X21 Speed and cost: four numbers, stage breakdown, processes vs threads, representative sample, cost per million | rule | 07-speed-and-cost.md:7; 07-speed-and-cost.md:10; 07-speed-and-cost.md:12; 07-speed-and-cost.md:14; 07-speed-and-cost.md:16; 07-speed-and-cost.md:27; 07-speed-and-cost.md:29 | in gate report against budget | `kit/student/bench.py` `projects/world-state/footprint.py` `projects/world-state/latency_encoder.py` `projects/world-state/timing_analyze2.py` | yes | encoder 17.1 ms median, 19.3 p95 (`projects/world-state/runs/pulse/latency_encoder.json`); chain p50 335 / p90 654 ms (f1.md) |
| X22 Release gate metrics: provenance 100%, tenant access, stream invariance, replay safety, structural correctness, classification, open-world F1, AI utilization, latency p50/p95/p99, ontology | gate | 00-knowledge-pipeline-v1.md:455; 00-knowledge-pipeline-v1.md:457; 00-knowledge-pipeline-v1.md:459; 00-knowledge-pipeline-v1.md:464; 00-knowledge-pipeline-v1.md:466; 00-knowledge-pipeline-v1.md:468 | all ten with criteria | partial: `simulation/check-durable.py` `simulation/check-evolve.py`; tenant, stream, utilization tests not found | yes (partly): partly | provenance 4,556 of 4,556 state rows (L2848); replay strict FAIL 7 of 8 files (L3352); tenant, stream, escalations, p99, promotion precision never measured |
| X23 Performance objectives: 10 MiB scan 1 ms stretch, solver vs 20 ms NER, sparse sub-ms, encoder <50 ms, async alignment, ontology batched | gate | 00-knowledge-pipeline-v1.md:73; 00-knowledge-pipeline-v1.md:470; 00-knowledge-pipeline-v1.md:472; 00-knowledge-pipeline-v1.md:474; 00-knowledge-pipeline-v1.md:479; 00-knowledge-pipeline-v1.md:519 | measure cost components separately | not found (no 10 MiB bench) | no | 10 MiB never measured; encoder p95 19.3 ms (`projects/world-state/runs/pulse/latency_encoder.json`) |
| X24 Test corpus T01-T10 plus hard negatives; human-reviewed held-out for accuracy | proof | 00-knowledge-pipeline-v1.md:416; 00-knowledge-pipeline-v1.md:420; 00-knowledge-pipeline-v1.md:429; 00-knowledge-pipeline-v1.md:431 | ten expected behaviours | not found (no fixture; T07 cited by `projects/world-state/leakage_check.py` only) | no | never measured |
| X25 Lean boundaries: proofs on reference kernel; Rust compared by differential/property tests | rule | 00-knowledge-pipeline-v1.md:349; 00-knowledge-pipeline-v1.md:536; 15-bitmob-stack.md:129 | proof is not accuracy | `projects/world-state/lean/Props.lean` `projects/world-state/props_mirror.py` | yes: offline | never measured (proofs) |
| X26 P0 bounds / valid span (ValidSpan) | proof | 00-knowledge-pipeline-v1.md:390; 00-knowledge-pipeline-v1.md:406 | valid source offsets | not found (no ValidSpan in lean/) | no | empirical: offsets inside text 7,507 of 7,507 (L3355) |
| X27 P1 evidence merge associative, commutative, idempotent | proof | 00-knowledge-pipeline-v1.md:354; 00-knowledge-pipeline-v1.md:407 | replay vs syndication not proved by union | `projects/world-state/lean/Props.lean` `projects/world-state/props_mirror.py` | yes offline (L2878); props_mirror later failed once (L2959) | exit 0, no sorry (L2878) |
| X28 P2 stream chunk invariance; P3 role/type and qualifiers; P5 lineage across splits | proof | 00-knowledge-pipeline-v1.md:408; 00-knowledge-pipeline-v1.md:409; 00-knowledge-pipeline-v1.md:411; 00-knowledge-pipeline-v1.md:414 | x++y equals x then y; qualifiers preserved | not found (P5 lineage tested in `simulation/check-evolve.py`, not proved) | no | never measured |
| X29 P4 is_a acyclicity and typed changes | proof | 00-knowledge-pipeline-v1.md:410 | acyclic | `projects/world-state/lean/Props.lean` | yes offline (L2878) | 44,023 adds, 0 failures (L2878) |
| X30 P6 optimized solver equals reference model | proof | 00-knowledge-pipeline-v1.md:412 | same normalized output | decider only: `projects/world-state/rust_pulse/src/decider.rs` | yes: decider replay yes (L1013); solver no | 160 Lean cases (`projects/world-state/runs/pulse/rust_decider_flat.json`) |
| X31 Chapter 15 Lean claims: BitMobFlow order, Decide, Routing, TrainReady, PulseDone | proof | 15-bitmob-stack.md:123; 15-bitmob-stack.md:124; 15-bitmob-stack.md:125; 15-bitmob-stack.md:126; 15-bitmob-stack.md:127 | rules consistent | `projects/world-state/lean/BitMobFlow.lean` `projects/world-state/lean/Decide.lean` `projects/world-state/lean/Routing.lean` `projects/world-state/lean/TrainReady.lean` `projects/world-state/lean/PulseDone.lean` | yes: checked once (L979, L1029, L1058, L968); not re-run here | never measured (proofs) |
| X32 Suggested repository structure (Rust crates, proofs/, tests/, benches/) | rule | 00-knowledge-pipeline-v1.md:483; 00-knowledge-pipeline-v1.md:515 | knowledge-engine layout | not found (Python prototypes in `projects/world-state`) | no | never measured |
| X33 Implementation checklist 1-7, none ticked; two first experiments in parallel | rule | 00-knowledge-pipeline-v1.md:519; 00-knowledge-pipeline-v1.md:525; 00-knowledge-pipeline-v1.md:542 | baseline bench, contract, sparse, solver, alignment, ontology, pulse | covered by E1, E15, U1, E5, C1, C13, D1 | unknown: see those rows | never measured as a list |
| X34 Design principles: deterministic Rust engine, CPU first, three systems Extract/Learn/Educate, source material in owner envelope | rule | 00-knowledge-pipeline-v1.md:9; 00-knowledge-pipeline-v1.md:11; 00-knowledge-pipeline-v1.md:533; 00-knowledge-pipeline-v1.md:535 | extraction, truth, graph invariants, explanation judged separately | Python, CPU: `projects/world-state/live_trace.py`; Rust engine not found | yes (partly): partly (T) | never measured |
| X35 00.1 boundary and standing rules: frozen params on unseen window; every round names stage, gate, prior bar, outside truth; <=1 h; prediction and score; 00 never edited from 00.1; dated addendum with owner yes | rule | 00.1-knowledge-enhancement-v1.md:17; 00.1-knowledge-enhancement-v1.md:20; 00.1-knowledge-enhancement-v1.md:22; 00.1-knowledge-enhancement-v1.md:67; 00.1-knowledge-enhancement-v1.md:69; 00.1-knowledge-enhancement-v1.md:71 | one track, no second pipeline | ledger `.ledger/ledger.jsonl`; `kit/live/run_round.py` | yes (rounds A-E, V, B, C scored) | never measured (rule) |
| X36 00.1 owner decisions D1-D7 | rule | 00.1-knowledge-enhancement-v1.md:133; 00.1-knowledge-enhancement-v1.md:139 | D1 off; D7 commit wait | n/a | unknown (current state of each not checked) | never measured |
| X37 Compute tiers, status tags, state words, running-now table with why/success/next/need | rule | 08-compute-and-runs.md:16; 08-compute-and-runs.md:24; 08-compute-and-runs.md:38; 08-compute-and-runs.md:54 | every status line tagged | `kit/live/heartbeat.py` `kit/live/poll_live.py` `projects/world-state/phases.json` | yes (poll_live process running today) | never measured |
| X38 Run rules: 5-min smoke, iterate locally, cheap teacher first, one owner per GPU, scripted loud-fail loop, no edit while running, pinned versions, spawn guard, frozen-input shas, per-task budgets | rule | 08-compute-and-runs.md:123; 08-compute-and-runs.md:126; 08-compute-and-runs.md:128; 08-compute-and-runs.md:130; 08-compute-and-runs.md:134; 08-compute-and-runs.md:137; 08-compute-and-runs.md:138 | cap and smoke recorded | `kit/ops/kaggle_run.sh` `kit/ops/local_gpu_run.sh` `kit/ops/preflight.mjs` | yes (kit used); compliance unknown | never measured |
| X39 Claude Console / ant CLI practice (workspace, vault, budget ceiling) | rule | 08-compute-and-runs.md:141; 08-compute-and-runs.md:149 | hosted: owner only now | no code needed | unknown | cost under 1 cent per Haiku session (08:152) |
| X40 Footprint rule, where a run goes, ops notes (GPU shared, smoke first, wait on pid, heartbeat for every process) | rule | 08-compute-and-runs.md:159; 08-compute-and-runs.md:160; 08-compute-and-runs.md:165; 08-compute-and-runs.md:170; 08-compute-and-runs.md:175 | serving path portable, no Java/GPU/server | `kit/live/heartbeat.py` `projects/world-state/log_run.py` | yes | not measured; footprint 643 MB (11:168) |
| X41 Ship: one entry point, pinned env, clean-env test; same file in Python and browser; offsets + model sha in output | gate | 09-ship-and-monitor.md:7; 09-ship-and-monitor.md:10; 09-ship-and-monitor.md:13; 09-ship-and-monitor.md:23 | clean test, model card | `kit/student/runtime.py` `kit/student/ship_check.py` `kit/student/web/runtime.js` | yes for first student (T65, T67 per 09:9); not for current chain | never measured for current chain |
| X42 Shadow before replace | gate | 09-ship-and-monitor.md:15 | run new beside old on live input | partial: `projects/world-state/t101_engine_shadow.py` (old consumer) | yes once (L1805) | 0.436 agreement with engine (L1805, old frame) |
| X43 Drift monitor: counts per 1,000, low-margin share, weekly teacher re-label sample | gate | 09-ship-and-monitor.md:16; 09-ship-and-monitor.md:21 | jump means re-check | not found | no | never measured; gap noted L782 |
| X44 Release decisions are the owner's | rule | 09-ship-and-monitor.md:18 | confirm before public weights | n/a | unknown | never measured |
| X45 Lessons rules (failures table, process drift C1-C8, what to copy) | rule | 10-lessons.md:8; 10-lessons.md:22; 10-lessons.md:38; 10-lessons.md:49; 10-lessons.md:60; 10-lessons.md:77; 10-lessons.md:90 | name baseline, check arithmetic, pilot yields, restate goal | `kit/live/note_guard.py` `kit/live/run_round.py` `LESSONS_LEARNED.md` | yes: guard yes | guard caught 6 of 8 known-bad notes, flagged 22 of 48 others (10:75) |
| X46 Round cycle and round card fields; runner writes prediction and score; baseline read from file; cap<=60 | gate | 16-the-working-loop.md:7; 16-the-working-loop.md:24; 16-the-working-loop.md:44; 16-the-working-loop.md:50 | one question, one change | `kit/live/run_round.py` `kit/live/round_cards/example_ok.json` | yes (47 entries in round_cards/done) | never measured |
| X47 Queue, backlog, wake on done file, sweep | technique | 16-the-working-loop.md:37; 16-the-working-loop.md:39; 16-the-working-loop.md:41; 16-the-working-loop.md:42 | start next ready card | `kit/live/backlog.py` `kit/live/backlog.enabled` `kit/live/sweep.py` `kit/live/tick.py` | yes (sweep row updated today; 177 history lines) | never measured |
| X48 Smoke test on 5 items to output; lint for hidden code | gate | 16-the-working-loop.md:65; 16-the-working-loop.md:67; 16-the-working-loop.md:69 | no full run without smoke | `kit/live/lint_swallow.py` `kit/live/run_round.py` | unknown per round | never measured |
| X49 Prediction writing and fixed scoring words; agreement never called accuracy | rule | 16-the-working-loop.md:73; 16-the-working-loop.md:75; 16-the-working-loop.md:82; 16-the-working-loop.md:94 | ranges, miss meaning, judge named | `kit/live/note_guard.py` `kit/live/ledger_pairs.py` | yes | never measured |
| X50 Sealed set read once; degenerate check; n vs gold; near-twin check | gate | 16-the-working-loop.md:96; 16-the-working-loop.md:98; 16-the-working-loop.md:102 | 1,499 items, agreement with Sonnet | `projects/world-state/label_sealed.py` `projects/world-state/neardup_check.py` | yes (L440, L765) | 1 of 1,499 near-twin (16:102) |
| X51 Job running rules: heartbeat, one owner of row end, alive_pid, watcher, isolation, caps, no GPU/hosted | rule | 16-the-working-loop.md:104; 16-the-working-loop.md:106; 16-the-working-loop.md:111; 16-the-working-loop.md:112 | rows self-describing | `kit/live/heartbeat.py` `kit/live/job.py` | yes | never measured |
| X52 Health check and reality check | gate | 16-the-working-loop.md:114; 16-the-working-loop.md:118; 16-the-working-loop.md:129 | BROKEN/WORKING/WAITING/IDLE every 3 min | `kit/live/health.py` `kit/live/tick.py` `runs-live/health.json` | yes (updated 12-05; 24,353 history lines) | tested on fake rows, six paths (16:127) |
| X53 Model rollout stages and trust grid | gate | 16-the-working-loop.md:132; 16-the-working-loop.md:136; 16-the-working-loop.md:150 | 11 stages from files only | `projects/world-state/flow_audit.py` `projects/world-state/build_training.py` | yes (training.json modified, git status) | state of 11-10 grid (16:150) |
| X54 Process self-improvement: five numbers, retrospective every 10 rounds, may/may-not lists | rule | 16-the-working-loop.md:152; 16-the-working-loop.md:158; 16-the-working-loop.md:168; 16-the-working-loop.md:172; 16-the-working-loop.md:174 | one process change with prediction; revert on miss | `kit/live/retro.py` `kit/live/next_delay.py` `runs/retro.json`; five numbers 'to build' (16:251) | yes: retro ran (L1793); five numbers no | never measured (targets provisional) |
| X55 Stall ladder rungs 0-6 and source inventory | rule | 16-the-working-loop.md:176; 16-the-working-loop.md:179; 16-the-working-loop.md:189; 16-the-working-loop.md:190 | one measurement per rung; do not stop | playbook rule; no ladder runner found | unknown | never measured |
| X56 Permissions file and gate; never human raters | gate | 16-the-working-loop.md:192; 16-the-working-loop.md:194; 16-the-working-loop.md:198; 16-the-working-loop.md:200 | exit 2 needs owner yes | `kit/live/loop_gate.py` `kit/live/loop_permissions.json` | yes | never measured |
| X57 What went wrong table and round start checklist | rule | 16-the-working-loop.md:202; 16-the-working-loop.md:208; 16-the-working-loop.md:221 | smoke, one row owner, duplicate ids | covered by X46-X52, X56 | unknown: see those | never measured |
| X58 Built / to-build list: cached pair list (to build), process numbers (to build), poller restart (owner) | rule | 16-the-working-loop.md:234; 16-the-working-loop.md:248; 16-the-working-loop.md:251; 16-the-working-loop.md:252 | order of building | cached pairs: not verified; others per X46-X54 | unknown: see rows | never measured |
| X59 Loop update: teacher-read label loop (Jev, decider, label rows, retrain, outside truth) and nine rules | technique | 16-the-working-loop.md:262; 16-the-working-loop.md:266; 16-the-working-loop.md:269 | scope never shrinks; leakage check; compare with majority guess | `projects/world-state/jev_wire.py` `projects/world-state/t135_full_read.py` `projects/world-state/t143_jev_retrain.py` `projects/world-state/t144_loop.py` | yes (L-lines per T143/T144; `projects/world-state/runs/pulse/t144/t144_eval.json`); hosted | queue held-out topic abstain 0.087, base variant C (`projects/world-state/runs/pulse/t144/t144_eval.json`) |
| X60 Executable pipeline check (8 invariants), first in every session | gate | 16-the-working-loop.md:283 | add a check whenever a mistake costs time | `kit/live/pipeline_check.py` `runs/checks/pipeline_check.json` | yes: ran 2026-11-12 (result file); not since, per that file | decider replay 160 PASS; 0 overlap of 1,030 ids (runs/checks file) |
| X61 Vocabulary (main loop/check/groundwork, ceiling, registered student, BitMob terms) and one-page checklist | rule | README.md:28; README.md:34; README.md:41; README.md:50 | tag every status line and note | README only | unknown | never measured |
| X62 Plan open items: owner decisions list (Area support bar, Kaggle kernel; T48 answered) | rule | 16-the-working-loop.md:256; 16-the-working-loop.md:260 | owner only | ledger | unknown | Area support 11% two-of-three, 4.5% exact (16:259) |
| X63 How to ask Clef and Jev (question wording standard) | rule | 08-compute-and-runs.md:80; 08-compute-and-runs.md:82 | narrow question, cannot-tell option, wording tested per model | `projects/world-state/ask_better.py` `projects/world-state/clef_wording_test.py` `projects/world-state/jev_wording_test.py` `projects/world-state/gold_q.py` | yes (2026-10-30) | Jev 2-of-3 finds 5 of 6 on 50 items (08:84) |


### Cross-stage: Stage code (projects/world-state)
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


### Cross-stage: Kit, simulation checks, Lean proofs, ledger rules
| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/Certainty.lean` | Lean proof | Five theorems: low end over bar implies point over bar; a constant guess has balanced accuracy 1 over class count; anchored agreement bounds one rater accuracy; union bound over two fields; "stated" needs four checks. Plus 5 examples. Hoeffding is cited, not proved | standalone arithmetic | compiled today, Lean 4.35.0, network removed, exit 0 | n/a |
| `projects/world-state/lean/ClaimSource.lean` | Lean proof | Eight theorems: the old note check accepts an unsupported number; the new path-and-key check is sound and complete on its model and rejects wrong number, missing key, missing file | mirrored by rule E5 in `kit/live/note_guard.py` | compiled today, Lean 4.35.0, network removed, exit 0 | n/a; tested by `kit/live/test_note_guard.py` |
| `projects/world-state/lean/JobLifecycle.lean` | Lean proof | 15 theorems: the old heartbeat rule could show a good job failed; the new one shows failed only on evidence; run and bundle "done" lines are sound | model of `kit/live/heartbeat.py` (imported by the window runner) | compiled today, Lean 4.35.0, network removed, exit 0 | n/a |
| `simulation/check-flow.py` | pre-flight gate (parts A to E) | What one stage writes is what the next reads, on 5 fixtures | run path: `kit/live/chain_windows.py` refuses a window if it fails | 5 of 5 in 95.8 s in window runs-e2e-102 (its window.json). 12-05: part A fails because the queue deleted fixture text after 7 days (L3347, L3348); 5 of 5 equal on a scratch queue copy filled with the saved text (L3355) | structural |
| `simulation/check-parts.py` | gate | Each of 23 status-page parts runs on its own on fixtures; includes a Props compile | used by check-flow fixtures; standalone | 23 of 23 (L3016) | structural |
| `simulation/check-durable.py` | gate (journal, store, resource ledger) | Reload and replay hashes, syndicated copy counted once, rows carry evidence | reached from `simulation/check-alignment.py` | ALL PASS (L2951) | journal-on p90 541.4 ms, budget 600 (L2898); structural |
| `simulation/check-alignment.py` | status tool | Writes per-component aligned / implemented / used and quality from repo, window and ledger | run path: last step of the window runner | status file dated 11-26; step failed rc=3 on runs-e2e-102; ended rc 0 in window F1 (L3350) | F1: 3 met, 12 provisional, 2 unmeasured of 17 core parts (`integration-2026-12-05/foundation/f1.md`) |
| `simulation/check-raw-complete.py` | page gate | Every stage and spot class has a rendered place; no errors or scroll | standalone, needs page server and browser | PASS 11-26 (L3035; L3059 supersedes the PASS labels there) | page completeness only |
| `simulation/server.py` | bench server | Run one article through the pipeline by hand | standalone page server (:18770) | not touched (owner only to restart) | n/a |
| `simulation/raw-units.py` | page record builder | Random queue articles through the chain into knowledge units and page feeds | page path; the shared logic is `projects/world-state/raw_core.py` | not run today | merge rule v0 unmeasured (its header) |
| `kit/eval/score_spans.py` | scorer (M1, R6) | Exact and overlap span F1 with bootstrap interval | standalone; not on the article path | unit tests today: 18 of 18 OK on synthetic data (`kit/eval/tests/test_eval.py`) | never run on real data: no research-ledger line naming it was found (same-named files elsewhere are different) |
| `kit/eval/agreement.py` | gate D1, D2 | Rater agreement (span F1 or kappa) with interval | standalone; not on the article path | unit tests today: 18 of 18 OK on synthetic data (`kit/eval/tests/test_eval.py`) | never run on real data: no research-ledger line naming it was found (same-named files elsewhere are different) |
| `kit/eval/compare.py` | gate M2, M8 | Paired difference of two systems, better / worse / no difference | standalone; not on the article path | unit tests today: 18 of 18 OK on synthetic data (`kit/eval/tests/test_eval.py`) | never run on real data: no research-ledger line naming it was found (same-named files elsewhere are different) |
| `kit/eval/consensus.py` | tool | Two-teacher span consensus and disagreements | standalone; not on the article path | unit tests today: 18 of 18 OK on synthetic data (`kit/eval/tests/test_eval.py`) | never run on real data: no research-ledger line naming it was found (same-named files elsewhere are different) |
| `kit/eval/gate.py` | gate M1 | Pass if lower bound at least 0.8 x agreement; writes gate report | standalone; not on the article path | unit tests today: 18 of 18 OK on synthetic data (`kit/eval/tests/test_eval.py`) | never run on real data: no research-ledger line naming it was found (same-named files elsewhere are different) |
| `kit/live/chain_windows.py` | runner | One window: gate, live, slow, consolidate, status; each step logged, capped | run path (root) | window F1 was run step by step, not through its gate (L3348, L3350) | runs-e2e-102: complete false, 761 slow of 904 (foundation map) |
| `kit/live/heartbeat.py` | tool | One status file per job | run path (imported by chain_windows) | `kit/live/test_heartbeat_auto.py` PASS today | n/a |
| `kit/live/test_heartbeat_auto.py` | test | Unregistered dead process is "lost", registered is "failed" | standalone | PASS today, temp dir | n/a |
| `kit/live/hb_cli.py` | tool | Heartbeat from shell | operations | not run today (writes) | L687 |
| `kit/live/job.py` | tool | Runs a command as a registered job | operations | not run today (writes) | never measured |
| `kit/live/run_round.py` | round runner (prediction, smoke, cap, score) | One card per round; numbers from files | operations (older training loop) | its test today: 1 PASS, 3 FAIL. Two bad test cards stop earlier at "card missing: smoke" (field required, `kit/live/run_round.py` line 19); the good card is valid in a dry run but the test still expects a scored result, which a dry run no longer makes | 19 scored rounds reviewed (L1793) |
| `kit/live/test_run_round.py` | test | Bad cards refused, good card scored (dry run) | standalone | FAILS today 3 of 4 (test lags the runner) | n/a |
| `kit/live/note_guard.py` | rule check E1 to E5 | Blocks comparison words without source, wrong quoted numbers | operations; also required by .ledger/AGENTS.md rule 8 | test PASS today | cannot check a number is right (its header) |
| `kit/live/test_note_guard.py` | test | Tests rule E5 | standalone | all printed cases PASS, exit 0, today | n/a |
| `kit/live/lint_swallow.py` | lint | Finds a comment that hides code | operations; called by run_round | not run today | L1767 |
| `kit/live/loop_gate.py` | permission gate | Round card needs owner yes or not | operations | not run today | L1839 |
| `kit/live/backlog.py` | scheduler | Starts next queued card; switch file `kit/live/backlog.enabled` is present | operations (reach tick.py) | not run today | never measured |
| `kit/live/retro.py` | report | Prediction against score across rounds | operations | not run today; output `runs/retro.json` exists | 15 of 19 inside predicted range (L1793) |
| `kit/live/pipeline_check.py` | invariant check | Lean vectors, label-store schema, leakage, cards, spend, canary, ledger replay | operations (older label and training state; reads the World Engine ontology export) | not run today (writes); last file `runs/checks/pipeline_check.json` 2026-11-12: all PASS | stale |
| `kit/live/contract_check.py` | contract check | Released contract intact, pending amendments, unrecorded decisions | operations (reach session_start) | run today (read only) | v1.0 intact; 6 pending (A1 to A6); unrecorded D55, D58 to D61, D63, D64, D72; GO.md older than ledger |
| `kit/live/ledger_pairs.py` | record check | Every prediction from L1117 has a score note | operations | run today, exit 2 | 193 of 193 predictions scored; 31 of 32 corrections cite (L2137 does not); does not check the scores are right |
| `kit/live/session_start.py` | briefing | Needs-you, in progress, stale items | operations | not run today | L2849 |
| `kit/live/needs_you_audit.py` | audit | Facts showing a blocked task is stale | operations | not run today | L2385 |
| `kit/live/health.py` | health verdict | Working / active / waiting / idle / broken | operations | writes `runs-live/health.json`; current file says ACTIVE | L2157 |
| `kit/live/monitor_pages.py` | page monitor | Two monitored pages current or stale | operations (older page rule) | not run today | never measured |
| `kit/live/tick.py` | refresh | Training tab and Kaggle heartbeats | operations (older loop) | not run today | never measured |
| `kit/live/sweep.py` | cleaner | Dead rows and orphan processes | operations | not run today; `runs-live/sweep.json` exists | L2436 |
| `kit/live/loop_beat.py` | heartbeat | Self-improvement loop status; reads older pulse files and task T48 | operations (older loop) | not run today | never measured |
| `kit/live/poll_live.py` | poller | Hosted console and Kaggle status, read only | operations | a `poll_live.py --every 180` process is running now | L1771 |
| `kit/live/next_delay.py` | scheduler helper | Wake delay from last 10 job durations | operations | run today: 355 s | n/a |
| `kit/live/backfill_live.py` | one-off | Backfills old rounds into history | standalone, done | not run today | L1238 |
| `kit/ops/ledger/ledger.mjs` | ledger tool | Append-only hash-chained JSONL for model-factory projects (not the research ledger) | standalone | synthetic test today: all passed | n/a |
| `kit/ops/ledger/test_ledger.mjs` | test | Refusals, chain tamper detection | standalone | all passed today | n/a |
| `kit/ops/preflight.mjs` | gate (R3, S1, R5) | Frozen file hashes, keys present, spend | standalone | never run: no ledger line found | never measured |
| `kit/ops/new_project.sh` | scaffold | New model-factory project | standalone | not run | never measured |
| `kit/ops/kaggle_dataset.sh` | ops | Private Kaggle dataset (off machine; owner rule applies) | standalone | not run | never measured |
| `kit/ops/kaggle_run.sh` | ops | Push, wait, fetch a Kaggle kernel | standalone | not run | never measured |
| `kit/ops/kaggle_run_lf.sh` | ops | Variant of the same | standalone | not run | never measured |
| `kit/ops/local_gpu_run.sh` | ops (GPU; refuses a busy GPU) | Remote or local GPU job | standalone | not run | never measured |
| `.ledger/AGENTS.md` | ledger rules 1 to 10 | Write only via the tool; never edit a released contract; read one answer; no evidence no claim; never judge own work; warnings; post-mortem; comparisons cited; prediction before and score after; read before proposing | governs every task | applied by `.ledger/engine.mjs` in part (rules 8 to 10 are practice or helper scripts) | rule 10 names GO.md findings and CLAUDE.md goal: wording is stage-neutral |
| `.ledger/contract/v1.0/release.yaml` | released contract lock | 16 hashed files, released 2026-10-30 | read by the ledger tool | `node cp.mjs verify` today: contract intact | see section 3 |


## Heading coverage [playbook]
| heading (file:line) | title | covered by rows, or why no item |
|---|---|---|
| 00-knowledge-pipeline-v1.md:7 | Executive decision | X34, E5, D2 |
| 00-knowledge-pipeline-v1.md:19 | 1. Operational architecture | R1, R2, E1, E5, U1, K1, C1, C13, D1, D2 |
| 00-knowledge-pipeline-v1.md:46 | 2. Stage gates and concrete techniques | R2, E1, E5, U1, U2, C1, C13, D1 |
| 00-knowledge-pipeline-v1.md:61 | 3. Established methods versus proposed components | U1, X8, C14, W5, E5, X23, X25 |
| 00-knowledge-pipeline-v1.md:86 | 4. Classification cascade | U2, U3, U4, U5, U7-U11 |
| 00-knowledge-pipeline-v1.md:124 | 5. Semantic data contract | E15, R3, E18 |
| 00-knowledge-pipeline-v1.md:172 | 6. Rust pipeline sketch | E18, E1, U2, K1 |
| 00-knowledge-pipeline-v1.md:208 | 7. End-to-end sequence | E1, U2, K1, C1, C13, D2 |
| 00-knowledge-pipeline-v1.md:240 | 8. Knowledge model: Observation, assertion, concept | K2, C2, C3, C4, C5, C17, R4 |
| 00-knowledge-pipeline-v1.md:279 | 9. Dynamic ontology design | C11-C16, K14 |
| 00-knowledge-pipeline-v1.md:326 | 10. Macro Pulse and educator | W1, D1 |
| 00-knowledge-pipeline-v1.md:347 | 11. Lean 4 verification boundaries | X25-X30 |
| 00-knowledge-pipeline-v1.md:416 | 12. Reproducible test corpus | X24 |
| 00-knowledge-pipeline-v1.md:433 | 13. CPU classifier training and rollout | X9, X8, U5 |
| 00-knowledge-pipeline-v1.md:455 | 14. Release gates and performance plan | X22, X23 |
| 00-knowledge-pipeline-v1.md:481 | 15. Suggested repository structure | X32 |
| 00-knowledge-pipeline-v1.md:517 | 16. Implementation checklist | X33 |
| 00-knowledge-pipeline-v1.md:527 | 17. Decisions and explicit assumptions | R4, R10, E19, E18, X34, C11, K1, D1 |
| 00-knowledge-pipeline-v1.md:544 | 18. Addendum 2026-11-07: the consolidation, stated plainly | K3, K14, C9, C11, W1-W3, X35 |
| 00.1-knowledge-enhancement-v1.md:5 | Why this file exists | no item: reason the file exists (history and motive) |
| 00.1-knowledge-enhancement-v1.md:10 | Why this is separate from 00 | X35 (rationale for separation, boundary rules) |
| 00.1-knowledge-enhancement-v1.md:19 | Boundary | X35 |
| 00.1-knowledge-enhancement-v1.md:24 | Goals | D10, K11 |
| 00.1-knowledge-enhancement-v1.md:41 | The breakdown (systematic) and where it sits in 00 | K4-K6, K12, D5-D8, R1 |
| 00.1-knowledge-enhancement-v1.md:58 | Delivery (visual) | D8 |
| 00.1-knowledge-enhancement-v1.md:66 | Standing rules (every round) | K8, K7, X35, D5 |
| 00.1-knowledge-enhancement-v1.md:73 | Phase 1: near term (enhances the knowledge area now, inside today's pipeline) | K7, K5, K8, D9 |
| 00.1-knowledge-enhancement-v1.md:81 | Phase 2: later (same pipeline, extends the stages above) | K9, K10, W4, D5, K11 |
| 00.1-knowledge-enhancement-v1.md:90 | Why near term vs later | no item: rationale for round order only (rounds are rows K7-K11, W4, D5, D9) |
| 00.1-knowledge-enhancement-v1.md:103 | Dependency outline | no item: dependency order of the same rounds (K5, K7-K11, W4, D5, D9) |
| 00.1-knowledge-enhancement-v1.md:118 | Building confidence per level | K12, K4, K5, W4, D5-D8 |
| 00.1-knowledge-enhancement-v1.md:132 | Owner decisions (defaults in brackets) | X36, D5, K5, W4 |
| 00.1-knowledge-enhancement-v1.md:141 | Evidence so far | K4, D8, D10 (evidence figures: developments, MM3-0756 plan vote, component audit, no new tool) |
| 00.1-knowledge-enhancement-v1.md:147 | Related documents | no item: links to related design documents |
| 01-frame-the-task.md:6 | Rules | U12, X1 |
| 01-frame-the-task.md:27 | Done when | U12, X1 |
| 02-guidelines-and-gold.md:8 | Rules | X2 |
| 02-guidelines-and-gold.md:29 | Done when | X2 |
| 03-teacher-labels.md:7 | Rules | X4, X5 |
| 03-teacher-labels.md:29 | Done when | X4 |
| 03-teacher-labels.md:34 | CPU-first cascade before any LLM (owner method, adopted 2026-11-01; measured on 7,710 doubly-labelled items) | X6, E20, E12 |
| 03-teacher-labels.md:53 | Fingerprint store (why, not just what) | K13 |
| 03-teacher-labels.md:60 | Label store, versions and what to pool (2026-11-04; ledger L643 to L649) | X7 |
| 04-student-model.md:5 | Rules | U21, U13, U2, R9, X11, E6 |
| 04-student-model.md:31 | What did not help (presence and topic; 2026-11-04; ledger L624 to L655) | U22 |
| 04-student-model.md:38 | Done when | X11 |
| 05-quantize-and-export.md:5 | Rules | X12 |
| 05-quantize-and-export.md:27 | Done when | X12 |
| 06-evaluate-and-gate.md:5 | Rules | X13-X16 |
| 06-evaluate-and-gate.md:37 | Done when | X13 |
| 07-speed-and-cost.md:5 | Rules | X21 |
| 07-speed-and-cost.md:29 | Done when | X21 |
| 08-compute-and-runs.md:6 | Where the time actually goes | no item: history of GPU hours (see X45) |
| 08-compute-and-runs.md:12 | Compute tiers | X37 |
| 08-compute-and-runs.md:22 | Where it runs: status tags (owner rule 2026-10-30) | X37 |
| 08-compute-and-runs.md:53 | Running-now table (owner rule 2026-10-31) | X37 |
| 08-compute-and-runs.md:56 | Local tool registry (measured, 2026-10-30; one thread unless noted; accuracy against Sonnet labels on dev waves, frozen 300 untouched) | U18, U19, U20, X63 |
| 08-compute-and-runs.md:121 | Rules | X38 |
| 08-compute-and-runs.md:141 | Claude Console and the `ant` CLI (added 2026-10-29) | X39 |
| 08-compute-and-runs.md:154 | Done when | X38 |
| 08-compute-and-runs.md:159 | Footprint rule: what may be installed, and where | X40 |
| 08-compute-and-runs.md:165 | Where a run goes (owner rule 2026-10-31) | X40 |
| 08-compute-and-runs.md:170 | Ops notes from the 2026-11-04 session (ledger L647, L662) | X40 |
| 09-ship-and-monitor.md:5 | Rules | X41, X42, X43, X44 |
| 09-ship-and-monitor.md:21 | Done when | X41, X43 |
| 10-lessons.md:6 | GPU-hours by job | X45 (GPU-hour table) |
| 10-lessons.md:22 | Other failures and the rule each produced | X45, U22 |
| 10-lessons.md:77 | What showed the process works (2026-11-03; figures are from the ledger, not recomputed) | X45 |
| 10-lessons.md:90 | What worked and should be copied | X45, U1, U2, X13 |
| 11-model-selection.md:5 | Rules | X20, R9 |
| 11-model-selection.md:17 | The stack and what each stage needs | U16, C6, C7, C8, U6-U8, R9 |
| 11-model-selection.md:28 | Field scan A: shared encoders (English MTEB v2, 41 tasks) | U15, U14 |
| 11-model-selection.md:85 | Field scan B: tags and spans | U16, C6 |
| 11-model-selection.md:116 | Field scan C: claim comparison | C7 |
| 11-model-selection.md:154 | Features that matter (read from model cards, 2026-11-01) | U17 |
| 11-model-selection.md:162 | Measured by us (all on the 1,466 later Sonnet-labelled items unless stated) | U14, R9, C8 |
| 11-model-selection.md:172 | Plan for the stack (to be confirmed by measurement, in this order) | U14, U16, C8, C7, C6 |
| 11-model-selection.md:180 | Sources | no item: source list for the scans |
| 12-cross-family-test.md:5 | The bundle (frozen before any model runs, sha256 recorded) | X19 |
| 12-cross-family-test.md:12 | Adapters carry the content, they do not change it | X19 |
| 12-cross-family-test.md:21 | Fairness rules (each one failed at least once on 2026-11-03/04) | X19 |
| 12-cross-family-test.md:33 | Verdict for a field | X19 |
| 12-cross-family-test.md:36 | Status of the presence test against this protocol (2026-11-04) | X19 |
| 13-field-qualifier.md:7 | The gate: a pilot of 50 to 100 items, local raters, no hosted spend | X3 |
| 13-field-qualifier.md:17 | Outcome | X3 |
| 14-routing-and-anchors.md:5 | Rules | X17, X18, U4, R4 |
| 14-routing-and-anchors.md:17 | What is not settled | X17 |
| 15-bitmob-stack.md:5 | Definitions | E16, X61 |
| 15-bitmob-stack.md:17 | Rules | E16, E18, X7, X10, C11 |
| 15-bitmob-stack.md:28 | Gates in the stack | R2, E1, E5, U3, K1 |
| 15-bitmob-stack.md:40 | Tools, in the order they are called | R5-R8, E2-E4, E6-E13, E15 |
| 15-bitmob-stack.md:77 | Toolchain rules (added 2026-11-08 after MM3-0002) | E17 |
| 15-bitmob-stack.md:85 | Models | U6-U11 |
| 15-bitmob-stack.md:100 | The Router | D3, D4 |
| 15-bitmob-stack.md:119 | Proof | X31, E18 |
| 15-bitmob-stack.md:131 | Done when | E18, X10 |
| 15-bitmob-stack.md:135 | Where the prototypes live (`projects/world-state/`) | E2-E4, E7-E9, E16, D4 (prototype file list) |
| 16-the-working-loop.md:5 | 0. The page in one paragraph | X46, X52, X54 |
| 16-the-working-loop.md:9 | 1. Words | X61, X46 |
| 16-the-working-loop.md:24 | 2. The cycle | X46, X47 |
| 16-the-working-loop.md:44 | 3. The round card | X46 |
| 16-the-working-loop.md:65 | 4. The smoke test | X48 |
| 16-the-working-loop.md:73 | 5. Writing a prediction | X49 |
| 16-the-working-loop.md:82 | 6. Scoring words (fixed) | X49 |
| 16-the-working-loop.md:96 | 7. The sealed set | X50 |
| 16-the-working-loop.md:104 | 8. Running jobs | X51 |
| 16-the-working-loop.md:114 | 9. The health check | X52 |
| 16-the-working-loop.md:132 | 10. The model rollout and the trust grid | X53 |
| 16-the-working-loop.md:152 | 11. How the loop improves itself | X54 |
| 16-the-working-loop.md:192 | 12. Permissions | X56 |
| 16-the-working-loop.md:202 | 13. What went wrong the first time, and the rule it produced | X57 |
| 16-the-working-loop.md:221 | 14. Checklist to start a round | X57, X46 |
| 16-the-working-loop.md:234 | 15. What exists and what to build, in order | X58 |
| 16-the-working-loop.md:256 | 16. Open decisions for the owner | X62 |
| 16-the-working-loop.md:262 | 17. Update 2026-11-11: the loop with a teacher read (what changed, written the day it was learned) | X59, X60 |
| README.md:28 | Words we use | X61, U6, D3 |
| README.md:50 | One-page checklist | X61, X1, X2, X4, X13, X15, X21 |

## Named but no code found [playbook]
Found by file-name and text search of `projects/world-state`, `kit`, `simulation` and `xtest`; a differently named implementation could be missed.

- Rust fused structural scan, SIMD spot map, Rust semantic solver, hot-path packed ids (E1, E5, E18); only the decider is Rust.
- Language check and format escalation at G0 (R2); tenant, permission policy and private-envelope enforcement (R4).
- Source adapters for email, chat, documents, transcripts, RSS or web/Markdown as separate adapters (R1).
- fastText language ID, simhash/minhash, Presidio, trafilatura (R11).
- compromise, wink-nlp, dateparser/HeidelTime, quantulum3, SetFit, LightGBM, GLiClass, VADER, YAKE (U19); GLiNER2.5-small (U16).
- POS head replacing spaCy (E6).
- Entity linking with ReFinED or entity-linkings (C6).
- Match formula with five weights as written (C3).
- DenStream comparison (C14); ADWIN drift detection (W5); W3C PROV-O model (00-knowledge-pipeline-v1.md:69).
- Relations enables, requires, related_to, same_as, supported_by by name (C12); validate/promote step and human-reviewed promotion regime (C13, C15).
- Local AI exception path and narration (D2); meaning level 7 and entailment harness (D5); stored per-reader state (D7).
- BitMob Router call-or-not half (D3); automatic retrain at each 10,000 articles (X10); BitMob Novelty model (U11).
- Snorkel-style label model (X8).
- T01-T10 fixture and hard-negative set (X24).
- ValidSpan proof, Streaming proof, P2, P3, P5 proofs (X26, X28); full-solver equivalence P6 (X30).
- 10 MiB benchmarks (X23); tenant, stream-invariance, AI-utilization and promotion-precision tests (X22).
- Rust crate, tests and benches repository layout (X32).
- Drift monitor with weekly teacher sample (X43).
- 10k items/day scale replay and identity index (K11).
- Process numbers file for the retrospective (X54); stall-ladder runner (X55).

## Old frame inside the playbook [playbook]
Reference only, not part of the new method: items that depend on the World Engine, its 328 Clef questions, the Step 1 tolerance, or Clef agreement as a bar. No playbook line uses the words 'Step 1 tolerance'; the nearest is the 328-key engine tolerance (10-lessons.md:70).

| source | quote | how it touches the new method |
|---|---|---|
| 00-knowledge-pipeline-v1.md:548 | "The World engine is one consumer." | framing; the shared core stands without it |
| 00-knowledge-pipeline-v1.md:549 | "The world-model view reads it as Macro Pulse (story type, topic, change and direction, size, traits, place, time)." | the field list matches the older consumer's view; keep only if re-justified |
| 06-evaluate-and-gate.md:32 | "The Engine page keeps its own verdict, the Ready rule (GO.md, L492 to L495); report both" | engine-surface verdict; same line's 0.80 x Sonnet ceiling is a model-agreement bar (not Clef) |
| 06-evaluate-and-gate.md:34 | "derives the exact error budget of the Ready rule" | Lean proof of the engine Ready rule |
| 04-student-model.md:36 | "The remaining gap to the Ready rule is 68 false alarms too many" | engine Ready rule as target |
| 14-routing-and-anchors.md:13 | "Under the Ready rule (a skipped item is a miss) this changes no verdict" | engine Ready rule |
| 08-compute-and-runs.md:80 | "### How to ask Clef and Jev (standard, owner rule 2026-10-30; ...)" | wording standard for the older teachers; the narrow-question rule is reusable |
| 08-compute-and-runs.md:116 | "local Clef Flash Q4 ... independent third voter" | measured only as agreement with Sonnet |
| 08-compute-and-runs.md:171 | "Clef holds 10.8 GB, the voice server 5.8 GB and the world engine 1.25 GB" | ops note naming old services |
| 10-lessons.md:3 | "From the world-engine news classifier ledger." | lessons come from the older project |
| 10-lessons.md:41 | "Local Clef and hosted Jev reached AUC 0.77 to 0.81 against the Claude teachers" | agreement only |
| 10-lessons.md:70 | "The presence head was set against the 328-key engine tolerance" | recorded as the wrong bar; confirms it is not this method's bar |
| 16-the-working-loop.md:32 | "local Clef through `tools/mm3local` is free, and a split is recorded" | local Clef as a reviewer of notes, not an accuracy bar (allowed by CLAUDE.md D73) |
| 16-the-working-loop.md:120 | "The poller, ledger viewer, console, Clef or pulse reader is not answering" | health check treats Clef as a core service |
| 16-the-working-loop.md:174 | "the engine or the Engine card's adopted version" | loop guardrail about the older engine |
| 16-the-working-loop.md:183 | "local Clef (CLAUDE.md: approved)" as a next teacher | teacher option; current CLAUDE.md says new system never used Clef |
| 16-the-working-loop.md:186 | "or the engine's own reading when the goal is agreement with it" | engine agreement as reference |
| 16-the-working-loop.md:189 | "the engine's stored Clef readings (1,736 stories)" | Clef-labelled source |
| 16-the-working-loop.md:190 | "a registered round that moves an outside score or an engine agreement figure" | engine agreement counts as improvement: drop that half |
| 16-the-working-loop.md:271 | "the engine's 328 questions (0.78)" | 328 Clef questions as the test of a teacher |
| 16-the-working-loop.md:279 | "the engine's 328 questions in one request about 7 thousand" | cost figures for the old instrument |
| README.md:36 | "The reader the Engine page names (now `v6b-student`)" | 'registered student' is defined by the engine page |
| README.md:40 | "The engine switch, condition tiers, capability sources" | owner decisions of the older consumer |

Not quoted as old frame but close: 01-frame-the-task.md:22 and 02-guidelines-and-gold.md:32 take budgets and gates from the first (news) project; 16-the-working-loop.md:19 scores the sealed set as agreement with Sonnet.

## Files not in the list (grouped) [stage-code]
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

## Models [stage-code]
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

## Not on run path but should be considered [stage-code]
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

## Gaps and cautions [stage-code]
- Measures marked "not read" or "never measured" mean no figure was opened in this pass; the whole ledger was not read.
- Ledger lines were read in part (opening text).
- Score files quoted from `projects/world-state/runs/pulse` are from their own date and were not re-run here, except where F5 is cited.
- Licences are listed only where a card, package record or file header showed one.

## 2. 12-03 v2 draft: item by item [kit-proofs-draft]
Folder: `integration-2026-12-03/plan/contract-v2.0-draft/`. File names below are inside it. The research ledger already says not to release it (L3372). KEEP = stage-neutral. REWORK = usable after a named change. OLD FRAME = keyed to the World Engine's 328 questions, engine tolerance, Clef agreement as bar, or the 12-step method.

### 2.1 Files (21): KEEP 13, REWORK 8, OLD FRAME 0

| File | Class | Lines | Why |
|---|---|---|---|
| `integration-2026-12-03/plan/contract-v2.0-draft/journey.yaml` | REWORK | 1-4 | ids must stay; but the seven run-time stages are not stages here, only a companion file |
| `integration-2026-12-03/plan/contract-v2.0-draft/components.yaml` | REWORK | 9-195 | only file carrying the seven stages; 15 components, thin on Understand (G3 detail), Connect (G5 evolve), Decision; old-frame rows inside |
| `integration-2026-12-03/plan/contract-v2.0-draft/journey-bridge.yaml` | REWORK | 1-89 | mapping is useful; old-frame rows inside |
| `integration-2026-12-03/plan/contract-v2.0-draft/quality.yaml` | REWORK | 21-57 | Q rows carry over; run-time side has only K01-K04, no gate per stage |
| `integration-2026-12-03/plan/contract-v2.0-draft/north-star.yaml` | REWORK | 31-54 | engine measures and options |
| `integration-2026-12-03/plan/contract-v2.0-draft/decision-switches.yaml` | REWORK | 1-56 | switches 3 and 3b are engine decisions and drop; 4, 5, 6 are overtaken; owner asks parked under D70, D72 |
| `integration-2026-12-03/plan/contract-v2.0-draft/method.yaml` | KEEP | 1-15 | one line to restate (P4) |
| `integration-2026-12-03/plan/contract-v2.0-draft/amendments-folded.yaml` | REWORK | 1-14 | review point stale |
| `integration-2026-12-03/plan/contract-v2.0-draft/rules/ledger.yaml` | KEEP | 1-135 | one stale section |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/batch-labelling.yaml` | KEEP | 9-15 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/drift-watch.yaml` | KEEP | 9-13 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/gate-scoring.yaml` | KEEP | 9-15 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/gold-and-agreement.yaml` | REWORK | 9-15 | two independent raters and "provisional while models stand in for people"; no human raters, so say public truth |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/item-pool-building.yaml` | KEEP | 9-21 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/label-voting.yaml` | KEEP | 9-14 | agreement filters labels only |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/phase-review.yaml` | KEEP | 9-22 | neutral; the nine MM3 questions are a review habit, not an accuracy bar |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/ship-packaging.yaml` | KEEP | 9-14 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/speed-measurement.yaml` | KEEP | 9-14 | neutral build-side budget |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/student-training.yaml` | KEEP | 9-30 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/task-framing.yaml` | KEEP | 9-14 | neutral |
| `integration-2026-12-03/plan/contract-v2.0-draft/capabilities/teacher-qualification.yaml` | KEEP | 9-14 | neutral |

### 2.2 Items (154): KEEP 122, REWORK 22, OLD FRAME 10

| Group (file) | Items | KEEP | REWORK | OLD FRAME |
|---|---|---|---|---|
| components.yaml | 18 | 8 | 7 | 3 |
| quality.yaml | 38 | 34 | 2 | 2 |
| capabilities/ | 12 | 11 | 1 | 0 |
| journey.yaml | 15 | 15 | 0 | 0 |
| north-star.yaml | 16 | 11 | 3 | 2 |
| decision-switches.yaml | 7 | 2 | 3 | 2 |
| method.yaml | 11 | 10 | 1 | 0 |
| amendments-folded.yaml | 6 | 5 | 1 | 0 |
| rules/ledger.yaml | 9 | 8 | 1 | 0 |
| journey-bridge.yaml | 22 | 18 | 3 | 1 |

Every item (evidence is `file:line` inside the draft folder):

| Item | Class | file:line | Why |
|---|---|---|---|
| source-intake | REWORK | components.yaml:13-22 | stage-neutral, but names simulation/source_adapters.py (line 15), which does not exist; the file is `projects/world-state/source_adapters.py` |
| field-crosswalk | OLD FRAME | components.yaml:26-34 | one row per engine key from rules_v2 and classify.py; not built |
| router-decider | REWORK | components.yaml:35-44 | decider is needed; evidence and field table are the older pulse fields, and L2446 withdrew the router verdict |
| heads | OLD FRAME | components.yaml:45-54 | engine head files, `truth_source: agreement:clef` (line 52), scored against Clef |
| evidence-record | REWORK | components.yaml:58-67 | neutral, but lumps claims, entities, places; note "no outside-gold bar passed for claims" omits the CaRB keep rule met (L2863) and Few-NERD (L2883); line 60 lists a function as a file |
| identity-join | REWORK | components.yaml:71-80 | neutral, but note pins an outside check "20.5 vs 20.6" on identity: that figure is the world-state event peak; the identity figure on L2885 is alias conflicts |
| consolidation | KEEP | components.yaml:81-90 | neutral; replay-equality is not met strictly yet (L3352) |
| sighting-store | KEEP | components.yaml:94-102 | neutral, not built; path was an owner switch |
| developments | KEEP | components.yaml:103-112 | neutral, ECB+ outside truth, negatives kept |
| ladder | KEEP | components.yaml:113-122 | neutral |
| concepts | KEEP | components.yaml:123-131 | neutral |
| resource-state | REWORK | components.yaml:135-144 | truth given as replay-equality only; the outside score at chance (L2885) is missing |
| pointers | REWORK | components.yaml:148-156 | Decision stage reduced to pointers; no answer or decision output component |
| contract | REWORK | components.yaml:161-170 | describes this superseded draft, five owner switches and HOLD |
| ledger-kit | KEEP | components.yaml:171-180 | neutral |
| consumer world-engine | OLD FRAME | components.yaml:182-187 | 328 keys, pass rule open (K04) |
| consumer knowledge-page | KEEP | components.yaml:188-192 | neutral |
| consumer other-consumers | KEEP | components.yaml:193-195 | placeholder |
| principle | KEEP | quality.yaml:7 | entry and exit gates |
| ratchet | KEEP | quality.yaml:8-12 | bars frozen, never moved after results |
| parity | KEEP | quality.yaml:13 | neutral |
| dimensions (8) | KEEP | quality.yaml:14 | neutral |
| measures (yield etc.) | KEEP | quality.yaml:15-20 | neutral |
| Q01 | KEEP | quality.yaml:22 | v1.0 text unchanged, truth_source added |
| Q02 | KEEP | quality.yaml:23 | v1.0 text unchanged, truth_source added |
| Q03 | KEEP | quality.yaml:24 | v1.0 text unchanged, truth_source added |
| Q04 | REWORK | quality.yaml:25 | agreement between independent raters; the draft itself says no human raters ever (method.yaml line 10), so the source must be public labelled data |
| Q05 | KEEP | quality.yaml:26 | v1.0 text unchanged, truth_source added |
| Q06 | KEEP | quality.yaml:27 | v1.0 text unchanged, truth_source added |
| Q07 | KEEP | quality.yaml:28 | v1.0 text unchanged, truth_source added; note: assumes headline plus description |
| Q08 | KEEP | quality.yaml:29 | v1.0 text unchanged, truth_source added |
| Q09 | KEEP | quality.yaml:30 | v1.0 text unchanged, truth_source added |
| Q10 | KEEP | quality.yaml:31 | v1.0 text unchanged, truth_source added |
| Q11 | KEEP | quality.yaml:32 | v1.0 text unchanged, truth_source added |
| Q12 | KEEP | quality.yaml:33 | v1.0 text unchanged, truth_source added |
| Q13 | KEEP | quality.yaml:34 | v1.0 text unchanged, truth_source added |
| Q14 | KEEP | quality.yaml:35 | v1.0 text unchanged, truth_source added |
| Q15 | KEEP | quality.yaml:36 | v1.0 text unchanged, truth_source added |
| Q16 | KEEP | quality.yaml:37 | v1.0 text unchanged, truth_source added; note: agreement used as a label filter, not as the bar |
| Q17 | REWORK | quality.yaml:38 | "at least 25 of 38" conditions is the older condition ontology |
| Q18 | KEEP | quality.yaml:39 | v1.0 text unchanged, truth_source added |
| Q19 | KEEP | quality.yaml:40 | v1.0 text unchanged, truth_source added |
| Q20 | KEEP | quality.yaml:41 | v1.0 text unchanged, truth_source added |
| Q21 | KEEP | quality.yaml:42 | v1.0 text unchanged, truth_source added |
| Q22 | KEEP | quality.yaml:43 | v1.0 text unchanged, truth_source added |
| Q23 | KEEP | quality.yaml:44 | v1.0 text unchanged, truth_source added |
| Q24 | KEEP | quality.yaml:45 | v1.0 text unchanged, truth_source added |
| Q25 | KEEP | quality.yaml:46 | v1.0 text unchanged, truth_source added; note: formula needs an agreement figure from the gold set |
| Q26 | KEEP | quality.yaml:47 | v1.0 text unchanged, truth_source added |
| Q27 | KEEP | quality.yaml:48 | v1.0 text unchanged, truth_source added |
| Q28 | KEEP | quality.yaml:49 | v1.0 text unchanged, truth_source added; note: build-side student budget; not the 600 ms chain budget |
| Q29 | KEEP | quality.yaml:50 | v1.0 text unchanged, truth_source added |
| K01 crosswalk completeness | OLD FRAME | quality.yaml:52 | 328 + 1 rows, asserts rules_v2 |
| K02 replay sha | KEEP | quality.yaml:53 | neutral; today strict equality fails on build time and paths (L3352) |
| K03 counts rebuild | KEEP | quality.yaml:54 | neutral; its component is not built |
| K04 engine tolerance d | OLD FRAME | quality.yaml:55 | engine tolerance as the accuracy gate |
| capability batch-labelling | KEEP | capabilities/batch-labelling.yaml:9-15 | neutral |
| capability drift-watch | KEEP | capabilities/drift-watch.yaml:9-13 | neutral |
| capability gate-scoring | KEEP | capabilities/gate-scoring.yaml:9-15 | neutral |
| capability gold-and-agreement | REWORK | capabilities/gold-and-agreement.yaml:9-15 | two independent raters and "provisional while models stand in for people"; no human raters, so say public truth |
| capability item-pool-building | KEEP | capabilities/item-pool-building.yaml:9-21 | neutral |
| capability label-voting | KEEP | capabilities/label-voting.yaml:9-14 | agreement filters labels only |
| capability phase-review | KEEP | capabilities/phase-review.yaml:9-22 | neutral; the nine MM3 questions are a review habit, not an accuracy bar |
| capability ship-packaging | KEEP | capabilities/ship-packaging.yaml:9-14 | neutral |
| capability speed-measurement | KEEP | capabilities/speed-measurement.yaml:9-14 | neutral build-side budget |
| capability student-training | KEEP | capabilities/student-training.yaml:9-30 | neutral |
| capability task-framing | KEEP | capabilities/task-framing.yaml:9-14 | neutral |
| capability teacher-qualification | KEEP | capabilities/teacher-qualification.yaml:9-14 | neutral |
| stage frame | KEEP | journey.yaml:13 | v1.0 id; build side only |
| stage define | KEEP | journey.yaml:14 | v1.0 id; build side only |
| stage teach | KEEP | journey.yaml:15 | v1.0 id; build side only |
| stage train | KEEP | journey.yaml:16 | v1.0 id; build side only |
| stage prove | KEEP | journey.yaml:17 | v1.0 id; build side only |
| stage ship | KEEP | journey.yaml:18 | v1.0 id; build side only |
| stage learn | KEEP | journey.yaml:19 | v1.0 id; build side only |
| domain D01 | KEEP | journey.yaml:21 | v1.0 id |
| domain D02 | KEEP | journey.yaml:22 | v1.0 id |
| domain D03 | KEEP | journey.yaml:23 | v1.0 id |
| domain D04 | KEEP | journey.yaml:24 | v1.0 id |
| domain D05 | KEEP | journey.yaml:25 | v1.0 id |
| domain D06 | KEEP | journey.yaml:26 | v1.0 id |
| domain D07 | KEEP | journey.yaml:27 | v1.0 id |
| domain D08 | KEEP | journey.yaml:28 | v1.0 id |
| statement | REWORK | north-star.yaml:31 | names the World Engine as a consumer; does not say seven stages or decision system |
| operational_promise | KEEP | north-star.yaml:32 | v1.0 statement, build side |
| promise | KEEP | north-star.yaml:33 | neutral |
| positioning | KEEP | north-star.yaml:34 | neutral |
| truth_source_allowed | REWORK | north-star.yaml:35 | allows engine-tolerance-d and unqualified agreement:<model> |
| M1 under 50 ms | KEEP | north-star.yaml:37 | build-side |
| M2 gate from agreement | KEEP | north-star.yaml:38 | outside gold |
| M3 repeat as depth | KEEP | north-star.yaml:39 | neutral |
| M4 same input same output | KEEP | north-star.yaml:40 | neutral |
| M5 engine key coverage | OLD FRAME | north-star.yaml:41 | 328 + 1 |
| M6 engine tolerance | OLD FRAME | north-star.yaml:42 | tolerance d |
| M7 independent sources | KEEP | north-star.yaml:43 | reported only |
| M8 placement | KEEP | north-star.yaml:44 | no bar |
| owner option-1 | REWORK | north-star.yaml:47-48 | names the World Engine |
| owner option-2 | KEEP | north-star.yaml:49-50 | neutral |
| owner option-none | KEEP | north-star.yaml:51-52 | neutral |
| switch 1 ledger shape | KEEP | decision-switches.yaml:3-9 | neutral |
| switch 2 north star | KEEP | decision-switches.yaml:10-17 | neutral question; options follow north-star.yaml; owner asks parked (D72) |
| switch 3 engine consumption and pass rule | OLD FRAME | decision-switches.yaml:18-25 | engine tolerance |
| switch 4 HOLD scope and log path | REWORK | decision-switches.yaml:26-33 | written against the 12-03 HOLD; restate against today's owner-only list |
| switch 5 two-ledger rule | REWORK | decision-switches.yaml:34-40 | options turn on the engine pass rule; CLAUDE.md now makes that ledger reference only |
| switch 3b absent-key policy | OLD FRAME | decision-switches.yaml:41-48 | engine reader change; Clef stays reader |
| switch 6 enforce no-acceptance, no-steps | REWORK | decision-switches.yaml:49-56 | settled as warn by D63 (L3290) and D64 (L3291); also says 7 stranded tasks here and six in rules/ledger.yaml line 133 |
| principle and order (tool, head, teacher, judge) | KEEP | method.yaml:2-3 | matches playbook 15; not the 12-step method |
| P1 | KEEP | method.yaml:5 | neutral |
| P2 | KEEP | method.yaml:6 | neutral |
| P3 | KEEP | method.yaml:7 | neutral |
| P4 judges last | REWORK | method.yaml:8 | names Clef, Jev, Sonnet; restate by role and the MM3 hosted/local rule (D73) |
| P5 predict then score | KEEP | method.yaml:9 | neutral |
| P6 no human raters | KEEP | method.yaml:10 | neutral |
| P7 agreement is not accuracy | KEEP | method.yaml:11 | neutral |
| P8 one hour, negatives stay | KEEP | method.yaml:12 | neutral |
| A5 grep decisions first | KEEP | method.yaml:14 | neutral |
| A6 session start checks | KEEP | method.yaml:15 | neutral |
| A1 close on evidence | KEEP | amendments-folded.yaml:3 | neutral |
| A2 needs-you shape | KEEP | amendments-folded.yaml:4 | neutral |
| A3 awaiting review apart | KEEP | amendments-folded.yaml:5 | neutral |
| A4 three rules enforced | KEEP | amendments-folded.yaml:6 | neutral |
| A7 scope decision D55 | KEEP | amendments-folded.yaml:9-13 | record only; A5, A6 counted under method.yaml |
| reviewed_through L3066 | REWORK | amendments-folded.yaml:14 | stale: today's check lists unrecorded D55, D58-D61, D63, D64, D72 |
| v1.0 body (verbatim) | KEEP | rules/ledger.yaml:1-93 | parsed values equal v1.0 on every v1.0 key |
| R1 who-format | KEEP | rules/ledger.yaml:96-103 | kit change not written |
| R2 component field | KEEP | rules/ledger.yaml:104-108 | needs run-time component ids |
| R3 supersedes / withdraws | KEEP | rules/ledger.yaml:109-113 | one carried void is an engine line, harmless |
| R4 cross-ledger ref | KEEP | rules/ledger.yaml:114-118 | only for ledger shape B |
| R5 usd supersedes | KEEP | rules/ledger.yaml:119-122 | neutral |
| R6 dataset licence | KEEP | rules/ledger.yaml:123-126 | neutral |
| R7 truth source on measures | KEEP | rules/ledger.yaml:127-130 | source set needs the REWORK of north-star line 35 |
| day-one enforcement of no-acceptance, no-steps | REWORK | rules/ledger.yaml:131-133 | overtaken by D63 and D64 (keep as warnings) |
| operational_to_runtime frame | REWORK | journey-bridge.yaml:4 | lists field-crosswalk |
| operational_to_runtime define | KEEP | journey-bridge.yaml:5 | neutral mapping |
| operational_to_runtime teach | KEEP | journey-bridge.yaml:6 | neutral |
| operational_to_runtime train | KEEP | journey-bridge.yaml:7 | neutral |
| operational_to_runtime prove | REWORK | journey-bridge.yaml:8 | cites K01-K04 |
| operational_to_runtime ship | KEEP | journey-bridge.yaml:9 | neutral |
| operational_to_runtime learn | KEEP | journey-bridge.yaml:10 | neutral |
| runtime_to_operational read | KEEP | journey-bridge.yaml:13-15 | feedback design, not built |
| runtime_to_operational understand | KEEP | journey-bridge.yaml:16-18 | feedback design, not built |
| runtime_to_operational extract | KEEP | journey-bridge.yaml:19-21 | feedback design, not built |
| runtime_to_operational connect | KEEP | journey-bridge.yaml:22-24 | feedback design, not built |
| runtime_to_operational knowledge | KEEP | journey-bridge.yaml:25-27 | feedback design, not built |
| runtime_to_operational world-state | KEEP | journey-bridge.yaml:28-30 | feedback design, not built |
| runtime_to_operational decision | KEEP | journey-bridge.yaml:31-33 | feedback design, not built |
| feedback_rules | KEEP | journey-bridge.yaml:34-36 | reference only |
| vocab: build step | KEEP | journey-bridge.yaml:39-45 | neutral |
| vocab: statement | KEEP | journey-bridge.yaml:46-52 | neutral |
| vocab: claim | KEEP | journey-bridge.yaml:53-59 | neutral |
| vocab: reusable idea | REWORK | journey-bridge.yaml:60-66 | engine "attribute" column |
| vocab: grouping | KEEP | journey-bridge.yaml:67-73 | neutral |
| vocab: slow quantity | OLD FRAME | journey-bridge.yaml:74-80 | defined as what the world engine tracks; dials, attributes, 328 keys |
| vocab: small classifier | KEEP | journey-bridge.yaml:81-87 | neutral |

Gaps in the draft that classing items does not show: all 12 capabilities and all 7 stages are model-build work, so no capability id exists for Read, Understand, Extract, Connect, Knowledge, World state or Decision work; run-time gates are K01 to K04 only, two of them old frame, and none has been run (quality.yaml:57). The 12-step method appears in no draft item as a rule; it is cited as a source for switch 3 and K04.

## 3. What contract v1.0 requires that v2 must carry [kit-proofs-draft]
Source: `.ledger/contract/v1.0/` (read only; `node cp.mjs verify` today: intact). Rule for change: a released version is never edited; copy to a new folder, release by the owner (`.ledger/AGENTS.md`). The engine refuses a line naming a stage, domain, capability or goal id the contract lacks (`unknown-space`, day one; `.ledger/engine.mjs` lines 93 to 98), so every id below that old lines use must stay.

| What | Count | Ids or content |
|---|---|---|
| Stages | 7 | frame, define, teach, train, prove, ship, learn |
| Domains | 8 | D01 Task card (frame); D02 Guideline and gold (define); D03 Item pool, D04 Label pool (teach); D05 Student model (train); D06 Gate report (prove); D07 Release (ship); D08 Plan and lessons (learn) |
| Capabilities | 12 (10 "v1 must", 2 "later": drift-watch, label-voting) | D01 task-framing; D02 gold-and-agreement; D03 item-pool-building; D04 teacher-qualification, batch-labelling, label-voting; D05 student-training; D06 gate-scoring, speed-measurement; D07 ship-packaging, drift-watch; D08 phase-review |
| Goal ids | 17 | batch-labelling.capped-labels; drift-watch.watched; gate-scoring.verdict; gold-and-agreement.agreement-gate, .frozen-gold; item-pool-building.clean-pool, .triage-sample; label-voting.two-agree; phase-review.reviewed, .confidence; ship-packaging.clean-ship; speed-measurement.under-budget; student-training.dataset, .trained, .exported; task-framing.signed-card; teacher-qualification.qualified |
| Acceptance lines | 35 | across the 17 goals |
| Quality gates | 29 (23 rule, 6 provisional: Q08, Q11, Q14, Q16, Q17, Q28) | Q01-Q02 frame; Q03-Q06 define; Q07-Q18 teach; Q19-Q24 train; Q25-Q28 prove; Q29 ship; none for learn |
| Ratchet | 4 rules, 3 never relaxed | frozen on release; yield falls means fix upstream; cooling off; never relaxed: frozen test set, test-side qualifiers, gate formula (lower 95% bound at least 0.8 x agreement) |
| Quality dimensions, measures | 8, 5 | validity, completeness, uniqueness, coverage, consistency, accuracy, provenance, independence; yield, rolled yield, margin, sampling, drift |
| North star | 5 keys | name, statement, promise, measure, positioning |
| Day-one enforced ledger rules | 25 | bad-kind, no-who, no-text, no-ts, bad-id, duplicate-wave, duplicate-task, duplicate-opportunity, duplicate-ceremony, unknown-task, unknown-wave, unknown-need, bad-transition, chain-broken, no-evidence, self-verdict, bad-result, no-criteria, verdict-inconsistent, unknown-space, no-validation, settled, no-new-evidence, bad-coverage, bad-mode |
| Promoted since release (pending A4) | 3 | not-owner, step-order, acceptance-too-long |
| Line kinds | 20 | wave, task, step, start, block, done, verdict, postmortem, opportunity, ceremony, decision, focus, exception, warning, drop, note, goal, draft, proof, answer |
| Five rules | 5 | one line per fact; no evidence no decision; completed is not closed; a miss is a post-mortem; never read the whole file |
| Other rule values | 3 | promotion after 3 warnings; stale window 48 hours (not decided); gate-map warn rules bad-measure, unknown-gate, bar-relaxed |
| Evidence types | 5 | run, file, mm3, gate-report, ledger |
| Rule file top keys | 18 | the tool reads purpose, enforcement.day_one, ready_after, five_rules, stale from it (draft `rules/ledger.yaml` header), so carry the whole body |
| Agent rules (`.ledger/AGENTS.md`) | 10 | listed in Cross-stage above |
| Pending amendments (`.ledger/contract/amendments.json`) | 6 | A1 to A6, reviewed through L2380 |

Not in v1.0 and needed by v2: run-time stage, component or capability ids for the seven pipeline stages; a truth-source field on gates; the owner words of D69 to D73 as rules (new goal, no legacy frame, MM3 use). How to add the seven stages without breaking old ids (a second axis, as the draft's `component` field does, or new stages beside the seven build stages) is a design choice not made here.

## Not verified [kit-proofs-draft]
- Simulation checks and most operations scripts were not run today; their results are the recorded ones, and code may have changed since.
- Ledger lines were read in excerpts; later caveats inside a line may be missed.
- Lean-to-Python agreement was checked today only for `Decide.lean` (160 cases) and `TopicMap.lean` (49 rows).
- The draft classes are my judgement; no second reviewer and no MM3 run.
