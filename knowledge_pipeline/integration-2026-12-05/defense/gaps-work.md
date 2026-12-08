# Work page: consolidation gaps

MM3 run: MM3-0001 (local, class, quick: 9 yes/no + 2 decisions). Consensus SPLIT, escalate true. Each MM3 "p" below is read as P(yes); the tool does not label it.

(a) Why the page exists now: job "Work: what needs me or is blocked", decided 2026-12-08 (ledger L3848, 3 of 3 voters); brief section 4 (tasks merged, phase chips empty, 12 live tasks in run-time stages).

(b) Decisions a reader can make from the front (new.js):
- Who must act: "Needs you" tile (line 23) and fold (line 36).
- What is stuck: "In progress" tile (line 24) and Invite hook (lines 28-31): every step done but open, or no ledger line for over 48 h.
- What to unpark: "Failed plus blocked" tile (line 25).
- What can start: "Waiting" tile (line 26), "Ready to start: N".
- Whether finished work was judged: "Judged tasks that passed" tile (line 27), "x of y" plus "n never judged".
- Why and proof per task: click to the task sheet (line 14), acceptance pill (line 18).

(c) Original element | status | evidence | real loss?

| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 Subtitle | MISSING (no-stage split) | line 33 shows live count, dropped count, build time; no stage text in new.js (grep: 0 hits); MM3-0001 Q1 p=0.23 | YES: "How much work is unplaced?" has no new place |
| E2 Phase chips | MISSING by design | brief 4.3 REMOVE; no wave/phase code in new.js (grep: 0 hits) | no: value says "no question today" |
| E3 Board, 5 columns | FRONT | tiles line 23-26 (Needs you, In progress, Failed plus blocked, Waiting); folds line 36-37 | no |
| E4 Task card | FOLD | row lines 13-18 (id, title, steps "d of n", who, last activity, acceptance pill); rows exist only inside sfold/invite `details` (lines 20, 28-30) | no; capability tag and stage chip absent (see notes) |
| E5 Finished history | FRONT (count), FOLD (list) | tile line 27 "G.good of judged" and "G.done more ... never judged"; folds line 38, newest first | no |
| E6 Task sheet | MISSING from front code | row click opens sheet (lines 14-15); sheet body not in new.js | no: brief E6 KEEP; sheet not checked here |

Counts: FRONT 2 (E3, E5), FOLD 1 (E4), MISSING 3 (E1, E2, E6).

Value questions (def.txt 4.2):
- "What is being worked on?": FRONT, In progress tile (line 24).
- "What waits on me?": FRONT, Needs you tile (line 23). MM3-0001 Q6 p=0.94 is the card check, not this one.
- "What is blocked?": FRONT, tile line 25 and fold line 37.
- "What finished recently, and was it judged?": FRONT line 27, FOLD line 38. MM3-0001 Q8 p=0.78, Q9 p=0.97 (flag check).
- "How much work is unplaced?": MISSING. MM3-0001 Q1 p=0.23 (no), agrees with my reading.
- "Why does this task exist and what proves it done?": "proves it done" is a FOLD (acceptance pill, line 18); "why" is MISSING from front. MM3-0001 Q5 p=0.05 (no), agrees.

Disposition items not met (not value losses):
- E4 stage chip (brief 4.3 "add stage chip"): absent, MM3-0001 Q3 p=0.02. Brief 4.1 says cards carry no stage, so the disposition conflicts with its own premise.
- E4 capability tag (brief 4.1): dropped with no disposition, MM3-0001 Q4 p=0.01. Unrecorded drop against the owner rule "lose nothing".
- E1 "run time" (brief 4.3 MOVE list): not shown; only "data built".
- E2 auto-return when waves exist: no code path in new.js.
- E3 order: brief puts Waiting before Stopped; new.js puts Waiting after the Failed and Blocked folds (line 37).

(d) Subtitle consistency: NO.
- Old shell subtitle (def.txt, still in viewer code, under the page title): "N live tasks in K stages; M have no stage yet. P of N passed."
- Page job: "Work: what needs me or is blocked."
- The subtitle counts stages (cards carry none, brief 4.1) and passed, not needs-me or blocked. Its "P of N" uses N live tasks; the front tile uses judged tasks as the denominator.
- new.js line 32 adds a second page statement: "This page answers: which tasks are moving, which wait on the owner, which stopped without passing, and which finished with their acceptance line met."
- Not verified live that the shell subtitle renders; def.txt says it is still in the code.

(e) REAL GAPS:
1. Unplaced-work count is missing. Evidence: new.js line 33 has no stage split; brief 4.3 E1 disposition says "no stage split"; value "How much work is unplaced?" has no new place; MM3-0001 Q1 p=0.23 (no).
2. Shell subtitle contradicts the page job and the page's own line 32. Evidence: def.txt subtitle text vs new.js line 32 text; job per ledger L3848.

Splits and unsure items:
- Header build time (MM3-0001 Q2, p=0.24, no): SPLIT. new.js line 33 renders "data built ... UTC"; the fact follows the quoted line, MM3 read it as absent.
- Failed count as own number (MM3-0001 Q7, p=0.52, unsure): shown as "F + P" in the tile (line 25) and as "N tasks" in the Failed fold summary (line 37). Read as covered.
- Route decision (MM3-0001 #11): "fix", p=0.52 (unsure). Severity (#10): "medium", p=0.43. Not evidence for any gap.
- MM3 gates: header-counts fail, task-card fail, tiles-flags unsure.
