#!/usr/bin/env python3
"""opkp: the operational knowledge pipeline mock-up, compact and automatable (T202 mock-up, not wired into the viewer).
  python3 opkp.py report                 rebuild data.json from the ledger page data and every past window (read-only, under a second: measured 0.29 s)
  python3 opkp.py run --minutes 45       DRY RUN: print what a bounded live window would do
  python3 opkp.py run --minutes 45 --go  launch the window (heartbeat first), wait, verify the chain, finish the heartbeat, rebuild data.json
One window = news in -> the seven stages -> hash-chained log -> verify -> quality row. Counts only: no article text is read or written.
Limits: a window is capped at 50 minutes; nothing recurring is scheduled here (that needs the owner)."""
import json, glob, os, sys, time, statistics, collections, subprocess, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
SL = "/workspace/demo/mockups/structure-live"; KP = "/workspace/knowledge_pipeline"; VIEW = "http://localhost:18766"
PY = "/workspace/models/embed-zs/.venv/bin/python"; WS = KP + "/projects/world-state"
# chain stage -> one of the seven stages, by the gate letter in the run itself (decider shown under Decision); this grouping is a reading, to confirm
MAP = {"read": [], "understand": ["windows", "area_function", "domain_rollup", "topic_landing", "condition", "place_student", "function_sentence", "time", "factuality_story"],
       "extract": ["scan_dates", "facts", "independent_counter", "tags_bundles", "span_rules", "place_linker", "ner_fewnerd", "claims_v1"],
       "connect": ["identity_g4", "contradictions", "journal_durable", "capability_list"], "knowledge": ["structure_pack", "novelty"], "world-state": [], "decision": ["decider"]}

def jget(u):
    try: return json.load(urllib.request.urlopen(u, timeout=20))
    except Exception as e: sys.exit("opkp: viewer data unavailable at %s (%s: %s); nothing written" % (u, type(e).__name__, e))
def share(dec, head):
    h = (dec or {}).get(head) or {}; t = sum(h.values())
    return round(sum(v for k, v in h.items() if k.startswith("ANSWER")) / t, 3) if t else None

def history():
    seen, rows = {}, []
    for p in sorted(glob.glob(SL + "/runs-*/trace/run.json")) + [SL + "/trace/run.json"]:
        try: d = json.load(open(p))
        except Exception: continue
        c = d.get("counts") or {}; n = c.get("traced") or 0; key = (d.get("code_hash"), d.get("start_epoch"))
        if key in seen or not n: continue
        seen[key] = 1; gaps = {g["code"]: g.get("rate") for g in (d.get("gaps") or [])}
        rows.append({"window": p.split("/")[-3] if "/runs-" in p else "trace (v1 era)", "version": d.get("version") or "live-trace-v1", "code": (d.get("code_hash") or "")[:8],
          "date": time.strftime("%Y-%m-%d", time.gmtime(d.get("start_epoch") or 0)), "traced": n, "p50": d.get("total_p50_ms"), "p90": d.get("total_p90_ms"),
          "over": round((d.get("over_budget_n") or 0) / n, 3), "errors": sum((s.get("error") or 0) for s in (d.get("stages") or {}).values()),
          "story_type": share(d.get("decider"), "story_type"), "topic": share(d.get("decider"), "topic"),
          "unplaced": gaps.get("UNPLACED_HIGH"), "topic_disagree": gaps.get("TOPIC_DISAGREE"), "decider_abstain": gaps.get("DECIDER_ABSTAIN"), "small": n < 100})
    return sorted(rows, key=lambda r: (r["date"], r["window"]))

def newest(rows): return max((r for r in rows if r["window"].startswith("runs-e2e")), key=lambda r: (r["date"], r["window"]))

def chain(window):
    agg = collections.OrderedDict(); W = "%s/%s/trace" % (SL, window)
    for l in open(W + "/chain.jsonl"):
        for s in json.loads(json.loads(l)["line"]).get("stages", []):
            a = agg.setdefault(s["name"], {"name": s["name"], "gate": s["gate"], "kind": s["kind"], "version": (s.get("version") or "")[:60] or None, "states": collections.Counter(), "ms": []})
            a["states"][s["state"]] += 1
            if s["state"] in ("ran", "empty", "abstain"): a["ms"].append(s["ms"])
    for a in agg.values(): a["p50"] = round(statistics.median(a["ms"]), 1) if a["ms"] else None; a["states"] = dict(a["states"]); a.pop("ms")
    return agg

