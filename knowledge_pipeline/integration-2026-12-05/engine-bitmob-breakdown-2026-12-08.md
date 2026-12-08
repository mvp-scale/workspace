# The BitMob engine: what the old training pipeline had, and what the new pipeline does with it (2026-12-08)

Author: `[F]` (Fable 5.2; effort level unknown, `~/.claude/settings.json` has no `effortLevel`). Read-only except this file. No pipeline run, no hosted call, no commit.
Owner words this answers: ledger L3885 (the engine is the BitMob model engine) and L3887 (the migration plan never addressed all of contract v2).

Words used once. **BitMob tool**: a fixed-rule program that finds and checks things in the text; not trained (`playbook/15-bitmob-stack.md:11`). **BitMob model**: a small CPU classifier that answers one question (`15:12`). **BitMob stack**: tools, then models, then the router, in that order (`15:9`). **Teacher**: a large model that writes training labels. **Student**: the small model trained on them. **Outside truth**: a public dataset labelled by people, not agreement with another model. **Gate**: a contract check with a fixed bar, Q01 to Q49 (`curl -s localhost:18766/data`, key `gates`). **Chain**: the 24 run-time steps that read one news item (`curl -s localhost:18766/ops`, key `stages`). **Old RAW pipeline**: the training method in playbook chapters 01 to 16 plus the Knowledge lane in `00.1`. **(mine)** marks my own reading.

## A. Bottom line

1. The BitMob engine is the loop that makes the BitMob stack: it frames a question, builds a training set, gets teacher labels, trains a small CPU student, proves it against outside truth, ships it into the chain, and turns the chain's misses into the next round's data.
2. It is one system in two layers under one contract. Contract v2.0 already holds both: seven run-time stages (Read to Decision) and seven build stages (Frame, Define, Teach, Train, Prove, Ship, Learn) (`/data` `journey`: 14 stage ids), and its north star says "The v1.0 promise stands for the build side" (`/data` `northStar.factory`).
3. The owner drew the same line on 2026-12-07: the Operations page is "the operational side of this whole knowledge pipeline, not the training engine that we're building" (L3699).
4. Recommended framing: **Operations = the chain that reads news. Engine = the build loop that makes and improves the tools and models the chain uses.** The Engine page shows the build loop per BitMob part, and where each part sits in the seven stages.
5. The two layers meet at three joints: the chain's tool output is the front of the training set (`15` rules 1 to 4); the decider's abstentions are the label queue (`15:107-117`); a shipped model becomes a chain step (11 of the 24 steps are models, 12 are tools, 1 is a pack: `/ops`).
6. Honest state: the build loop is mostly manual and unproven. No script runs the whole loop (`engine-crosswalk-and-training-2026-12-08.md` section 2). 13 of 29 build gates pass, 12 were never read; 8 of 20 run-time gates pass; of the gates that name an outside truth set, 2 were measured and both miss (Q35, Q39).

| Layer | What it is | Where it shows | Proven today |
|---|---|---|---|
| Chain (run time) | 24 steps: 12 tools, 11 models, 1 pack | Operations page, `/ops` | 8 of 20 run-time gates pass |
| Engine (build loop) | Frame, Define, Teach, Train, Prove, Ship, Learn per tool and model | Engine page (to redesign) | 13 of 29 build gates pass, 12 never read |

What would prove this framing wrong: (a) the owner answers no to F1; (b) joint one fails when measured: tool evidence used as training features or label checks gives no gain. The only test so far ended outside tolerance (L3271) and the label-checker round was dropped unrun (T199, L3292); (c) most answers end up settled by tools alone, so "model engine" names the small part (mine).

## B. Key aspects of the old RAW pipeline

"Defined in" names the file. "Evidence" is a file, ledger line (L) or gate reading from `/data`. Scores marked "agreement" are agreement with Sonnet, not accuracy.

