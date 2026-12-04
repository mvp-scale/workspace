# Map 2: the teacher / BitMob model-refiner side (read-only)

Shortcodes: this session [H?] (Haiku 5.5; effort level unknown: no effortLevel key found in /root/.claude/settings.json). No subagents launched.

## MM3 status (read first)
- No MM3 verdict or class request was sent. Reason: /workspace/.mm3/config.yaml has no reviewer or baseURL, so a default MM3 call routes to hosted Jev (api.typesafe.ai). The log shows 766 typesafe-adapter rows and 323 jev rows (/workspace/.mm3/log.jsonl). The local-only config is /workspace/.mm3/config.clef-flash.yaml (Clef on :8018), but using it needs a config swap, which this read-only task does not allow.
- Free verbs used (no model call): `mm3 agent`, `agent probe`, `agent delegate`, `budget` ($4.99 of $5.00 left), `template class`, and `view` on /workspace/.mm3/requests/t42_pulse_done.yaml. The view returned only recorded history: MM3-0619 (PulseDone.lean, not refiner-specific).
- Earlier refiner MM3 runs cited in the ledger, not re-run here: MM3-0601 (consensus_rescore.py leaves split items out, playbook 14 rule 1), MM3-0619.
- So every finding below is my own reading of files and ledger lines, not an MM3 verdict.

## Terms
- Teacher: a labelling model (Sonnet, Haiku, Clef, Jev) that writes labels for articles.
- Student: a small CPU model trained on teacher labels (BitMob Expert 1, v6b-student = a 22.6M-parameter encoder fine-tuned on 16,000 Sonnet labels, plus linear heads).
- Gate / Ready rule: the pass test a head must meet (ledger L2350 rule; playbook 06).
- Agreement vs accuracy: agreement is match with a teacher; accuracy is match with outside truth. Owner rule L192 (2026-10-31): no human labelling ever; truth only from trusted public datasets.
- Tolerance (d): the recorded per-output error budget against Clef's own reading (L2448).

## (1) Inventory of the refiner components
Line counts are `wc -l`. "not built" = no code found by grep.

