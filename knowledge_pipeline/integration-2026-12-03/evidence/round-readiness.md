# Round readiness: I4, I5, I6 (recon 2026-12-03)

Receipts are in RECEIPTS.csv (rows from run1-run4 helper files). HOLD D57 stands: nothing here was run. MM3 ids are local-Clef agreement, not accuracy.

## I4 Tool arm in the replay harness on 880 stories (plan/ledger-task-list.yaml:358-388)
Runnable now: NO (inputs exist, the arm and the pass rule do not).
| Piece | Status | Receipt |
|---|---|---|
| 880 stories with third wording | present: /workspace/data/newsreader/labels/clef-q4km-w3.jsonl, 880 lines, 159 keys each, meta in clef-q4km-w3.meta.json | run1.jsonl |
| 1,736 stories with Clef reads | present: /workspace/data/newsreader/labels/clef-q4km.jsonl, 1,736 lines, 328 keys | run1.jsonl, run2.jsonl |
| P0a harness | /workspace/knowledge_pipeline/projects/world-state/p0a_router_tolerance_d.py (sibling t215_router_tolerance_d.py); env OUT, B (default 100), TLIM 1500; top-level code, no main guard, cannot be imported; arms router, cpu_only, clef_w0, clef_w1, clean (lines 59-60) | run1.jsonl, run4.jsonl |
| Tool arm with no edit to existing files | YES as a NEW copied script (build_P line 50, variant dicts 62-63). Using decider.py for it would need a new Source member (an edit) plus the 160-vector Lean check | run1.jsonl, MM3-0842, MM3-0841 |
| t105 / t212 files | /workspace/knowledge_pipeline/projects/world-state/runs/pulse/t105/t105_engine_heads.json (1,736 stories, 11 dials) and runs/pulse/t212/t212_router_sweep.json (800 stories, 286 keys with heads) | run2.jsonl |
Missing / corrected:
- The third wording is not scored by the replay: the harness reads only its ids; P values come from clef-q4km.jsonl (run1.jsonl).
- Plan cites L2455 for the 66.7 / 0.73 / 1.50 / 65.1 reproduction: wrong. L2455 is the prediction (noise 0.03, band 0.4-6.0). The figures are at L2457, L2566, L2568 (all confirmed).
- Resamples: L2566 used 38; harness default B=100, so set B to match or the router-only reproduction will not match.
- No tool arm, no pass rule (decision 3), and no HOLD-lift by name enforcement (loop_gate does not read HOLD).
- "+3 points" of the first draft: no receipt found (unknown).
- Recipe code: extract.py:17 COND, direction_v1.py, decider.py are git-tracked under knowledge_pipeline/projects/world-state/; QTY / VALIDATOR_NOUNS are constants in gen_crosswalk.py (importing it runs its top level; copy the constants).

## I5 Per-key TPR/FPR of tools vs Clef (plan block lines 389-419)
Runnable now: NO.
- Clef reference exists (clef-q4km.jsonl P dicts of 328 floats, probabilities not yes/no). At P>=0.5 (helper's threshold, not in the spec) 129 of 328 keys have support >= 20 (run2.jsonl; abandon rule needs >= 10 keys, so the table would not be descriptive-only).
- No per-story tool output exists, so TPR/FPR cannot be computed from files today (MM3-0845: the inputs gate failed on exactly that). tools_to_training.json is an aggregate of 14 keys.
- The 100 fired non-finance claims (runs-v7) were not found under projects/world-state/runs by run4; run3 found runs-v7 under /workspace/demo/mockups/structure-live (chain.jsonl 3,604 lines). Reconcile first.
- Needs: a script that fires the tool recipe per story (depends on I4's arm), decision 3, HOLD lift by name for a new script.

## I6 Repeat census and score F1 on four windows (plan block lines 420-450)
Runnable now: PARTIAL, a new read-only script is feasible; no scorer exists.
| Window | Folder under /workspace/demo/mockups/structure-live | chain.jsonl | slow / g4 store | knowledge.json |
|---|---|---|---|---|
| 101 | runs-e2e-101 | 464 | 464 / 464 | yes |
| 102 | runs-e2e-102 (partial: slow cut, consol and align rc=3) | 904 | 761 / 761 | yes (consolidated.json absent) |
| v7 | runs-v7 (not runs-e2e-*) | 3,604 | none | none |
| fwd4 | runs-fwd4 (not runs-e2e-*) | 876 | 120 / 120 | none |
- 8 runs-e2e-* folders exist (1,2,3,4,5,6,101,102). The census inputs "traced windows runs-e2e-101/102" are present; v7 and fwd4 lack the slow outputs, so four windows is not possible without rebuilding, and rebuilding overwrites sealed outputs (slow_consolidate.py:24-25), so the block's abandon rule applies: drop those windows.
- No repeat-census script exists; check-ranking-hindsight.py computes AUC and precision@k, never F1; the plan's "F1 bar" label is wrong (run3.jsonl).
- journal.replay, named as a sealed input, is on disk in no window.
- g4 store and knowledge.json schemas were not opened, so join keys are unverified.
- Pre-registered prediction lines (<1% slots, 10-20% anchors, 30-60% same-anchor stories) were not found in the ledger (unknown); L2998 not checked.

## Reading order for the next session
1. I6 on windows 101 and 102 (read-only, free_to_run per loop_permissions).
2. I4 router-only reproduction with B set to the L2566 value, then the tool arm, after decision 3.
3. I5 only after I4's arm writes per-story tool fires.
