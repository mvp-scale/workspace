# Recon wave receipts summary (2026-12-03)

Source: RECEIPTS.csv (338 receipts merged by script gen merge.py from 30 helper JSONL files). HOLD D57 stands. MM3 = agreement with local Clef, never accuracy.

## Counts per slice

| slice | confirmed | contradicted | gap | unknown | total |
|---|---|---|---|---|---|
| 1 crosswalk coverage | 51 | 7 | 31 | 2 | 91 |
| 2 outside truth | 11 | 6 | 8 | 10 | 35 |
| 3 round runnability I4-I6 | 46 | 4 | 12 | 12 | 74 |
| 4 component statuses | 7 | 12 | 3 | 2 | 24 |
| 5 join points | 73 | 20 | 7 | 14 | 114 |
| all | 188 | 49 | 61 | 40 | 338 |

## Top 15 findings that change the plan (contradictions first; script ranked, max 2 per helper)

1. [contradicted] (5 join points, jp8.jsonl) lexicons.json has 8 readers -> Only 4 modules import the loader (lexicons.py) and 2 more touch the file; 8 readers not reproduced. Runtime readers are reached through lexicons.py:8. Other lexicons.json mentions are comments.  
   receipt: knowledge_pipeline/projects/world-state/claims_v1.py:14; knowledge_pipeline/projects/world-state/g4_align.py:16; knowledge_pipeline/projects/world-state/concepts_v0.py:13; knowledge_pipeline/projects/world-state/developments_v0.py:16; knowledge_pipeline/projec  mm3: none
2. [contradicted] (5 join points, jp8.jsonl) contract ids D01-D08 used outside .ledger by the six files -> Zero D01-D08 hits in all six files (grep -E '\bD0[1-8]\b').  
   receipt: knowledge_pipeline/simulation/check-truth.py; knowledge_pipeline/projects/world-state/score_version.py; knowledge_pipeline/projects/world-state/engine_history.py; knowledge_pipeline/projects/world-state/expert1_runtime.py; knowledge_pipeline/projects/world-sta  mm3: none
3. [contradicted] (5 join points, jp2.jsonl) runs-history.jsonl has 3 readers -> Contradicted: 5 readers confirmed: projects/world-state/audit_pipeline.py:17, kit/live/health.py:54, kit/live/next_delay.py:4, tools/hw.py:97, and .ledger/cp.mjs:257 (histRead). grep: grep -rln 'runs-history' --include=*.py --include=*.mjs --include=*.sh  
   receipt: knowledge_pipeline/projects/world-state/audit_pipeline.py:17; knowledge_pipeline/kit/live/health.py:54; knowledge_pipeline/kit/live/next_delay.py:4; tools/hw.py:97; knowledge_pipeline/.ledger/cp.mjs:257  mm3: none
4. [contradicted] (5 join points, jp5.jsonl) Join 5: 46 .py files name rules_v2 -> Repo-wide grep -rl rules_v2 --include=*.py (excl .git,data,venv) gives 138 files. Under probes/persona only 2 match. 46 is not reproduced.  
   receipt: grep -rl rules_v2 --include=*.py over /workspace excl .git,data,.venv,venv = 138; probes/persona = 2; probes/persona/rules.py:4-5  mm3: none
5. [contradicted] (5 join points, jp1.jsonl) Plan's 18 readers = the reader count under the stated grep -> 27 reader-only files match (ledger.jsonl or cp.mjs read verbs, minus the write files); 26 name ledger.jsonl and 2 call cp.mjs read verbs (overlap possible). Definitions differ from the plan's, which the plan does not state; the 18 number is not reproduced.  
   receipt: grep -lE 'ledger\.jsonl|cp\.mjs.*(view|ready|brief|check|readme|versions)' minus writers; scratchpad/recon-wave/jp1-readers.txt  mm3: none
6. [contradicted] (5 join points, jp4.jsonl) 14 names are set by nobody -> Not set by chain_windows: 14 names. Only 11 have no setter anywhere in knowledge_pipeline: ALLOW_NO_LANDING, ALLOW_NO_RERANK, TIME_IDS, TIME_SINCE, TIME_SKIP, LT_SLOW_CLOCK, LT_V4_JOURNAL, LT_V4_FEWNERD, LT_V4_CLAIMS, LT_V4_IDENTITY, LT_V4_CONTRADICTIONS  
   receipt: knowledge_pipeline/projects/world-state/live_trace.py; live_trace_v4.py; live_trace_schema_v4.json:203-231 (names only as docs)  mm3: none
