#!/usr/bin/env bash
# G5 (2026-12-06, [S2]): copy of plan/cutover/dry_run_cutover.sh for the path chosen (shape A, no enforce lines, no refile). Original untouched.
# dry_run_cutover.sh <contract-draft-dir> <scratch-dir>
# Rehearses the whole cut-over (both shapes) on COPIES of the research ledger. Never writes under the real
# /workspace/knowledge_pipeline/.ledger and never deletes anything (no rm; rollback = "start again from a fresh copy").
# Proves at the end that no file under the real .ledger changed (sha256 list before/after).
# Shape A and shape B both go through plan/carry-over/carry_apply.py (the same script the runbook uses): A = void markers, enforce D-lines, drop-and-refile
# of the seven stepless tasks; B = the full carry onto an empty v2 project, then --verify. The carry list is REGENERATED into the scratch dir first.
# SKIP_CARRY_B=1 skips the ~5-25 minute shape B carry (a quick run); the default runs it.
# Read-only against the real tree: `node cp.mjs check --project <real>`, ps, sha256sum, git status.
set -u
DRAFT="${1:-}"; SCR="${2:-}"
[ -n "$DRAFT" ] && [ -n "$SCR" ] || { echo "usage: $0 <contract-draft-dir> <scratch-dir>"; exit 2; }
[ -d "$DRAFT" ] || { echo "REFUSED: draft dir not found: $DRAFT"; exit 2; }
for f in journey.yaml north-star.yaml quality.yaml rules/ledger.yaml; do
  [ -f "$DRAFT/$f" ] || { echo "REFUSED: draft lacks $f"; exit 2; }
