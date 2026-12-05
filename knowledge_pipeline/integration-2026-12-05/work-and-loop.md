# Work inventory and loop (planner B, 2026-12-05)

Written by planner B `[O2]` for D59 (research ledger L3195). Design only: nothing was run, no ledger line written, no agent launched.
Planner A designs the decision layer; this file assumes it can settle data questions and reversible engineering choices as PROVISIONAL, and never permissions.
Ids: `L####` = research ledger line (`knowledge_pipeline/.ledger/ledger.jsonl`); `F-`, `S-`, `C-`, `N-`, `R-`, `T-00xx` = World Engine ledger (`node tools/ledger.mjs`).
State file: `queue.yaml` (54 items). Picker: `python3 next_item.py` (read only); run an item's check with `python3 next_item.py --check <id>` (the raw strings need KP/NEW/NI/LED set).
REVIEW 2026-12-05 `[O2]`: items gated and the first batch reordered; see review.md. Where this file and decision-layer.md disagreed, the edits below say which one won.

## Why it stopped
The 12-04 design (`integration-2026-12-03/fable-team-and-loop.md` section 4 step 14) ended when the copy-safe rows were done or waiting on the owner, then woke only to look for answers.
Two gaps caused the stall: (1) no list of free work beyond the first wave, so "waiting on the owner" swallowed items that only needed data; (2) no way to settle a data question without the owner.
This design fixes (1) with a queue that names every item and what it needs; planner A's layer fixes (2).

## 1. Main phase (proposed definition; the owner did not define it)
Main phase = every piece of work that can be finished without an owner yes is finished and checked, and every piece that cannot is reduced to one batched ask with its evidence and a one-command close.
It is finished when `python3 next_item.py --summary` prints `main-phase items not finished: 0` and M1-M9 hold:

| # | Item | Check (file or command) |
|---|---|---|
| M1 | Every round T182-T202 has a final state: done, failed-stands, packet-ready, or gated with its ask written | `next_item.py --summary`; no T18x-T20x item in ready or unsettled provisional |
| M2 | Copy-safe analysis run once each: B1, B2, I5prep, T181. B7, I6fwd4, T192, T193, T198 are gated (same-data retry, abandon rule, decision 3) and appear only as asks | their `check` lines in queue.yaml |
| M3 | Method: step 3 (current step) has its truth map (B3). Steps 4-11 (B4, B5, B6, S04p, S05off, S07c, S08b, S11p) are gated `method-order`/`truth`: CLAUDE.md says the 12 steps run in order and no recorded decision lets them run before step 3 | one ask in needs-you.md |
| M4 | Step 3 truth map v2: 16 rows, source and licence per row, the N-0055 split re-checked against files; what still splits is recorded as a split | B3 check; World Engine note citing N-0055 |
| M5 | No engine prediction left "waiting" without a reason; no unscored PREDICTION from this phase in the research ledger | `next_item.py --check PRED`, or each left has a note |
| M6 | A close packet for every item whose work is done but whose close is gated (T183, T184, T185, T194, T200; T188 already has lanes/int/close-T188.md) | `next_item.py --check B8`, each Haiku-checked |
| M7 | One batched NEEDS YOU, at most 6 asks, each open-ended with a context brief, written once to the research ledger | `needs-you.md`; one ledger block line citing it |
| M8 | Handoff current: GO.md top block and `data/progress/loop.json` name this queue and its state | `session_start.py` does not print REFRESH THE HANDOFF |
| M9 | Main-phase report: M1-M8 with a file per line, counts of done / failed / parked / gated | `main-phase-report.md` |

Outside the main phase (each needs an owner yes; the loop prepares, never does): I-pre and every step that needs the owner's own words (T182, T187, T191); applying the I3a patch and restarting the viewer (T188, T202); shape-B kit changes (T189, T190); live pipeline code (T195 writer, T196, T197); contract release (T201); Step 3 as written (human raters, banned) and therefore steps 4, 11 on a reference; engine change (step 5 live, CPU reader switched in); GPU work (step 6 re-ask, step 7 labelling, regrouped-request readings); step 12 drift monitor live; the Knowledge page (T179, T180, GO.md Next a-f) and T180 scoring (needs D58 scope, ask 4); hosted calls; commits; takeover of tasks held by `S?` (D46).
Honest limit: the main phase does not reach the CLAUDE.md goal (engine runs on a CPU reader). That needs the truth definition (ask 2), the pass rule (decision 3; L2446 forbids an agent-made bar), an engine change and a live change.

