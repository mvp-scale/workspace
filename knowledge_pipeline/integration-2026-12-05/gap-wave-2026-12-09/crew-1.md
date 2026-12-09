# Crew 1: T253 to T257 (recommendations only)

Common facts: contract v2.0 has no gate for cross-family test, model selection or retrain loop (engine-bitmob-breakdown section G rows 9, 10, 18, lines 167-168, 176). Gates exist for export (Q22, Q23) and ship (Q29): /workspace/knowledge_pipeline/.ledger/contract/v2.0/quality.yaml lines 41, 42, 48. Playbook chapters 05, 09, 11, 12 exist in /workspace/knowledge_pipeline/playbook/ (00.1 is not touched by any item below).

## T253 Cross-family test (aspect 9)
- Recommendation: DROP as a new build; fold into the existing T153 to T155 unpark (agent waves, owner-only, held, GO.md STATUS item 2).
- Reason: the method is already written (playbook/12-cross-family-test.md lines 1-12: frozen bundle, adapters, one scorer). A cross-family run needs hosted/other-vendor models, which costs money and is owner-gated. No gate to build against. Contract v2.1 could add a gate; that is an owner call.
- Evidence: toolchain.yaml line 1077 (X19, method only, source 12-cross-family-test.md:5-36); quality.yaml has no entry; breakdown line 167; GO.md "OPEN" items (2), (3).

## T254 Model selection (aspect 10)
- Recommendation: FOLD into Q28/Q33 speed work (the existing latency gates) and the T230-era toolchain record; no new build.
- Reason: playbook 11 already sets the rule (measured fit, under 50 ms on one thread, report parameters, memory, latency for every candidate; line 9). The only measurable part is latency, already covered by Q28 and Q33 (Q33 miss, p50 368 ms against 300 on window 107, GO.md). Selecting a different model is round-two BitMob consolidation, which GO.md Goal says is out of scope now ("Convert only: no new areas").
- Evidence: playbook/11-model-selection.md:9; toolchain.yaml line 1087 (X20); GO.md Goal line 20; breakdown line 168.

## T255 Quantize and export (aspect 12)
- Recommendation: FOLD into the existing gate scripts for Q22 and Q23 (never read); no new task. Optionally retire the card as "covered".
- Reason: contract already has Q22 (int8 vs fp32 drop at most 0.01) and Q23 (tokenizer parity 100%). The code exists: kit/student/export.py, kit/student/tokenizer_parity.py, projects/world-state/int8_check.py, export_student.py. The breakdown's "not addressed" refers to the 12-03 plan, not to v2.0 or code. What is missing is a measuring script run that reads the gates (state "never read"); that is gate-reading work under the stage tasks T203-T215 pattern.
- Evidence: quality.yaml:41-42; toolchain.yaml lines 1012-1017 (X12), 2445-2447; `ls /workspace/knowledge_pipeline/kit/student` (export.py, tokenizer_parity.py); breakdown line 170 (Q22, Q23 never read).

## T256 Ship and monitor (aspect 16)
- Recommendation: FOLD (Q29 release check into a gate-read task) and keep drift monitor as GATED, not build. Split: ship half = fold; monitor half = already queue item S12 (gated).
- Reason: Q29 exists (clean-environment run, identical; quality.yaml:48) and code exists (kit/student/ship_check.py, runtime.py). Drift monitor (playbook 09 line 14-16: counts per 1,000, low-margin share, weekly re-label) is queue S12 "drift monitor live", gated on live-change plus GPU, owner-only. toolchain.yaml X43 records "drift monitor no" runs. A live monitor is a live-engine change: owner only.
- Evidence: quality.yaml:48; integration-2026-12-05/queue.yaml line 115 (S12); toolchain.yaml lines 1278-1298 (X41, X43), line 990; playbook/09-ship-and-monitor.md:14-16.

## T257 Retrain and label loop (aspect 18)
- Recommendation: FOLD into the existing improvement loop (runs-live/improvement-loop.json; projects/world-state/learn_loop.py, lap_retrain.py, t144_loop.py); contested: whether a v2.1 gate is wanted (owner).
- Reason: the loop is built and has run (X59 teacher-read label loop, run proven 2026-11-11; X9/X10 runs build-time, L2850). What is missing is a gate and automatic delivery of stored labels to the retrain job (X10 "stored labels reach retrain job automatically"), which needs live code changes (owner approval) and a contract amendment (owner-only release). No gate in v2.0, so nothing to measure now.
- Evidence: toolchain.yaml lines 985-997 (X9, X10), 1440-1444 (X59); `ls /workspace/knowledge_pipeline/projects/world-state` (learn_loop.py, lap_retrain.py, t144_loop.py, forward_test.py); breakdown line 176; git status shows runs-live/improvement-loop.json active.

## Owner-needed / contested
- T253 and T257: a new v2.1 gate is an owner contract decision. T256 monitor half: live-engine change, owner only.
- Not checked: whether Q22/Q23/Q29 gate scripts already exist under kit/ or tools/ by those ids (only the underlying scripts were listed).
