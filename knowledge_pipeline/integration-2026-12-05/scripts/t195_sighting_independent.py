#!/usr/bin/env python3
"""t195_sighting_independent.py (T195, copy-only rehearsal, D66; prediction L3337: at least one counter disagrees). Does NOT score round I7; no live code, no bar changed.
1. language and publish date per trace article from the news queue by id AND url (sqlite mode=ro); placeholders refused and counted.
2. sighting store built on COPIES of the trace inputs (row builder: lanes/int/sighting_rehearsal.py, unchanged consolidate code).
3. counters from the log compared with counters read by THIS file straight from the copied G4 stores (no consolidate import in that part; bridging also needs the area per article, parsed here from chain.jsonl).
4. replay in a second process; new rows counted.
Definitions fixed before the run (G4 side): new = distinct claim keys; reinforced = claim keys with >= 2 distinct publishers; contested = claim keys on any side of a G4 contradiction edge;
bridging = G4 capability nodes whose capability edges come from articles in >= 2 distinct areas. Ids: sha1(key)[:12]; cap:<label with hyphens>."""
import os, sys, re, json, glob, hashlib, shutil, sqlite3, subprocess, time, argparse, datetime, collections
KP = "/workspace/knowledge_pipeline"; WS = KP + "/projects/world-state"; LIVE = "/workspace/demo/mockups/structure-live"
OUT = WS + "/runs/pulse/q-t195-copy"; DB = "/workspace/data/newsreader/queue.sqlite"; W = ["101", "102"]
REH = KP + "/integration-2026-12-03/lanes/int"
BAD = {"", "unknown", "und", "none", "null", "n/a", "na", "xx", "zz", "mul", "zxx", "?", "-"}
def sha(p):
    d = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): d.update(b)
    return d.hexdigest()
def td(root, w): return "%s/runs-e2e-%s/trace" % (root, w)
def inputs(root, w):
    t = td(root, w); return sorted(glob.glob(t + "/a/*.json")) + [t + "/chain.jsonl", t + "/g4/store.jsonl", t + "/slow_consolidate/knowledge.json"]
def real_lang(v):
    v = (v or "").strip().lower(); return v if v not in BAD and re.fullmatch(r"[a-z]{2,3}([-_][a-z0-9]{2,8})?", v) else None
def real_date(v):
    v = str(v or "").strip()
    try: d = datetime.date.fromisoformat(v[:10])
    except ValueError: return None
    return v if 2000 <= d.year and d <= datetime.date(2027, 12, 31) else None
def queue_meta(copies):
    c = sqlite3.connect("file:%s?mode=ro" % DB, uri=True); res = {}; per = {}; feeds = collections.defaultdict(set)
    for w in W:
        n = collections.Counter()
        for p in sorted(glob.glob(td(copies, w) + "/a/*.json")):
            a = json.load(open(p, encoding="utf-8"))["article_line"]; n["articles"] += 1
            r = c.execute("select lang, published, feed from items where id=? and url=?", (a["id"], a.get("url"))).fetchone()
            if not r: n["not_found"] += 1; continue
            n["found"] += 1; l, d = real_lang(r[0]), real_date(r[1]); feeds[r[2]].add(r[0])
            n["lang_real"] += bool(l); n["lang_refused"] += not l; n["date_real"] += bool(d); n["date_refused"] += not d
            n["date_same_day_as_trace"] += bool(d) and d[:10] == (a.get("published") or "")[:10]
            n["lang_" + str(l)] += 1
            res[(w, a["id"])] = (l, d)
        per[w] = dict(n)
    per["feeds_seen"] = len(feeds); per["feeds_with_more_than_one_lang"] = sum(len(v) > 1 for v in feeds.values())
    return res, per
def build(tag):
    sys.path.insert(0, REH); import sighting_rehearsal as R
    copies = OUT + "/copies"; R.LIVE = copies; meta, _ = queue_meta(copies); log = R.Log(OUT + "/sighting_log.jsonl"); iptc = R.C.load_iptc(); res = {}
    for w in W:
        t = time.time(); rows, info = R.rows_of(w, iptc); ph = 0
        for r in rows:
            l, d = meta.get((w, r["art"]), (None, None))
            r["language"] = l; r["published"] = d; r["date_kind"] = "published" if d else None
            r["day"] = r.get("day"); ph += not (l and d)
        new, refused = log.add(rows)
        res[w] = {**info, "rows_built": len(rows), "rows_new": new, "rows_refused": refused, "rows_without_real_language_or_date": ph, "owner_unknown": sum(r["owner"] == "owner unknown" for r in rows), "seconds": round(time.time() - t, 1)}
        print(tag, w, json.dumps(res[w])[:500], flush=True)
    neg = R.Log(OUT + "/negative_%s.jsonl" % tag); base = json.loads(open(OUT + "/sighting_log.jsonl", encoding="utf-8").readline())
    bad = [{**base, "ref": "neg-" + f, f: None} for f in R.NEED]; nn, nr = neg.add(bad); res["negative_control"] = {"offered": len(bad), "refused": nr}
    json.dump(res, open(OUT + "/%s.json" % tag, "w"), indent=1)
