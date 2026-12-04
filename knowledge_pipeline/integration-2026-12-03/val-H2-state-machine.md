# H2 state machine catalogue (plan-only, read-only)

Author: H2 [H-session, Haiku 5.5; effort from settings.json default, not confirmed live]. Read only: no repo edits, no ledger, no hosted call, no GPU, no run of chain_windows/tick/poll_live. (mine) = my own reading of code; file:line cites are from `sed -n` / `grep -n` on 2026-12-03.

Key: P1 = blocks cut-over; P2 = before the first round; P3 = later. "not handled" = no code path found.

## Group A: cold / empty / partial / failed

| State or transition | (1) Handled in code | (2) Owner sees it | (3) Detect | (4) Fallback / recovery | (5) | (6) Plan changes it? |
|---|---|---|---|---|---|---|
| Cold start, no window folder | chain_windows.py:136 `os.makedirs(win)` creates next `runs-e2e-<n>` (next_n :58-59) | window.json state "gate" then "running" (:140, :149) | `ls demo/mockups/structure-live/runs-e2e-*` | none needed | P3 | no |
| Cold start, no journal file | journal.py:46 `if os.path.exists(path)` skips reload; first add creates it (:58) | none | none | none | P3 | the plan's cross-window store must do the same |
| Cold start, new ledger project (not in code yet) | not handled (plan item) | none | none | none | P2 | yes, define the empty state |
| Empty window: 0 articles ready | live_trace.py:367 selects ready rows; no explicit branch for 0 rows found (mine). Per-article "empty" states exist only per stage (live_trace.py:148,153,157,162,183). chain.jsonl may stay empty | chain.jsonl 0 lines; outputs(): `complete` False (chain_windows.py:122) | `wc -l trace/chain.jsonl` | chain_windows then still runs slow/consol; consol refuses only when chain.jsonl is missing (slow_consolidate.py:256), not when empty | Not verified: what live_trace writes for 0 rows and what consolidate writes for 0 items (I did not run it) | P1 (plan's sighting store must not read an empty window as "nothing new") |
| Partial window: slow stops at deadline (761/904, runs-e2e-102) | slow_clock.py:150 `time.time() >= deadline` -> state "cap" (run.json state, slow_run.json); chain_windows.py:121 `slow_cut` = slow.jsonl < traced; problem line added (:172) | window.json state "partial"; problems list; ledger note (:182-183) | `wc -l trace/slow.jsonl trace/chain.jsonl` (761 vs 904) | Re-run slow only: slow_clock.py:10 says ids already in slow.jsonl are skipped (docstring, mine not run) | P1 | yes: plan keeps this; sightings must read only complete windows |
| Failed step rc=3, consol | slow_consolidate.py:259-260: SIGALRM handler writes manifest and `os._exit(3)`; alarm at :261 with cap = --cap-min (421 s in runs-e2e-102) | window.json consol "failed rc=3", 422.3 s (runs-e2e-102/window.json); runs-history.jsonl:1127 | exit code 3 plus manifest `state: stopped: hard cap ... reached` in `trace/slow_consolidate/slow_consolidate_run.json` | none automatic; later steps still run (chain_windows.py:167-168 has no skip on failure) | P1 | yes: plan must give consol its own time or make it resumable |
| Failed step rc=3, align | check-alignment.py:460 `sys.exit(3 if regressions ...)`: rc 3 = ratchet regression, not a crash. runs-e2e-102 align log says `wrote .../status.json` and `ratchet: 1 regression(s)` (logs/align.log) | window.json align "failed rc=3" (chain_windows.py:106 treats any non-zero as failed) | exit code | none; the status page is still written | P1 (the runner labels a successful write as failed; misleads the owner) | yes: separate "wrote" from "regressed" |
| Later steps and pages with missing consolidated.json | raw-units.py:172 `_jload(... consolidated.json, {}) or {}` = silent empty dict; raw-units.py:306 explicit message only for knowledge.json | knowledge page shows "no knowledge.json" (raw-units.py:306) | `test -f <window>/trace/slow_consolidate/consolidated.json` | none; page shows empty | P1 (silent default hides the missing file) | plan: add a completeness check per window |

## Group B: re-run, idempotency, concurrency

| Transition | (1) Handled | (2) Owner sees | (3) Detect | (4) Fallback | (5) | (6) |
|---|---|---|---|---|---|---|
| Second live_trace on same folder | live_trace.py:309 refuses when chain.jsonl already has lines; chain_windows.py:136 `os.makedirs` fails first for an existing folder (FileExistsError, uncaught, no lock written) | traceback / refusal line | run returns error | use a new n (chain_windows next_n :58) | P2 | no change needed |
| Re-run item in journal | journal.py:53-54 `add` returns stored result, writes nothing if item_id is in log; reload skips repeats (:50) | `replayed: True` in result | count lines vs unique item_id | none needed | P2 | keep |
| Journal shared across windows | live_trace_v4.py:34 default dir `runs/journal`, shared unless JOURNAL_DIR set (chain_windows sets it only with --journal-dir, chain_windows.py:160) | none | none | none | P1: the sighting store will read this | yes |
| Torn last line in journal log | journal.py:47-49 `json.loads(l)` with no try: a half-written last line raises at reload (**my finding; MM3 disagreed, see MM3 runs**) | window start fails in Durable() (live_trace.py:306) | run.json state "error" if caught (live_trace.py:313) | none: manual repair of the file | P1 | yes: add a try and a repair rule |
| Concurrent appends to the journal | journal.py:59 fsync per line, but no lock (MM3-0771 Q6 = 0.01, no lock: agrees with code) | none | none | none | P2 | define one writer |
| Second slow_consolidate on same window | slow_consolidate.py:257 `makedirs(exist_ok=True)`; write() (:25) overwrites every file in place. No refusal (MM3-0774 Q3 unsure; my reading: no guard) | consolidated.json replaced; manifest rewritten | compare sha256 before and after | none; rerun gives same sha if inputs unchanged (slow_consolidate.py header, deterministic) | P1 (overwrites sealed output) | yes: refuse or version the output folder |
| "Sealed" meaning | slow_consolidate.py:20-23 `seal()`: sha256 over body without the sha256 field, written into the file; nothing reads it back to check | none | recompute sha of body | none | P2 | the plan should check sha on read |
| Two chain_windows at once | lock check chain_windows.py:132-135 and other_live_trace :51-57 run before the lock is written (:139): a gap of seconds, so two starts can both pass | two runs in one tick | two pids in `runs-live/chain-window-*.json` | one of them stops later; no fix | P2 | yes: take the lock with O_EXCL |

## Group C: resumption, HOLD, stale pages, cache

| Transition | (1) Handled | (2) Owner sees | (3) Detect | (4) Fallback | (5) | (6) |
|---|---|---|---|---|---|---|
| Resume after compaction | session_start.py:9 reads GO.md mtime and ledger lines since then; :15 reads viewer :18766; :19-22 NEEDS YOU; :27 next free round | printed briefing | `python3 kit/live/session_start.py` | none | P2 | keep as first step |
| Runner dead, lock left | chain_windows.py:47-50 `lock_holder`: pid whose cmdline lacks chain_windows.py returns None, so a new run proceeds and overwrites the lock (:139). lock file not present now (ls runs-live) | window.json stays "running" forever (no `finally` on SIGKILL; chain_windows.py:177-181 does not run) | heartbeat file older than 10 min shows stale (heartbeat.py header) | start a new window; stale lock is harmless | P2 | yes: write the lock with the window id |
| Runner dead, child still running | other_live_trace chain_windows.py:51-57 refuses any new run while a live_trace/slow_clock exists; `--stop` needs the runner (:76) so it refuses ("nothing to stop") | "refusing: a live_trace ... is already running" | `ps` for live_trace.py/slow_clock.py | kill by verified PID by hand (the rule in CLAUDE.md) | P1: no automatic path; the runner's SIGKILL does not reach children (start_new_session, chain_windows.py:97) | yes: child watchdog or pid file in the window |
| HOLD (D57, GO.md line 1) | loop_gate.py:4-9 exits 2 on keyword/cap/needs_yes; its only caller found is backlog.py:36. run_round.py has no reference to loop_gate (grep empty, mine). chain_windows.py never calls loop_gate or reads GO.md | the rule is a ledger line and GO.md text, not code | `grep -n HOLD GO.md`; a card run through loop_gate | a human stops the runner; no code refusal | P1: HOLD is not enforced in the runner | yes: put the HOLD check in chain_windows |
| "run by hand, not through the runner" | not found in GO.md or kit/live (grep, mine) | none | none | none | P2: define it | define in the plan |
| Who may lift HOLD | GO.md line 1 says owner answers; loop_permissions.json "needs_owner_yes" | none | none | none | P2 | owner answer required |
| Stale page: Engine tab | monitor_pages.py:24 rule; :37 `stale = newest > data_built + 5` for Reading gates | "STALE" line from monitor_pages.py | run it (free, read only) | rebuild order in session_start.py:27 | P2 | the new status page needs the same check |
| Stale page: status.json vs ledger | check-alignment.py writes status with ledger_last (:451 prev file) | status shows its ledger line | compare status.json ledger_last with `ledger.jsonl` last id | rerun align (no GPU) | P2 | yes: cut-over must reread |
| Cache: developments_v0.py | developments_v0.py:56 `_CACHE` is in-process only; key at :351 = (window dir, chain mtime, kp mtime, filter, seed). Code change is not in the key, but a restart clears it (mine) | none | none | restart the process | P2 | plan: per-window cache with input shas + code sha |
| Cache: raw-units.py area cache | raw-units.py:267 `_stamp` = max mtime of SLOW_FILES/CONS_FILES (:256); :288 rebuild when stamp newer. Code change is detected by mtime, not sha (mine); a `git checkout` bumps mtime and rebuilds | page builds area on first request (raw-units.py:282) | compare stamp | delete the area folder (not done here) | P2 | yes: key by input sha + code sha |

## Group D: caps, rollback, clock, atomicity

| Transition | (1) Handled | (2) Owner sees | (3) Detect | (4) Fallback | (5) | (6) |
|---|---|---|---|---|---|---|
| 60-min cap | chain_windows.py:18 CAP_S=3600; :131 duration 1..50; :161 live limit = duration+300 s; :162 live cap min(live, CAP_S-480-60); slow budget :163; consol lim ≤600 (:166-167); align ≤480 (:168); stop by verified pid (:37-46, SIGTERM then 120 s then SIGKILL) | "stopped: limit reached" (:102) | steps' `limit_s` in window.json | none beyond stop | P2 | keep; move numbers to chain_config.json |
| Slow cap | slow_clock.py:119 `min(cap, 3600)`; watchdog `os._exit(3)` at :131 after cap + 90 s | state "cap_hard_exit" in slow_run.json | slow_run.json state | none | P2 | keep |
| Hosted budget | not in these files; session_start.py prints hosted spend (D43 2.5 USD cap line) and loop_permissions.json states another number: two caps (GO.md T177 asks which governs) | session briefing | `session_start.py` | owner | P1 for any hosted step (none in the window path) | owner decides |
| MM3 budget | tools/mm3local output: `budget: $4.99 left of $5.00` (local route, reported by the tool) | in tool output | `tools/mm3local budget` (free) | stop at exit 3 (mm3 rule) | P3 | no |
| Rollback of a round | git only (mine); no revert step in chain_windows; windows are new folders, so a bad window is simply not used | none | `git log` | `git revert` of code; delete a window folder only with owner yes | P2 | define |
| Restore a sealed window | not handled: sealed output is overwritten in place (slow_consolidate.py:25) | none | none | none | P1 | yes |
| Cannot roll back: appended ledger lines | cp.mjs note appends (chain_windows.py:187) | a new line | none | a correction line (ledger rule) | P3 | no |
| Cannot roll back: sighting log (plan) | not built yet | none | none | none | P1 | design append-only with a version key |
| Clock: START/DURATION | live_trace.py:307 START = env or time.time(); DUR = min(3600, env); POLL. chain_windows sets START = epoch minus start-ago (:159) | run.json times | `date` vs run.json | none | P3 | no |
| Clock: TIME_SINCE | live_trace.py:367 epoch seconds; default now minus 7200 | none | none | none | P3 | no |
| Clock: UTC vs local | window ids are numbers (no time) (chain_windows.py:58-59); now_iso uses gmtime (:21); monitor_pages uses localtime for display (monitor_pages.py:37) | mixed in pages | none | none | P3 | pick UTC everywhere |
| Atomic writes | chain_windows.py:22-23 `atomic()`: writes fixed name `<file>.tmp` then os.replace; no fsync (not durable on power loss); same in slow_clock.py:25-26 and heartbeat.py:20 | none | none | a stray .tmp file | P2 | add fsync |
| Not atomic | live_trace.py:319 chain.jsonl appended with "a" (torn last line possible; chain_windows.py:118 tolerates it via try, mine); journal lines (fsync, but torn last line not handled, see Group B); ledger note is a subprocess call (chain_windows.py:187) | none | count lines | repair by hand | P1 for the journal | yes |
| Process death mid-write | window.json not finalised; LOCK not removed (:180 is in `finally`, not reached on SIGKILL) | heartbeat stale | heartbeat age | new run after lock check | P2 | yes |

## Env flags read (grep os.environ) — live_trace.py, live_trace_v4.py, plus the runner and the two clock scripts

| Flag | Read at | Default | Effect |
|---|---|---|---|
| PYTHONHASHSEED | live_trace.py:10-11; slow_clock.py:13 | must be "0" (else re-exec) | determinism |
| THREADS | live_trace.py:12 | 4 | OMP/MKL/OpenBLAS threads (:13) |
| CUDA_VISIBLE_DEVICES | live_trace.py:14; slow_clock.py:20 | forced "" | no GPU |
| WORLD_GPU | live_trace.py:14; slow_clock.py:20 | "0" | CPU only |
| HF_HUB_OFFLINE | slow_clock.py:20 | "1" | no download |
| ALLOW_NO_LANDING | live_trace.py:90 | unset = fail | allow a missing topic landing |
| ALLOW_NO_RERANK | live_trace.py:98, 101 | unset = fail | allow a missing re-ranker |
| JOURNAL_DIR | live_trace.py:306, 372; live_trace_v4.py:34 | runs/journal (shared) | durable journal folder |
| START | live_trace.py:307 (set by runner :159) | now | trace clock start (epoch) |
| DURATION | live_trace.py:307 (runner :159) | 3600, max 3600 | trace length |
| POLL | live_trace.py:307 (runner :159) | 15 | poll seconds |
| PAGE_DIR | live_trace.py:308 (runner :159) | demo/mockups/structure-live | window folder |
| TIME_SINCE | live_trace.py:367 | now - 7200 | timing harness only |
| TIME_IDS | live_trace.py:368 | unset | timing harness only |
| TIME_SKIP | live_trace.py:380 | 2 | timing harness only |
| LT_SLOW_CLOCK | live_trace_v4.py:25 | "1" | slow stages deferred |
| LT_V4_<FLAG> (journal, fewnerd, claims, identity, contradictions) | live_trace_v4.py:29-30 via read_flags | DEFAULT_ON journal, fewnerd True; claims, identity, contradictions False (:13) | v4 stages on/off |
| LT_V4_G4_DIR | live_trace_v4.py:41; slow_clock.py:118; slow_consolidate.py:79 | unset = window g4 folder | G4 store folder |
| LT_V4_G4_DIR / --g4-dir | slow_clock.py:118 | window g4 | same |
| KR_AREA_CACHE (raw-units, not in the two files) | simulation/raw-units.py:257 | STRUCT | cache folder |

Note: the plan wants these in one config file (chain_config.json). Read count: 19 named env vars in live_trace/v4/clocks, plus the runner's own env writes (chain_windows.py:159-160).

## MM3 runs (local reviewer only; `tools/mm3local class ...`, dry run first each time; 3 runs, the budget I was given)

| Run | Target | Gate | What MM3 said | My reading (code) |
|---|---|---|---|---|
| MM3-0766 (pilot) | chain_windows.py:31-50, 90-107, 132-139, 173-181 (lock, step, kill) | fail | goal pass .81; availability fail (Q1 .20, Q2 .88, Q3 .93); correctness fail (Q4 .19); access pass (.97, .96, .96); consensus SPLIT, escalate true | Q4 is YES by code: lock_holder (:47-50) returns None for a dead pid, so MM3's "no" is wrong. Q1 mixes two cases: a STOP-flag skip (:94-95) does stop later steps; a failed child does not (main calls every step, :165-168). So Q1 is a wording split, not a clean finding. |
| MM3-0771 | journal.py:42-60, 62-70 | fail | availability fail: Q4 .74 (torn line survives), Q5 .93, Q6 .01 (no lock) | Q4 is NO by code (journal.py:47-49 has no try): MM3 false pass. Q6 agrees (no lock). |
| MM3-0774 | slow_consolidate.py:20-25, 256-262 | fail | goal p .15; Q3 unsure .52 (overwrite guard); Q4 .97; Q5 .90; Q6 .04; scope partial .53 | Q3 is NO (no guard, :257 and :25). Q4 and Q5 agree (:260 writes manifest before os._exit). Q6 wording is ambiguous: the state field already says stopped; MM3 said no. |

Not run: no drill (the suggested `mm3 template drill`), no loop, no replay, no scan, no hosted call, no third-party reviewer. MM3-0725 and MM3-0742 were flagged "stale" by the tool (older code); I did not use them.

## Priority summary

P1 (blocks cut-over): consol rc3 at cap, with no sealed output kept; align rc3 misread as failure; missing consolidated.json silently read as {} (raw-units.py:172); HOLD not enforced in chain_windows.py; child processes orphaned after runner death; journal torn-line crash and shared default journal; overwrite of sealed slow_consolidate outputs; 0-article window behaviour (not verified); non-atomic chain.jsonl appends.
P2 (before first round): lock race at start (chain_windows.py:132-139); lock not tied to window id; window.json stays "running" after SIGKILL; stale page checks; cache keys (mtime, no sha); sealed sha not checked on read; define "run by hand"; cold start of a new ledger project; atomic() without fsync.
P3 (later): clock/timezone mix; ledger lines are append-only (correction lines only).

## Not verified

- What live_trace writes when 0 articles are ready, and what consolidate writes for 0 items (no run; read only).
- A real torn journal line (I read the code, did not reproduce).
- Whether check-alignment's rc3 is the only exit-3 case in the pages path.
- The sighting store, the chain_config.json, the new ledger project and the crosswalk do not exist yet; their behaviour is the plan's, not code.
- Whether slow_clock resume skips the ids in slow.jsonl (docstring only, slow_clock.py:10).
- Which hosted spend cap governs (T177 open, GO.md).
- "run by hand, not through the runner" is not defined in any file I read.
- Power-loss durability: fsync is only on the journal (journal.py:59).
- No window was run and no file was changed. Reports only in scratchpad.
