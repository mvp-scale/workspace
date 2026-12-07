"""t197_before_after: replay fixed story ids through live_trace.py and write a normalised JSON (T197 acceptance a).
    CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python t197_before_after.py --trace <trace folder> --ids <n or id,id,...> --out before.json
    t197_before_after.py --compare before.json after.json     exit 0 only if every id and stage has equal state, n and out
--trace: a window's trace folder (its chain ids are read through verify_trace.check, same as verify_trace.py --replay); --ids N picks N ids with random.Random(0) exactly like verify_trace.py --replay N, or give the ids as a comma list.
The replay runs live_trace.py --replay-run twice in fresh processes (verify_trace.replay logic) and keeps state, n, out per stage; ms and other timing keys are dropped. Reads the news queue read-only, as verify_trace.py does."""
import sys, os, json, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
PY = "/workspace/models/embed-zs/.venv/bin/python" if os.path.exists("/workspace/models/embed-zs/.venv/bin/python") else sys.executable
TIMING = {"ms", "t", "time_ms", "elapsed", "elapsed_ms", "slow", "t0", "t1"}
def norm(o):
    """drop timing keys at any depth; keep everything else as is"""
    if isinstance(o, dict): return {k: norm(v) for k, v in o.items() if k not in TIMING}
    if isinstance(o, list): return [norm(v) for v in o]
    return o
def stages(rec):
    """{stage name: {state, n, out}} from one replayed id; falls back to the normalised record if the shape differs"""
    items = rec.get("stages") if isinstance(rec, dict) else None
    if isinstance(items, list) and all(isinstance(s, dict) and "name" in s for s in items):
        return {s["name"]: {"state": s.get("state"), "n": s.get("n"), "out": norm(s.get("out"))} for s in items}
    if isinstance(rec, dict) and all(isinstance(v, dict) for v in rec.values()):
        return {k: {"state": v.get("state"), "n": v.get("n"), "out": norm(v.get("out"))} for k, v in rec.items()}
    return {"_record": norm(rec)}
def run_replay(ids):
    r = subprocess.run([PY, os.path.join(HERE, "live_trace.py"), "--replay-run", ",".join(ids)], capture_output=True, text=True, cwd=HERE, env={**os.environ, "THREADS": "4", "PYTHONHASHSEED": "0", "CUDA_VISIBLE_DEVICES": ""})
    j = [x for x in r.stdout.splitlines() if x.startswith("REPLAY_JSON ")]
    if not j: sys.exit("replay process failed: " + r.stderr[-300:])
    return json.loads(j[0][12:])
def compare(a, b):
    A, B = json.load(open(a)), json.load(open(b)); bad = []
    if os.path.realpath(a) == os.path.realpath(b): bad.append("the same file was given twice")
    if not A["ids"]: bad.append("zero ids compared")
    for nm, X in (("before", A), ("after", B)):
        if X.get("self_diff_two_runs"): bad.append("%s: two fresh runs differ for %s" % (nm, X["self_diff_two_runs"]))
        empty = [i for i in X["ids"] if not X["results"].get(i)]
        if empty: bad.append("%s: no replay result for %s" % (nm, empty))
    if sorted(A["ids"]) != sorted(B["ids"]): bad.append("id sets differ")
    for i in A["ids"]:
        if A["results"].get(i) != B["results"].get(i): bad.append("id %s differs in stages %s" % (i, [k for k in set(A["results"].get(i, {})) | set(B["results"].get(i, {})) if A["results"].get(i, {}).get(k) != B["results"].get(i, {}).get(k)]))
    print("EQUAL for %d ids" % len(A["ids"]) if not bad else "DIFFERENT: " + "; ".join(bad)); sys.exit(1 if bad else 0)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--compare": compare(a[1], a[2])
    import verify_trace as VT
    trace = a[a.index("--trace") + 1].rstrip("/"); sel = a[a.index("--ids") + 1]; out = a[a.index("--out") + 1]
    why, n, allids = VT.check(trace)
    if why: sys.exit("trace chain check failed: " + "; ".join(why))
    ids = sel.split(",") if not sel.isdigit() else random.Random(0).sample(allids, min(int(sel), len(allids)))
    r1, r2 = run_replay(ids), run_replay(ids)
    res = {i: stages(r1.get(i)) for i in ids}
    self_diff = [i for i in ids if res[i] != stages(r2.get(i))]
    json.dump({"ids": ids, "results": res, "self_diff_two_runs": self_diff}, open(out, "w"), indent=1, sort_keys=True)
    print("wrote", out, "ids", len(ids), "two-run self diff", self_diff or "none")
