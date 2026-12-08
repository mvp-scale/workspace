# Live page: consolidation gaps (2026-12-08)

Read-only check. Inputs: `/workspace/_remove/defense/live/def.txt`, `new.js`; old code `knowledge_pipeline/.ledger/viewer.html` (liveOld, runTable, activeRuns) read to see what the reference fold keeps. MM3 run MM3-0001 (local, class, quick).

(a) Why the page exists now: page job decided 2026-12-08 (ledger L3848, 3 of 3 voters): "is anything running, stuck or failing now"; brief section 2 (Live) calls it a neutral job monitor (plan section 1).

(b) Decisions a reader can make from the front: (1) is anything running, and is any run late (tile "Running now", amber when late); (2) how old the oldest heartbeat is (tile "Oldest heartbeat"); (3) does a failure in the last 24 h need action, i.e. no later done run (tile "Failures not retried"); (4) which jobs run and why, plus where and succeeds-if (closed fold "Invite"); (5) finished-run totals and the automatic/manual split (closed fold "History" summary); (6) the newest 12 manual runs with result and a "then retried and done" tag (closed fold).

(c) Element status. FRONT = rendered on new.js outside any closed fold. FOLD = only in a fold on the page (the reference fold `olderFold('Older Live record (reference only)', liveOld())`, new.js line 34, or a closed fold). MISSING = nowhere in new.js. "Real loss" = def.txt value line names the question and no new place answers it (the reference fold counted as a place, see REAL GAPS note).

| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 Active (n) | FRONT | tile: `big(String(a.length), ...)` "Running now" (new.js line 6) | no (count includes services, see G1) |
| E2 Active table: Job, State, Why | FRONT | tile line `h('b', { text: r.job }) ... r.why` | no |
| E2 Progress, Updated, Where, Succeeds if | FOLD | closed "Invite" fold, `svc` line: "Now: ${r.progress}", "Where: ${whereWords(r.where)}", "Succeeds if: ..." | no |
| E2 Cost | FOLD (reference only) | MISSING in new.js; old `col('Cost', ...)` viewer.html:290 inside liveOld | yes, if the reference fold does not count (value: "spending money") |
| E2 Then / You | FOLD (reference only) | Then only as fallback `r.success || r.next` in "Succeeds if"; "You" in viewer.html:295 only; MM3 Q5 p=0.02 | not named by def.txt value line; no |
| E3 Stale marking | FRONT | tile colour `stale.length ? 'warn'`, sub "${stale.length} late" | no |
| E4 History (total) | FOLD (summary line) | summary `History: ${total} runs, ${auto} of the ${rows.length} loaded are automatic...` (visible while closed); MM3 Q1 p=0.33 | no |
| E5 14-day bar strip | FOLD (reference only) | MISSING in new.js; `strip` in liveOld, viewer.html:322-327; MM3 Q2 p=0.02 | yes, if the reference fold does not count (value: "failing more than usual") |
| E6 Filter chips | FOLD (reference only) | new.js text "use the filters ... in the older record below"; chips viewer.html:329-330; MM3 Q7 p=0.03 | no |
| E7 History table | FOLD | `hist` fold table: Job, Kind, State, Ended, Why, Result | no, but Cost, Where, Succeeded if dropped (G3) |
| E8 Load more | FOLD (reference only) | viewer.html:338; MM3 Q8 p=0.08 | no |
| E9 Row click to task | FOLD (reference only) | MISSING in new.js (no `open(`); `onclick` in runTable viewer.html:302; MM3 Q6 p=0.05 | yes, if the reference fold does not count (value: "which task owns this run") |
| E10 Rail badge | outside page | `liveBadge` viewer.html:268 (rail, not in new.js); MM3 Q3 p=0.09 | no (not a page element) |
| Phase column | MISSING (replacement not built) | no Phase or Stage in new.js; disposition says replace with Stage | no (value: "no question") |

Subtitle check: NO. Shell subtitle (def.txt): "What is running now, where, and what finished." New page job (def.txt and new.js line 4): "is anything running, stuck or failing right now?" The subtitle promises "where" and "what finished" and omits "stuck or failing". Two texts show on one page.

MM3 vs my reading: MM3-0001 gate fail on all 3 categories (status, rows, controls); severity p(high)=0.49, route "fix" p=0.49. Per-question scores are p(yes) as printed; MM3 gave no per-question yes/no. MM3 agrees with my reading on Q2-Q9. Split: Q1 (History total, p=0.33) is ambiguous: the count is in the closed fold's summary line, which I read as visible. MM3 saw only def.txt and new.js, so it could not see the reference fold.

REAL GAPS
- G1 (disposition not built): L3 says count real jobs only and move services to one line. activeRuns (viewer.html:266) excludes only `health` and some `batch-` rows, so poller, sweep and improvement-loop still count in "Running now". Evidence: new.js line 6 and viewer.html:266.
- G2 (subtitle conflict): the old subtitle still shows under the title and does not match the page job. Evidence: def.txt subtitle vs new.js line 4.
- G3 (disposition not built): brief E7 says KEEP with Cost, Where, Succeeded if. The new history table drops all three (new.js line 25 table header: Job, Kind, State, Ended, Why, Result). They survive only in the reference fold.
- G4 (disposition not built): E6 "add one chip: automatic retries (off by default)" is absent from new.js. The page says the automatic rows are hidden and points to the reference fold for filters.
- G5 (disposition not built): Phase replaced by Stage (from task's stage) is absent from new.js and viewer.html. No question is lost (value "no question"), but the plan step is undone.

Conditional real losses: if the reference fold does not count as a place on the page, then Cost (E2), the 14-day trend (E5), the task link (E9) and the filter chips (E6) and Load more (E8) are real losses. E9 and E5 have no other place in new.js. I did not check the rest of the viewer for them.

Verdict: no element is missing from both the page and its reference fold. The real gaps are G1-G5 (build vs brief), plus the owner question on whether the reference fold counts as a place.