1. **Information up front (intake and item pool).** Takes items in with source, date and hash, dedupes them and samples the pool to label. Defined: `00` section 2 (G0), `15:44-47`, `16` section 11a source inventory. Evidence: Q07 fail (43,560 of 46,714 pool items complete, L269), Q09 fail (1,246 of 24,775 near-twins), Q10 pass, Q11 pass (9.4 times random, L136). Status: pool last built 2026-11-04, by hand (crosswalk section 2, step 1).
2. **Task framing.** One question per head, output shape, per-item budget. Defined: `01`. Evidence: Q01 pass (11 of 11 cards, L121), Q02 pass. Status: done once, 2026-10-31; no reading since.
3. **Guidelines and gold.** A written definition, measured agreement, a frozen test set. Defined: `02`. Evidence: Q06 pass (6 of 6 file fingerprints), Q05 fail (8 of 1,500 sealed items have a near-duplicate, L3570), Q03 and Q04 never read. Status: the human-gold half was replaced by "no human raters" (L192; contract `method.yaml` P5); the sealed set of 1,499 items is scored against Sonnet (`16` section 7).
4. **Field qualifier.** A 50 to 100 item pilot that says GO, REVISE or PARK before any labelling. Defined: `13`; rule checked in `lean/FieldGate.lean`. Evidence: traits 3 of 51 GO (card L2350, as quoted in `integration-2026-12-03/map-2-teacher-bitmob-refiner.md`). Status: lives on as the decider's "not admitted" outcome (`15:109`).
5. **Tools first (the evidence record).** 15 tools produce one record per article with exact spans; a fact that passes four checks is `proved` and is never sent to a teacher. Defined: `15:19-22, 40-58`. Evidence: tool-then-teacher labelling passed 6 of 6 layer gates at 0.75 USD per 1,000 (`03` rule 1). Status: 12 tool steps in the chain; 9 ran on window 105, 3 deferred (`/ops`).
6. **Teacher labels (the intelligence).** Two model families label what tools and models leave open; output is checked JSON; spend is capped. Defined: `03`. Evidence: 70,395 Haiku, 55,500 Sonnet, 47,513 Gemma, 1,596 Qwen, 5,885 other labels (`training/training.json` `teacher_label_counts`); Q14 pass (99.06% pass the schema), Q15 pass, Q18 pass (3.79 USD against a 20 USD cap); Q12 (teacher against gold) and Q13 (judge independence) never read. Status: runs per head, by hand.
7. **Routing, consensus and anchors.** Agreeing labels are kept; split labels get a soft weight, never dropped; every field needs an outside anchor. Defined: `14`. Evidence: `consensus_rescore.py` leaves split items out (MM3-0601, cited `14` rule 1); soft targets "not a clear gain" (`14`, last section); Q16 never read. Status: designed, not applied.
8. **The training set.** One label store, newest guideline version first, split by publisher and time, leakage checked. Defined: `03` (label store section), `00` section 13. Evidence: 180,889 rows over 50,354 items (`03`); Q19 pass (0 test ids in training), Q17 pass (37 of 38 conditions have 30 or more positives), Q20 never read. Status: no data-to-model lineage is shown anywhere (crosswalk section 3).
9. **Cross-family test.** One frozen test run unchanged on any model family. Defined: `12`. Evidence: its own status block: fairness rules F3, F4, F6 not met; no OpenAI or Google adapters. Status: stopped 2026-11-04.
10. **Model selection.** Pick the trunk, span and claim models on measured CPU fit. Defined: `11`. Evidence: the engine card "chosen from the full field of 215 scored models" (`/data` `engine.card`). Status: reference; no gate.
11. **Student (the BitMob model).** One small encoder, one head per question. Defined: `04`. Evidence: v6b-student, 22.6M parameters, distilled from 16,000 Sonnet labels (`/data` `engine.card`); sealed story type agreement 0.915 (L773); topic against human labels top-1 0.676, top-2 0.799 (crosswalk line 42, citing L2399). Status: the same file serves three chain steps (`/ops`: windows, area_function, condition). Q21 and Q24 never read.
12. **Quantize and export.** One int8 ONNX file that matches the full-precision model. Defined: `05`. Evidence: Q22 and Q23 never read; an int8 top-2 drop of 0.019 against a 0.01 bar is on record (drop register section 3, citing L297). Status: the live steps name `.pkl` files (`/ops` `version`), so the int8 path is not what runs (mine).
13. **Evaluate and gate (validation).** Score once on a frozen set, judge the lower 95% bound, compare with the registered baseline, then outside truth. Defined: `06`. Evidence: Q25 pass with 119 readings, all agreement; Q26 pass; Q27 never read. Outside truth on disk: MN-DS, Few-NERD, CheckThat, CaRB, SENTiVENT, MAVEN-FACT, Wikipedia Current Events (`ls /workspace/data/anchors`). Status: runs; see C for the outside scores.
14. **Speed and cost.** Four numbers per model on the target CPU. Defined: `07`. Evidence: Q28 pass: 4.4 ms typical, 95% under 22.6 ms, 643 MB peak, one thread (L380, older v5-leaf). Status: measured for the old reader only.
15. **Compute and runs.** Where jobs run, the one-hour cap, heartbeats. Defined: `08`, `16` section 8. Evidence: `runs-live/*.json`, health verdict ACTIVE (`/ops` `health`). Status: running.
16. **Ship and monitor.** One entry point, pinned environment, shadow before replace, weekly drift sample. Defined: `09`. Evidence: Q29 never read; no drift reading found. Status: not done.
17. **Router and decider.** Per head: tool, else admitted model, else abstain with a reason; abstentions feed the label queue. Defined: `15:100-117`, `lean/Decide.lean`. Evidence: 160 Lean vectors replay PASS (`runs/checks/pipeline_check.json`, 2026-12-07). Status: live; one decider step, 0.1 ms p50.
18. **Retrain trigger and label loop.** Stored labels retrain the models every 10,000 articles (`15:24`, `15:133`). Evidence: one proven lap, Jev read to decider to label rows to retrain to MN-DS score (`16` section 17, T143, T144; L2205). Status: nothing schedules it; only `lap_retrain.py` exists (crosswalk section 2, step 8).
19. **The working loop and ratchet.** One round = one change, a prediction first, a smoke test, a capped run, a score, a record. A bar never loosens. Defined: `16`; ratchet in `/data` `ratchet` (0 relaxations). Evidence: round runner, health check, backlog built (`16` section 15). Status: the round-card queue is empty (`kit/live/round_cards/queue`: 0 files); GO.md lists playbook 16 under "Do not pull in".
20. **The stall ladder.** Seven rungs to walk when a head stalls: data run right, label noise, teacher ceiling, input view, next data, outside reference, report. Defined: `16` section 11a. Evidence: none found as one ledger note per rung. Status: rule only.
21. **Rollout trust grid.** Per model: data, in/out, trained, curve, beats old, beats live, no leakage, outside truth, loop, repeats, v1. Defined: `16` section 10. Evidence: `training/training.json` `audit` (14 columns), built 2026-12-08. Status: built, folded out of sight on the Training tab (drop register section 2).
22. **Knowledge lane (00.1).** Developments, stable ids, lexicons as data, a second source, the ladder view. Defined: `00.1`; the ladder is in `services.md:31`, not in `00.1` (0 mentions). Evidence: rounds A, D, E, V, C PASS (L3014, L3016, L3013, L3022, L3021); round B FAIL on ECB+ (L3020); rounds F, S not started, G blocked (`00.1:86-88`). Status: Phase 1 done; Phase 2 open.
23. **Pre-flight checks and the bench.** About 25 `simulation/check-*.py` scripts and `check-alignment.py`, which writes `demo/mockups/knowledge-raw/status.json` with a ratchet. Evidence: `status.json` (2026-12-06): 29 rows, 8 quality met, 19 PROVISIONAL, 2 unmeasured; 1 regression (0.9306 to 0.9296). Status: file is two days old; bench :18770 not touched here.
24. **Lean proofs of the rules.** Order of tools, model, teacher; decider outcomes; routing. Defined: `15:119-129`. Evidence: aspect 17. Status: holds; proves the rules are consistent, not that a model is accurate (`15:129`).
25. **World-state layer.** Resources per place and day from the chain's ticks. Defined: `00` section 18. Evidence: Q40 fail: 0.2049 against chance 0.2056, bar 0.80 (L3618). Status: at chance.
26. **Lessons.** Defined: `10`, `LESSONS_LEARNED.md`. Status: kept current to 2026-11-23.
27. **Traits (51 questions).** Evidence: 3 of 51 GO (aspect 4). Status: no home in the new pipeline (drop register section 4).
28. **Fingerprint store.** Per-item parts next to every layer's labels, mined for rules. Defined: `03`. Evidence: top-50 parts repeat 52% at 12,000 items (`03`). Status: no reference found in the 12-05 files I opened; code not searched.

