#!/usr/bin/env python3
"""Receipts: recompute every status claim from files and live data. Counts only, no article text.
Run: /models/embed-zs python or system python3. Writes receipts-2026-12-08.md next to the register."""
import json, subprocess, re, glob, os, urllib.request, collections, datetime
KP = "/workspace/knowledge_pipeline"; LED = f"{KP}/.ledger/ledger.jsonl"
OUT = f"{KP}/integration-2026-12-05/receipts-2026-12-08.md"
rows = []
def add(n, claim, value, receipt): rows.append((n, claim, str(value), receipt))
def get(path):
    return json.load(urllib.request.urlopen("http://localhost:18766" + path, timeout=20))
lines = open(LED).read().splitlines()
L = {i + 1: json.loads(l) for i, l in enumerate(lines)}
D = get("/data"); O = get("/ops")
# A process
st = collections.Counter(t["status"] for t in D["tasks"])
add("A1", "ledger length (lines)", len(lines), "wc -l ledger.jsonl")
add("A2", "tasks by status", dict(st), "GET /data tasks[].status")
add("A3", "in progress", [t["id"] for t in D["tasks"] if t["status"] == "in_progress"], "GET /data")
add("A4", "blocked", [t["id"] for t in D["tasks"] if t["status"] == "blocked"], "GET /data")
add("A5", "waiting", [t["id"] for t in D["tasks"] if t["status"] == "waiting"], "GET /data")
h = subprocess.run(["python3", f"{KP}/kit/live/health.py"], capture_output=True, text=True).stdout.strip().splitlines()
add("A6", "health.py first line", h[0] if h else "none", "python3 kit/live/health.py")
last = lines[-1]; add("A7", "last ledger line id and kind", f"{L[len(lines)].get('id')} {L[len(lines)].get('kind')} {L[len(lines)].get('ts')}", "tail -1 ledger.jsonl")
# B services
for p in (18766, 8100, 8140, 8020, 8018, 8112):
    try:
        code = subprocess.run(["curl", "-s", "-o", "/dev/null", "-m", "3", "-w", "%{http_code}", f"http://localhost:{p}/"], capture_output=True, text=True).stdout
    except Exception as e: code = str(e)
    add(f"B{p}", f"port {p} answers", code, f"curl http://localhost:{p}/ (answers = a listener; not a health check)")
pg = subprocess.run("pgrep -af 'cp.mjs serve|poll_live|opkp|chain_windows|live_trace' | cut -c1-90", shell=True, capture_output=True, text=True).stdout.strip().splitlines()
add("B-proc", "processes (viewer, poller, any run)", [x for x in pg if "pgrep" not in x][:6], "pgrep -af")
# C window 105
W = O["window"]; add("C1", "newest window", f"{W['window']} traced {W['traced']} p50 {W['p50']} p90 {W['p90']} over {round(W['over']*100,1)}%", "GET /ops window")
steps = O["stages"]; live = [a for a in steps if set(a["states"]) & {"ran", "empty", "abstain"}]
add("C2", "chain steps / live steps", f"{len(steps)} / {len(live)}", "GET /ops stages: states containing ran, empty or abstain")
add("C3", "not attached", [a["name"] for a in steps if "not_attached" in a["states"]], "GET /ops")
TR = "/workspace/demo/mockups/structure-live/runs-e2e-105/trace"
items = [json.load(open(f))["article_line"] for f in sorted(glob.glob(TR + "/a/*.json"))]
add("C4", "per-step state counts: deferred and not attached (from the 78 item files)", {k: v for k, v in sorted(collections.Counter((s_["name"], s_["state"]) for it in items for s_ in it["stages"] if s_["state"] in ("deferred", "not_attached")).items())}, "runs-e2e-105/trace/a/*.json article_line.stages[].state")
dec = collections.Counter((f, v.get("outcome")) for it in items for f, v in (it.get("decider") or {}).items() if isinstance(v, dict))
add("C5", "decider outcomes per field over 78 items", dict(sorted(dec.items())), "runs-e2e-105/trace/a/*.json article_line.decider.<field>.outcome")
add("C5b", "items in window 105 files / with a reason on the decider change field", f"{len(items)} / {sum(1 for it in items if (it.get('decider') or {}).get('change', {}).get('reason'))}", "a/*.json decider.change.reason")
src = open(f"{KP}/integration-2026-12-05/pipeline-mock/opkp.py").read()
mp = re.search(r"MAP = (\{.*?\})\n", src, re.S); 
mapd = eval(mp.group(1)) if mp else {}
add("C6", "steps mapped to Read and World state (opkp MAP)", f"read {len(mapd.get('read', []))}, world-state {len(mapd.get('world-state', []))}", "opkp.py MAP lines 13-15")
# D gates
run7 = ["read", "understand", "extract", "connect", "knowledge", "world-state", "decision"]
G = D["gates"]; rg = [g for g in G if g["stage"] in run7]; meas = [g for g in rg if g.get("last")]
add("D1", "run-time gates / measured", f"{len(rg)} / {len(meas)}", "GET /data gates[].stage in the seven")
add("D2", "run-time pass (Q36 counted unsure) / fail", f"{sum(1 for g in meas if g['last']['pass'] and g['id']!='Q36')} / {sum(1 for g in meas if not g['last']['pass'])}", "gates[].last.pass")
add("D3", "run-time passes against outside truth", [g["id"] for g in meas if g["last"]["pass"] and (g.get("truth_source") or "").startswith("outside")], "gates[].truth_source startswith outside")
add("D4", "all gates measured / total", f"{sum(1 for g in G if g.get('last'))} / {len(G)}", "GET /data")
nores = [g["id"] for g in G if not g.get("last")]
add("D5", "gates with no reading", nores, "gates[].last is null")
scripts = subprocess.run(f"grep -rlE 'Q(03|04|12|13|16|20|21|22|23|24|27|29)\\b' {KP}/integration-2026-12-05/scripts {KP}/projects/world-state/gates_auto.py 2>/dev/null | head", shell=True, capture_output=True, text=True).stdout.split()
add("D6", "files naming one of those 12 gate ids", scripts or "none", "grep -rlE in scripts and gates_auto.py")
t215 = [i for i, d in L.items() if "0 of 98" in str(d.get("text", "")) and d.get("task") == "T215"]
add("D7", "T215 ledger lines with '0 of 98'", t215[:4], "python scan of ledger text")
# E drops
for t in D["tasks"]:
    if t["status"] == "dropped":
        dl = [i for i, d in L.items() if d.get("kind") == "drop" and d.get("task") == t["id"]]
        i = dl[-1] if dl else None
        add(f"E-{t['id']}", f"dropped {t['id']}: {t['title'][:50]}", f"L{i} {L[i].get('who')} {str(L[i].get('ts'))[:10]}: {str(L[i].get('text',''))[:110]}" if i else "NO DROP LINE", "ledger kind=drop")
