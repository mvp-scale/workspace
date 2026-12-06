# Contract v2 draft: gap list (2026-12-06, [S2])

Question (owner L3391): is everything in the mature pipeline carried into the v2 draft, with no gaps? Method: two read-only Sonnet helpers compared the knowledge-raw page (`demo/mockups/knowledge-raw/`) and the stage code in `projects/world-state/` with `draft/contract/` and `inventory.md`; I then checked every claimed gap file and 16 claimed coverage rows with grep. Nothing was changed in the draft. This is a list, not a fix.

## Result
- About 64 methods listed by the helpers (38 for Read to Connect, 26 for Knowledge to Decision). 25 files are named in neither the draft nor the inventory (confirmed by grep for each). One more, the pronoun resolver in `claims_units.py`, sits in a file the draft names, so only the sub-method is missing.
- 16 of 16 sampled coverage claims point at a draft row that names the file.
- Whole folder: 596 `.py` files in `projects/world-state/`; 395 are named in neither the draft nor the inventory (list: `parts/uncovered-stage-code-files.txt`). Many are experiments, builders and probes, not run path. Which of the 395 are run path has NOT been decided; the list is not a claim that 395 are gaps.

## Confirmed gaps by stage (file, then what it does)
Read / Understand: `article_topics.py` single-article sentence clusters; `article_beats.py`, `article_levels.py` four-beat reading; `article_views.py` gist, keyphrases, core triples; `iptc_alias.py` IPTC alias map; `domain_signals.py`, `domain_evidence.py` domain from several signals; `source_fingerprint.py` source as a feature; `extraction_inventory.py`.
Extract: `event_features_probe.py`, `event_trigger_cv.py` (inventory only, line 737); `t226_g4_event.py`, `t182_attribute_selective.py` event-level align and selective attribution; `t185_time_shift.py`, `t208_clock_time_amounts.py` time shift and clock-time amounts; pronoun resolver in `claims_units.py:40`; `t172_label_sentences.py`, `t73_extract.py`.
Connect / Knowledge: `multi_publisher.py` multi-publisher story counting.
Decision: `decider_threshold_measure.py` threshold sweep; `pulse_assemble.py` rule-assembled answers; `dial_engine_soft.py`, `dial_engine_replay.py`, `dial_soft_calibrate.py` soft calibrated dial reader.
Measurement and display: `engine_history.py` re-scoring saved artefacts; `progress_board.py`; `scorecard.py`.
Page views with no draft row (`knowledge-raw/index.html`): Graph, Relations and Table views (line 443); entity tabs Entities, Claims, Who said what, Change signals, Events (line 318); development "Expect" section and certainty word on cards (lines 725, 745). The draft has no mention of "Change signals".

## Limits
- Helper coverage claims were checked on 16 rows by grep (file named at the cited line), not for whether the row describes the method well.
- Helpers matched by file name; a method renamed in the draft would show as a gap here.
- status.json on the page is dated 2026-11-26.

## Run-path closure (mechanical, 2026-12-06)
Static imports from 13 entry files (live_trace, slow_clock, slow_consolidate, developments_v0, developments_history, ladder_v0, concepts_v0, decider, educate, route, knowledge_yield, consolidate, journal) reach 17 files; all 17 are named in the draft or inventory. This does not settle the 395: the chain also loads files by path and the page builders run apart from these entries, so the closure undercounts. Deciding which of the 395 are run path stays open; the confirmed gaps above are the list to act on first.

## Update 2026-12-06 evening (G1 v2 and G2)
The "395 unclassified" statement above is superseded. G1 was redone: the first keyword table failed its blind check (13 of 30 wrong, ledger L3414), 266 rows were re-read from docstrings by five Haiku helpers, and a fresh blind sample of the v2 table (`parts/run-path-classes.tsv`, v1 kept as `run-path-classes-v1.tsv`) gave 25 supported, 5 partly, 0 wrong of 30 (L3418). Classes v2: experiment 187, check or measurement 129, older consumer 48, builds a run-path file 20, undecided 8, run path 3 (`t182_selective_place`, `t184_combined_encoders_selective`, `t199_place_vs_judge`, named by `simulation/server.py`). The 23 run-path and builds rows were not in the sample. G2 then named all 596 stage-code files in the draft (`parts/stage-code-g2.md`, 397 rows) and G3 added the 17 page labels (`parts/page-views.md`). The statement above that no unnamed file is on a runner's direct path is withdrawn: three are. Limits: classes rest on the first 40 lines of each file; a row is a record, not a verified claim.
