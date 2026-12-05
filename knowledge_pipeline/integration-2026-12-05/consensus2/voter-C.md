# Voter C [S2], lens: blast radius and reuse (2026-12-05). Independent; no MM3 run. L#### = `sed -n '/"id":"L####"/p' .ledger/ledger.jsonl`; paths from knowledge_pipeline/.
WAITING = a ledger `block` line (as L3296/L3297), undone by `start`. No bar is changed anywhere below.

## T152. BLOCKER: no recorded answer on what "correct Domain" means (L2597 Q2); the P3 cut-off is a live change (L2548; simulation/server.py:10 imports analyze2).
OPTIONS: a DO NOW offline precision-coverage curve from topic_loop/r1 caches. b WAITING on the owner's words on correctness (and MN-DS scoring for P3). c CLOSE.
PICK b: "WAITING on your words on what a correct Domain answer is judged on; then a bar-0.90 measurement written first, offline, reusing the topic_loop split."
DATA: `python3 -I -c` on runs/pulse/topic_loop/r1/results.json: confirm top-1 0.696 over all items (no answered-only precision read by me). L2751 grant covers the re-ranker only (kit/live/loop_permissions.json owner_grants not_covered).
UNDO: `start T152`. WRONG IF: a later owner line already names the Domain truth and goal; then a is free.