## C. Consolidation

Marks: SAME, BETTER IN NEW, MERGE (best of both), GAP IN NEW, ONLY OLD. "New" is the seven-stage pipeline under contract v2.0.

| # | Aspect | Mark | Why, with evidence |
|---|---|---|---|
| 1 | Information up front | MERGE | New adds a source record per item (Q30, Q31, Q44 pass thin; Q43 fail, adapter named 0 of 43). Old adds pool hygiene (Q07 to Q11). Neither feeds the other today. |
| 2 | Task framing | SAME | Capability `task-framing`, Q01 and Q02 pass. |
| 3 | Guidelines and gold | MERGE | Human gold is replaced by public truth sets, but Q32 says 0 of 30 fields have a truth map (L3595). |
| 4 | Field qualifier | SAME | Decider marks change, size and traits "not admitted" on 78 of 78 items (crosswalk section 1). |
| 5 | Tools first | BETTER IN NEW | Now contract rule P1 (`.ledger/contract/v2.0/method.yaml`); facts resolve to source characters 3,109 of 3,109 (Q34, L3596). Overall Q34 still misses (92.19%). |
| 6 | Teacher labels | SAME | Capabilities `teacher-qualification`, `batch-labelling` carried over; Q12, Q13 never read. No new labelling found since the T143 and T144 lap. |
| 7 | Consensus and anchors | GAP IN NEW | Q16 never read; the split-item rule is not applied in code (`14` rule 1). |
| 8 | Training set | GAP IN NEW | No lineage from rows to model; tool evidence does not yet build or check labels (I10b dropped, L3292). |
| 9 | Cross-family test | ONLY OLD | No v2 gate; nearest is Q13, never read. |
| 10 | Model selection | ONLY OLD | No v2 gate or capability named for it (mine, from the `/data` journey list). |
| 11 | Student | SAME | Same v6b file is live. Outside truth exists for topic only (0.676 top-1). |
| 12 | Quantize and export | GAP IN NEW | Q22, Q23 never read; live steps load `.pkl` files. |
| 13 | Validation | MERGE | New rule is stronger: every gate carries a `truth_source`. Scores: Few-NERD unseen names 0.5957 against 0.6126, miss (Q35); ECB+ 0.6357 against headline-only 0.7776, miss (Q39); CheckThat AUC 0.791 against 0.85, miss (L2795); direction on SENTiVENT 0.859 against 0.80, met on finance text only (L2895). |
| 14 | Speed and cost | MERGE | Old: per model. New: per item through the chain (Q33). Chain memory never measured (page plan C3). |
| 15 | Compute and runs | SAME | Heartbeat, health and the one-hour cap run unchanged. |
| 16 | Ship and monitor | GAP IN NEW | Q29 never read; a drift gate is only a v2.1 proposal (crosswalk line 29). |
| 17 | Router and decider | BETTER IN NEW | Outcomes carry a reason code, but Q41 reads 33.3% with reason text and 0 of 98 answers point to their source (L3659). |
| 18 | Retrain and label loop | GAP IN NEW | Proven once on the old reader; no schedule; topic_landing is the only live step with even a partial loop (crosswalk line 42). |
| 19 | Working loop, ratchet | MERGE | Ratchet and prediction rule are contract P4. The round runner is parked by GO.md. |
| 20 | Stall ladder | ONLY OLD | Not in contract v2 files I opened. |
| 21 | Trust grid | MERGE | Exists per model; hidden. It is the nearest thing to an Engine row today (mine). |
| 22 | Knowledge lane | BETTER IN NEW | Now the Connect and Knowledge stages with gates Q36 to Q39 and Q47. Developments still miss outside truth. |
| 23 | Pre-flight checks | MERGE | Three checks became gate scripts (Q36, Q39, Q40 readings name them). The rest sit outside the contract. |
| 24 | Lean proofs | SAME | 160 vectors PASS. |
| 25 | World state | SAME | Same check, same result: at chance. |
| 26 | Lessons | SAME | Same file. |
| 27 | Traits | ONLY OLD | Needs an owner call. |
| 28 | Fingerprint store | ONLY OLD | Nothing replaces it in the files I opened. |