for t in D["tasks"]:
    if t["status"] == "blocked":
        bl = [i for i, d in L.items() if d.get("kind") == "block" and d.get("task") == t["id"]]
        i = bl[-1] if bl else None
        add(f"F-{t['id']}", f"blocked {t['id']}: {t['title'][:50]}", f"L{i} {L[i].get('who')} {str(L[i].get('ts'))[:10]}: {str(L[i].get('text',''))[:110]}" if i else "NO BLOCK LINE", "ledger kind=block")
hold = [i for i, d in L.items() if "T153" in str(d.get("text", "")) and "hold" in str(d.get("text", "")).lower() and "OWNER ANSWERS" in str(d.get("text", ""))]
add("F-hold", "owner hold on T153 to T155 (line)", hold, "ledger text OWNER ANSWERS ... hold")
# G viewer
v = open(f"{KP}/.ledger/viewer.html").read()
def body(name):
    i = v.index(f"function {name}("); j = v.index("\n}\n", i); return v[i:j]
sb = body("story")
for k in ("Where we are", "runningStrip", "pulseCard", "Running now", "roadmap()", "truthStrip()", "RUN7"):
    add(f"G-{k}", f"'{k}' appears in the live story() function", k in sb, "viewer.html story() text search")
add("G-rolled", "'rolled yield' anywhere in viewer.html", "rolled yield" in v, "grep")
add("G-old", "storyOld (hidden old Story) still in the file", "function storyOld" in v, "grep")
add("G-training", "trainingView wraps old view in a closed details", "Older consumer training record" in v, "grep")
mk = sorted(glob.glob("/workspace/demo/mockups/viewer-redesign/v3/*.html")); add("G-mocks", "v3 mock files", [os.path.basename(m) for m in mk], "ls v3")
add("G-wired", "v3 mock text found in viewer.html (wired?)", "Healthy, no alarms" in v, "grep 'Healthy, no alarms' viewer.html")
# H git
ah = subprocess.run("git -C /workspace rev-list --count origin/contract-v2-release..HEAD", shell=True, capture_output=True, text=True).stdout.strip()
add("H1", "local commits ahead of origin", ah, "git rev-list --count origin/contract-v2-release..HEAD")
dirty = subprocess.run("git -C /workspace status --short | grep -v '^??' | wc -l", shell=True, capture_output=True, text=True).stdout.strip()
add("H2", "tracked files modified, uncommitted", dirty, "git status --short")
# write
with open(OUT, "w") as f:
    f.write(f"# Receipts (generated {datetime.datetime.now(datetime.timezone.utc).isoformat()}Z by scripts/receipts/receipts.py)\n\nEvery value is computed from the files or live data when the script runs. No article text. Counts only.\n\n| # | Claim | Value | Receipt |\n|---|---|---|---|\n")
    for n, c, val, r in rows: f.write(f"| {n} | {c} | {val.replace('|','/')} | {r} |\n")
print(len(rows), "rows written to", OUT)
