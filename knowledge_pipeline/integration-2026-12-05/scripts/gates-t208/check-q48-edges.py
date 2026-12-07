"""T208 Q48 + coverage/freshness. Builds the resource state for a saved window with ledger_split.py (CPU, writes to a temp dir),
then checks every evidence edge (states[].evidence[]) carries a valid source pointer. Prints counts and pass/fail only.
  python3 -I check-q48-edges.py [window_dir]   default runs-e2e-104
A pointer is valid when: id is 64 hex AND equals the chain item id at that seq (in the window trace) AND seq is an int AND span is two ints 0<=a<b<=chars of that item
AND publisher is a non-empty string. Denominator = evidence edges."""
import sys, os, json, re, subprocess, tempfile, collections
W = sys.argv[1] if len(sys.argv) > 1 else "/workspace/demo/mockups/structure-live/runs-e2e-104"
WS = "/workspace/knowledge_pipeline/projects/world-state"; PY = "/workspace/models/embed-zs/.venv/bin/python"
tr = W + "/trace"; d = tempfile.mkdtemp(prefix="t208-")
r = subprocess.run([PY, "-I", WS + "/ledger_split.py", tr, "--state", d + "/state.json", "--persist", d + "/ticks.jsonl", "--state-only"], capture_output=True, text=True, cwd=WS, env=dict(os.environ, CUDA_VISIBLE_DEVICES=""))
if r.returncode: print("FAIL ledger_split rc", r.returncode); sys.exit(2)
st = json.load(open(d + "/state.json"))
items = {}
for ln in open(tr + "/chain.jsonl"):
    o = json.loads(json.loads(ln)["line"]); items[o["seq"]] = (o["id"], o["input"]["chars"])
HEX = re.compile(r"^[0-9a-f]{64}$"); edges = ok = 0; why = collections.Counter(); st_noev = 0
for s in st["states"]:
    if not s["evidence"]: st_noev += 1
    for e in s["evidence"]:
        edges += 1; bad = None
        if not (isinstance(e.get("id"), str) and HEX.match(e["id"])): bad = "id_not_hex"
        elif not isinstance(e.get("seq"), int) or e["seq"] not in items: bad = "seq_not_in_chain"
        elif items[e["seq"]][0] != e["id"]: bad = "id_mismatch_seq"
        elif not (isinstance(e.get("span"), list) and len(e["span"]) == 2 and all(isinstance(x, int) for x in e["span"]) and 0 <= e["span"][0] < e["span"][1] <= items[e["seq"]][1]): bad = "span_invalid"
        elif not (isinstance(e.get("publisher"), str) and e["publisher"].strip()): bad = "no_publisher"
        if bad: why[bad] += 1
        else: ok += 1
print("Q48 window %s: states %d, states without evidence %d, evidence edges %d, with valid source pointer %d, rate %.4f, bar 1.00 -> %s, fail reasons %s%s" % (os.path.basename(W), len(st["states"]), st_noev, edges, ok, ok / edges if edges else 0, "PASS" if edges and ok == edges else "FAIL", dict(why), ", THIN (n<30)" if edges < 30 else ""))
# secondary reading: item-level pointer only (id + seq + publisher; span not required)
item_ok = sum(1 for s_ in st["states"] for e in s_["evidence"] if isinstance(e.get("id"), str) and HEX.match(e["id"]) and e.get("seq") in items and items[e["seq"]][0] == e["id"] and isinstance(e.get("publisher"), str) and e["publisher"].strip())
print("Q48 item-level reading (span not required): %d of %d edges = %.4f -> %s; edges with span null %d" % (item_ok, edges, item_ok / edges, "PASS" if item_ok == edges else "FAIL", sum(1 for s_ in st["states"] for e in s_["evidence"] if e.get("span") is None)))
# coverage and freshness: two separate numbers
ids = st["seed"]["ids"]; have = {s["resource"] for s in st["states"]}
print("COVERAGE resources with at least one state: %d of %d seed resources = %.4f (missing %s); states with evidence %d of %d" % (len(have & set(ids)), len(ids), len(have & set(ids)) / len(ids), sorted(set(ids) - have), len(st["states"]) - st_noev, len(st["states"])))
fd = collections.Counter(s["freshness_days"] for s in st["states"]); n = len(st["states"])
print("FRESHNESS states whose latest evidence is on the as-of day (freshness_days 0): %d of %d = %.4f; within 1 day: %d of %d; histogram %s; trail %s days" % (fd[0], n, fd[0] / n, fd[0] + fd[1], n, dict(sorted(fd.items())), st["trail_days"]))