done
# resolve without creating anything first (a refused path must leave no trace)
case "$(realpath -m "$SCR")/" in
  /workspace/*) echo "REFUSED: scratch dir $(realpath -m "$SCR") is under /workspace"; exit 2;;
esac
mkdir -p "$SCR" || exit 2
SCRA="$(cd "$SCR" && pwd -P)"
case "$SCRA/" in
  /workspace/*|/workspace/) echo "REFUSED: scratch dir $SCRA is under /workspace"; exit 2;;
esac
[ -z "$(ls -A "$SCRA")" ] || { echo "REFUSED: scratch dir $SCRA is not empty (the script never deletes; give it a fresh folder)"; exit 2; }
KP=/workspace/knowledge_pipeline; REAL=$KP/.ledger
CO=/workspace/knowledge_pipeline/integration-2026-12-03/plan/carry-over      # plan/carry-over (read only; outputs go to the scratch dir)
BENCH_PID=$(ss -ltnp 2>/dev/null | grep ":18770" | grep -o "pid=[0-9]*" | head -1 | cut -d= -f2); BENCH_PID=${BENCH_PID:-0}
PASS=0; FAIL=0
ok(){ echo "  PASS: $*"; PASS=$((PASS+1)); }
bad(){ echo "  FAIL: $*"; FAIL=$((FAIL+1)); }
step(){ echo; echo "== $*"; }

step "0. Fingerprint the REAL tree before (sha256 of every file under .ledger, plus runs-live)"
( cd "$REAL" && find . -type f | LC_ALL=C sort | xargs sha256sum ) > "$SCRA/real-ledger.before.sha"
( cd "$KP/runs-live" && find . -type f | LC_ALL=C sort | xargs sha256sum ) > "$SCRA/real-runs-live.before.sha"
echo "  files under real .ledger: $(wc -l < "$SCRA/real-ledger.before.sha"); ledger.jsonl sha: $(sha256sum "$REAL/ledger.jsonl" | cut -c1-16)...; lines: $(wc -l < "$REAL/ledger.jsonl")"
echo "  bench :18770 PID $BENCH_PID before: $(ps -p $BENCH_PID -o pid=,etime= 2>/dev/null || echo 'not found')"
echo "  git status of .ledger (before): $(git -C /workspace status --porcelain -- knowledge_pipeline/.ledger | wc -l) changed paths"

step "1. Copy the ledger and the layout the viewer and kit scripts expect (copies only)"
mkdir -p "$SCRA/kp"
cp -r "$REAL" "$SCRA/kp/.ledger"
mkdir -p "$SCRA/kp/kit" "$SCRA/kp/projects/world-state/runs"
cp -r "$KP/kit/live" "$SCRA/kp/kit/live"
cp -r "$KP/runs-live" "$SCRA/kp/runs-live"
cp "$KP/runs-history.jsonl" "$SCRA/kp/runs-history.jsonl" 2>/dev/null
cp "$KP/projects/world-state/phases.json" "$SCRA/kp/projects/world-state/phases.json" 2>/dev/null
CP="$SCRA/kp/.ledger"
B=$(cd "$CP" && node cp.mjs check --project "$CP" 2>&1 | tail -1); echo "  copy baseline : $B"
R=$(cd "$CP" && node cp.mjs check --project "$REAL" 2>&1 | tail -1); echo "  real (read)   : $R"
[ "$B" = "$R" ] && ok "copy replays identically to the real ledger" || bad "copy and real differ"
echo "  (the plan text records 3066/166/69; the ledger has grown since, so later steps compare against this baseline)"

step "2. SHAPE A (in place): install the draft as contract/v2.0 in the copy, verify, release, replay"
cp -r "$DRAFT" "$CP/contract/v2.0"
[ -f "$CP/contract/v2.0/release.yaml" ] && mv "$CP/contract/v2.0/release.yaml" "$SCRA/draft-release.yaml.stashed"
( cd "$CP" && node cp.mjs versions --project "$CP" )
OUT=$(cd "$CP" && node cp.mjs release v2.0 --by dry-run --project "$CP" 2>&1); echo "  release: $OUT"
echo "$OUT" | grep -q '^released v2.0' && ok "v2.0 released in the copy" || bad "release refused"
V=$(cd "$CP" && node cp.mjs verify --project "$CP" 2>&1); echo "  verify : $V"
echo "$V" | grep -q 'contract intact' && ok "verify intact" || bad "verify refused"
A=$(cd "$CP" && node cp.mjs check --project "$CP" 2>&1 | tail -1); echo "  check  : $A"
[ "$A" = "$B" ] && ok "old ledger replays under v2.0 (0 refusals)" || bad "replay refused under v2.0"
VC=$(cd "$CP" && node cp.mjs view --project "$CP" 2>/dev/null | python3 -c 'import json,sys; d=json.load(sys.stdin); c=d.get("contract") or {}; print(c.get("version") if isinstance(c,dict) else c, "| tasks", len(d.get("tasks",[])) if isinstance(d.get("tasks"),list) else "?")' 2>&1)
echo "  view   : contract version | $VC"
echo "$VC" | grep -q 'v2.0' && ok "view reports v2.0" || bad "view does not report v2.0"
# the carry list is regenerated from the REAL ledger (read only) into the scratch dir, so a ledger that moved since the checked-in list cannot make the run stale
mkdir -p "$SCRA/carry"; python3 -I "$CO/gen_carry_list.py" --ledger "$REAL/ledger.jsonl" --out "$SCRA/carry" > "$SCRA/carry/summary.json" 2>"$SCRA/carry/gen.err" && ok "carry list generated: $(python3 -c "import json;d=json.load(open('$SCRA/carry/summary.json'));print(d['selected_rows'],'rows',d['by_class'])")" || bad "gen_carry_list.py failed: $(cat "$SCRA/carry/gen.err")"
# shape A through carry_apply: 15 field void markers, the two enforce D-lines (ids computed from the target), drop-and-refile of all stepless open tasks (incl. T148)
AO=$(python3 -I "$CO/carry_apply.py" --list "$SCRA/carry/carry_list.json" --project "$CP" --shape A  --log "$SCRA/applyA.log" 2>&1 | tail -3); echo "  carry_apply A: $AO"
echo "$AO" | grep -q 'refusals 0' && ok "shape A carry_apply wrote with 0 refusals" || bad "shape A carry_apply refused"
VA=$(python3 -I "$CO/carry_apply.py" --list "$SCRA/carry/carry_list.json" --project "$CP" --shape A  --verify 2>&1 | tail -5); echo "$VA" | sed 's/^/  /'
echo "$VA" | grep -q 'verify A PASSED' && ok "verify A: markers, enforce rule names and ids, refile all present" || bad "verify A FAILED"
# G5 (no enforce path): carry_apply must have written 0 decision lines with mode enforce
NE=$(python3 -c "import json;print(sum(1 for l in map(json.loads,open('$CP/ledger.jsonl')) if l.get('kind')=='decision' and l.get('mode')=='enforce' and l.get('id','')>'' and 0))" 2>&1); NEW_ENF=$(python3 - <<PY
import json
real=[json.loads(l) for l in open("$REAL/ledger.jsonl")]; cp=[json.loads(l) for l in open("$CP/ledger.jsonl")]
print(sum(1 for l in cp[len(real):] if l.get("kind")=="decision" and l.get("mode")=="enforce"))
PY
)
echo "  enforce decision lines written by the carry: $NEW_ENF"
[ "$NEW_ENF" = "0" ] && ok "0 decision lines with mode enforce written" || bad "$NEW_ENF enforce decision lines written"
echo "  after: $(cd "$CP" && node cp.mjs check --project "$CP" 2>&1 | tail -1)"

step "3. SHAPE B (new sibling .ledger-v2 on v2.0) in the copy"
BP="$SCRA/kp/.ledger-v2"; mkdir -p "$BP/contract"
cp "$CP/cp.mjs" "$CP/engine.mjs" "$CP/package.json" "$CP/viewer.html" "$BP/"
ln -s "$CP/node_modules" "$BP/node_modules"
cp -r "$DRAFT" "$BP/contract/v2.0"; [ -f "$BP/contract/v2.0/release.yaml" ] && mv "$BP/contract/v2.0/release.yaml" "$SCRA/draft-release-b.yaml.stashed"
: > "$BP/ledger.jsonl"
O=$(cd "$BP" && node cp.mjs release v2.0 --by dry-run --project "$BP" 2>&1); echo "  release: $O"
echo "$O" | grep -q '^released v2.0' && ok "v2.0 released in .ledger-v2 (copy)" || bad "release refused in .ledger-v2"
E=$(cd "$BP" && node cp.mjs check --project "$BP" 2>&1 | tail -1); echo "  empty replay: $E"
echo "$E" | grep -q 'ledger replays: 0 lines' && ok "empty v2 project replays" || bad "empty v2 project did not replay"
if [ "${SKIP_CARRY_B:-0}" = "1" ]; then
  echo "  (SKIP_CARRY_B=1: the shape B carry was not run)"
else
  # shape B: the full carry through the same script, then --verify (string check of every status word, ids above v1, carries before new decisions)
  BO=$(python3 -I "$CO/carry_apply.py" --list "$SCRA/carry/carry_list.json" --project "$BP" --shape B  --log "$SCRA/applyB.log" 2>&1 | tail -3); echo "  carry_apply B: $BO"
  echo "$BO" | grep -q 'refusals 0' && ok "shape B carry wrote with 0 refusals" || bad "shape B carry refused"
  VB=$(python3 -I "$CO/carry_apply.py" --list "$SCRA/carry/carry_list.json" --project "$BP" --shape B  --verify --close-step 2>&1 | tail -8); echo "$VB" | sed 's/^/  /'
  echo "$VB" | grep -q 'verify PASSED' && ok "verify B PASSED (every status word verbatim)" || bad "verify B FAILED"
  EB=$(cd "$BP" && node cp.mjs check --project "$BP" 2>&1 | tail -1); echo "  v2 replay after the carry: $EB"
  echo "$EB" | grep -q ' 0 warnings' && ok "carried v2 replays with 0 warnings" || bad "carried v2 replay has warnings or refused"
fi

step "4. Which of the 40 path-reading files can be pointed at the copy today? (grep each file)"
LIST=/tmp/claude-0/-workspace/96db5fb6-16f4-432b-9649-e38551183f22/scratchpad/ledger-path-files.txt
if [ -f "$LIST" ]; then
  ACC=0; HARD=0; FP=0
  ABS=0; REL=0; CWD=0; DATA=0; ACC=0; FP=0
  while read -r f; do
    p="/workspace/$f"
    if [ "$f" = "service.yaml" ] || [ "${f%.json}" != "$f" ]; then DATA=$((DATA+1)); echo "  config/data (viewer start line or an exported file; cannot be env-driven): $f"
    elif grep -qE 'LEDGER_PROJECT|--project' "$p" 2>/dev/null; then ACC=$((ACC+1)); echo "  accepts env/flag today          : $f"
    elif grep -E '/workspace/knowledge_pipeline"|/workspace/knowledge_pipeline/' "$p" >/dev/null 2>&1; then ABS=$((ABS+1)); echo "  HARD-CODED absolute path        : $f"
    elif grep -E '\.\./\.\./\.ledger|\.\./\.ledger' "$p" >/dev/null 2>&1; then CWD=$((CWD+1)); echo "  HARD-CODED relative to cwd      : $f"
    elif grep -E '(/|")\.ledger|\.ledger/|\.ledger"' "$p" 2>/dev/null | grep -qv 'rules\.ledger'; then REL=$((REL+1)); echo "  HARD-CODED relative to __file__ : $f"
    else FP=$((FP+1)); echo "  not a path reader (name match only): $f"; fi
  done < "$LIST"
  echo "  summary: accepts env/flag=$ACC, absolute=$ABS, relative-to-script=$REL, relative-to-cwd=$CWD, config/data=$DATA, name-match only=$FP (total $((ACC+ABS+REL+CWD+DATA+FP)))"
else echo "  (path list not found; skipped)"; fi
echo "  Files that derive ROOT from __file__ (kit/live copied into the scratch layout) CAN run on the copy:"
H=$(cd "$SCRA/kp/kit/live" && timeout 90 python3 health.py 2>&1 | tail -3); echo "  health.py (scratch layout): $H"
[ -n "$H" ] && ok "health.py ran inside the scratch layout (reads the copy's ledger.jsonl and runs-live)" || bad "health.py printed nothing"

step "5. Spare-port viewer on the copy (shape A copy), then stop it by its own verified PID"
PORT=18799
cd "$CP" && { node cp.mjs serve --port $PORT --project "$CP" > "$SCRA/viewer.log" 2>&1 & echo $! > "$SCRA/viewer.pid"; }; cd "$SCRA"
sleep 3; VP=$(cat "$SCRA/viewer.pid")
if ps -p "$VP" -o args= | grep -q 'cp.mjs serve'; then
  D=$(curl -s -m 10 "http://127.0.0.1:$PORT/data" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("contract", (d.get("contract") or {}).get("version") if isinstance(d.get("contract"),dict) else d.get("contract"), "| live rows", len(d.get("live",[])), "| history total", d.get("historyTotal"))' 2>&1)
  echo "  /data on :$PORT -> $D"
  echo "$D" | grep -q 'v2.0' && ok "viewer /data on the copy shows v2.0" || bad "viewer /data does not show v2.0"
  kill "$VP" && echo "  stopped viewer PID $VP (own child, command verified)"
else bad "viewer did not start; see $SCRA/viewer.log"; fi

step "6. ROLLBACK rehearsal (append-only: nothing is truncated; the copy is simply re-taken from the real ledger)"
cp -r "$REAL" "$SCRA/kp/.ledger-rolledback"
RB=$(cd "$SCRA/kp/.ledger-rolledback" && node cp.mjs check --project "$SCRA/kp/.ledger-rolledback" 2>&1 | tail -1); echo "  rolled-back copy: $RB"
[ "$RB" = "$R" ] && ok "rolled-back copy replays as v1.0 again, identical to real" || bad "rolled-back copy differs"
VR=$(cd "$SCRA/kp/.ledger-rolledback" && node cp.mjs versions --project "$SCRA/kp/.ledger-rolledback" 2>&1 | tr '\n' ';'); echo "  versions: $VR"
echo "  v2 lines written in the dry-run copy before rollback: $(( $(wc -l < "$CP/ledger.jsonl") - $(wc -l < "$REAL/ledger.jsonl") )) (this count goes in one v1 note in the real rollback)"

step "7. PROOF: nothing under the real tree changed"
( cd "$REAL" && find . -type f | LC_ALL=C sort | xargs sha256sum ) > "$SCRA/real-ledger.after.sha"
( cd "$KP/runs-live" && find . -type f | LC_ALL=C sort | xargs sha256sum ) > "$SCRA/real-runs-live.after.sha"
diff -q "$SCRA/real-ledger.before.sha" "$SCRA/real-ledger.after.sha" >/dev/null && ok "real .ledger: $(wc -l < "$SCRA/real-ledger.after.sha") files, sha list identical before/after" || { bad "REAL .ledger CHANGED"; diff "$SCRA/real-ledger.before.sha" "$SCRA/real-ledger.after.sha"; }
if diff -q "$SCRA/real-runs-live.before.sha" "$SCRA/real-runs-live.after.sha" >/dev/null; then echo "  (info) real runs-live identical too"; else echo "  (info) real runs-live differs: the live heartbeat writers (heartbeat.py/tick.py) rewrite it by themselves; not caused by this script (it only reads it). Changed files:"; diff "$SCRA/real-runs-live.before.sha" "$SCRA/real-runs-live.after.sha" | grep '^>' | awk '{print "     "$3}'; fi
echo "  bench :18770 PID $BENCH_PID after: $(ps -p $BENCH_PID -o pid=,etime= 2>/dev/null || echo 'not found')"
echo "  git status of .ledger (after): $(git -C /workspace status --porcelain -- knowledge_pipeline/.ledger | wc -l) changed paths"

echo; echo "RESULT: $PASS passed, $FAIL failed (scratch: $SCRA)"
[ "$FAIL" -eq 0 ]
