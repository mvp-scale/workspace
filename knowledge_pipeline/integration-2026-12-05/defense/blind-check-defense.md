# Blind fact check: viewer.html claims (2026-12-08)

Read-only check. No edits to the viewer, no hosted calls. Code read from `/workspace/knowledge_pipeline/.ledger/viewer.html` (function bodies sliced by brace matching). Live data from `localhost:18766/data` (fetched 2026-12-08 about 20:45 UTC) and `/ops`.

| # | Claim (short) | Verdict | Evidence |
|---|---|---|---|
| 1 | activeRuns filters only 'health'; poller, sweep, improvement-loop count as running | CONFIRMED | `activeRuns` at line 266: `r.job !== 'health'`; `poller` appears only inside the `batch-` exemption, not as its own filter. Live `/data` has 4 rows: health (running), improvement-loop, poller, sweep (all state running, none terminal). So 3 count as running. |
| 2 | trainingView names none of: windows, scan_dates, facts, span_rules, decider, place_student, topic_landing, independent_counter | CONFIRMED | trainingView (lines 755-828) has no match for any of the eight. The eight names do not appear in any function body of the file. |
| 3 | trainingView contains 'Counts the older model list' | CONFIRMED | Inside trainingView's V1 tile: "...Counts the older model list, not the live chain." |
| 4 | quality first tile counts passing over all gates together | CONFIRMED | quality (lines 1218-1244), tile 'Gates passing, of those measured': `P = G.filter(gpass)` over all gates, shown as `${P.length} of ${M.length}`, no build/run-time split. |
| 5 | rules table of broken rules sits in a closed folded details | CONFIRMED | rules (lines 933-962): `ruleTbl` is the kid of `gRules = grp(...)`, and `grp` renders `h('details', {class:'det', name:'more'}, ...)` with no `open` attribute. |
| 6 | engineView has 'load seconds: not served yet' and no memory/RAM figure | CONFIRMED | engineView (lines 1115-1180) line 1170: 'load seconds: not served yet (run.json holds load_s)'. No match for memory, RAM or mem in the function body or the file. |
| 7 | Four subtitle strings still present | CONFIRMED | Line 1343, `sub` object: engine, quality, rules and live strings all present verbatim. |
| 8 | mapView page sentence says explored and conquered, not 'where each task sits' | CONFIRMED | mapView (lines 552-592): "This page answers: where has the work explored the pipeline, stage by stage and capability by capability, and where has it been conquered?" 'where each task sits' absent. |
| 9 | opsView window table has no 'unplaced' column | CONFIRMED | The 'unplaced' column header is at line 680, inside opsOld (lines 661-685), not opsView (lines 686-739). opsView has no 'unplaced' text. |
| 10 | opsView lacks 'window 103' and 'no run record' | CONFIRMED | Neither string appears anywhere in viewer.html. |
| 11 | work has no unplaced count split by stage | CONFIRMED | work (lines 619-660) has no 'stage' or 'unp' text. The unplaced-by-stage counts sit in the `sub` line 1343 and mapView's 'Not on any stage' fold, not in work. |
| 12 | story does not render a 'Running now' block | CONFIRMED | story (lines 507-527) has no 'Running now'. 'Running now' appears only in runningStrip (line 312) and liveView (line 353). |
| 13 | nine gaps files exist and each cites an MM3 run id | CONFIRMED | All nine exist in the defense folder. Each contains `MM3-0001`. I did not check that the run exists in the MM3 log. |
| 14 | /data: gates read 42/49; passing 23; never read 7; run-time Q30-Q49 passing 7 of 20 | CONFIRMED | Computed from `/data` gates: 49 total, 42 with `last`, 23 pass (Q36 excluded), 7 never read (Q03, Q04, Q12, Q16, Q21, Q24, Q29), run-time Q30-Q49 pass 7 of 20 (Q30, Q31, Q44, Q45, Q46, Q47, Q49). |

## Totals

- CONFIRMED: 14
- WRONG: 0
- UNSURE: 0

## Notes

- Scratch files (`/tmp/claude-0/viewer_data.json`, `/tmp/claude-0/ops.txt`, and the sliced bodies under the scratchpad) hold raw `/data` and `/ops` copies used for this check.
