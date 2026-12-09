# Crew 2 recommendations (recommend only; read-only; paths under /workspace/knowledge_pipeline)
Basis: contract v2.0 .ledger/contract/v2.0 (quality.yaml gates Q01-Q49, method.yaml P1-P8 + A1-A6, toolchain.yaml rows X1..X55, K13); gap table integration-2026-12-05/engine-bitmob-breakdown-2026-12-08.md:153-189. Contract v2.0 is frozen (a release is owner-only), so "build" below means scripts/tasks, not contract edits, unless stated.

T251 Task framing (aspect 2): DROP as a gap (already covered).
 Reason: Q01 (card has question, output shape, budget, caps, stop rule) and Q02 (owner decision line with targets and floor) exist and read pass. A task-card template exists.
 Evidence: .ledger/contract/v2.0/quality.yaml Q01/Q02 (gates list); breakdown doc line 158 (aspect 2 gates Q01,Q02 pass); templates/task-card.md; toolchain.yaml:911 (X1, "never measured for current goal" - only residual: no per-goal measurement, not a build).

T252 Field qualifier (aspect 4): FOLD into the existing qualify tooling; no new build. Optional: a gate in v2.1 proposals (owner-only).
 Reason: breakdown says "no gate covers it", but code and playbook exist and ran: pilot 50-100, five checks, GO/REVISE/PARK. Only the contract gate is missing, and contract is frozen.
 Evidence: playbook/13-field-qualifier.md:7-17; toolchain.yaml:930-936 (X3, runs yes, L546, L742); projects/world-state/qualify.py, field_check_run.py, lean/FieldGate.lean (exist); breakdown line 161. Related: Q32 (per-field scores on public truth) is the nearest gate. Fold target: the draft v2.1 proposals (ledger L3562, not applied).

T258 Stall ladder (aspect 20): BUILD (small) or FOLD into the working-loop/retro task; cheapest is a ledger-note checker, not a runner.
 Reason: rule exists in playbook only; toolchain says "no ladder runner found", never measured; no gate. GO.md says the queue shows NOTHING STARTABLE, so the ladder has never been exercised. Not a contract change.
 Evidence: playbook/16-the-working-loop.md:176-190 (11a ladder rungs 0-6); toolchain.yaml:1404-1411 (X55 "no ladder runner found"); breakdown line 178. Nearest existing code: kit/live/retro.py, kit/live/loop_gate.py (checked to exist, not read for ladder logic). Contested: owner may prefer retire as pure process text; needs owner call.

T259 Trust grid (aspect 21): FOLD into Training tab / T236 (already rewired); do not build separately.
 Reason: the grid is built and shown (older list, in a closed fold); the open gap is the chain rows not named, not the grid itself. Rebuilding duplicates.
 Evidence: toolchain.yaml:1386-1393 (X53, runs yes, flow_audit.py, build_training.py); integration-2026-12-05/defense/gaps-training.md (E6 trust grid FOLD; gap 1 "front never names a chain model"; gap 3 E6 column reuse for live steps not built); GO.md STATUS (T236 Training and Rules done).

T260 Pre-flight checks (aspect 23): FOLD into the gates already scripted (Q36, Q39, Q40) and into the existing check-flow part A issue; no new build.
 Reason: the checks exist as scripts (simulation/check-*.py: flow, knowledge, alignment, developments-ecb, ...). Breakdown's "leave alone (107)" cite is plan line 107, which is about raw-units.py (a page orchestrator), not these checks, so that row of the breakdown is a weak basis. Known defect: check-flow part A cannot pass because the news queue purges article text after 7 days (GO.md, L3348); fix is a fixture-based path, which is owner-visible only if it touches live code.
 Evidence: ls simulation/check-*.py; integration-2026-12-03/fable-migration-plan.md:107 (raw-units.py, not checks); GO.md STATUS 2026-12-08 (L3348, L3935); breakdown line 182.

T261 Lessons (aspect 26): FOLD into LESSONS_LEARNED.md plus kit/live/note_guard.py (existing); drop as a separate build.
 Reason: lessons rules exist in the playbook, the live file LESSONS_LEARNED.md (90 lines), and enforcement in note_guard.py/run_round.py. No gate is the only gap; an accuracy-style gate on "lessons applied" is not measurable.
 Evidence: playbook/10-lessons.md (106 lines); toolchain.yaml:1314-1320 (X45 code: note_guard.py, run_round.py, LESSONS_LEARNED.md); kit/live/note_guard.py, test_note_guard.py exist; memory rule feedback_lessons_learned_file.

T262 Traits (aspect 27): RESTORE decision goes to the owner (contested, owner-only); do not build.
 Reason: 51 trait questions have no outside truth and no home; labelled LOST/owner-only in GO.md item (4) with T181. Pilot and gate code already exist (T20), but without outside truth any score is agreement only (P5: agreement is not accuracy). Recommend: keep as a visible gap, ask owner restore vs retire; if restore, fold under T181 (outside judges), not a new task.
 Evidence: GO.md STATUS 2026-12-08 OPEN item (4); integration-2026-12-05/drop-register-2026-12-08.md:34; gap-method-plan-2026-12-08.md:62; toolchain.yaml:2134 (F4: traits not admitted 303 of 303), :2309-2324 (traits_gate_outcomes.py, TraitsGate.lean), :3423, :4962 (T20 pilot/main scripts); method.yaml P5.

T263 Fingerprint store (aspect 28): FOLD into the knowledge-lane sighting store (T195) / retire as a separate item; no build.
 Reason: store exists and ran (parts-per-item to outcomes, repeat on independent sample); results recorded (repeat 12%/42%/52% at 1k/5k/12k). Contract row K13 already carries it; the sighting store M8/M9 is the live-chain successor. Output is git-ignored and holds publisher text, so it must stay local. Gap is only "no gate", acceptable under P7.
 Evidence: projects/world-state/fingerprint_store.py (header lines 1-2); toolchain.yaml:757-764 (K13); playbook/03-teacher-labels.md:53-57; toolchain.yaml:3551 (mockup holds publisher text, local only); breakdown line 165 and plan M8/M9 (T194-T196).

Not opened in depth: kit/live/retro.py and loop_gate.py contents (T258); the ledger lines L546, L742, L3562 (cited via toolchain/GO text, not read raw).