GPU conflict (stated, not resolved): `kit/live/loop_permissions.json` lists "any job on the 5090" under needs_owner_yes (file written 11-08) and, in the same file, owner grant L2752 (11-20) allows local 5090 jobs up to 1 hour. GO.md (12-04) and the agent readings D58 (L3092) and D59 (L3195) list GPU as needing a yes. The queue marks GPU items `gate:gpu` because that is the latest written rule; this is the loop's operating choice until ask 4 is answered, not a reading of which rule is right.

## 2. Inventory (full list with fields in queue.yaml; ledger states read from raw lines L3067-L3195)
Counts after review: 12 ready, 34 gated, 3 packet-ready, 2 failed-stands, 3 done, 0 provisional (54 items).

Integration rounds:
| Round | Task | State now (ledger) | Queue state | Needs |
|---|---|---|---|---|
| I-pre | T182 | block L3142 | gated | owner words, decisions 1, 2, 3, 5 |
| I0 | T183 | block L3149 | gated | placement settled by rule R-T183 in B8 (L3148: F-0020); close needs takeover |
| I1a | T184 | 4/4 steps, close refused by D46 (L3162) | gated | takeover; packet fix L3194 (B8) |
| I1b | T185 | FAILED floor 52.0% vs 50% (L3106, L3158) | failed-stands | B7 draft gated: same 329 rows (retry on same data) |
| I1c | T186 | done L3115 | done | - |
| I2 | T187 | block L3182 | gated | after I-pre |
| I3a | T188 | patch on copies, block L3184 | packet-ready | kit change + restart |
| I3b, I3c | T189, T190 | not started | gated | shape B + kit change |
| I3d | T191 | dry run 2 HIT L3173 (rehearsal) | gated | after T182, T188, T190 |
| I4 | T192 | router repro done, block L3165 | gated | decision 3, decision 4, HOLD lift by name (no descriptive or sealed pre-run) |
| I5 | T193 | not started | gated | decision 3 (+ I4, I5prep) |
| I6 | T194 | partial, block L3163 | packet-ready | takeover; I6fwd4 gated by the abandon rule |
| I7 | T195 | rehearsal HIT but circular (L3191, L3193) | gated | live code (slow_consolidate writer) |
| I8 | T196 | known-stories half untestable (L3192) | gated | live code; B1 finds a testable pair |
| I9 | T197 | not started | gated | live code |
| I10a | T198 | not run (L3190) | gated | I5, decision 3, HOLD lift 'condition heads' |
| I10b | T199 | FAILED, abandon rule (L3178) | failed-stands | successor only on fresh evidence |
| I10c | T200 | grid FAIL (L3146), steps 2-3 HIT (L3153) | packet-ready | takeover; T178 weights |
| I11a, I11b | T201, T202 | not started | gated | contract release; poller resume |

Method steps (World Engine): 1 and 2 done (S-0001, S-0002). 3 open, gated by the no-raters rule (S-0003; truth map split N-0055). 4-11: all gated by review (method order; S04p/S05off/S08b also the truth question): S04p, S11p, S05off, B4, S07c, S08b, B5, B6; live/GPU parts gated as before. 8: a first student exists (F-0139, 880 stories, macro AP 0.424 over 7 keys vs Clef), run ahead of order with no recorded decision. 12: gated (live + GPU). Engine full-text router done (F-0138).
Other open tasks: 15 engine predictions waiting (PRED, ready); T181 outside judges map (ready after B3); T42, T148, T158 and engine tasks T-0007/8/9/11/13/14/25/26 get one keep/park/close reading (TRIAGE, ready; T42/T148/T158 already reviewed L3057-L3059); T171, T175, T178 recorded defaults stay PROVISIONAL (DEF, ready, writes defaults.md); T173, T176, T177, T179, T180 are owner asks; T180 option scoring (KN) waits on D58 scope.

