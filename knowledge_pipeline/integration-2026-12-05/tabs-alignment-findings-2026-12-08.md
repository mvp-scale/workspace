# Deep alignment findings (2026-12-08), four read-only Sonnet reviews, task T221

Owner ask: ledger line after L3777 ("follow it down ... where the problems are for aligning all of it"). Reviewers followed numbers to source. Not repeats of tabs-verification-findings-2026-12-07.md. Paths: viewer.html and cp.mjs are in knowledge_pipeline/.ledger/. All claims below are the reviewers' and are checked by a blind Haiku (section 5). Counts only, no article text.

## 1. Chain and contract (item trace of window runs-e2e-105)
- C1. Windows 104 and 105 were made by opkp.py, which runs only live_trace.py, verify_trace.py and report (opkp.py:83, 90-91). Windows 101 and 102 were made by kit/live/chain_windows.py, which also runs slow_clock, slow_consolidate and alignment. Only 101 and 102 hold slow.jsonl, g4/ and slow_consolidate/. Window 105 holds none of them.
- C2. Every gate Q30 to Q49 has a measure line in the ledger (L3566 to L3664) but none was measured on window 105. They use window 104, a global store, or a public fixture.
- C3. claims_v1, identity_g4 and contradictions are deferred on 78 of 78 items (live_trace_v4.py:73); nothing in opkp.py launches slow_clock.py.
- C4. Three Decision-stage capabilities have no chain step: meaning-projection and reader-state have empty file lists, answer-render has no chain step (educate.py runs only via slow_consolidate).
- C5. Read has no chain step (opkp.py:13 maps read to nothing); source-intake promises adapter, language and tenant; the trace shows adapter on 0 of 78 items; source_adapters.py is not imported by live_trace.py.
- C6. The contract and opkp.py MAP disagree: contract puts journal.py under Read, structure_pack under Extract, g4_align under Extract; MAP puts them under Connect, Knowledge, Connect. Correction to the earlier note: MAP does follow the gate letters (G1 and G2 Extract, G3a Understand, G3b Decision, G4 Connect, G5 Knowledge); the mismatch is gate letters against contract stages.
- C7. Q34 (Extract, 92.19 percent) misses all 382 on structure_pack.placed_spans, a step whose MAP stage is Knowledge, and whose spans carry a lemma word, not quoted text.
- C8. Q41 (decision completeness) is 156 of 468 (33.3 percent) on window 105, the same share as window 104; only change and traits carry a reason.
- C9. Q32 reports 30 fields with 0 measured, but the 30 are 6 decider fields plus 24 step names.
- C10. Q33 is filed under Understand but measures whole-chain latency; two answers exist: p50 458 (window 104, Q33) and p50 262.89 (window 105, run.json).
- C11. The decider field table is the Pulse layer (runs/pulse/field_table.json has layer pulse), judged by "Claude labels", so the older frame sits inside the live Decision stage.
- C12. domain_rollup uses the legacy 49-to-17 map (live_trace.py:211, specs/topic_to_iptc_v1.json), is promised by no capability and feeds agrees_rollup evidence.
- C13. Written but unpromised: windows, place_student, tags_bundles, independent_counter, capability_list, domain_rollup, the 15 gap codes.
- C14. Window 105 keeps article text on disk (a/N.json holds a text key, queue_rows.sqlite holds title, teaser, body), git-ignored.
- C15. Live steps per stage in window 105: Understand 6, Extract 7, Connect 2, Knowledge 1, Decision 1 (17); Read and World state have none.
- C16. toolchain.yaml:18 cites the fixed permission at live_trace.py:278; it is at line 289.