7. [contradicted] (5 join points, jp3.jsonl) The plan's 4-files-plus-Lean-literal list matches the code -> field_table.json holds no threshold and decider.py holds no literal 700, so the plan's list overstates the threshold sources  
   receipt: knowledge_pipeline/projects/world-state/runs/pulse/field_table.json; knowledge_pipeline/projects/world-state/decider.py  mm3: none
8. [contradicted] (5 join points, jp1.jsonl) Plan's 40 set equals my 42 set -> Not equal. 36 shared. Only in plan (outside my knowledge_pipeline/ scope): demo/mockups/trainer/ledger.json, service.yaml, tools/kaggle/runs.py, tools/mm3-scope/files/jevbench__jevbench__cli.py. Only in mine: .ledger/viewer.html, plan/carry-over/carry_apply.py, carry_list.json, gen_carry_list.py, plan/cutover/dry_run_cutover.sh, plan/lint/lint.py  
   receipt: comm -23 / comm -13 of sorted lists (scratchpad/recon-wave/jp1-mine-prefixed.txt vs scratchpad/ledger-path-files.txt)  mm3: none
9. [contradicted] (5 join points, jp5.jsonl) Join 5: 54 files name the sources (probes/persona/rules_v2/*.csv) -> Folder holds 28 CSVs (1964 lines). The plan states no grep for 54 and the count does not match. Repo-wide grep for rules_v2/ gives 37 files, not 54.  
   receipt: probes/persona/rules_v2/ (find -name *.csv = 28); grep -rl 'rules_v2/' excl .git,data,venv = 37  mm3: none
10. [contradicted] (5 join points, jp4.jsonl) Brief says 19 names and file header says 15 -> Header of live_trace_v4.py names five stages and says default OFF (stale: DEFAULT_ON journal and fewnerd are True); no env-name count of 15 found in that header. Total is 20, not 19  
   receipt: knowledge_pipeline/projects/world-state/live_trace_v4.py:1-4, 13  mm3: none
11. [contradicted] (5 join points, jp6.jsonl) contradicted -> grep finds 8 static imports of decider: the 6 listed plus slow_clock.py:44 and live_trace.py:63 (both inside function bodies, absent from the plan table). check-parts.py:177 also loads it dynamically via mod("decider"), not counted  
   receipt: grep -rn 'import.*decider' knowledge_pipeline (filtered to .py)  mm3: knowledge_pipeline/projects/world-state/slow_clock.py:44; knowledge_pipeline/projects/world-state/live_trace.py:63; knowledge_pipeline/simulation/check-parts.py:177
12. [contradicted] (5 join points, jp3.jsonl) Routing.lean is a threshold source holding 700 -> Routing.lean has no 700 and no threshold argument; it defines accept/soft routing over vote lists  
   receipt: knowledge_pipeline/projects/world-state/lean/Routing.lean:4-12  mm3: none
13. [contradicted] (5 join points, jp2.jsonl) Phases tab shows blank when phases is empty -> Partly contradicted: viewer.html:748 shows 'No phase definitions found (projects/world-state/phases.json)' when D.phases is empty. Missing and empty look identical in the UI, so the message does not separate the two cases. The blank-tab claim holds for runs-live and history, which have no such message.  
   receipt: knowledge_pipeline/.ledger/viewer.html:748  mm3: none
14. [contradicted] (5 join points, jp7.jsonl) MM3 says slow_consolidate does not write into a runs-e2e window (q8 p0.15) -> contradicted by code: default out nests in runs-N/trace (slow_consolidate.py:13,257); MM3 answers are agreement with Clef, not accuracy  
   receipt: MM3-0859 q8; slow_consolidate.py:13,257  mm3: MM3-0859
15. [contradicted] (3 round runnability I4-I6, run3.jsonl) check-ranking-hindsight.py computes an F1 score -> Script (107 lines) computes Mann-Whitney AUC with bootstrap CI and precision@top-k with Wilson CI; it prints a RESULT line from AUC CI bounds; it never computes F1. The plan calls it the F1 bar  
   receipt: /workspace/knowledge_pipeline/simulation/check-ranking-hindsight.py:1-107 (def auc; main RESULT print); /workspace/knowledge_pipeline/integration-2026-12-03/fable-migration-plan.md:59  mm3: MM3 class dry-run failed 5 times on request format (mm3local class - --dry-run): 'mak.ask.decisions: category format' errors; no MM3 run id recorded
