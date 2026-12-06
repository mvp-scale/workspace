# Contract v2 inventory, part: kit, simulation checks, Lean proofs, ledger rules (task C2A)

Written 2026-12-05 by [S2], read only. Paths are relative to `knowledge_pipeline`. "L####" is a line of `.ledger/ledger.jsonl`. "Today" means run or compared in this pass; every other result is quoted from the record and was not rerun.

Terms: **run path** = executed when a story window runs; **operations** = scripts that watch or schedule work, never touching a story's answer; **standalone** = run by hand; **structural** = the check tests shape and consistency, not whether the answer is true; **decidable example** = Lean checks one concrete case, not a general statement.

Limits: the Lean compile shows the proofs hold for the Lean models; it does not show the Python matches, except where a replay is named. "No ledger line found" is a text search of the research ledger, not proof the file never ran. No simulation check was run today (several load models or need a server).

## 1. Inventory by stage

### Stage: Read

No `kit/` file and no Lean proof is specific to Read. Intake, journal and dedupe checks sit in Cross-stage (`simulation/check-durable.py`, `simulation/check-flow.py`).

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/build-ce-fixture.py` | tool (second source) | Builds the staged window from the Wikipedia current-events adapter (`projects/world-state/source_adapters.py`) | standalone fixture builder | ran 11-24 (L3021) | round C passed its registered items: 64 of 64 traced, 27 outlets (L3021); structural, not outside truth |
| `simulation/fetch-ce-articles.py` | tool (public page fetch) | Saves the first cited page of each bullet, obeys robots.txt; uses the public internet at build time | standalone, not in the chain | not run today (network) | round C2 predicted in L3023; its score was not read |

### Stage: Understand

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

### Stage: Extract

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/SpanDates.lean` | Lean proof | Five theorems on day numbers: a bare or "last" weekday lands on that weekday inside the window; a valid day is at most 31. Plus 6 decidable calendar examples (leap years, month 13) | spec of `projects/world-state/scan_gate.py` date resolve (run path); no differential test against the Python found | compiled today, Lean 4.35.0, network removed, exit 0 | date accuracy never measured (foundation map, G1) |
| `projects/world-state/lean/GistSelect.lean` | Lean proof | Seven theorems on greedy sentence selection for any similarity table: indices in range, no repeat, word budget kept, at most `fuel` pieces, adding a piece never lowers coverage. One example uses `native_decide` (trusts the compiler) | reference for `projects/world-state/gist.py`; offline experiments, not in the chain runners | compiled today, Lean 4.35.0, network removed, exit 0 | selection quality is not proved |
| `simulation/check-lexicons.py` | gate (00.1 round E) | Word lists load from data, are WordNet-consistent, no literals left in code, on/off switch works | standalone gate over run-path modules | 5 of 5 recorded (L3016); not run today | equivalence passed: same outputs before and after the move, CaRB F1 0.565 unchanged (L3013) |

### Stage: Connect

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/Props.lean` | Lean proof | 19 theorems, no examples: evidence-set merge is idempotent, commutative, associative, replay-safe (as sets) and adds no duplicate key (P1); an is_a insert that would close a cycle is refused and an accepted one keeps the graph acyclic (P4) | spec of `projects/world-state/consolidate.py` (run path); mirror `projects/world-state/props_mirror.py` | compiled today, Lean 4.35.0, network removed, exit 0 | mirror: 0 failures, planted mutant caught (L2878); mirror not rerun today. Keys modelled as numbers; merge commutes modulo the source field |
| `simulation/g4-align.py` | shim | Re-exports `projects/world-state/g4_align.py` (G4/G5 align) | not the run path: `projects/world-state/slow_clock.py` imports the underscore module; this name serves the page loader | not run today | G4/G5 labelled unmeasured in its own header |
| `simulation/check-contradictions.py` | gate (G4) | Synthetic opposite pairs keep both with one edge; non-contradictions give none | standalone | ALL PASS recorded (L2948); not run today | synthetic only; real contradictions never scored against truth (foundation map, G4) |
| `simulation/check-consolidate.py` | gate (00 s18) | Replay hash, independence counting, graph and lineage on consolidation | standalone | 22 of 22 (L2859); ALL PASS again (L2955) | structural only |
| `simulation/check-evolve.py` | gate (G5) | Promotion gates (windows, publishers), no-cycle, lineage, determinism | standalone | 19 of 19 (L2881) | structural; 0 promotion candidates on real stores (L2881) |
| `simulation/check-reinforced-precision.py` | heuristic measure | Flags likely wrong merges among sampled reinforced edges | reached from `simulation/check-alignment.py` | L2962 | unflagged 94.7% (c1) and 87.5% (mix), bar 80%; heuristic, not truth |
| `simulation/check-agent-grounding.py` | automatic measure (who did it) | Stored subject must appear in the sentence subject span | reached from `simulation/check-alignment.py` | L2962 | 94.1% and 93.0%; 7 wrong-agent statements on c1 against a bar of 0: PROVISIONAL (status file 11-26); not outside truth |

### Stage: Knowledge

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/check-knowledge.py` | gate (K1 to K8) | Slow pass, consolidation and knowledge file checks on fixed areas | standalone | 24 of 24 on three areas (L3016); 8 of 8 on ce1 (L3021) | structural, except K8 fact-join F1 0.5133, bar 0.49, on ECB+ (L2956) |
| `simulation/check-developments.py` | gate (Level 5, 6) | Developments are grounded quotes, certainty words, stable ids | standalone | 25 of 25 (L3016) | structural |
| `simulation/check-developments-ecb.py` | outside-truth score | Developments grouping against ECB+ document groups | standalone | ran 11-24 to 12-03; figures reproduce today (foundation F5, L3359) | FAIL: F1 0.636, 0.636, 0.705 against headline-only 0.778 (L3020, L3039, L3043); documents are about 2 sentences |
| `simulation/check-ladder.py` | gate (ladder) | Ladder numbers re-derived from the trace; page word and layout bars | standalone, needs a page server | 15 of 15 on two piles (L3036) | shows exact and short only; placement ties 45 of 96 and 61 of 147, no placement bar (L3059) |
| `simulation/check-concepts.py` | gate (concepts) | Contract fields and evidence resolution of the concept layer | standalone | 43 of 43 (L3016) | structural; concepts never measured against truth |
| `simulation/check-coverage-per-word.py` | measure with bars | First ladder screen against a headline list at equal words | standalone | ran 12-03 (L3066) | FAIL: 0.76x and 0.73x of baseline, bar 1.5x (L3066) |
| `simulation/check-triage-stream.py` | observational measure | What is new since last look, on a real window; seeded changes | standalone | ran (L2987) | 8 of 9; compression 1.0 to 1 against bar 10 to 1: FAIL (L2987) |