## 2. Quality, Engine, Training
- Q1. cp.mjs:217 sets last = ms.at(-1); ledger L773 carries 8 Q25 measures (one per field); the last (size_within_one, pass true, n_in 46) shows green while condition_reach in the same line fails (0.293 of 164). Q25 runs = 119 and Q26 runs = 38 count fields, not runs.
- Q2. Q25 funnel row prints undefined/46 (no n_pass) and a NaN bar width.
- Q3. Q25 and Q26 carry truth_source outside-gold:frozen-gold-set, but the Engine card says agreement with Sonnet, never accuracy; the Quality tile "2 checked against outside truth" counts exactly Q25 and Q26 and so overclaims.
- Q4. "20/37 passing of measured": 13 of the 20 passes sit in frame, define, teach, train and prove (the other 7 are run-time stages); the seven run-time stages have 20 gates, all measured, 8 pass (7 of 19 with Q36 unsure); none of those passes is outside truth.
- Q5. 13 of the 20 passes are 34 to 38 days old (Oct 31 to Nov 4); the other 7 are dated Dec 7; the tab shows no age.
- Q6. The Q36 override is the hard-coded UNSURE set (viewer.html:741); the stage row for Connect still counts Q36 as pass; the gate sheet shows a grey Passing, thin margin pill; the funnel shows 2/2; passing plus failing (20 + 16) is 36, not 37.
- Q7. "thin" has three meanings (thin margin in quality.yaml, thin evidence in ledger notes, n under 100), and 12 gates with no thin key render as non-thin.
- Q8. Gate scripts exit 0 while the recorded gate is fail: q37_policy_cases.py, q41_q49_check.py, and Q40 (simulation/check-truth.py:67). (Q46 is recorded pass and check-t212 does have a pass bar, ok == n: those two reviewer claims were wrong.)
- Q9. Stage heat bars use measured gates only: Train shows 100 percent with 1 of 6 measured; 12 gates have no reading (Q03, 04, 12, 13, 16, 20 to 24, 27, 29).
- Q10. The funnel mixes binary pass counts (Q33 0/43, Q39 0/206, Q32 0/30) with true item yields (Q07 43,560/46,714).
- Q11. Training KPI "0 of 11 models with every step shown" (denominator TR.models.length, 11) is 0 because 11 audit rows contain na cells and no row is all ok; it cannot rise and the test is every cell ok.
- Q12. Training rows are the older heads (domain, function, condition, area, capability, novelty, understanding, size, place, factuality, time, evidence span, opinion, Clef attributes), with no stage column; the live chain's ner_fewnerd, topic_landing, domain_rollup, claims_v1, decider, facts, independent_counter, identity_g4 and the windows reader have no Training row; rows exist for four steps that are not attached on 43 of 43 items (function_sentence, novelty, time, factuality_story).
- Q13. build_training.py:45-48 static text says Area has no trained model, while window 104 ran area_function, domain_rollup and topic_landing.
- Q14. The Engine card text says the per-kind heads have "nothing calls it yet" while the live chain runs condition.
- Q15. The Engine banner dates (recorded 2026-11-12, window 105) are literals in viewer.html:724, not data; no engine-card timestamp exists in data.json.

## 3. Story and Map
- S1. Stage ship holds 13 live tasks, all with no domain or capability (tooling and convergence work); its card reads 0/13 passed; its two real capabilities have no live work (ship-packaging task T13 is dropped; drift-watch has 0).
- S2. Map stage header counts (tasksIn stage) and rows (tasksIn capability) differ: define 19 against 16, train 11 against 10, learn 24 against 22, prove 19 against 19 (different tasks, T83 to T88 have capability but no stage), ship 13 against 0. The stage sheet (viewer.html:811) sums capabilities only.
- S3. The Map subtitle "Not shown: 81 with no stage and 100 with no capability" double counts: the 100 includes the 81; six no-stage tasks (T83 to T88) are shown on Map; 25 tasks with a stage but no capability are in the stage header and in no row. Correct split of the 100: 75 with neither, 25 with a stage only.
- S4. 149 of 186 live tasks are completed (Auto-review) and are drawn in the same quiet colour as Waiting (viewer.html:216, 233-236); all seven run-time stages render grey Waiting; the 13 failed and 2 parked tasks are painted grey in stage bars but red on squares; GROUPS labels parked as Finished without passing although T42 and T148 are blocked.
- S5. 23 dropped tasks are hidden with no note; capabilities whose only task was dropped (teacher-qualification, label-voting, speed-measurement, ship-packaging) read no tasks yet; capSheet (:802-808) lists dropped tasks, so gold-and-agreement shows 24 on its sheet against 16 on Map.
- S6. The roadmap heading says phases P0 to P12 (:384) but phases.json holds 14 entries (P5 absent, plus P7b and W); phDot maps completed and dropped to grey.
- S7. Phase P8 says stage teach while task T9 says train; phase W says define while T14 says teach.
- S8. The Story Now tag (currentStage, :230) needs good under total, which is always true for run-time stages because no task is passed.
- S9. The sparkline "ledger events, 14 days" sums task history only (733); ledger.jsonl has 756 lines in the window.
- S10. Story total 186 comes from live(); server counts.total is 209; only needsYou is read from server counts.
- S11. The capability sheet shows tasks only via goals[].tasks; T83 to T88 have no goal and appear on no sheet; gate-scoring has 20 tasks, 14 under a goal.
- S12. Story Needs you shows 1 item (rule no-severity) while the header badge (needsYou) shows 0.
- S13. journey.yaml:1 still says Contract v2.0 DRAFT; release.yaml says the marker was removed.
- S14. cp.tier is shown only when a capability has 0 tasks (:398).
- S15. Journey stage ids, names and order match the contract (14 stages; D09 to D15 run-time, D01 to D08 build); 27 capabilities are placed once each. (A check that agreed.)

