#!/usr/bin/env python3
"""Alignment check against the target (owner 2026-12-11). Free, no model call, read only.
    python3 align_check.py [--json]
Target = the page's north star: seven stages, claims with evidence, each part with a measured result or the words 'never measured'.
Checks (one line each, OK or DRIFT):
  1 page vs ledger      the viewer's line count equals ledger.jsonl
  2 handoff position    GO.md's newest 'ledger to L####' is within 60 lines of the ledger
  3 stale close-out     an in-progress task whose every step is closed (needs closing, or the one open step named)
  4 stage coverage      each of the seven stages has gates on the page, and how many were ever measured
  5 startable idle      the queue says something is startable while nothing is running
Exit 0 when all OK, 1 on any DRIFT. On DRIFT the loop asks MM3 (loop verb, kit/live/align_mm3.yaml) for guidance."""
import json, pathlib, re, subprocess, sys, urllib.request
W = pathlib.Path("/workspace"); L = W / "knowledge_pipeline/.ledger/ledger.jsonl"
STAGES = ["read", "understand", "extract", "connect", "knowledge", "world-state", "decision"]
out = []
def say(ok, name, text): out.append((ok, name, text))
try: d = json.loads(urllib.request.urlopen("http://127.0.0.1:18766/data", timeout=15).read())
except Exception as e:
    print(f"DRIFT  page: :18766/data does not answer ({e}); run ./service.sh start ledger-viewer"); sys.exit(1)
n = sum(1 for _ in open(L))
say(d["lines"] == n, "page vs ledger", f"page at L{d['lines']}, ledger file at L{n}")
m = re.search(r"STATUS [\d-]+ \([^)]*ledger to L(\d+)\)", (W / "GO.md").read_text())
if m: say(n - int(m.group(1)) <= 60, "handoff position", f"GO.md says L{m.group(1)}, ledger is L{n}")
else: say(False, "handoff position", "GO.md has no 'STATUS ... (ledger to L####)' line")
stale = []
for t in d["tasks"]:
    if t["status"] != "in_progress": continue
    steps = t.get("steps") or []
    openn = [s for s in steps if not (s.get("done") if isinstance(s, dict) else True)]
    if steps and not openn: stale.append(t["id"] + " (all steps closed)")
    elif len(openn) == 1: stale.append(t["id"] + " (one open step: " + (openn[0].get("text") if isinstance(openn[0], dict) else str(openn[0])) + ")")
say(not stale, "stale close-out", "; ".join(stale) or "no in-progress task is waiting only to be closed")
cov = []
for s in STAGES:
    g = [x for x in d["gates"] if x.get("stage") == s]
    meas = [x for x in g if x.get("last") and x["last"].get("pass") is not None]
    cov.append((s, len(g), len(meas)))
bad = [f"{s}: {m_} of {g} measured" for s, g, m_ in cov if g == 0 or m_ == 0]
say(not bad, "stage coverage", "; ".join(f"{s} {m_}/{g}" for s, g, m_ in cov) + (" | NONE MEASURED: " + ", ".join(bad) if bad else ""))
q = subprocess.run(["python3", str(W / "knowledge_pipeline/integration-2026-12-05/next_item.py"), "--all"], capture_output=True, text=True).stdout
run = [x for x in d["live"] if x.get("state") == "running"] if d.get("live") else []
say("NOTHING STARTABLE" in q or bool(run), "startable idle", "queue: " + (q.strip().splitlines() or ["(empty)"])[0][:90])
if "--json" in sys.argv: print(json.dumps([{"ok": o, "check": c, "text": t} for o, c, t in out]))
else:
    lines = [("OK     " if o else "DRIFT  ") + c + ": " + t for o, c, t in out]
    print("\n".join(lines))
    if "--write" in sys.argv:
        (W / "knowledge_pipeline/runs-live/align.txt").write_text("ALIGNMENT CHECK at L%d\nTarget: %s\n%s\n" % (n, d["northStar"]["statement"], "\n".join(lines)))
sys.exit(0 if all(o for o, _, _ in out) else 1)