def report():
    D = jget(VIEW + "/data"); T = jget(VIEW + "/training"); H = history(); cur = newest(H); agg = chain(cur["window"])
    run = json.load(open("%s/%s/trace/run.json" % (SL, cur["window"])))
    stages = []
    for s in D["journey"][:7]:
        stages.append({"id": s["id"], "name": s["name"], "question": s.get("question"), "goal": s.get("goal"), "chain": [agg[n] for n in MAP[s["id"]] if n in agg],
          "gates": [{k: g[k] for k in ("id", "test", "threshold", "status", "runs")} | {"last": str(g.get("last"))[:120] if g.get("last") else None} for g in D["gates"] if g["stage"] == s["id"]],
          "tasks": [{"id": t["id"], "title": t["title"], "status": t["status"]} for t in D["tasks"] if t.get("stage") == s["id"]]})
    bv = collections.OrderedDict()
    for r in H:
        if not r["small"]: bv.setdefault(r["version"], []).append(r)
    by_version = [{"version": v, "windows": len(rs), "items": sum(r["traced"] for r in rs), "p50": round(statistics.median(r["p50"] for r in rs)), "p90": round(statistics.median(r["p90"] for r in rs)),
                   "story_type": round(statistics.median(r["story_type"] for r in rs), 3), "topic": round(statistics.median(r["topic"] for r in rs), 3)} for v, rs in sorted(bv.items())]
    meas = [{"id": g["id"], "stage": g["stage"], "side": g.get("side"), "status": g["status"], "runs": g["runs"], "last": str(g.get("last"))[:140]} for g in D["gates"] if g["runs"]]
    out = {"contract": D["contract"], "built": time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime()), "north": D["northStar"]["statement"], "counts": D["counts"],
      "window": {"name": cur["window"], "traced": cur["traced"], "p50_ms": cur["p50"], "p90_ms": cur["p90"], "over_budget": round(cur["over"] * cur["traced"]), "budget": run["budget_ms"],
                 "code_hash": run["code_hash"], "minutes": round((run["ends_epoch"] - run["start_epoch"]) / 60, 1)},
      "stages": stages, "history": H, "by_version": by_version, "gate_readings": meas, "gates_total": len(D["gates"]),
      "factory": [{"model": m.get("model"), "v1": m.get("v1"), "status": m.get("status")} for m in T.get("models", []) if isinstance(m, dict)],
      "automation": {"report": "python3 opkp.py report", "run_dry": "python3 opkp.py run --minutes 45", "run": "python3 opkp.py run --minutes 45 --go"}}
    json.dump(out, open(HERE + "/data.json", "w"), indent=1); print("data.json:", len(H), "windows,", len(meas), "gates with readings, newest", cur["window"])

def run(minutes, go):
    minutes = min(int(minutes), 50); n = 1 + max(int(p.rsplit("-", 1)[1]) for p in glob.glob(SL + "/runs-e2e-*") if p.rsplit("-", 1)[1].isdigit()); win = "%s/runs-e2e-%d" % (SL, n)
    env = dict(os.environ, START=str(int(time.time())), DURATION=str(minutes * 60), POLL="15", THREADS="4", PAGE_DIR=win, PYTHONHASHSEED="0", CUDA_VISIBLE_DEVICES="")
    print("PLAN: window %s, %d min, CPU only, bare live_trace.py, heartbeat first, then verify_trace.py, then report" % (win, minutes))
    if not go: print("DRY RUN: nothing started. Add --go to launch."); return
    if os.path.exists(win): sys.exit("opkp: refusing to reuse %s (a chain never restarts in place)" % win)
    sys.path.insert(0, KP + "/kit/live"); import heartbeat as H
    H.beat("opkp-window", where="[CPU]", task="T202", state="running", progress="starting", last="window runs-e2e-%d" % n, why="One bounded window of the operational pipeline on live news.",
           success="Chain verifies, counts add up, code hash unchanged.", next="Verify, then rebuild the one-page data.", need="Nothing")   # registered BEFORE the process exists
    os.makedirs(win)
    p = subprocess.Popen(["timeout", str(minutes * 60 + 300), PY, "live_trace.py"], cwd=WS, env=env, stdout=open(win + ".out", "w"), stderr=subprocess.STDOUT, start_new_session=True)
    try: H.beat("opkp-window", pid=p.pid)
    except Exception as e: p.terminate(); H.finish("opkp-window", "failed", last="could not attach the pid, process stopped: %s" % e); sys.exit("opkp: heartbeat failed, window stopped")
    while p.poll() is None:
        time.sleep(30)
        try: c = json.load(open(win + "/trace/run.json"))["counts"]; H.beat("opkp-window", progress="%d traced" % c["traced"])
        except Exception: pass
    v = subprocess.run([PY, "verify_trace.py", win + "/trace"], cwd=WS, capture_output=True, text=True).stdout.strip().splitlines()[-1:]
    H.finish("opkp-window", "done", last="exit %s; verify %s" % (p.returncode, v)); report()

if __name__ == "__main__":
    a = sys.argv[1:] or ["report"]
    if a[0] == "report": report()
    elif a[0] == "run": run(a[a.index("--minutes") + 1] if "--minutes" in a else 45, "--go" in a)
    else: print(__doc__)