No model above is claimed to work. The only outside-truth bar met is direction on finance sentences, and that step is not live ("direction waits for the slow clock", crosswalk section 1).

## D. Mature future state

One picture, the BitMob stack in the middle. Each arrow is a joint that exists as a rule today; "(not wired)" marks the ones with no running code.

```
 news in ─> READ (source record) ─> TOOLS (12 steps: dates, facts, spans, places, change words)
                                        │ evidence record, exact spans
                                        ├─> a validated fact answers the field (proved)
                                        ▼
                                    MODELS (11 steps) ─> DECIDER ─> answer / provisional / abstain + reason
                                        ▲                              │ abstain = label queue (not wired)
   SHIP (adopt only if it beats         │                              ▼
   the live model; shadow first) <── PROVE <── TRAIN <── TRAINING SET <── TEACHER labels only what is left
        │                        (sealed set, then    (student,    (label store + tool evidence as
        ▼                         outside truth)       int8)        features and label checks: not wired)
   MONITOR (drift sample, gate readings per window) ─> misses become the next round's rows (not wired)
```

What the new pipeline adds to the old loop, in the owner's terms "more information, broken down more concretely": every item now arrives with dated, placed, span-backed facts before any model runs. The old loop trained on a headline and teaser, 64 word pieces (`training/training.json` `models[].inp`).