# ---------- independent side: no consolidate import below ----------
def dec(v):
    if isinstance(v, list): return [dec(x) for x in v]
    if isinstance(v, dict):
        if "__d" in v: return {dec(k): dec(x) for k, x in v["__d"]}
        if "__t" in v: return tuple(dec(x) for x in v["__t"])
    return v
def h(s): return hashlib.sha1(s.encode()).hexdigest()[:12]
def g4_counters(copies, w):
    asr = {}; pubs = collections.defaultdict(set); caps = collections.defaultdict(set); con = {}
    for ln in open(td(copies, w) + "/g4/store.jsonl", encoding="utf-8"):
        o = json.loads(ln)
        for k, v in o.get("asr", []):
            r = dec(v)
            if r.get("kind") != "claim": continue
            asr[k] = r["key"]; pubs[r["key"]] |= {p for p in (r.get("arts") or {}).values() if p}
        for k, v in o.get("edges", []):
            e = dec(v)
            if e.get("via") == "capability": caps[e["b"]] |= {e["art"], *(e.get("arts") or {})}
            elif e.get("via") == "contradiction": con[json.dumps(k, sort_keys=True)] = (e["a"], e["b"])
    area = {}
    for ln in open(td(copies, w) + "/chain.jsonl", encoding="utf-8"):
        l = json.loads(json.loads(ln)["line"])
        for s in l.get("stages") or []:
            if s.get("name") == "area_function" and s.get("state") == "ran":
                u = ((s.get("out") or {}).get("topic") or [[None]])[0][0]
                if u: area[l["id"]] = u
    sides = [re.sub(r"#[+-]$", "", x) for ab in con.values() for x in ab]
    out = {"new": {h(k) for k in pubs}, "reinforced": {h(k) for k, p in pubs.items() if len(p) >= 2},
           "contested": {h(asr[x]) for x in sides if x in asr},
           "bridging": {"cap:" + "-".join(c[2:].lower().split()) for c, a in caps.items() if len({area[x] for x in a if x in area}) >= 2}}
    return out, {"contradiction_edges": len(con), "unmapped_sides": sum(x not in asr for x in sides), "capability_nodes": len(caps), "articles_with_area": len(area)}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pass2", action="store_true"); a = ap.parse_args()
    if a.pass2: build("pass2"); return
    if os.path.exists(OUT + "/result.json") or os.path.exists(OUT + "/copies"): raise SystemExit("refused: output exists")
    os.makedirs(OUT, exist_ok=True); open(OUT + "/pid", "w").write("%d\n" % os.getpid()); t0 = time.time(); copies = OUT + "/copies"
    live = {p: sha(p) for w in W for p in inputs(LIVE, w)}
    for p in live:
        q = copies + p[len(LIVE):]; os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copyfile(p, q)
    _, q = queue_meta(copies); print("queue", json.dumps(q), flush=True)
    G = {w: g4_counters(copies, w) for w in W}
    for w in W: print("g4", w, {k: len(v) for k, v in G[w][0].items()}, G[w][1], flush=True)
    assert "consolidate" not in sys.modules
    build("pass1"); n1 = sum(1 for _ in open(OUT + "/sighting_log.jsonl", encoding="utf-8"))
    subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--pass2"], check=True)
    rows = [json.loads(l) for l in open(OUT + "/sighting_log.jsonl", encoding="utf-8")]
    import sighting_rehearsal as R
    res = {"task": "T195", "status": "PROVISIONAL copy-only rehearsal; round I7 not run, not scored", "prediction": "L3337: at least one counter disagrees", "queue": q, "log_rows_pass1": n1, "log_rows_after_replay": len(rows), "replay_new_rows": len(rows) - n1,
           "pass1": json.load(open(OUT + "/pass1.json")), "pass2": json.load(open(OUT + "/pass2.json")), "owner_unknown_rows": sum(r["owner"] == "owner unknown" for r in rows), "languages_in_log": dict(collections.Counter(r["language"] for r in rows)), "counters": {}}
    agree = 0
    for w in W:
        got = R.counters([r for r in rows if r["window"] == w]); sealed = json.load(open(td(copies, w) + "/slow_consolidate/knowledge.json", encoding="utf-8"))["counters"]; res["counters"][w] = {"g4_info": G[w][1]}
        for k in ("new", "reinforced", "contested", "bridging"):
            s, g, l = set(sealed[k]["evidence"]), G[w][0][k], got[k]; ok = l == g; agree += ok
            res["counters"][w][k] = {"log_n": len(l), "g4_n": len(g), "sealed_n": sealed[k]["n"], "both": len(l & g), "only_log": len(l - g), "only_g4": len(g - l), "log_agrees_g4": ok, "log_equals_sealed": l == s and sealed[k]["n"] == len(l)}
    res["agree"] = agree; res["total"] = 8; res["prediction_result"] = "HIT" if agree < 8 else "MISS"
    res["live_inputs_fingerprinted"] = len(live); res["live_inputs_changed"] = [p for p, v in live.items() if sha(p) != v]; res["seconds"] = round(time.time() - t0, 1)
    json.dump(res, open(OUT + "/result.json", "w"), indent=1); print(json.dumps(res["counters"], indent=1)); print("agree", agree, "of 8; replay new rows", res["replay_new_rows"], "changed", len(res["live_inputs_changed"]), "s", res["seconds"], flush=True)
if __name__ == "__main__": main()