## T181. BLOCKER: heads with no outside judge; 4 of 7 trained heads have an on-disk judge, none in full (L3205).
OPTIONS: a DO NOW score the 4 partial judges, labelled proxy (L3227). b WAITING on a public truth source (or owner's words) for the uncovered heads and keys. c CLOSE.
PICK b: "WAITING on truth for heads with no public judge (needs-you ask 2); judges.tsv is the record, proxy scores never meet this criterion."
DATA: `cat integration-2026-12-05/t181-judges/judges.tsv`: biodiversity direction and traits heads show no judge; story type judge is CC BY-NC-SA.
UNDO: `start T181`. WRONG IF: every head already has a registered public-source score on disk; then it can be collated and scored today.

## T189. BLOCKER: needed only under ledger shape B; the standing choice is A (L3233, 3/3, provisional, nothing applied).
OPTIONS: a DO NOW regenerate the file list by grep (read-only). b WAITING on the v2.0 release in shape A. c CLOSE now.
PICK b: "WAITING on T201 releasing in shape A; drop then as not needed (a drop cannot be restarted, waiting costs nothing)."
DATA: `grep T189 integration-2026-12-05/queue.yaml` -> "33 files (shape B only)"; task note: "only needed under shape B".
UNDO: `start T189`. WRONG IF: the owner has confirmed A as final in his own words; then CLOSE loses nothing (plan text stays in ledger-task-list.yaml).

## T190. BLOCKER: same shape-B dependency; also edits ledger kit code, and cp.mjs already has uncommitted changes.
OPTIONS: a DO NOW write the guard on a scratch copy of the kit. b WAITING on the v2.0 release in shape A. c CLOSE now.
PICK b: "WAITING on T201 releasing in shape A; drop then; no kit write meanwhile."
DATA: `git -C /workspace status --short -- knowledge_pipeline/.ledger/cp.mjs` -> M (13 changed lines), so the planned "git revert" undo would not be clean today.
UNDO: `start T190`. WRONG IF: a freeze guard is wanted for shape A as well (rollback or old-copy protection); then it is not B-only.

## T191. BLOCKER: the draft is not final (waits on T182 words, T187 carry list); dry run 2 is a rehearsal (L3173).
OPTIONS: a DO NOW another rehearsal. b WAITING on T182, then T187, then a final draft. c CLOSE (reuse L3173 as final).
PICK b: "WAITING on T182 and T187; run the existing dry_run_cutover.sh once on the final draft."
DATA: L3173 19 passed 0 failed; L3233 "no more rehearsals". Defects to fix before the run: criterion 3 says "3,066 lines", ledger is 3,305 (`wc -l .ledger/ledger.jsonl`); queue.yaml:68 still depends on dropped T188 (L3294).
UNDO: `start T191`. WRONG IF: the north-star words do not enter the draft; then only the T187 dependency remains.

## T195. BLOCKER: live writer edit needs the HOLD lift by name; its rehearsal is also circular, with language "unknown" on every row (L3191, L3193).
OPTIONS: a DO NOW on copies only: a NEW script beside lanes/int/sighting_rehearsal.py that reads lang and published from queue.sqlite (mode=ro) by id, and compares counters with the G4 stores instead of the same consolidate code. b WAITING on the lift. c OWNER ask for the slow_consolidate.py edit now.
PICK a (prediction first, new output folder, no score on the I7 round), then block: "WAITING on your lift for the slow_consolidate.py writer".
DATA: my read-only join (items.lang by id AND url): window 101 464/464, window 102 904/904 have lang; queue 75,051/75,051 non-empty. The rehearsal looks for lang in the trace (sighting_rehearsal.py:59), so "unknown" is a missed source. lang may be feed-declared; correctness unchecked.
UNDO: leave the new script and folder unused. WRONG IF: items.lang is a per-feed default that disagrees with article text, or the G4 stores share the consolidate code path (then still circular).

## T196. BLOCKER: I7 store does not exist; known-stories half not testable on 101/102, which share 0 stories (L3192, L3201); edits developments_v0.py and ladder_v0.py.
OPTIONS: a DO NOW nested-pair e2e-3/e2e-4 rehearsal on copies. b WAITING on T195 done and the lift. c CLOSE.
PICK b: "WAITING on T195 (I7) and your lift for developments_v0.py / ladder_v0.py."
DATA: simulation/raw-units.py:317,323 import both lazily into the owner's bench (PID 2912166, `ps -p 2912166`): an edit can reach it on a first request without a restart, or sit unloaded until one. Do the work on copies.
UNDO: `start T196`. WRONG IF: I8 can read a copied store without touching the two live files and without I7.

## T197. BLOCKER: a refactor of live_trace.py and live_trace_v4.py needs the HOLD lift; no waiting task needs its output.
OPTIONS: a DO NOW grep the flag list (read-only). b WAITING on the lift, taken with the next needed live_trace change. c CLOSE.
PICK b: "WAITING on your lift for the live_trace config change; low value alone."
DATA: `grep -n environ projects/world-state/live_trace.py` shows env switches including refusal overrides (:90-101); kit/live/chain_windows.py:162 launches live_trace with an env. A config file must keep those callers working.
UNDO: `start T197`. WRONG IF: a queued run is failing or unreproducible because of unrecorded env flags; then it is worth lifting now.

## T201. BLOCKER: contract release is a gate and cannot be edited afterwards; preconditions T182, T187, T191 are open.
OPTIONS: a DO NOW nothing safe beyond reads. b WAITING on T182, T187, T191. c OWNER release ask now.
PICK b: "WAITING on T182, T187 and T191; then your release (plus your yes for each process stop)."
DATA: L3233 "release is the owner's"; decide SKILL GATE list: contract release. Blast: all research-ledger writers (cut-over-runbook.md:49-53), poller and viewer.
UNDO: `start T201`. WRONG IF: all three preconditions are already met; then it is an OWNER item.

## T202. BLOCKER: nothing to verify until T201 releases; resuming writers needs the owner's yes.
OPTIONS: a DO NOW pre-check rows on today's ledger. b WAITING on T201. c CLOSE.
PICK b: "WAITING on T201; then the 10 runbook rows, and your yes before the poller resumes."
DATA: queue.yaml:91 `depends_on: [T201], needs: "gate:restart"`; `ps aux` filtered for the writers showed no poller (only `cp.mjs serve --port 18766`), so re-read the writer list at the time.
UNDO: `start T202`. WRONG IF: T201 is dropped; then T202 drops with it.

## Order (all stay open)
T195 copy rehearsal now -> T182 words -> T187 -> T191 final dry run -> T201 owner release -> T202 -> drop T189, T190 (shape A). Separately: lift for T195 writer -> T196 -> T197 with the next live_trace change; T152 and T181 after the owner's words on truth and correctness (ask once, together).
