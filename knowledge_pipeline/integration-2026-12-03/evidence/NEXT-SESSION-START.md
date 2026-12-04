# NEXT SESSION START (one page) - recon wave 2026-12-03

HOLD D57 stands. Read GO.md DIRECTION 2026-12-03 first, then this page.

## What exists (all under /workspace/knowledge_pipeline/integration-2026-12-03/)
- Plan: fable-real-integration-plan.md (scratchpad copy), plan/ (framing, complexity-analysis, ledger-task-list.yaml, crosswalk/, contract-v2.0-draft/, carry-over/).
- Evidence (this wave): evidence/RECEIPTS.csv (338 receipts, 30 Haiku helpers + local MM3), RECEIPTS-summary.md (counts per slice, ranked list), crosswalk-coverage-delta.csv, outside-truth-candidates.md, round-readiness.md, mm3-probes/ (13 probe files) + mm3-guide.md, recon-wave-manifest.md.

## Top findings that change the plan (receipts in RECEIPTS.csv by helper file)
1. K01 floor still FAILS: 171/329 = 52.0% rows have neither tool nor head; only 2 rows are newly fillable by a real tool or head (51.4% after). 26 more rows are fillable only through classify.py, which is the Clef/Winnow teacher, not a CPU tool; counting them would give 43.5% (crosswalk-coverage-delta.csv). cw03, cw10.
2. 12 of 16 component cards carry a status ("none") that components.yaml contradicts (PROVISIONAL or weak); card file paths are relative to knowledge_pipeline/ not repo root; one card path (simulation/source_adapters.py) does not exist. cc1-cc5.
3. Join 1: 42 files name .ledger (not 33/34/40), 27 reader-only files (not 18); 13 of 15 named writers confirmed; loop_gate has one caller (backlog.py:36); HOLD D57 is not enforced in code (decision text at ledger line 3037). jp1.
4. Join 5: rules_v2 has 28 CSVs (plan 54), 138 .py name rules_v2 (plan 46), 78 import classify (plan 12). classify.py raises KeyError on an absent key (lines 64, 70, 114). jp5, MM3-0853.
5. Join 6: decider.py has 8 static importers plus one dynamic load (plan 6): add slow_clock.py:44, live_trace.py:63, check-parts.py:177. jp6.
6. Join 3: 700 sits in rust_decider/fields.json:3, fields_read.json:3, lean/Decide.lean:67-68, lean/BitMobFlow.lean:77-81; field_table.json has no threshold. jp3.
7. Join 2: runs-live writers 2 direct (heartbeat.py:20, chain_windows.py:139) not 7; runs-history readers 5 not 3; a missing training.json is a 404, not silent. jp2.
8. Join 4: 20 env flags confirmed; 11 set by nobody (plan 14). jp4. Join 7: slow_consolidate.py:25/:258 overwrites in place and its default out folder is inside a sealed window (MM3-0859). jp7. Join 9: D01-D08 appear in none of the six files (plan says they use them). jp8.
9. Rounds: I4 harness cannot be imported and does not score the third wording; plan cites L2455 for the reproduction, the figures are at L2457/L2566/L2568; I5 has no per-story tool output (cannot compute TPR/FPR yet); I6 has no census scorer, the "F1 bar" script computes AUC, and only windows 101 and 102 have slow outputs. round-readiness.md.
10. Outside truth: SENTiVENT "internal scoring only" is our own project rule, the upstream licence is CC BY 4.0 (ot1); forecast and announced genre keys have no labelled set (ot2); GeoNames and Wikipedia current events are local, licensed, and score place but not scope (ot3). 49 contradictions, 61 gaps, 40 unknown in all.

## Which plan items they contradict
Complexity-analysis section 2 counts (joins 1, 2, 3, 5, 6, 9), section 5 "routing number in 4 files", the card status fields, I4 acceptance 3 (L2455 cite), I6 "four windows" and "F1", crosswalk coverage claim for K01.

## What to do first
1. Correct the counts and statuses above in the plan drafts (new versions; do not edit released or ledger files).
2. Run the mm3-probes per mm3-guide.md with `where` re-pointed at real output; fix wording before reading a fail.
3. I6 read-only census on windows 101 and 102, then I4 router-only reproduction (B set to the L2566 value) and the tool arm after decision 3.
4. Decide how crosswalk coverage is counted: teacher-path rows are not tools.

## Owner decisions still open (five)
1 ledger shape A or B; 2 words (vocabulary); 3 engine unit, pass rule and the absent-key yes (classify.py:70-71 change is an engine change); 4 HOLD scope (what may write; the 15 writers); 5 which ledgers and consumers cut over.

## Rules
HOLD D57 stands. No hosted calls (hosted Jev costs money; never the MCP mm3 tool or the default .mm3/config.yaml). Local MM3 only via /workspace/tools/mm3local. No GPU, no service restarts, never the bench :18770, no browser. Commit only when the owner asks. Never touch churn, data or secrets. MM3 is agreement with local Clef, not accuracy. Do not write to either ledger without a named HOLD lift and an open task.