Provisional decisions (review 2026-12-05): none left in the queue. Every question the planners marked provisional was either a recorded rule (T192/T193/T198: L3165 and the I4/I5/I10a owner_needs say decision 3 and a HOLD lift by name come first; I6fwd4: the I6 abandon rule says do not rebuild), the truth question (S04p, S05off, S08b: ask 2 / C-0009), or a class-A fact (T183 placement by rule R-T183 inside B8; TRIAGE supersession readings; DEF recorded defaults, self-answerable from D57 V5). The decision layer still runs on class-A/B questions that come up during work.
Not provisional (permissions or recorded rules, never settled by the layer): takeover, kit change, restart, live change, engine change, contract release, GPU, hosted, human raters, D58 scope, commit, decision 3, abandon rules, method order, truth.

## 3. Queue file
`queue.yaml`, one item per line: id, ref, kind, title, depends_on, needs (`none` | `provisional:<question>` | `gate:<name>`), state, cap_min, out (the only folder written), check (read-only shell, exit 0 = finished), redo_if_overturned, main_phase.
Rules: the main session is the only writer; it changes `state` only after the matching ledger line exists; on disagreement the ledger wins. A settled provisional item gets `settled_by: D..` (the decision line, marked PROVISIONAL). `next_item.py` returns the first item in file order whose state is ready (or provisional with settled_by) and whose depends_on items are done, failed-stands or packet-ready; gate items are never returned.

## 4. The loop
Roles. Main session = driver, the only ledger and queue writer, does the checks' bookkeeping. Builders = Sonnet agents, one item (or 2-3 small items with the same input) per launch, two phases as in the 12-04 design (proposal with prediction, then run after "go" with the ledger ids). Checks = one blind Haiku per claim (file, command and question; never the expected number) plus one local MM3 via `tools/mm3local` after `mm3 agent probe` (narrow yes/no questions about files and numbers, not plans: MM3-0887 to 0890 on plan text all failed or split). Never `mm3hosted`, never the default MCP route (routes to hosted Jev).
Shortcodes: the Agent tool cannot set effort and `settings.json` has no `effortLevel`, so launches are labelled `[S?]` / `[H?]` (inherited, level unknown); through Workflow `agent()` use `[S2]` builders (`[S3]` for B3, S05off, S11p: correctness-sensitive) and `[H1]` checks.

