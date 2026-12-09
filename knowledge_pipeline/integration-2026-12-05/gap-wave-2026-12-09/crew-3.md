# Crew 3: T264 to T267 (recommendations only; owner/main decides)
Source for all four: fable-migration-plan.md lines 57,58,62,63 (/workspace/knowledge_pipeline/integration-2026-12-03/fable-migration-plan.md), listed "not started / no task found" in integration-2026-12-05/engine-bitmob-breakdown-2026-12-08.md:206-209. Plan predates v2.0 and cites no gate id (breakdown line 155).

## T264 M6 story type with tool features
- Recommendation: FOLD into an existing story-type/anchor measurement task if one is open; otherwise build later as one frozen-file measurement (no chain change). Do not build now.
- Reason: v2.0 already carries story type as a field with gates and a recorded measure (sealed 0.950 at coverage 0.921; CheckThat balanced acc 0.684; sentence-head AUC 0.791 vs bar 0.85 not met). The M6 idea (sentence factuality tags as features beside the v6b embedding) is a possible improvement experiment, not a missing contract item. CheckThat is only 300 items, so +0.03 AUC is not provable (plan risk row, line 142, interval crossing 0.791 = "not shown"). A gate-only story-type tree already exists (projects/world-state/gate_only_story_type.py, toolchain.yaml:3927), so part of M6 was tried.
- Evidence: .ledger/contract/v2.0/toolchain.yaml lines 138, 159-165, 3927-3929; fable-migration-plan.md:57,142; ledger task list shows no M6 task among T183-T200 (node cp.mjs brief T183..T200). Weak-quality rule: not a blocker (CLAUDE.md).

## T265 M7 retire list
- Recommendation: FOLD into the existing "LOST items restore or retire" work (T268-T273) and the drop register; write the retire list as one dated note, not a new build.
- Reason: M7 is a ledger record, not code. Contract v2.0 already has an add/retire-by-test rule (toolchain.yaml:459, E17) and retired items are already recorded (U14 bge-small and granite retired, toolchain.yaml:222; size labels L959). A drop register already exists (integration-2026-12-05/drop-register-2026-12-08.md). Remaining candidates (direction head, place head, time/novelty heads, anchors/events/consolidation heads) have cited evidence in plan line 58 (L2895, L954, L2852, L2791); they need an owner decision since retiring a live head touches live pipeline (owner-only per CLAUDE.md).
- Evidence: fable-migration-plan.md:58; toolchain.yaml:222,459; drop-register-2026-12-08.md (file exists); breakdown :207. NEEDS OWNER for any head actually removed.

## T266 M11 latency ledger
- Recommendation: FOLD into Q33 (per-item chain latency gate) readings / the window-run timing record; drop as a separate task.
- Reason: Q33 exists in v2.0 (p50 300 ms, p90 600 ms, p95 and p99 recorded) and is read each window (window 107: p50 368, p90 882, over budget, GO.md STATUS 2026-12-08). Encoder latency is recorded (toolchain.yaml:1102: encoder 17.1 ms median, 19.3 p95; chain p50 335 / p90 654). Timing scripts exist: projects/world-state/latency_encoder.py, timing_analyze2.py, p0b_timing_and_reach.py. What is missing is only the side-by-side table (BitMob head vs chain fast vs chain slow vs tool recipe vs Clef 6 s on the same 120 ids); that is minutes of work on frozen files and no bar. It is cheap and fits as an addendum to the Q33 reading, if wanted.
- Evidence: .ledger/contract/v2.0/quality.yaml:53; toolchain.yaml:1100-1102; GO.md status line; fable-migration-plan.md:62; `ls projects/world-state | grep -i latenc` shows latency_encoder.py.

## T267 M12 playbook 00 and 00.1 addenda
- Recommendation: SPLIT: (a) contract amendment part = DROP as done (became v2.0 rule P1); (b) addendum to playbook 00 section 18.9 = FOLD into contract amendments A7-A13 / v2.1 proposals (a contract or playbook-00 change is owner-gated); (c) any 00.1 dependency change = RETIRE, never edit 00.1 (CLAUDE.md: do not edit 00.1).
- Reason: P1 "A validated tool answer meets a field's gate without a student" is already in v2.0 (source playbook 15 rule 2). The 00:18.9 dated addendum (items 2 to 8 "not built" -> measured PROVISIONAL state) is a proposal-only text for owner approval; GO.md lists contract amendments and v2.1 as owner-only open item (3).
- Evidence: .ledger/contract/v2.0/method.yaml:10-12; breakdown :209; fable-migration-plan.md:63; /workspace/CLAUDE.md ("do not edit 00.1"); GO.md STATUS 2026-12-08 OPEN item (3).

Contested / owner: T265 (retiring live heads), T267 (playbook 00 addendum).
