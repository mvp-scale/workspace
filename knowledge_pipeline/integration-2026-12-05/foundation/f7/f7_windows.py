#!/usr/bin/env python3
"""F7: three consecutive 2-hour windows of queue stories through the chain, identity (one shared G4 graph, one shared journal) and developments carried forward.
Developments are built on cumulative cuts (window 1, 1+2, 1+2+3): the carry rule keeps an id when half of an earlier development's articles are inside a later one, so disjoint windows share nothing.
Private run folder /workspace/data/foundation/step7/<name> (git-ignored, holds article text). No pipeline code changed. Resumable per step.
    CUDA_VISIBLE_DEVICES= timeout 3500 unshare -n /workspace/models/embed-zs/.venv/bin/python f7_windows.py <name>"""
import json, os, pathlib, shutil, sqlite3, subprocess, sys, time

WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); PY = "/workspace/models/embed-zs/.venv/bin/python"; SPAN = 7200; N = 3
BASE = pathlib.Path("/workspace/data/foundation/step7") / sys.argv[1]; SHARED = BASE / "shared"
ENV = {**os.environ, "PYTHONHASHSEED": "0", "CUDA_VISIBLE_DEVICES": "", "WORLD_GPU": "0", "HF_HUB_OFFLINE": "1", "THREADS": "4", "TOKENIZERS_PARALLELISM": "false"}
STATE = BASE / "state.json"


def load(p, d=None): return json.load(open(p)) if p.exists() else d
def save(p, o): p.write_text(json.dumps(o, ensure_ascii=False, indent=1))


def sh(cmd, log, timeout, env=None):
    t = time.time()
    with open(log, "w") as f:
        r = subprocess.run(cmd, cwd=WS, env=env or ENV, stdout=f, stderr=subprocess.STDOUT, timeout=timeout)
    s = round(time.time() - t, 1); print(log.name, "rc", r.returncode, s, "s", flush=True)
    return {"rc": r.returncode, "s": s}


def snapshot():
    snap = BASE / "queue-snapshot.sqlite"
    if not snap.exists():
        src = sqlite3.connect("file:/workspace/data/newsreader/queue.sqlite?mode=ro", uri=True); dst = sqlite3.connect(snap); src.backup(dst); dst.close(); src.close()
    return snap


def window_db(snap, lo, hi, path):
    if path.exists(): path.unlink()
    db = sqlite3.connect(path); db.execute("attach ? as s", (str(snap),))
    db.execute(db.execute("select sql from s.sqlite_master where name='items'").fetchone()[0])
    db.execute("insert into items select * from s.items where ready_at > ? and ready_at <= ?", (lo, hi)); db.commit()
    return db.execute("select count(*) from items").fetchone()[0]


def lines(p): return [json.loads(l) for l in open(p) if l.strip()]