## 4. Live, Work, Rules, World news
- L1. Rules KPI "ready to enforce 4" and the owner call "Decide: 4 rules (no-severity, no-blast, no-area, bug-no-evidence)" come only from B1, B2 and B3: engine.mjs:290 treats ids matching B followed by digits as bugs, and the four rules warn only on those three tasks (L3728 to L3741, 12 warnings). Defects matrix stays No defects recorded.
- L2. B1 shows In progress forever: its start and steps were written as who agent (cp.mjs:376 default); done is refused; after 48 hours engine.mjs:436 stale() lists it as stale (a checker found no code that moves it, only a flag for a ceremony). Ids B1 to B3 also collide with older titles T15 (B1 tag head) and T17 and T18 (B3 claim comparison).
- L3. Live Active (3) counts three permanent daemons (improvement-loop since 2026-11-09, poller since 2026-10-30, sweep since 2026-11-10); the health row says no job running.
- L4. The improvement-loop row's task is the latest start line in the ledger (loop_beat.py:9), so it points at an unrelated task.
- L5. runs-history.jsonl has 1190 rows; 595 are auto-* (336 failed, 258 lost, 1 done); health.py:56 excludes them, the Live history chips count them.
- L6. Health "2 jobs failed in 24 h" counts t158-live-trace and gates-six, each followed by a done row for the same job 19 to 46 seconds later; the count of such pairs is disputed (reviewer 18, checkers 25 and 31), so treat it as many.
- L7. T200, T201 and T202 are failed by verdict (L3222, L3489, L3490) although T201 records CUT-OVER DONE (L3475); Rules pass rate 48 percent is 12 of 25.
- L8. The stand-alone World news health chip uses only p50, p90 and stage errors (index.html:40); window 105 has 4 steps not attached and 3 deferred on 78 of 78 items.
- L9. Window 103 has only window.json and logs (no run.json), so both World news surfaces omit a window that ran; runs-e2e-6/trace/run.json says state running.
- L10. Windows are sorted by date plus name string (opkp.py:37, cp.mjs:294): e2e-6 sorts above e2e-101.
- L11. Headline p50 and p90 are nearest-rank (live_gaps.py:75-77: 262.89 and 882.05); per-step medians are true medians; linear p90 would be 815.5; not stated on either page.
- L12. Stand-alone data.json is a manual copy (counts.total 202 against 209 now).
- L13. opkp.py:80 hard-codes task T202 (failed); the window ran under T217 (L3700); history holds a done row for T202 and a lost auto-opkp-2346148 row; T217's commit b1cb699 holds three ledger lines, not the window files.
- L14. The Work and Map subtitle says 14 stages, but only 12 live tasks sit in the seven run-time stages, all auto-review with none passed.
- L15. The Rules rail badge shows 13 (rules); about 39 to 48 of the 87 warning lines belong to enforced rules (counts disagree between checkers) but still add to the KPI and bars.
- L16. Counts that agree: ledger replay (209 tasks: 149 completed, 23 dropped, 13 failed, 12 passed, 6 blocked, 4 open, 2 in progress); Rules warning counts (87 lines, 13 rules); opkp.py MAP covers all 24 step names; window 105 recount (78 items, p50 262.89, p90 882.05, 16 over 600 ms, 45.3 min, 0 stage errors).

## 5. Blind check (L3781 bar: 90 percent of decided claims, not moved)
Two blind Haiku checkers, 62 claims: 49 confirmed, 8 wrong, 5 unsure. Confirmed over all claims 79 percent; over decided claims 86 percent (49 of 57). MISSED the 90 percent line either way; prediction 85 to 92 was at the edge. Checker A (sections 1 and 3, 31 claims): 28 confirmed, 1 wrong (S9: 755 against 756), 2 unsure. Checker B (sections 2 and 4, 31 claims): 21 confirmed, 7 wrong, 3 unsure. Wrong claims are corrected above (numbers and line cites; the finding held in each case except the Q46 and check-t212 parts of Q8, which were dropped). Unsure and not re-checked: C9, S4, Q12, L8, L14, and parts of Q3 (the Engine card says older teacher, not Sonnet) and Q14. MM3-0001 local (Clef, folder /workspace/_remove/viewer-mm3): gate fail, SPLIT; agreed on the unsure-set tile (0.88), the outside-truth count (0.89), held rules (0.76) and enforced-rule warnings (0.81); it missed that the stage row counts Q36 (0.43) and that the gate-sheet pill is muted (0.13); unsure on n_pass (0.37) and last-reading-only (0.54).