"Fast" in measured terms, files only:

| What | Measured | Against | Source |
|---|---|---|---|
| One item through the whole chain | p50 263 ms, p90 882 ms (78 items) | budget p50 300, p90 600: p90 misses | `/ops` `window`, runs-e2e-105 |
| Same, earlier window | p50 458 ms, p90 740 ms (43 items) | both miss | Q33, L3595 |
| The shared reader step alone | p50 20.2 ms | none set | `/ops` `stages` windows |
| Slowest live step | topic_landing p50 104 ms | none set | `/ops` `stages` |
| Old single reader | 4.4 ms typical, 95% under 22.6 ms | bar 50 ms: pass | Q28, L380 |
| Train one student | 8 to 13 minutes on a Kaggle T4 | none | `04` rule 1 |
| Train linear heads | 1.1 s on GPU against 703 s | none | `04` rule 10 |
| Teacher read | Jev about 13 stories a second; local Clef about 12 a minute | none | `16` section 17 |
| One full round, question to adopted model | never measured | none | crosswalk section 2 |

My arithmetic, not a measurement: the `00.1` scale target of 10,000 items a day is one item per 8.6 s, far above a 263 ms chain. The README's 3,000 to 4,000 items a minute is listed there as not proven. The real unknown for "fast" is the round time of the build loop, which has no number.

## E. What the Engine page should show (direction, not a design)

Base: the Opus plan (`engine-page-plan-2026-12-08.md`): a momentum strip, seven stage rows, steps on click, "runs" and "proven" as separate signals. Keep all of that. Changes because of this breakdown:

1. **Say which layer the page is.** The Opus plan is a page about the chain. Under the framing in A that is closer to Operations. Engine should be the build loop; each row links to its chain step.
2. **Rows = BitMob parts, grouped stage, then tool or model.** One row per tool (12) and per model (11), under its stage. Old names in brackets so the palatable parts survive: Macro/Pulse = the Understand models; Area = Extract typing and Connect identity; Understanding = the Knowledge stage; Consensus = the Teach step (crosswalk section 1).
3. **Per-row evidence = the build loop, left to right.** Seven cells, the contract's build stages: Frame (question, budget), Define (truth set named or "none on disk"), Teach (rows, which teachers, date), Train (model file, sha, date), Prove (sealed score as agreement; outside-truth score against its bar), Ship (live in the chain or why not attached), Learn (rows added from misses since last round). Tools show Define, Prove, Ship only. This is the trust grid of `16` section 10 with the contract's names.
4. **A loop strip above the rows.** Seven build stages with gate counts from `/data`: Frame 2 of 2 pass; Define 1 of 4; Teach 6 of 12; Train 1 of 6; Prove 3 of 4; Ship 0 of 1 (counted from the gate list in this session; 12 never read in total).
5. **Momentum signals, each a file fact, never output share.** Code hash and model sha changed or not (the Opus plan found 0 changes from window 104 to 105); label rows added since the last build (store last built 2026-11-04); gate verdicts flipped; new outside-truth readings; rounds scored and forecast hits; chain p50 and p90 against the last window.
6. **One honest line on the loop itself.** "No script runs the whole loop; last proven lap 2026-11-12 (T143, T144)."
7. **Three visible gaps, not folded:** traits; the retrain trigger; rows with no outside truth.

## F. Open questions for the owner (yes or no)

1. Is this correct: Engine = the build loop that makes the BitMob tools and models; Operations = the chain that reads news; one contract, two pages?
2. Is this correct: an Engine row is one BitMob tool or model, shown under its stage, with the old names (Macro/Pulse, Area, Understanding, Consensus) in brackets?
3. Is this correct: "momentum" means a change to the engine (code, model, label rows, gate verdict, outside score), and a change in news mix is not momentum?
4. Is this correct: tool evidence becoming training features and label checks is the next engine work, although the first test ended outside tolerance (L3271)?
5. Is this correct: the retrain rule "every 10,000 articles" (`15:24`) still stands and should be shown as not wired?
6. Is this correct: the round runner of playbook 16 comes back as the engine's loop, although GO.md lists it under "Do not pull in"?
7. Is this correct: traits (51 questions), the cross-family test, model selection, the stall ladder and the fingerprint store stay visible as "only in the old pipeline" until you decide each?
8. Is this correct: the int8 export path (chapter 05) is still wanted, although the live steps load `.pkl` files?

## G. Contract v2 coverage

Gate states from `/data` on 2026-12-08: pass, miss, or never read. "Plan" is `integration-2026-12-03/fable-migration-plan.md`, with its line numbers. The plan was written on 2026-12-03 against contract v1.0 (plan line 7), four days before v2.0 was released (`release.yaml`: 2026-12-07). It cites no gate id anywhere in its 150 lines.

| # | Aspect | v2 gates | State | Plan |
|---|---|---|---|---|
| 1 | Information up front | Q07 to Q11; Q30, Q31, Q43, Q44 | Q07, Q08, Q09, Q43 miss; Q10, Q11, Q30, Q31, Q44 pass | partly: adapter shape "later" (87, 93) |
| 2 | Task framing | Q01, Q02 | pass | not addressed |
| 3 | Guidelines and gold | Q03 to Q06; Q32 | Q03, Q04 never read; Q05, Q32 miss; Q06 pass | partly: truth set per field (33, 90) |
| 4 | Field qualifier | no gate covers it | | not addressed (one mention of "admitted", 30) |
| 5 | Tools first | Q34, Q45 | Q34 miss; Q45 pass | addressed (28, 53, 54) |
| 6 | Teacher labels | Q12 to Q15, Q18 | Q12, Q13 never read; Q14, Q15, Q18 pass | addressed (32, 56) |
| 7 | Consensus and anchors | Q16 | never read | partly: plain majority vote (32, 40) |
| 8 | Training set | Q17, Q19, Q20 | Q17, Q19 pass; Q20 never read | addressed as proposals (39 to 41, 55, 56) |
| 9 | Cross-family test | no gate covers it | | not addressed |
| 10 | Model selection | no gate covers it | | not addressed |
| 11 | Student | Q21, Q24 | never read | partly (31, 55) |
| 12 | Quantize and export | Q22, Q23 | never read | not addressed |
| 13 | Validation | Q25, Q26, Q27; Q35 | Q25, Q26 pass (agreement); Q27 never read; Q35 miss | partly (33, 41, 147) |
| 14 | Speed and cost | Q28, Q33 | Q28 pass (old reader); Q33 miss | partly: latency ledger M11 (62) |
| 15 | Compute and runs | no gate; method rule P6 | | partly: one-hour rule (47) |
| 16 | Ship and monitor | Q29 | never read | not addressed |
| 17 | Router and decider | Q41, Q42, Q49 | Q41, Q42 miss; Q49 pass | addressed (30, 113) |
| 18 | Retrain and label loop | no gate covers it | | not addressed |
| 19 | Working loop, ratchet | no gate; method rule P4, `/data` ratchet | | partly (47) |
| 20 | Stall ladder | no gate covers it | | not addressed |
| 21 | Trust grid | no gate covers it | | not addressed |
| 22 | Knowledge lane | Q36, Q37, Q38, Q39, Q46, Q47 | Q36, Q46, Q47 pass; Q37, Q38, Q39 miss | partly: sighting store M8, M9 (59, 60) |
| 23 | Pre-flight checks | scripts behind Q36, Q39, Q40 | | not addressed ("leave alone", 107) |
| 24 | Lean proofs | no gate covers it | | partly: "do not change the semantics" (113) |
| 25 | World state | Q40, Q48 | miss | addressed: earn-a-row rule M10 (61, 125) |
| 26 | Lessons | no gate covers it | | not addressed |
| 27 | Traits | no gate covers it | | not addressed (named once as having no outside truth, 147) |
| 28 | Fingerprint store | no gate covers it | | not addressed |