def cumulative(k):
    """cut k = windows 1..k in one trace folder, sequence numbers shifted; data only, the window folders stay as they were"""
    out = BASE / ("c%d" % k) / "trace"
    if out.exists(): shutil.rmtree(out)
    (out / "a").mkdir(parents=True); off = 0; chain = []; slow = []
    for w in range(1, k + 1):
        tr = BASE / ("w%d" % w) / "trace"; rows = lines(tr / "chain.jsonl")
        for r in rows:
            l = json.loads(r["line"]); l["seq"] += off; r["seq"] += off; r["line"] = json.dumps(l, sort_keys=True, separators=(",", ":"), ensure_ascii=False); chain.append(r)
            a = tr / "a" / ("%d.json" % (r["seq"] - off))
            if a.exists(): shutil.copyfile(a, out / "a" / ("%d.json" % r["seq"]))
        for r in lines(tr / "slow.jsonl"):
            if isinstance(r.get("line"), str):
                l = json.loads(r["line"]); l["seq"] += off; r["line"] = json.dumps(l, ensure_ascii=False)
            if "seq" in r: r["seq"] += off
            slow.append(r)
        off += max(r["seq"] for r in lines(tr / "chain.jsonl")) + 1
    for name, rows in (("chain.jsonl", chain), ("slow.jsonl", slow)):
        (out / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    shutil.copyfile(BASE / ("w%d" % k) / "trace" / "run.json", out / "run.json")
    return out


def developments(k, trace):
    sys.path.insert(0, str(WS)); import developments_v0 as D, developments_history as H
    prev = load(BASE / ("c%d" % (k - 1)) / "developments.json")
    res = D.build(str(trace), prev=D.members_of(prev) if prev else None)
    H.append(res, str(SHARED), "w1-w%d" % k)
    save(BASE / ("c%d" % k) / "developments.json", res)


def main():
    BASE.mkdir(parents=True, exist_ok=True); SHARED.mkdir(exist_ok=True); st = load(STATE, {}); snap = snapshot()
    if "end" not in st:
        st["end"] = sqlite3.connect(snap).execute("select max(ready_at) from items").fetchone()[0]; save(STATE, st)
    for k in range(1, N + 1):
        hi = st["end"] - (N - k) * SPAN; lo = hi - SPAN; w = BASE / ("w%d" % k); r = st.setdefault("w%d" % k, {})
        if "live" not in r:
            qdb = BASE / ("w%d.sqlite" % k); r["rows"] = window_db(snap, lo, hi, qdb)
            code = "import sys; sys.path.insert(0,'.'); import live_trace as L; L.QUEUE=%r; L.main()" % str(qdb)
            env = {**ENV, "START": str(lo), "DURATION": "300", "POLL": "5", "PAGE_DIR": str(w), "JOURNAL_DIR": str(SHARED / "journal")}
            r["live"] = sh([PY, "-c", code], BASE / ("w%d-live.log" % k), 700, env); save(STATE, st)
        if "slow" not in r:
            r["slow"] = sh([PY, "slow_clock.py", str(w), "--g4-dir", str(SHARED / "g4"), "--cap-min", "25"], BASE / ("w%d-slow.log" % k), 1600); save(STATE, st)
        if "consol" not in r:
            tr = cumulative(k)
            cmd = [PY, "slow_consolidate.py", "--trace", str(tr), "--g4", str(SHARED / "g4" / "store.jsonl"), "--cap-min", "10"]
            if k > 1: cmd += ["--prev", str(BASE / ("c%d" % (k - 1)) / "trace" / "slow_consolidate" / "evolved.json")]
            r["consol"] = sh(cmd, BASE / ("c%d-consol.log" % k), 660); save(STATE, st)
        if "dev" not in r:
            t = time.time(); developments(k, BASE / ("c%d" % k) / "trace"); r["dev"] = {"s": round(time.time() - t, 1)}; save(STATE, st); print("developments cut", k, r["dev"]["s"], "s", flush=True)
    score(st)


def score(st):
    ok_all = {"complete": True, "ids": True, "slow_fits": True, "identity": True}; seen_ent = set(); rep = []
    for k in range(1, N + 1):
        r = st["w%d" % k]; tr = BASE / ("w%d" % k) / "trace"
        ch = [json.loads(x["line"]) for x in lines(tr / "chain.jsonl")]; traced = sum(l["state"] == "traced" for l in ch)
        slow = [json.loads(o["line"]) if isinstance(o.get("line"), str) else o for o in lines(tr / "slow.jsonl")]
        run = load(BASE / ("c%d" % k) / "trace" / "slow_consolidate" / "slow_consolidate_run.json", {})
        complete = len(ch) == r["rows"] and len(slow) == traced and run.get("state") == "done" and all(r[s]["rc"] == 0 for s in ("live", "slow", "consol"))
        total = r["live"]["s"] + r["slow"]["s"] + r["consol"]["s"] + r["dev"]["s"]
        ents = {e.get("id") for o in slow for e in o.get("identity_g4", {}).get("entities_list", [])}
        again = len(ents & seen_ent); seen_ent |= ents
        res = load(BASE / ("c%d" % k) / "developments.json"); ids = [d["id"] for d in res["developments"] + res["thin"]]
        row = {"window": k, "rows": r["rows"], "lines": len(ch), "traced": traced, "slow": len(slow), "complete": complete, "seconds": {s: r[s]["s"] for s in ("live", "slow", "consol", "dev")},
               "job_seconds": round(total, 1), "slow_s_per_story": round(r["slow"]["s"] / max(1, traced), 2), "entities": len(ents), "entities_seen_before": again,
               "developments": len(res["developments"]), "thin": len(res["thin"]), "collisions": len(ids) - len(set(ids))}
        if k > 1:
            old = load(BASE / ("c%d" % (k - 1)) / "developments.json"); prev = [d["id"] for d in old["developments"]]
            kept = sum(i in set(ids) for i in prev); row.update(prev_developments=len(prev), survived=kept, survival=round(kept / len(prev), 4) if prev else None)
            all_prev = [d["id"] for d in old["developments"] + old["thin"]]; row.update(prev_with_thin=len(all_prev), survived_with_thin=sum(i in set(ids) for i in all_prev))
            row["moved_since_previous"] = sum(bool(d.get("moved")) for d in res["developments"])
            ok_all["ids"] &= bool(prev) and kept / len(prev) >= 0.9
            ok_all["identity"] &= again > 0
        ok_all["ids"] &= row["collisions"] == 0
        ok_all["complete"] &= complete and total < 3600
        ok_all["slow_fits"] &= r["slow"]["s"] < SPAN
        rep.append(row); print(json.dumps(row))
    save(BASE / "f7.json", {"windows": rep, "checks": ok_all})
    print("checks", ok_all, "->", "PASS" if all(ok_all.values()) else "FAIL")


if __name__ == "__main__": main()