Tick (each tick opens with the status header, the where-tag and the session's own shortcode):
1. Owner answer present? Record it verbatim first (owner words, quoted), mark the items it releases, re-run the picker.
2. Running job? Read its heartbeat (`knowledge_pipeline/runs-live/<job>.json`), verify the PID is the one recorded at launch. Alive and under cap: Yield. Over cap: the `timeout` armed at launch should have stopped it; if not, kill that verified PID and record it.
3. Finished job: open the output, recompute the headline number once (a report is a claim, not a fact).
4. Check: blind Haiku + local MM3, in parallel, combined by decision-layer.md section 3 step 9 (MM3 per-question p only, >= 0.70 / <= 0.30; its goal and gate lines are ignored). Both agree: score and close. Split: record the split as it is; the item stays open; a data split goes to the decision layer as a question, anything else to the asks list. Never pick a side.
5. Score the prediction (right / wrong / partial, with the actual). Wrong is recorded, not explained away. Then update the queue state.
6. Failure: one retry with one named change and a new prediction. Second failure: state `parked` with both ids; no third variant, no bar moved, no rerun on the same data.
7. Provisional items with no settled_by: send each question to planner A's layer in one batch per tick. A PROVISIONAL answer becomes one `DECISION-LAYER` note in the record format of decision-layer.md section 3 step 11 (never a research `decision` line: D-ids are owner decisions); the item's `settled_by` is that note's L-id.
8. Pick: `python3 next_item.py --all`. Start the first item; start a second only if it writes a different folder and at most one item is CPU-heavy (cap over 20 min) at a time (CPU contention would distort timings and caps).
9. Before launch: prediction with a range and a why. Engine items: `node tools/ledger.mjs predict <S-/T-id> "..." --p .. --check ".."` with `--authorised-by method:N` where an add is needed. Research items: a run_round.py card (`kit/live/run_round.py card.json`, gated by `loop_gate.py`) or a PREDICTION note on the task. New task ids (B7 successor) are added by the main session.
10. Launch: `python3 kit/live/job.py <job> --task <id> --where [CPU] --why .. --success .. --next .. -- timeout <cap*60> <command>`, with `CUDA_VISIBLE_DEVICES=` and `WORLD_GPU=0`. The heartbeat shows it on :18766 Live. Note the PID in the ledger.
11. Visibility: update `data/progress/loop.json` (phase = "Main phase: N of 12 items finished; running <id>"; detail = next item and open asks) every tick; `tools/loop_status.py` reads it. GO.md top line refreshed at each day stop and at END.
12. Wake: Yield while agents run. With only a timed job running, wake after `python3 kit/live/next_delay.py` seconds, never past the job's cap. Nothing running and nothing startable: go to END checks, never poll.
13. Budget check (below). Over: day stop.

Two-phase builders cost two turns; for items whose command is already written in queue.yaml and whose prediction the main session can state (B1, B2, PRED), the main session may run the command itself instead of launching a builder.

Survival across compaction and /clear. The state is GO.md (top block) + `queue.yaml` + the two ledgers. Proposed GO.md top line for the main session to write (not written here): "LOOP (D59): queue knowledge_pipeline/integration-2026-12-05/queue.yaml, design work-and-loop.md. On /go: session_start.py, `next_item.py --summary`, read the last 15 lines of both ledgers, check runs-live heartbeats for a live PID, then continue the tick." Nothing that lives only in chat is state: decisions, predictions, run PIDs and split results go to the ledger when they happen.

Budget per day (proposal; the owner may replace it; yesterday's helpers used over 2 million tokens): at most 6 Sonnet builder launches (about 60k tokens each), 12 Haiku checks (about 20k each), 20 local MM3 runs; helper total at most 600k tokens a day; 0 USD hosted; 0 GPU minutes outside local MM3 (local Clef is approved in CLAUDE.md). Count launches in `loop.json` detail. A day stop writes state and the GO.md line; the next session resumes from the picker. It is not END.

END conditions (the loop does not idle while free work remains):
- Picker returns nothing startable: (a) send every unsettled provisional question to the decision layer; (b) re-check parked items only for new evidence named in the ledger; (c) if still nothing: run HK, ASKS (one batched NEEDS YOU) and MPEND, then stop. ASKS and MPEND start even when an analysis item is parked (next_item.py treats parked as finished for ask/housekeeping items). No hourly wake to look for answers; an owner answer restarts the loop through /go.
- A rule conflict no recorded decision settles: gate that one item, add it to the asks list, continue with the rest. Only a conflict about the loop itself (single writer, cap, hosted, GPU) stops everything.
- Main phase finished (M1-M9): write the report, update GO.md, send the batched asks, stop. No commit.

## 5. First batch (review 2026-12-05: final order; all CPU, read-only on inputs, outputs are new folders)
| Order | Id | Why the owner would care | Output | Cap |
|---|---|---|---|---|
| 1 | B3 | Step 3 is the current method step; settles the N-0055 split and gives ask 2 (truth) its data: which of 16 keys have any open-licence truth | b3-truthmap/truth_map_v2.tsv | 30 |
| 2 | T181 | same ask 2, per head: which outside judges exist on disk with a licence | t181-judges/judges.tsv | 30 |
| 3 | B8 | turns five stuck tasks into one-command closes behind one takeover ask (T184 with the L3194 fix) | packets/ | 20 |
| 4 | PRED | CLAUDE.md "after: score it"; 15 engine predictions waiting | engine ledger | 10 |
| 5 | B2 | new measurement of the routed I6 miss (generic anchors); the I6 MISS stands; one fixed cut-off | runs/pulse/q-b2-anchors/ | 20 |
| 6 | B1 | makes the I8 known-stories half testable; I8 itself is gated, so low priority | runs/pulse/q-b1-overlap/ | 10 |
Then I5prep, TRIAGE, DEF, HK, ASKS, MPEND. Dropped from the batch: B4, B5, B6 (method order), B7 (retry on the same 329 rows; its own draft leaves "worth a round at all" to the owner).
B2 rule: the top-1-percent cut-off is written into the prediction before counting; a result outside 30-60 percent is recorded as a finding, no second cut-off on 101/102.

## 6. Not verified by planner B
- Whether the window folders' chain.jsonl files carry a common story id field (B1); whether any slow-path script calls Clef (I6fwd4 preflight).
- Which of the 15 waiting engine predictions have a check file on disk (PRED).
- That runs/pulse/eng-c-keystudent OOF scores cover all 16 priority keys (F-0139 says 7 in the macro, 8 with at least 15 positives).
- The token sizes per launch are estimates, not measured; no ledger records yesterday's split by helper.
- Whether D46 lets a successor session take over a task held by `S?` at all (L3162 says the close was refused; the takeover verb was not tested).
