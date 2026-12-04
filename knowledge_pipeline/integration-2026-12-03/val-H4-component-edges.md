# H4 component edges catalogue (plan-only, read-only)

Labels: session [H?] (Haiku; effort level unknown, no effortLevel key in /root/.claude/settings.json). MM3 runs [C?] (local Clef Flash Q4 at :8018, free). "(mine)" = my own reading. Paths are under /workspace/knowledge_pipeline/projects/world-state/ unless stated.

Short version: the router has no tool arm, no disagreement record, no per-stage latency budget, no drift detector, and no test of env-flag combinations. The mirror tests for the Decider exist and run in two live paths. The facts_lib.py "checked identical" claim has no code behind it that I could find.

## 1. Edges table

P1 = blocks the tool-arm design. P2 = must be in the spec, not blocking. P3 = note only.

| # | Edge | Handled today (file:line) | How it shows up | DETECT (existing or new) | FALLBACK | P | Tool-arm / crosswalk must specify |
|---|---|---|---|---|---|---|---|
| E1 | Tool answer and head answer disagree on one field | Unhandled. decider.py:7 takes one source per call. Tools settle first, so the head is not called when a validated tool answer exists (lean/BitMobFlow.lean:34, :48) | Only visible where both run (shadow or eval). In the live path the head never sees the field | New check: router asserts that a field with both answers writes one row with both values | Tool wins when validated (playbook "The Router" step 1, BitMobFlow.lean:34) | P1 | Who wins (tool, by rule), and a disagreement record with both values and both confidences |
| E2 | Disagreement recorded as a label-store row | Unhandled. decider.py:14-19 maps outcome to a harvest code only; no disagreement code | Silent: nothing is stored | New: add a disagreement harvest code, kept apart from TRAINING_LABEL | Not recorded | P1 | A row kind "disagreement" with field, tool value, head value, strength; it is a checker input, never a label (rule 5 in playbook 15) |
| E3 | Tool fires but a validator check fails | Partly. facts_lib.py Validator gives stated / unbound / invalid (playbook 15 fact table). decider.py:10 turns a not-validated fact into ABSTAIN_NOT_VALIDATED, which goes to LABEL_QUEUE (decider.py:17) | Abstain with label queue. The Decider takes one bool, so unbound and invalid look the same (mine, from decider.py:7 signature) | Existing: the four checks in facts_lib.py (generated copy, see E13) | Label queue; not a weak label | P1 | Map status to strength: stated = proved; unbound and invalid each need their own strength. Plan currently does not say which |
| E4 | Head below confidence threshold | decider.py:11 gives ABSTAIN_LOW_CONFIDENCE, then LABEL_QUEUE (decider.py:17). Threshold is thr_permille from rust_decider/fields.json (route.py:36) | Abstain. Head answer not kept (playbook "The Router" table) | Existing: Decide.lean head_answer_needs_confidence (Decide.lean:34) | Teacher labels the field (playbook rule 4) | P2 | Threshold source must be one file in the crosswalk |
| E5 | Decider withholds: what the World Engine gets for an unanswered key | Not verified. probes/world-engine/world_service2.py READS log at :13, :20-21. No abstain, withheld or null path found in probes/world-engine/*.py (grep, mine). Precedent: world_service2.py:202 "no key" means the key is left out and the old text stays | Unknown: a missing key is the only precedent. The reader's 328 yes/no answers come through classify.py:24 ask, which has no null branch (mine) | New: a check that every engine key is either answered or absent, and a test for the absent case | Omit the key (world_service2.py:202 precedent) | P1 | Engine contract: an unanswered key is absent, not "no" and not null. Write it in the crosswalk per key |
| E6 | Tool answer for a field the gate says is not admitted | Handled by order: decider.py:8-9 returns ABSTAIN_NOT_ADMITTED before the source check. Lean: Decide.lean:25 not_admitted_abstains | A validated stated fact still abstains if the field gate is closed | Existing: Decide.lean:25; route.py:21 Admit mirror | Abstain (by design) | P1 | Decide whether the field gate applies to tool answers. Current order says yes. Say so in the crosswalk |
| E7 | No tool arm in the router | Unhandled. route.py only mirrors the Decider (route.py:23-29). live_trace.py:160 runs build_bundles on the facts, which is evidence only | Tool answers do not feed the router decision | New: the tool arm itself | n/a | P1 | Tool arm placement: before the head, after the gate; the arm's output carries strength and source |
| E8 | Drift in heads or inputs | Unhandled for statistics. No ADWIN or drift detector in projects/world-state or kit python (grep, mine). Only live_trace.py:358 drift_stop: a file hash changed during the run | A head trained on old data keeps answering | New: a rolling accuracy or agreement watch per field, with a stated bar | Retrain every 10,000 articles (BitMobFlow.lean:31 retrainDue) | P2 | A drift rule per field; retrain trigger is the count only today |
| E9 | Head still in use that the plan wants to retire: place_student | live_trace.py:69 loads it; :221-226 runs it; :297 lists its file hash. Not retired | It is in the live chain | Existing score: runs/pulse/t223_place_fresh.json (answered 0.935 on 260 of 414 decidable; majority baseline 0.215) and ledger L2479 (T148-P1 PASS). The plan's "no score line" premise is wrong (mine) | Keep until the tool covers place | P2 | Retire only when a tool answer covers place; the place linker (structure_pack.link_place) is the tool |
| E10 | Head retired but still referenced: novelty and time | live_trace.py:79-81 says no model exists (NA dict). Proxies only: live_trace.py:40-53 (PROVISIONAL). raw_core.py:201-206 still lists time and novelty in HEAD_FILES; raw_core.py:229 loops over them | Stale entries in raw_core.py | New: grep check in the retire step | n/a | P2 | Remove the raw_core.py:201-229 entries in the retire step |
| E11 | Head retired but still referenced: size | No size head found in live_trace.py, live_trace_v4.py, expert1_runtime.py (grep, mine). Size is a decider input with confidence 0 (route.py:69, :68-70) | Input with no model | Existing: route.py:69 | n/a | P2 | Replace the size input with the tool answer (stated amount) in the crosswalk |
| E12 | Env-flag combinations untested | See section 2. live_trace_v4.py:13 sets defaults. Five LT_V4 flags give 32 combinations, times LT_SLOW_CLOCK on or off. Only the all-off, +journal, +fewnerd, +claims runs were timed (ledger L2898). No test file enumerates the combinations (grep LT_V4 hits only live_trace.py, slow_clock.py, slow_consolidate.py, live_trace_v4.py) | A flag combination can run that nobody timed or checked | New: a test that runs every combination on a fixed input and checks the schema | n/a | P1 | Replace the flags with chain_config.json (plan) and have the loader reject untested combinations |
| E13 | facts_lib.py edited or overwritten by a stale generator | facts_lib.py:1-2 says GENERATED, do not edit, and "checked identical" by check_analyze2.py. I found no writer of facts_lib.py (stated_facts.py has none, grep, mine) and no identity check in check_analyze2.py (it only imports facts_lib, :4-6) | Edit can go unnoticed | New: sha256 of the function section recorded in a header line and checked in check_analyze2.py | Regenerate from stated_facts.py | P1 | The crosswalk must name facts_lib.py as read-only and point to the source |
| E14 | Two sources of truth for routing: crosswalk vs route.py | route.py:36 reads rust_decider/fields.json; route.py:57 writes runs/pulse/field_table.json; live_trace.py:66 reads runs/pulse/field_table.json; live_trace.py:122 uses decider.py directly | Three places hold routing numbers | New: one check that the three agree on threshold and field list | n/a | P1 | Crosswalk is the single source; the other two read it, with a hash in the trace |
| E15 | Lean mirror drift (route.py vs Admit.lean and Decide.lean) | Checked in part: route.py:12-21 checks the Admit mirror against 6 hand cases (Admit.lean has 8 examples at :51-58, not the same list, mine). route.py:33-34 checks the Decide mirror against rust_decider/vectors.txt (160 lines). Run-time asserts: slow_clock.py:46 (must equal 160), jev_wire.py:11, decider.py:20-24. Not checked: Routing.lean, and BitMobFlow.lean route (:19) has no Python counterpart found (mine) | Mirror can drift silently if a Lean rule changes and vectors.txt is not regenerated | Existing: vectors check (route.py:33-34, slow_clock.py:46). New: regenerate vectors from Decide.lean main (Decide.lean:71) and diff | n/a | P2 | Name the Lean file and theorem for every crosswalk rule; a test that fails when a theorem is added without a vector |
| E16 | Calibration file missing (threshold) | live_trace.py:86-89: no calibration gives a degraded landing, p null, and run.json says why. live_trace.py:99-102: re-ranker with no matching calibration raises "topic re-ranker has no matching calibration" unless ALLOW_NO_RERANK=1. landing_calibrate.py:37-39 returns None for a missing file or a card hash mismatch | Run stops, or runs degraded with the reason recorded | Existing: the RuntimeError at live_trace.py:101 | ALLOW_NO_RERANK=1 (degraded, recorded) | P1 | Fail, not degrade, for a field the tool arm needs. Degrade only the optional stages |
| E17 | Model registry name not found at run time | backends.py:73-77 name() returns the raw id when not found. backends.py:79-80 ask() raises; callers retry or skip (docstring). Router itself uses no registry (tools are CLI) | A raw id on a page, or a skipped head | Existing: tools/check_models.py (page scan only; it does not test runtime lookup) | Skip the head; teacher labels the field | P3 | Tool arm names no model; heads name a registry entry; a missing entry is a failed check, not a skip |
| E18 | Tool features change the input shape of an existing head | live_trace.py:104-106 records head versions (file names only). No feature-list hash or dimension check found (mine) | A feature change can load a head with wrong input size, or silently | New: pin the feature list version and the dimension; refuse to load on mismatch | n/a | P2 | Versioned feature list; a head records its list version; mismatch is a refusal |
| E19 | Label-checker refutes a correct teacher label (one-sidedness) and soft weight 0.5 | Routing.lean:4 weights are vote counts; Routing.lean:18 soft output is [2,2,0], integers. The 0.5 weight was not found in Routing.lean (mine) | Soft labels are vote-weighted, not 0.5 | New: a checker that can refute must write a disagreement row (E2), not change the label | Keep the teacher label | P2 | Say the checker can only add a row; it never edits a label. Soft label weight is the vote count |
| E20 | Latency regression when the tool arm runs on every article | live_trace.py:24 BUDGET p50 300, p90 600; SLOW_MS 2000. Budget is for the whole chain only; live_trace.py:107 passes the p90 total to V4. No per-stage budget in code. Timed values in ledger L2898: all-off p90 558.5 and 579.9; +journal 541.4; +fewnerd 551.3; +claims 675.9 (fail) | A tool arm that adds time pushes the total over 600 ms; nothing names which stage | Existing: live_trace.py:135 marks a stage slow over 2000 ms. New: per-stage budget that the tool arm must fit | Move the stage to the slow clock (live_trace.py:6, LT_SLOW_CLOCK) | P1 | A tool arm p90 share, written into the crosswalk per field |
| E21 | Tool arm disagrees with head and the head is retrained on the tool's answer | Unhandled: no code path loads tool answers into head training labels except as stated facts (decider.py:19, TRAINING_LABEL) | A head can learn the tool's errors | New: training labels from tools carry strength proved and a version; a head's labels never copy a tool's label without the tool version | n/a | P2 | Version the tool label with the tool version (playbook rule 5) |

## 2. Env-flag table

Count (mine): live_trace.py reads 17 env names (PYTHONHASHSEED, THREADS, OMP/MKL/OPENBLAS_NUM_THREADS, CUDA_VISIBLE_DEVICES, WORLD_GPU, ALLOW_NO_LANDING, ALLOW_NO_RERANK, JOURNAL_DIR, START, DURATION, POLL, PAGE_DIR, TIME_SINCE, TIME_IDS, TIME_SKIP). live_trace_v4.py adds 7 more (LT_SLOW_CLOCK, five LT_V4_ flags, LT_V4_G4_DIR). That is 24 distinct names. The file header at live_trace.py:6 says "15 env flags"; it does not match the code (mine).

| Flag | file:line | Default | Effect |
|---|---|---|---|
| PYTHONHASHSEED | live_trace.py:10-11 | forced 0 (re-exec) | Same hashing every run |
| THREADS | live_trace.py:12 | 4 | Thread count; also sets OMP/MKL/OPENBLAS (:13) |
| CUDA_VISIBLE_DEVICES | live_trace.py:14 | forced empty | No GPU |
| WORLD_GPU | live_trace.py:14 | 0 (setdefault) | Engine on CPU |
| ALLOW_NO_LANDING | live_trace.py:90 | unset, so raise | 1: run with no topic landing, degraded |
| ALLOW_NO_RERANK | live_trace.py:98, :101 | unset, so raise | 1: run without the re-ranker, degraded and recorded |
| JOURNAL_DIR | live_trace.py:306, :372; live_trace_v4.py:34 | runs/journal | Durable journal folder |
| START, DURATION, POLL, PAGE_DIR | live_trace.py:307-308 | now, 3600, 15, structure-live | Window and output |
| TIME_SINCE | live_trace.py:367 | unset | Fixed timing window |
| TIME_IDS | live_trace.py:368 | unset | Time exact ids |
| TIME_SKIP | live_trace.py:380 | 2 | Warm-up skip in timing mode |
| LT_SLOW_CLOCK | live_trace_v4.py:25 | 1 (on) | 0: slow-clock stages become "not attached" (mine, from the :6 header) |
| LT_V4_JOURNAL | live_trace_v4.py:13, read_flags :30-33 | on | Story-key journal stage |
| LT_V4_FEWNERD | live_trace_v4.py:13 | on | Few-NERD typing |
| LT_V4_CLAIMS | live_trace_v4.py:13 | off | claims_v1 (failed p90 gate, ledger L2898) |
| LT_V4_IDENTITY | live_trace_v4.py:13 | off | G4 identity (slow clock) |
| LT_V4_CONTRADICTIONS | live_trace_v4.py:13 | off | Contradiction edges (slow clock) |
| LT_V4_G4_DIR | live_trace_v4.py:41 | unset, so in memory | Graph folder |

read_flags (live_trace_v4.py:30-33): any value other than "1" counts as off, and an unset flag takes its default. So LT_V4_CLAIMS=yes is off, silently (mine).

ALLOW_NO_LANDING and ALLOW_NO_RERANK raise by default (live_trace.py:90, :101). Set to 1, the run continues degraded and says why in run.json (live_trace.py:86-89, and the run_block at live_trace_v4.py:45-47).

## 3. Lean files and theorems

The Lean folder has 22 files. Theorem counts are from grep -c "theorem" (mine; the count includes any comment hits): Props 19, JobLifecycle 17, PresenceWhy 17, Certainty 7, ClaimSource 8, GistSelect 7, MavenFactFit 7, PresenceReady 7, TopicMap 6, FitChecks 6, BitMobFlow 6, Verdict 6, SpanDates 5, PulseDone 4, Admit 4, TrainReady 3, FieldGate 3, PairStats 2, Decide 9, Routing 1, TraitsGate 0, TraitsGateV1 0. Total 144 hits.

Router-relevant theorems (read, mine):
- Decide.lean: not_admitted_abstains (:25), too_few_abstains (:26), answer_needs_admission (:27), full_answer_needs_meets (:31), head_answer_needs_confidence (:34), decide_le_six (:52), head_never_trains (:55), provisional_never_trains (:57), train_label_needs_full_answer (:59). Vectors list at :64, main at :71.
- Admit.lean: claude_agreement_never_admissible (:33), no_judge_never_admissible (:35), meets_means_bar (:37), unconfirmed_contract_never_meets (:43). Examples :51-58.
- BitMobFlow.lean: tools_settle_no_teacher (:34), teacher_only_if_open (:38), model_only_if_open (:48), only_tools_proved (:55), no_model_no_model_call (:59), unvalidated_not_proved (:64). retrainDue examples :70-74.
- Routing.lean: route_total (:23), examples :16-21 (vote-count weights).
- Not read (count only): the other 18 files.

No theorem covers: a tool-vs-head disagreement, the engine's unanswered-key contract, drift, or the tool arm. Those are gaps for the plan.

## 4. MM3 runs (all local, [C?], free; budget after runs $4.99 of $5.00, 9718 of 10000 runs left)

| Run | Request | Gate | Key answers (p) | Reading vs mine |
|---|---|---|---|---|
| MM3-0772 | class, pilot. Goal: "The router records a tool-vs-head disagreement and returns exactly one outcome per field". Files: decider.py, route.py. quick | fail | goal 0.13; correctness Q1 0.61, Q2 0.09, Q3 0.11; design pass (0.92 to 0.97); design-risk Q7 0.24, Q8 0.06, Q9 0.13; severity medium; route fix 0.47; scope partial 0.51; SPLIT, escalate | Agrees with E1, E2, E7 and E3 |
| MM3-0775 | class. Goal: "Live trace stops with an error when the topic re-ranker has no calibration". Files: live_trace.py:83-103, live_trace_v4.py:12-35. quick | fail | goal 0.87; correctness 0.95 / 0.97 / 0.98 (pass); design Q4 0.92, Q5 0.19, Q6 0.85; design-risk Q7 0.88, Q8 0.03, Q9 0.03; SPLIT, escalate | Goal agrees with E16. Q5 (flags written to trace output) is a wording point: the flags are written to run.json (live_trace_v4.py:45-47), not per article. Q8 and Q9 agree with E12 and E20 |
| MM3-0776 | class. Goal: "Change evidence bundles from build_bundles are not used to answer any field". Files: analyze2.py:63-82. quick | unsure | goal 0.92; correctness pass (0.93 to 0.97); design pass; design-risk Q8 0.81 (no head reads bundles); route ship 0.66 (unsure band); scope partial 0.41; STRONG, no escalate | Agrees with the comment at analyze2.py:62-82. My caller grep (live_trace.py:160, check-parts.py:129) shows no head reading bundles. The range check alone does not prove that |

Notes: the pilot dry run flagged questions that join two properties with "and" or "or" (advisory). I left them as they were for the pilot, so the scores carry that noise. Stale notes in the MM3 output (MM3-0671, -0686, -0691 and others) mean some decision answers were on older code. I did not rerun any run.

## 5. Not verified / not run

- Did not call the hosted MM3 tool. Did not run any model, GPU job, service, browser, or the live trace. Did not run route.py, decider.py checks, tools/check_models.py, or any test (route.py writes runs/pulse/field_table.json, so I did not run it).
- Did not confirm what world_service2.py sends for an unanswered key beyond grep and the :202 precedent (E5).
- Did not confirm whether rust_decider/vectors.txt is regenerated from lean/Decide.lean:71 (E15).
- Did not read the other 18 Lean files or chapter 00. The 0.5 soft weight could not be found (E19).
- Did not check the head embedding dimension at load (E18).
- Did not confirm the claim that the flag header says 15 flags beyond the count I made (section 2).
- The t223 score (E9) is taken from its JSON and ledger L2479 only; I did not rerun it.
- MM3 answers are local Clef, not hosted Jev. The local reviewer is not a hosted model, and its answers are advisory.