### Stage: World state

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `simulation/check-truth.py` | gate + outside truth | Structure of saved Wikipedia current-events and Wikidata snapshots; prints the truth results; network blocked | reached from `projects/world-state/wikidata_cache.py`; standalone | ALL PASS (L2948); not run today | event peak 20.5% against chance 20.6%, bar 80%: FAIL; identity alias conflicts 85 of 94 (L2885, reproduced L3359) |
| `simulation/check-ranking-hindsight.py` | outside-free truth (persistence) | Which ranking rule predicts growth after a freeze | standalone | ran 12-04 (L3119); output `integration-2026-12-03/evidence/conversion-monitor/i6-ranking-output.txt` | no ranking signal: no rule beats both recency and random (L3119) |

### Stage: Decision

| File | Tool / gate / proof / rule | What it does or proves | Run path or standalone | Runs? (evidence) | Measure or check result (source) |
|---|---|---|---|---|---|
| `projects/world-state/lean/Decide.lean` | Lean proof | Nine theorems: not admitted and too few items abstain; an answer needs admission; a full answer needs "meets"; a head answer needs confidence at or above threshold; a head output never becomes a training label; a training label needs a full answer from a stated fact. No examples; prints 160 cases | run path: spec of `projects/world-state/decider.py`; `projects/world-state/slow_clock.py` refuses to start unless all 160 replay | compiled today, Lean 4.35.0, network removed, exit 0 | today: `lean --run` output is byte-equal to `projects/world-state/rust_decider/vectors.txt`; Python replay 160. Rule consistency, not accuracy; window F1 gave 0 plain answers (L3350) |
| `projects/world-state/lean/Admit.lean` | Lean proof | Four theorems (Claude agreement and no judge are never admissible; "meets" implies low end at bar, above guess, rare cases at bar; unconfirmed contract never meets) and 8 decidable examples, 4 on old recorded results | offline: mirrors `projects/world-state/admit_mirror.py` and `projects/world-state/route.py`, which feed `projects/world-state/runs/pulse/field_table.json` read by `projects/world-state/live_trace.py` | compiled today, Lean 4.35.0, network removed, exit 0 | recorded examples: topic below bar (MN-DS low end 0.779, L761); story type and direction not admissible |
| `projects/world-state/lean/PulseDone.lean` | Lean proof | Four theorems (agreement or no judge is not done; done needs every field; any blocker means not done) and 8 decidable examples on five fields as read on 2026-11-05 | standalone; definition for an older five-field pulse | compiled today, Lean 4.35.0, network removed, exit 0 | status rows are a reading of the ledger, now dated |
| `simulation/check-educate.py` | gate (G6) | Every answer statement has a pointer and comes from a template | standalone | ALL PASS, 16 checks (L2882) | pointers 100% of 82 fixture and 3345 sweep statements; structural; answer truth never measured |

### Cross-stage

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

## 2. 12-03 v2 draft: item by item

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

## 3. What contract v1.0 requires that v2 must carry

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

## Not verified

- Simulation checks and most operations scripts were not run today; their results are the recorded ones, and code may have changed since.
- Ledger lines were read in excerpts; later caveats inside a line may be missed.
- Lean-to-Python agreement was checked today only for `Decide.lean` (160 cases) and `TopicMap.lean` (49 rows).
- The draft classes are my judgement; no second reviewer and no MM3 run.