Count (mine): of 28 aspects the plan addressed 5, partly 10, not at all 13. The 13 are mostly the build side: framing, qualifier, cross-family test, model selection, export, ship and monitor, retrain trigger, ladder, trust grid, checks, lessons, traits, fingerprint store. That is the unpolished part the owner named.

**Gates no old training aspect feeds** (mine, checked against the crosswalk's list of new promises, line 26). The table above gives each of these its nearest aspect, but no chapter 01 to 16 defines such a check: Q43 to Q49, the seven "entering with" gates that pass provenance from stage to stage; Q41 outcome reasons; Q37 disclosure cases; Q38 graph invariants; Q31 chunking replay; Q42 the ten cases. Their wording comes from playbook 00 section 14 (release gates). So the training method has nothing to say about 12 of the 20 run-time gates.

**Migration plan items never finished** (task states from `/data` `tasks`; the M-to-I mapping is my reading of the task titles):

| Plan round | Ledger task | State |
|---|---|---|
| M0 record note | T183 (I0) | finished without passing |
| M1 field crosswalk | T185 (I1b) | completed |
| M2 tool arm on 880 stories | T192 (I4) | completed; result outside tolerance (L3271) |
| M3 per-key tool rates against Clef | T193 (I5) | finished without passing |
| M4 condition as two simple fields | T198 (I10a) | finished without passing |
| M5 tool label-checkers on teacher labels | T199 (I10b) | dropped by D65 (L3292), never run |
| M8 repeat census | T194 (I6) | finished without passing |
| M9 sighting store and warm replay | T195, T196 (I7, I8) | finished without passing |
| M10 world-state earn-a-row rule | T200 (I10c) | finished without passing |
| One config file for chain flags (plan line 106) | T197 (I9) | finished without passing |
| M6 story type with tool features | no task found | not started |
| M7 retire list | no task found | not started |
| M11 latency ledger | no task found | not started |
| M12 contract and playbook addenda | part became contract v2.0 rule P1; the `00` and `00.1` addenda: none found | partly |

Still open beside the plan: T181 outside judges for every head (blocked), T224 and T225 (owner asks), T153 to T155 (held).

## Not found, not opened

- No measured time for one full build round.
- No drift or monitoring reading; no memory figure for the chain.
- `fable-131-synthesis.md`: only section 0 read. `fable-integration-validation-plan.md`, `integration-plan-2026-12-06.md` and the 27 capability files: not opened; gate facts come from `/data` instead.
- L2399 was opened only in part; the MN-DS figures are quoted from the crosswalk, which cites it.
- The crosswalk's own blind check left 14 of 59 claims unsure (its section 4); rows here that lean on it carry that caveat.