| Component | Files (lines) | Deps | Cost recorded | Measured number |
|---|---|---|---|---|
| Teacher labelling, Claude batch | knowledge_pipeline/kit/teacher/claude_batch.py (522), task_spec.py (254), candidates.py (216), open_model.py (217), qualify.py (186) | Anthropic Batch API, prompt cache, spend.jsonl | Sonnet batch $1.27 per 910 items with caching vs about $7.32 without (L61); Haiku gate $0.0059 for 270 items (L63); T14 spend $1.43 to $14.45 over waves 1-8, $15 per-family cap (L17, L51, L42) | Sonnet vs Clef agreement on topic 0.821, story type 0.901 (L17) |
| Teacher labelling, local/hosted scripts | newsreader/bitmob/clef_label.py (65), jev_label.py (134), clef_two_step_label.py (85), kaggle_label_kernel.py (44); knowledge_pipeline/projects/world-state/tag_label.py (60), tag_pilot.py (112) | local Clef :8018; hosted Jev; Kaggle 2xT4 | Kaggle GPU quota 30 h/week shared with BitMob (L35) | not recorded as CPU hours in the lines I searched |
| Label store (pools every labels.jsonl) | projects/world-state/build_label_store.py (27) | runs/label_store/ | none | 180,889 rows, 50,354 items (playbook 03) |
| Consensus / majority vote | kit/eval/consensus.py (113), kit/eval/agreement.py (122), projects/world-state/consensus_rescore.py (59), newsreader/bitmob/consensus_test.py (71) | none beyond stdlib | none | topic voters split on 1 in 8 items (card L2350) |
| Dawid-Skene aggregation | only projects/world-state/sourced_checks_test.py (test C, line 28), run by field_check_run.py | none | none | not used in production (playbook 14 rule 6 says use only with a dependency model) |
| Guideline (frozen instruction text) | playbook/02-guidelines-and-gold.md; projects/world-state/specs/make_spec.py, make_spec_v3.py; gen_probe_library.py (10) | none | none | guideline versions v2 vs v3b, presence alpha 0.71 between them (playbook 03) |
| Gold / reference set | data/anchors/ (git-ignored): MN-DS (topic, IPTC), MAVEN-FACT (presence, one-sided), CheckThat (fact vs opinion); gold_q.py (41) | public datasets only after L192 | none | topic v6b 92.2% with two guesses, but 79.9% against human labels (card L2350) |
| Student training | kit/student/train.py (435), core.py (257), export.py (386), runtime.py (155), bench.py (212), ship_check.py (136); projects/world-state/finetune_cpu.py (53), build_v6_student.py (34), bench_train.py (33, GPU), train_traits.py (39), t128_finetune.py (66), d1_distill.py (55), build_expert3.py (47), build_expert31.py (53), build_expert_trunk.py (38) | torch (GPU for linear heads, playbook 04 rule 10), ONNX, numpy | 8-13 min per student on a Kaggle T4 (playbook 04) | v6b story type 91.5% (always-fact 84.5%) (card L2350) |
| Gates (pass tests) | kit/eval/gate.py (115), kit/student/ship_check.py (136), projects/world-state/leakage_check.py (43), lean/PresenceReady.lean (54), lean/Routing.lean (23), projects/world-state/decider.py (24, the Python mirror of lean/Decide.lean) | Lean proofs | none | presence Ready rule: 149 false alarms at 177 of 221 found (playbook 06 rule 15, L662) |
| Router / decider (who answers per head) | projects/world-state/route.py (76), t211_router_replay.py (51), t212_router_sweep.py (63), run_router.py (12), t232_router_coverage.py; decider.py (24) | Clef, Jev, student heads | none | best router 30.6% of outputs inside the band at 38.2% of 328 questions answered (L2442) |
| Quantification / ACC correction | not built (grep for quantif, adjusted classify, ACC: no refiner code) | none | none | none |
| Confident learning (cleanlab-style label cleaning) | not built (no code found) | none | none | none. A confidence threshold does exist as a tier: story type 0.950 at coverage 0.921 (playbook 14 rule 7, runs/pulse/selective_check.json; code file not located) |
| Loop scheduler | projects/world-state/learn_queue.py (360), learn_loop.py (75); kit/live/run_round.py (54), loop_gate.py (9), backlog.py (44), next_delay.py (18), tick.py (26), health.py (93), sweep.py (65), heartbeat.py (140), job.py (15); kit/live/loop_permissions.json | Opus picker, ledger, cp.mjs | hosted spend 67.7 of 70 USD at last count (loop_permissions.json) | status "6 measures moved, 2 flat" (runs-live/improvement-loop.json) |

Current engine card: ledger line L2350 (T39, BitMob Expert 1 v6b-student, updated 2026-11-12). Per field, the card records: story type 91.5% (Fact/forecast/opinion/unclear); topic 92.2% with two guesses but 79.9% vs human labels; condition presence finds 29.3% of real cases (80% needed) and is Reject, voters agree 68%; which-condition 95.8% but only 48 cases; direction 84.2% overall, finds 77% of falls; size 97.5% pass the four checks, 13 in 100 belonged to something else; traits 3 of 51 GO.

