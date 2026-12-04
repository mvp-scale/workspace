# Cut-over runbook: research ledger to contract v2.0 (shape A or shape B)

Written 2026-12-03 by Helper E `[S?]` (Sonnet; effort digit inherited, level unknown: `~/.claude/settings.json` has no `effortLevel`). PLAN ONLY. HOLD D57 (research ledger L3037, `/workspace/GO.md` line 1) stands: nothing in this file was run against the real ledger. The only things run were the dry-run script (section 8) on COPIES, and read verbs (`check`) on the real project.

Evidence key. `L####` = line of `/workspace/knowledge_pipeline/.ledger/ledger.jsonl` (`sed -n 'NNNNp'`). `file:line` = a file I opened. `(mine)` = my reading. `(guess)` = a made-up number. "The ledger kit" = `cp.mjs` + `engine.mjs` in `.ledger/`. "Project" = a folder with `contract/v<n>/` and `ledger.jsonl`, driven by `node cp.mjs <verb> --project <dir>` (`cp.mjs:298-299`).

Terms. **Shape A** = release contract v2.0 inside the existing `.ledger/`; ids continue (highest today are D57 and T181; I-pre writes the owner's decisions as D58-D62, so the next decision is D63 and the next task T182; `node cp.mjs view`). **Shape B** = a new sibling project `knowledge_pipeline/.ledger-v2/` on v2.0; v1 (`.ledger/`) frozen; carried lines re-recorded by script; new ids start above v1's highest. **Writer** = any program or session that appends to `ledger.jsonl` or rewrites a file the viewer reads. **Quiesce** = make sure no writer is active. **Release** = `node cp.mjs release v2.0 --by <owner>`: fingerprints every file of the folder with sha256 and locks it; a released version is never edited (`cp.mjs:56-64`, `AGENTS.md` "Release a new contract version").

Who decides. The owner chooses the shape (decision 1) and says "release" (the release is the owner's word, `.ledger/AGENTS.md` rule 2). Everything below that says OWNER-YES needs that yes written in chat before the command runs. Switch: set `SHAPE=A` or `SHAPE=B` in your shell and follow only the sections marked for it. If the owner has not answered decision 1, nothing moves.

```bash
export KP=/workspace/knowledge_pipeline
export SHAPE=A            # or B: the owner's decision 1; never choose it yourself
export STAMP=$(date -u +%Y%m%dT%H%M%SZ)
export PLAN=$KP/integration-2026-12-03/plan
```

---

## 1. Pre-conditions (all must be true; each has a command)

| # | Condition | Command | Pass looks like |
|---|---|---|---|
| P1 | Owner decisions 1-5 signed as D-lines (task I-pre, `ledger-task-list.yaml`) | list the last decision lines: `python3 -c "import json; r=[x for x in map(json.loads,open('$KP/.ledger/ledger.jsonl')) if x['kind']=='decision']; [print(x['decision'], x['text'][:110]) for x in r[-8:]]"` | five decision ids after D57, each text quoting the owner (shape, north star, engine consumption, HOLD scope, two-ledger rule) |
| P2 | HOLD scope written (decision 4): which rounds may run, and the sighting-log path | the same listing as P1, plus `sed -n '1p' /workspace/GO.md` | one decision text names the HOLD scope and the log path; GO.md line 1 no longer says only "wait" (if it does, the cut-over waits) |
| P3 | The v2.0 draft folder is complete and lint-clean (the content lint, not the crosswalk check) | `python3 -I $PLAN/lint/lint.py $PLAN/contract-v2.0-draft` and `python3 -I $PLAN/check_ids.py` (the three id spaces join); `python3 -I $PLAN/crosswalk/K01_check.py` is a separate crosswalk check | lint prints `LINT PASS` (exit 0) and check_ids prints `IDS OK`; dry run RESULT line has 0 failed. Output of the final run is quoted in `scratchpad/plan-work/H-fix-report.md` |
| P12 | The carry list is regenerated AFTER I-pre (the list is a snapshot of v1: I-pre adds D58-D62, so a list made before it is stale) | `python3 -I $PLAN/carry-over/gen_carry_list.py` (reads the ledger read-only) then `python3 -I -c "import json;print(json.load(open('$PLAN/carry-over/carry_list.json'))['summary']['highest_ids'])"` | `'decision': 'D62'`; carry_apply refuses a list whose source sha no longer matches (`the list is STALE`) |
| P4 | Owner has read and signed the north-star words and the `decision-switches.yaml` choices | the same listing as P1; and `grep -c DRAFT $PLAN/contract-v2.0-draft/north-star.yaml` | a decision text cites the north star; the DRAFT marker count is 0 in the folder that will be released (owner removes it) |
| P5 | Backup of the whole ledger project outside the tree's git churn | `mkdir -p /workspace/data/backups && cp -r $KP/.ledger /workspace/data/backups/ledger-$STAMP && sha256sum $KP/.ledger/ledger.jsonl \| tee /workspace/data/backups/ledger-$STAMP.sha` | the sha file exists; `/workspace/data/` is git-ignored (CLAUDE.md layout) |
| P6 | Fingerprint of the real tree (the proof list for "nothing changed by accident") | `cd $KP/.ledger && find . -type f \| LC_ALL=C sort \| xargs sha256sum > /workspace/data/backups/ledger-$STAMP.files.sha` | 262 files listed at the time of writing (dry run section 0) |
| P7 | `git status` clean except the known churn files | `git -C /workspace status --porcelain \| grep -vE 'runs-live/\|training/training.json\|mockups/trainer/live.json\|integration-2026-12-03/'` | prints nothing (the files in the opening snapshot: `GO.md`, `trainer/live.json`, four `runs-live/*.json`, `training.json`, the untracked integration folder) |
| P8 | Baseline replay | `cd $KP/.ledger && node cp.mjs check` | `ledger replays: 3066 lines, 166 tasks, 69 warnings` (plus any lines appended since; write the real numbers in the change note) |
| P9 | Bench and viewer untouched | `ps -p 2912166 -o pid=,etime=` (bench :18770); `ps -p 540433 -o args=` (viewer :18766) | both alive; PIDs written down |
| P10 | Dry run passed on the FINAL draft | `$PLAN/cutover/dry_run_cutover.sh $PLAN/contract-v2.0-draft /tmp/dry-$STAMP` | `RESULT: N passed, 0 failed`; `real .ledger ... identical` |
| P11 | Local reviewer verdict on the runbook and, for shape B, the carry script | `/workspace/tools/mm3local view MM3-0795 MM3-0796` (this runbook's runs; re-run on the final text) and read each log line | `baseURL http://127.0.0.1:8018`, `costUsd None`; every `gate: fail` category has a recorded fix or a recorded reason |

If any row fails: stop, record a note, route it. Do not "fix and continue".

---

## 2. Quiesce (both shapes; OWNER-YES for every stop)

Why: writers keep appending or rewriting while the contract changes, which tears the Live tab and, under shape B, appends to a frozen ledger (review edge 14, plan §4.7 edges 14, 18).

Writers to account for (verified by reading the files; PIDs from this run, re-check them at cut-over):

| Writer | What it writes | How to find it | Stop (OWNER-YES, by verified PID only) |
|---|---|---|---|
| `kit/live/poll_live.py --every 180` (poller) | `runs-live/*.json`, calls `tick.py`, `health.py`, `sweep.py`, `backlog.py` | `pgrep -af poll_live.py` (PID 49810 at writing; `kit/live/poller.pid` says 85033: STALE, trust `ps`) | `ps -p <PID> -o args=` shows `poll_live.py`; then `kill <PID>` |
| `kit/live/tick.py` / `heartbeat.py` (called by the poller and by every round) | `runs-live/*.json`, `runs-history.jsonl`, `training/training.json` | `pgrep -af 'tick.py\|heartbeat.py'` | they exit by themselves once the poller is stopped; wait, then re-check |
| `kit/live/chain_windows.py` | `runs-live/*`, ledger notes through `cp.mjs` | `pgrep -af chain_windows` and its child `live_trace`/`slow_clock` (a dead runner leaves children, plan §4.2) | `chain_windows.py --stop` if the runner is alive; else verified-PID kill of the child |
| `kit/live/run_round.py`, `backlog.py` | PREDICTION/SCORE notes | `pgrep -af 'run_round\|backlog'`; the queue switch is the file `kit/live/backlog.enabled` | `mv kit/live/backlog.enabled kit/live/backlog.enabled.off` (a move, not a delete); put it back after |
| `ledger_sync.py`, `engine_history.py`, `gates_auto.py`, `score_version.py`, `build_expert*.py`, `loop_driver.py`, `field_check_run.py` | ledger lines via `node cp.mjs ...` | `pgrep -af 'cp.mjs'` and `pgrep -af 'ledger_sync\|gates_auto\|score_version'` | wait until they finish; none runs by itself except through the poller |
| Agent sessions (this session, forks, helpers) | notes, verdicts | the owner and the captain | no agent writes a ledger line between "quiesce start" and "quiesce end" |

NEVER: the bench `simulation/server.py` on :18770 (PID 2912166 at writing); the demo console :8100; Clef :8018. They do not write the ledger and are not part of the cut-over.

Commands:

```bash
cd $KP
# 1. who is running (read only)
pgrep -af 'poll_live|tick.py|heartbeat|chain_windows|run_round|backlog|cp.mjs|ledger_sync' | grep -v pgrep
# 2. last ledger line and its time: it must stay the same for 10 minutes before you continue
tail -n1 .ledger/ledger.jsonl | python3 -c 'import json,sys; d=json.loads(sys.stdin.read()); print(d["id"], d["ts"])'
# 3. stop the poller (OWNER-YES) by verified PID
PID=$(pgrep -f 'poll_live.py --every' | head -1); ps -p "$PID" -o args= ; kill "$PID"
# 4. queue off (OWNER-YES)
mv kit/live/backlog.enabled kit/live/backlog.enabled.off
# 5. confirm quiet
sleep 60; pgrep -af 'poll_live|tick.py|chain_windows|run_round' | grep -v pgrep; echo "writers left: $?"   # grep exit 1 = none left
# 6. bench still up
ps -p 2912166 -o pid=,etime=
```

Resume (after section 7 verification): `mv kit/live/backlog.enabled.off kit/live/backlog.enabled`; start the poller the way the owner starts it today (its command line is `python3 -I poll_live.py --every 180` from `kit/live/`; OWNER-YES). Do not restart the viewer or services with `./service.sh up/reset/down`; only `./service.sh start ledger-viewer` (shape B, OWNER-YES).

---

## 3. The contract step (both shapes; the target project differs)

Target: `TARGET=$KP/.ledger` for shape A, `TARGET=$KP/.ledger-v2` for shape B (created in section 5).

```bash
# A: contract folder goes into the live project. B: do section 5 steps 1-2 first, then run this with TARGET=.ledger-v2
export TARGET=$KP/.ledger                      # shape B: $KP/.ledger-v2
cd $TARGET
cp -r $PLAN/contract-v2.0-draft contract/v2.0
test ! -e contract/v2.0/release.yaml && echo "unreleased copy ok"      # a draft must not carry a release record
node ../.ledger/cp.mjs verify --project $TARGET      # expect: contract intact: v1.0   (v2.0 not yet released)
node ../.ledger/cp.mjs versions --project $TARGET    # expect: v1.0 released ...; v2.0 not released
node ../.ledger/cp.mjs check --project $TARGET       # expect the P8 line unchanged (an unreleased folder changes nothing)
# THE OWNER'S WORD (shape A: readers move to v2.0 at once, `cp.mjs` reads the newest released version on every request):
node ../.ledger/cp.mjs release v2.0 --by <owner-name> --open "<anything knowingly unfinished, from the owner>" --project $TARGET
node ../.ledger/cp.mjs verify --project $TARGET      # expect: contract intact: v1.0, v2.0
node ../.ledger/cp.mjs check --project $TARGET       # shape A expect: same line count as P8, 0 refusals
```

If `check` refuses after release (a v1 id missing from v2.0: observed form `refused: line 1188: unknown-space`, plan §4.7 edge 1): the release record is already written and a released version is never edited. Do NOT edit v2.0. Roll back with section 6 and write a v2.1 draft. This is why P3 and P10 must pass first.

---

## 4. SHAPE A steps (in place, ids continue)

Requires: sections 1, 2 and 3 done in that order (pre-conditions pass, writers quiet, v2.0 released in `.ledger`).

Pre: sections 1-3 done. Each command writes ledger lines; every one needs a recorded owner decision, `--who <letter><digit-or-?> ` per the v2 `who` rule, and an evidence ref.

ONE script writes everything below, so the void markers, the enforce decisions and the refile are made one way (the same way `--shape A --verify` checks them). The old hand-typed `note T148 "VOID MARKER..."` lines are gone: a plain note cannot carry the `withdraws:` / `supersedes:` + `by:` fields (the `note` verb cannot set extra fields), so the script writes them through `append_marker.mjs`, which uses the kit's own `append()`.

```bash
cd $PLAN/carry-over
python3 -I gen_carry_list.py                         # P12: regenerate after I-pre (reads .ledger read-only; writes carry_list.json/.csv here)
# Rehearse first on a COPY (never skip): same flags, a copy of the live project as --project
python3 -I carry_apply.py --project <copy of $KP/.ledger> --shape A --with-enforce --refile all --print-only      # prints every command; writes nothing
# OWNER-YES, then the real write (the script refuses a real ledger unless told, twice):
export CARRY_OWNER_YES="<the owner's quoted yes, with date>"
python3 -I carry_apply.py --project $KP/.ledger --allow-real-ledger --shape A --with-enforce --refile all --log /workspace/data/backups/carry-A-$STAMP.log
python3 -I carry_apply.py --project $KP/.ledger --allow-real-ledger --shape A --with-enforce --refile all --verify
```

What it writes, in this order (all with `--who S?` unless `--who` is given; the numbers are the L3066 ledger, they are recomputed from the list):
1. 15 void markers: notes with `withdraws:` or `supersedes:` and `by:` fields (L2442 withdrawn by L2446; L3031 and L3035 superseded by L3059, replaced by L3036; 12 more, `void_review.json`). One mechanism: the runbook has no second one.
2. Two enforce decisions, ids computed at run time as (highest `D` in the target ledger) + 1 and + 2: after I-pre that is **D63 `no-acceptance` enforce** and **D64 `no-steps` enforce**, each citing the warning lines L2823, L2826, L2829 (the first warnings on three separate tasks). The ids are never typed by hand: `D1`/`D2` would be refused as `settled` (engine.mjs:223).
3. Drop-and-refile of the SEVEN stepless open tasks: T148 (in progress, 0 steps, 0 acceptance), T171, T173, T175, T176, T177, T178 (blocked). Each gets one `drop` line and one new task with acceptance and 2-4 steps (T148's are marked `[AUTHORED by carry_apply, restate with the owner]`); the refile ids are T182-T187 for the six asks (in task order) and T190 for T148 (T188/T189 are reserved for T179/T180, which have steps and stay). T171 and T175 were moot as working defaults (D57 V5): after the carry the owner may close them with a note; the script does not decide that.

`--verify` prints `verify A PASSED` only when: the first 3,066 (+5 after I-pre) lines are byte-identical to v1; all 15 markers exist with the right fields; the enforce decisions have the right rule names, `enforce` mode and the computed ids; and every refiled task was dropped and has a new task with steps and acceptance.

Observed on a copy (dry run, see `scratchpad/plan-work/H-fix-report.md`): after D64 a `start` on any of the seven un-refiled tasks is refused (`no-steps: T173 starts with no steps`), which is why the refile is part of this step. `done` is allowed only from in_progress; `needs` must name an existing task id.

Finish: `node cp.mjs check` (expect the P8 line plus the lines you appended, 0 refusals) and go to section 7.

---

## 5. SHAPE B steps (new sibling project, v1 frozen)

Requires: sections 1 and 2 done; round I3b (LEDGER_PROJECT in the 33 files) and I3c (freeze guard) built and reviewed; the carry script present and dry-run (round I2). Section 3 is run inside step B2 with `TARGET=$KP/.ledger-v2`.

All commands below are for `SHAPE=B`. Order matters: carries first, new ids start above v1's highest (`engine.mjs:221-223` refuses a carried old id after a new line with that id).

```bash
cd $KP
# B1. Create the sibling project (viewer reads ../runs-live etc. relative to the project, so it must sit next to .ledger, cp.mjs:249-287)
mkdir -p .ledger-v2/contract && : > .ledger-v2/ledger.jsonl
# the kit stays in .ledger (cp.mjs, engine.mjs, viewer.html are shared; --project selects the data). Do NOT copy cp.mjs: two kits drift.
# B2. Contract step (section 3) with TARGET=$KP/.ledger-v2, including the release (the owner's word)
# B3. Carry-over by script (plan/carry-over/carry_apply.py; flags verified by --help and by the dry run on a copy, H-fix-report.md)
python3 -I $PLAN/carry-over/gen_carry_list.py                  # P12: regenerate after I-pre; refused if stale
python3 -I $PLAN/carry-over/carry_apply.py --project <scratch copy of the EMPTY v2 project> --kit $KP/.ledger --shape B --with-enforce --print-only     # prints the plan; writes nothing
export CARRY_OWNER_YES="<the owner's quoted yes, with date>"
python3 -I $PLAN/carry-over/carry_apply.py --project $KP/.ledger-v2 --allow-real-ledger --kit $KP/.ledger --shape B --with-enforce --log /workspace/data/backups/carry-B-$STAMP.log   # OWNER-YES: writes carried lines; about 25 min, run in chunks if the list grows (one-hour cap)
python3 -I $PLAN/carry-over/carry_apply.py --project $KP/.ledger-v2 --kit $KP/.ledger --shape B --with-enforce --verify --close-step      # string check of every status word; the trace is <project>/carry-trace.json
node $KP/.ledger/cp.mjs check --project $KP/.ledger-v2      # expect 0 refusals; compare counts to V4 in the validation plan
# B4. New ids start above v1's highest: after I-pre the carried D-lines include D58-D62, so the first NEW decisions (the enforce pair) are D63 and D64, computed by the script from the v1 source at run time; first new task T182 (the carry-over task)
# B5. Path switch: LEDGER_PROJECT read in the 33 files that hard-code the path (section 8.3 lists them; round I3 makes the change, reviewed, BEFORE the cut-over)
#     pattern in each Python file:   LEDGER = pathlib.Path(os.environ.get("LEDGER_PROJECT", str(ROOT / ".ledger")))
#     in shell:                      ${LEDGER_PROJECT:-../../.ledger}
#     Then, for every long-lived process started from a shell, the variable is set where it starts (service.yaml env or the poller's launch line). Python scripts run by hand: `export LEDGER_PROJECT=$KP/.ledger-v2`.
export LEDGER_PROJECT=$KP/.ledger-v2
# B6. Code-level freeze on v1: kit change in engine.mjs append(): refuse when <project>/frozen.yaml exists (plan §4.7 edge 14; I3b). Then:
printf 'frozen: true\nby: <owner>\non: %s\nreason: "contract v2.0 cut-over, shape B; the live record is .ledger-v2; read with cp.mjs --project"\n' "$(date -u +%F)" > $KP/.ledger/frozen.yaml
cd $KP/.ledger && node cp.mjs note T148 --who <who> "this line must be REFUSED once the guard is in"     # expect: refused: project is frozen
# Belt-and-braces ONLY if the guard cannot ship: `chattr +i $KP/.ledger/ledger.jsonl` (immutable). Note: we run as root, so `chmod a-w` does NOT stop root; check `lsattr` first (file system may not support it). The code guard is the authority; `chattr -i` is the undo.
# B7. Viewer on the new project (OWNER-YES; the viewer is service 'ledger-viewer' PID 540433):
#     edit service.yaml (ledger-viewer entry, lines 185-196): keep cwd knowledge_pipeline/.ledger, cmd: [node, cp.mjs, serve, --port, "${port}", --project, ../.ledger-v2]
cd /workspace && ./service.sh start ledger-viewer      # only with the owner's yes; confirm the PID changed and :18766/data shows v2.0
```
Count and record: `wc -l $KP/.ledger-v2/ledger.jsonl` (carried + new).

---

## 6. ROLLBACK (exact steps per shape; nothing is ever truncated)

Requires: section 2 (quiesce) done first. Every process stop in this section follows the verified-PID rule of section 2: `ps -p <PID> -o args=` shows the expected command, then `kill <PID>`, only with the owner's yes; never `pkill`, never the bench :18770.

Principle: the ledger is append-only (`AGENTS.md` rule 1; `engine.mjs` hash-chains each line). A released contract version is never edited or un-released. So rollback is never "delete lines". It is "stop reading the new thing, and write one note that says so".

### 6A. Shape A rollback

Plain statement (G §3.4): this is a RESTORE FROM BACKUP. The live `ledger.jsonl` is made shorter (the lines appended after the release are taken out of it) and those removed lines are kept, unmodified, in a side file whose path is written into the one rollback note. It is not an edit of any line, but it does shorten the live file, so it needs the owner's yes and the P5 sha check.

What cannot be undone by design: `contract/v2.0/release.yaml` and every line appended after the release stay as history (`cp.mjs:59`: "a change is a new version, never an edit").

1. Quiesce (section 2).
2. Move the contract folder out of the reader's way (git-tracked; `contract/` is tracked, plan H6): `cd $KP/.ledger && git -C /workspace checkout -- knowledge_pipeline/.ledger/contract` restores tracked files only; v2.0 is untracked until committed, so `mv contract/v2.0 /workspace/data/backups/contract-v2.0-rolledback-$STAMP`. If v2.0 was already COMMITTED, `git -C /workspace revert <the commit>` (needs the owner's yes; commit only when asked).
3. Now `node cp.mjs check` must replay with v1.0 as the newest released version. Expected failure: any line appended after the release that names an id only v2.0 defines (a new component or gate id) is refused (`unknown-...`). If it refuses, the ledger is NOT truncated: restore the pre-cut-over file and keep the new lines in a side file:
   `cp $KP/.ledger/ledger.jsonl /workspace/data/backups/ledger-after-cutover-$STAMP.jsonl` then `cp /workspace/data/backups/ledger-$STAMP/ledger.jsonl $KP/.ledger/ledger.jsonl` ONLY with the owner's yes, as it overwrites. Check `sha256sum` equals the P5 file.
   This is a restore from backup, not a truncation of the live history: the after-cutover lines are kept in the side file. Say so in a note.
4. One note at the end: `node cp.mjs note T148 --who <who> "ROLLBACK of contract v2.0 (shape A) at <time>: <N> lines were appended after the release (L<a>-L<b>); kept in <side file or still in ledger>; reason: <...>. v2.0 stays unreleased/removed from the readers; the next attempt is v2.1."`
5. Verify (section 7 checks, with v1.0 expected).

### 6B. Shape B rollback

1. Quiesce.
2. Env back: `export LEDGER_PROJECT=$KP/.ledger` (and in every launch line where you set it); the default in the 33 files already is `.ledger`, so unset the variable.
3. Remove the freeze: `mv $KP/.ledger/frozen.yaml /workspace/data/backups/frozen-$STAMP.yaml` (a move); if `chattr +i` was used: `chattr -i $KP/.ledger/ledger.jsonl`.
4. Viewer back: revert the `service.yaml` ledger-viewer entry (`git -C /workspace checkout -- service.yaml` if that was the only change, else edit by hand) and `./service.sh start ledger-viewer` (OWNER-YES).
5. Record the v2 count in v1 as ONE note: `N=$(wc -l < $KP/.ledger-v2/ledger.jsonl); cd $KP/.ledger && node cp.mjs note T148 --who <who> "ROLLBACK of shape B at <time>: .ledger-v2 holds $N lines (kept at knowledge_pipeline/.ledger-v2, unmodified, not deleted); v1 is live again; decisions made in v2 and not in v1: <list of D-ids, or none>"`. Lines written in v2 are NOT silently lost: they stay in `.ledger-v2/` and the count is in v1.
6. Proof: sha256 of every file under `.ledger/` except the one new note's `ledger.jsonl` equals the P6 list; `node cp.mjs check` = the P8 line + 1.

---

## 7. Verification (after the cut-over, both shapes)

| # | Check | Command | Expect |
|---|---|---|---|
| V1 | Replay | `node $KP/.ledger/cp.mjs check --project $LEDGER` (A: `$KP/.ledger`; B: `$KP/.ledger-v2`) | A: P8 count + lines added, 0 refusals. B: carried + new, 0 refusals |
| V2 | Contract in force | `node cp.mjs view --project $LEDGER \| python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["contract"])'` | version `v2.0` |
| V3 | Viewer `/data` counts vs before | `curl -s http://127.0.0.1:18766/data \| python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["counts"], d["lines"], len(d["tasks"]))'` | A: counts >= before, tasks 166 + refiled; B: carried counts equal the carry list (V4) |
| V4 | Side files exist (a wrong path shows blank tabs, `cp.mjs:251,:258,:266`) | `curl -s :18766/data \| python3 -c '... print(len(d["live"]), d["historyTotal"], len(d["phases"]))'` and `curl -s :18766/training \| head -c 80` | non-zero live rows once the poller is back; `historyTotal` equals `wc -l $KP/runs-history.jsonl`; training JSON returns data |
| V5 | Re-asked items surface | `python3 $KP/kit/live/session_start.py` | prints the re-asked NEEDS YOU items (T176, T177 text, T178, T179 asks) under their NEW task ids |
| V6 | Live tab still shows runs-live | open nothing; `curl -s :18766/data \| python3 -c '... [r.get("job") for r in d["live"]]'` | the same jobs as `ls $KP/runs-live` |
| V7 | Gates | `python3 $KP/kit/live/contract_check.py` (A reads the real path) ; `python3 $KP/kit/live/pipeline_check.py` ; `python3 $KP/kit/live/health.py` | no new FAIL against the pre-cut-over run you saved; contract_check's D55 flag cleared only if A7 was signed |
| V8 | Bench unchanged | `ps -p 2912166 -o pid=,etime=` | same PID, etime grown |
| V9 | No stray writes | `git -C /workspace status --porcelain` | only the files this cut-over meant to write |
| V10 | Shape B only: v1 refuses appends. RUN ON A COPY of the frozen v1 (never the real file: a broken guard would leave a junk line for good, G §3.4): `cp -r $KP/.ledger $SCR/v10-copy && cd $SCR/v10-copy && node cp.mjs note T148 --who x "should refuse" --project $SCR/v10-copy` | `refused:` and `wc -l $SCR/v10-copy/ledger.jsonl` unchanged; then the real file: `sha256sum $KP/.ledger/ledger.jsonl` equals the P5 value |

Then resume writers (section 2 "Resume"), and write the closing note citing every V-row result.

---

## 8. DRY RUN (copies only; script `plan/cutover/dry_run_cutover.sh`)

```bash
$PLAN/cutover/dry_run_cutover.sh <contract-draft-dir> <scratch-dir>
# e.g.  $PLAN/cutover/dry_run_cutover.sh $PLAN/contract-v2.0-draft /tmp/dry-$STAMP
```
Rules built into the script: it REFUSES a scratch dir under `/workspace` (resolved with `realpath -m`, so `..` and symlinks do not slip through; a refused path creates nothing); it REFUSES a non-empty scratch dir; it never deletes anything (no `rm`); it stops its own spare-port viewer by that child's PID after checking the command line; it uses port 18799, never 18766 or 18770. It reads the real tree only to copy it and to run `node cp.mjs check --project <real>`; the last step compares sha256 lists of every file under the real `.ledger/` (262 files) before and after.

### 8.1 What it does (steps 0-7)
0 fingerprint the real tree; 1 copy `.ledger` + `kit/live` + `runs-live` + `runs-history.jsonl` + `phases.json` into a scratch layout and prove the copy replays like the real one; 2 SHAPE A: install the draft as `contract/v2.0`, `verify`, `release --by dry-run`, `check`, `view`, then `carry_apply.py --shape A --with-enforce --refile all` (15 field void markers, the two enforce D-lines, drop-and-refile of the seven stepless tasks incl. T148) and `--verify`, a refused stepless task, a refused restart of a dropped task; 3 SHAPE B: empty `.ledger-v2` with the draft released, empty replay, then `carry_apply.py --shape B --with-enforce` (the full carry) and `--verify --close-step` (set `SKIP_CARRY_B=1` to skip this 5-25 minute part); the carry list is regenerated into the scratch dir first; 4 classify the 40 path files and run `health.py` inside the scratch layout; 5 viewer on the copy at :18799, `/data` shows v2.0, stop by PID; 6 rollback rehearsal (a fresh copy of the real ledger replays as v1.0; the count of v2 lines is printed); 7 proof the real tree is byte-identical, bench PID unchanged.

### 8.2 Output, verbatim (structural stand-in: a copy of contract/v1.0 installed as v2.0; run at the time of writing)

```
RESULT: 17 passed, 0 failed
```
Full log, with every line: `/tmp/claude-0/-workspace/96db5fb6-16f4-432b-9649-e38551183f22/scratchpad/plan-work/E-dryrun-standin-output.txt` (quoted in the report `E-tasks-runbook-report.md`). A second run on Helper B's draft AS IT STOOD at 18:58 UTC (21 files, still being written) also gave `RESULT: 17 passed, 0 failed` (`E-dryrun-realdraft-output.txt`). The captain must re-run on the final draft (P10).

### 8.3 Which of the 40 files accept a path today (grep of each file; approximate, I3 regenerates it by reading each file)

| Class | Count | Files |
|---|---|---|
| Accepts `--project` | 1 | `.ledger/cp.mjs` (the only one; 0 of 40 read `LEDGER_PROJECT`) |
| Hard-coded ABSOLUTE `/workspace/knowledge_pipeline/...` (cannot run on a copy at all) | 10 | `kit/live/backfill_live.py`, `contract_check.py`, `ledger_pairs.py`, `loop_beat.py`, `monitor_pages.py`, `needs_you_audit.py`, `note_guard.py`, `session_start.py` (`W = pathlib.Path("/workspace/knowledge_pipeline")`, line 3); `projects/world-state/gates_heads.py`, `router_test.py`* |
| Hard-coded relative to `__file__` (follow the copy when the whole folder layout is copied) | 20 | `kit/live/backlog.py`, `chain_windows.py`, `health.py`, `pipeline_check.py`, `retro.py`, `run_round.py`, `sweep.py`; `projects/world-state/audit_pipeline.py`, `build_expert.py`, `build_expert2.py`, `build_expert3.py`, `build_expert31.py`, `engine_history.py`**, `gates_auto.py`, `ledger_sync.py`, `loop_driver.py`, `p6_pilot.py`, `score_version.py`, `validate/validate_phase.py`; `simulation/check-alignment.py` |
| Hard-coded relative to the current directory (`../../.ledger`; need `cd` into a copy of `projects/world-state`) | 3 | `projects/world-state/field_check_run.py`, `ood_check.py`, `verify_t1.sh` |
| Data or config, not a reader | 2 | `demo/mockups/trainer/ledger.json` (an export of the MAIN ledger text), `service.yaml` (the viewer start line, lines 185-196) |
| Name match only (`self.ledger`, `rules.ledger`, `args.ledger`: not a path) | 4 | `projects/world-state/raw_core.py`, `simulation/raw-units.py`, `tools/kaggle/runs.py`, `tools/mm3-scope/files/jevbench__jevbench__cli.py` |

(The one that accepts a flag, `cp.mjs`, is the first row: 1 + 10 + 20 + 3 + 2 + 4 = 40, the script's own summary line.)

`*` router_test.py reads `../../.ledger/ledger.jsonl` (cwd-relative, `router_test.py:27`) but also holds an absolute path elsewhere, so the grep files it as absolute; either way it cannot follow a copy. `**` engine_history.py defines `H0 = pathlib.Path(".").resolve()` (`engine_history.py:7`), so it follows the current directory. The one I exercised: `health.py` inside the scratch layout (it printed `ACTIVE: no job running; ...` using the copy's `ledger.jsonl` and `runs-live`; it also made two read-only HTTP calls to live services).

So: only `cp.mjs` can be dry-run against a copy by an argument today; 20 scripts can be run on a copy only by copying the whole `knowledge_pipeline` layout (the script copies `kit/live`); the 10 absolute-path files and the 3 cwd-relative files cannot be dry-run against a copy without the round-I3 change (`LEDGER_PROJECT`).

### 8.4 What the dry run proves
- Mechanics: the copy of the real ledger, with a v2.0 folder released in it, replays all 3,066 lines with 0 refusals; `verify` is intact; `view` reports v2.0; the viewer serves `/data` with v2.0 on a spare port; a fresh project on v2.0 replays empty and accepts its first task at T182.
- Day-one rules: after the two D-lines a task without acceptance is refused; the seven stepless tasks are dropped and refiled by the script and `verify A` passes (markers, rule names, ids, refile); a dropped task cannot be restarted.
- Rollback mechanics: a fresh copy of the untouched ledger replays as v1.0 with the same counts, and the number of lines the dry run wrote is printed.
- Containment: the sha256 list of all 262 files under the real `.ledger/` is identical before and after; the bench PID is unchanged; `git status` of `.ledger/` shows 0 changed paths.

### 8.5 What it does NOT prove
- Content of the contract. A stand-in (or any superset) replays by kit design, so "0 refusals" cannot fail for a superset (val-opus-review §4 "V1 cannot fail"); the content lint (every gate has a `truth_source`, every component a card file; `plan/lint/lint.py`) is a separate test (round I1, pre-condition P3) and is not run by the script.
- The 33 files I did not run on a copy: 10 absolute and 3 cwd-relative cannot be (without round I3), and 19 of the 20 relative-to-`__file__` files could be but were not executed. All are classified by grep, not run. V9 of the plan needs round I3 first.
- The code-level freeze (a kit change that does not exist yet). Shape B's carry IS run now (`carry_apply.py --shape B` then `--verify`), unless `SKIP_CARRY_B=1`; it does not run the freeze guard.
- Live behaviour: a writer that appends to the real ledger during the cut-over, the poller restart, the real viewer restart (`./service.sh start ledger-viewer`), `service.yaml` edits, the Live tab on :18766, the engine and the bench.
- That the owner's wording of the contract is right. The runbook moves bytes; it does not judge words.

### 8.6 Cost
0 USD. No GPU. The script runs about 8 seconds of CPU (guess; measured wall time 7 s). No hosted call; the MM3 checks below use local Clef (:8018).