## (2) Where the loop stalled: evidence, in order of weight
1. The condition head never reached its bar. Presence finds 29.3% of real cases against 80% needed (L2350). The 38-condition union stays parked; per-kind heads were rejected (alpha 0.5, voters agree 68%, card L2350, L892/L894/L905).
2. The pass bar itself is undecided. Tolerance (d) is about 52 times the noise band at the median (L2448). The owner must choose among options (a), (b), (c) (L2442). T148 is blocked on this (L3058), T42 waits on it (L2310, L3058). Without the bar there is no "done".
3. Teacher ceiling. Clef replayed against its own second wording puts 0.0% and 11.1% of outputs inside the band (L2442). Replacing the teacher fully fails: student TPR 0.20 at FPR 0.0025 (L2256). Agreement among teachers is not accuracy (playbook 14 rule 3).
4. Outside truth was cut. Owner rule L192 (2026-10-31) dropped human labels. What remains is one-sided (MAVEN-FACT refutes a yes, never confirms it, playbook 14 rule 4), partial (topic MN-DS) or missing (story type, playbook 14 rule 4). Gains can only be measured as agreement.
5. Jev-trained students are worse. T109 direction 0.632 against 0.740 for the engine-label heads: MISS (L1858). The owner's "one yes" is recorded at L1847: "T109-S waits for the owner".
6. Predictions miss. In refiner-task score notes, my count: 112 HIT and 69 PASS against 53 MISS, 33 FAIL, 11 NO GAIN, 5 FALSIFIED. The ledger says "80 percent of last night's predictions missed" (L2256). Noise floor: presence alpha moves plus or minus 0.03 between identical reruns (playbook 06 rule 16), so many gains read as no gain.
7. The owner queue. 8 blocked tasks (runs-live/improvement-loop.json). Owner note: "needs you grew out of control" (L2327). T27 and T36 are held by S? (L1586, L1427).
8. Caps and quotas. Cost caps trimmed Sonnet batches to 895 and 861 of 1000 items (L42, L54). Kaggle 30 GPU-hours a week (L35). Hosted $70 cap with $67.7 spent (loop_permissions.json).
9. Label pooling cut recall: adding older guideline versions moved presence recall at 80% precision from about 0.5 to about 0.4 (playbook 03).

## (3) Top 10 most complex or fragile pieces
1. kit/teacher/claude_batch.py (522 lines): batch labeller with a worst-case dollar cap that trims chunks (line 18-19). Its cost model is an estimate (line 44, EXPECTED_OUT_FRAC) and it has already trimmed batches twice (L42, L54).
2. projects/world-state/learn_queue.py (360 lines): the loop's queue, sending weak articles to a hosted teacher. Largest loop file; I did not trace all its branches.
3. kit/student/train.py (435) and export.py (386): shared-encoder BIO training and ONNX export with parity check and a pick-by-rule step (playbook 04).
4. kit/student/runtime.py and core.py (155 + 257): windowing, BIO decode and word-boundary snap. Any drift here changes served output, not just scores.
5. The Ready rule: stated in words at L2350 and as proof in lean/PresenceReady.lean (54 lines). A hand figure was once wrong by a factor of 2.4 (playbook 06 rule 15, L662).
6. Bar drift. Topic bar re-decided after an owner objection (L1658); tolerance (d) against the noise band (L2448); traits product need defaulted (L820). Definitions moved in place.
7. Label pooling: projects/world-state/build_label_store.py (27) pools all label files across guideline versions. Pooling lowered recall (playbook 03); the TA_PRES_MAX rule is the only guard.
8. Router chain: route.py (76), t211_router_replay.py (51), t212_router_sweep.py (63), lean/Routing.lean (23). Coverage and tolerance hinge on one sweep (L2442).
9. Agreement and gate stack: kit/eval/agreement.py (122), consensus.py (113), gate.py (115). Two-family consensus with no dependency model; the Dawid-Skene test is only a test.
10. Loop control: kit/live/run_round.py (54), loop_gate.py (9), backlog.py (44), next_delay.py (18), health.py (93), heartbeat.py (140), loop_permissions.json. Many small gates and status files, each reading the others.

## Unknowns (not recorded or not checked)
- CPU hours per refiner step: not recorded in the lines I searched.
- Hosted USD per student run: not recorded.
- learn_queue.py and learn_loop.py: sized, not traced.
