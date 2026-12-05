#!/usr/bin/env python3
"""sighting_rehearsal.py (lane INT, DRYRUN; predictions L3188 I7, L3189 I8). NOT the I7 or I8 round, no live code changed.
Back-fills an append-only sighting log for windows 101 and 102 from the trace inputs (chain.jsonl, trace/a/*.json, the window's own g4 store) with the UNCHANGED consolidate code, replays it in a second process,
rebuilds the four knowledge counters from the log alone and only then opens the sealed knowledge.json files. Same-code replay: not an independent check.
Writes only under --out (a new folder). CPU only, no model service, no network."""
import os, sys, json, glob, hashlib, time, argparse, subprocess, collections
WS = "/workspace/knowledge_pipeline/projects/world-state"; LIVE = "/workspace/demo/mockups/structure-live"
sys.path.insert(0, WS)
import consolidate as C
import slow_consolidate as SC

NEED = ("language", "date_kind", "owner")
def sha_file(p):
    d = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): d.update(b)
    return d.hexdigest()
def trace_dir(w): return "%s/runs-e2e-%s/trace" % (LIVE, w)
def fingerprint(windows):
    """every sealed output and every input of the windows"""
    out = {}
    for w in windows:
        td = trace_dir(w)
        for p in sorted(glob.glob(td + "/slow_consolidate/*")) + [td + "/chain.jsonl", td + "/g4/store.jsonl"]: out[p] = sha_file(p)
    return out
def row_key(r): return hashlib.sha256(json.dumps([r.get(k) for k in ("window", "kind", "ref", "art", "sub")], ensure_ascii=False).encode()).hexdigest()

class Log:
    """append-only JSONL; a row already there is not written again; a row lacking language, date_kind or owner is refused"""
    def __init__(self, path):
        self.path = path; self.keys = set()
        if os.path.exists(path):
            for l in open(path, encoding="utf-8"): self.keys.add(json.loads(l)["key"])
    def add(self, rows):
        new = refused = 0; buf = []
        for r in rows:
            if any(not r.get(f) for f in NEED): refused += 1; continue
            k = row_key(r)
            if k in self.keys: continue
            self.keys.add(k); buf.append(json.dumps({**r, "key": k}, sort_keys=True, ensure_ascii=False) + "\n"); new += 1
        if buf:
            with open(self.path, "a", encoding="utf-8") as f: f.writelines(buf); f.flush(); os.fsync(f.fileno())
        return new, refused

def articles(td):
    out = {}
    for p in glob.glob(td + "/a/*.json"):
        a = json.load(open(p, encoding="utf-8"))["article_line"]; out[a["id"]] = a
    return out

def rows_of(w, iptc):
    td = trace_dir(w); arts = articles(td); items = C.load_trace(td + "/chain.jsonl")
    jr = os.path.join(SC.ROOT, "runs", "journal", "journal.jsonl"); items += C.load_journal(jr)   # as slow_consolidate.main does
    g4p, missing = SC.find_g4([], td); stores = [C.load_g4(p) for p in g4p]
    body = C.consolidate(items, stores, (), iptc)   # no ticks: they make resource edges only, and no counter reads those
    ST = C.Stories(list(items), stores); A = [e for e in body["edges"] if e["kind"] == "assertion"]; by_id = {e["id"]: e for e in A}
    C.owner_of("")   # loads the owner map
    def meta(art, pub):
        a = arts.get(art) or {}; lang = a.get("language") or a.get("lang") or (a.get("input") or {}).get("language") or "unknown"
        return {"language": lang, "date_kind": "published" if a.get("published") else "unknown", "owner": C._OWN[0].get(pub) or "owner unknown"}
    rows = []
    for i, a in sorted(arts.items()):
        k = (a.get("journal") or {}).get("story_key") or {}
        rows.append({"window": w, "kind": "story", "ref": i, "art": i, "sub": "", "pub": a.get("source"), "day": (a.get("published") or "")[:10] or None, "title_key": k.get("title"), "prefix_key": k.get("prefix"), **meta(i, a.get("source"))})
    for e in A:
        src = {}
        for n, s in enumerate((e.get("independent") or {}).get("sources") or []):
            for a in s["arts"]: src.setdefault((a, n), s)
        for n, s in enumerate((e.get("independent") or {}).get("sources") or []):   # one row per (assertion, independent source, article)
            for a in s["arts"]:
                rows.append({"window": w, "kind": "assertion", "ref": e["id"], "art": a, "sub": "src%d" % n, "anchor": e.get("anchor"), "pub": s["pub"], "source_owner": s["owner"], "day": ST.day(a), **meta(a, s["pub"])})
    pairs, dropped = SC.contested_pairs(body, stores, g4p, by_id, ST)
    for c in pairs:
        for side in ("a", "b"):
            for art in sorted({f["art"] for f in by_id[c[side]]["fragments"]}):
                pub = ST.pub(art); rows.append({"window": w, "kind": "contested", "ref": c[side], "art": art, "sub": "%s|%s|%s" % (c["a"], c["b"], c["kind"]), "pub": pub, "day": ST.day(art), **meta(art, pub)})
    caps = {}
    for art, it in ST.by.items():
        for c in it.get("caps") or []: caps[(c["id"], art)] = (it.get("area"), it.get("source"))
    for cid, m in C.open_caps(ST, body["edges"]).items():
        for art, pub in m["arts"].items(): caps.setdefault((cid, art), ((ST.by.get(art) or {}).get("area"), pub))
    for (cid, art), (area, pub) in sorted(caps.items()):
        rows.append({"window": w, "kind": "capability", "ref": cid, "art": art, "sub": area or "", "area": area, "pub": pub, "day": ST.day(art), **meta(art, pub)})
    info = {"items": len(items), "journal_present": os.path.exists(jr), "g4": g4p, "g4_missing": missing, "trace_articles": len(arts), "assertion_edges": len(A), "contested_dropped": dropped}
    return rows, info

def write_pass(windows, out, tag):
    log = Log(out + "/sighting_log.jsonl"); iptc = C.load_iptc(); res = {}
    for w in windows:
        t = time.time(); rows, info = rows_of(w, iptc); new, refused = log.add(rows)
        res[w] = {**info, "rows_built": len(rows), "rows_new": new, "rows_refused": refused, "seconds": round(time.time() - t, 1)}
        print(tag, w, json.dumps(res[w])[:600], flush=True)
    json.dump(res, open(out + "/%s.json" % tag, "w"), indent=1)

def counters(rows):
    """the four counters from log rows only"""
    A = collections.defaultdict(set); new = set(); con = set(); cap = collections.defaultdict(set)
    for r in rows:
        if r["kind"] == "assertion":
            new.add(r["ref"])
            if r.get("pub"): A[r["ref"]].add(r["source_owner"])
        elif r["kind"] == "contested": con.add(r["ref"])
        elif r["kind"] == "capability":
            if r.get("area"): cap[r["ref"]].add(r["area"])
    return {"new": new, "reinforced": {e for e, o in A.items() if len(o) >= 2}, "contested": con, "bridging": {c for c, a in cap.items() if len(a) >= 2}}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--windows", nargs="+", default=["101", "102"]); ap.add_argument("--out", required=True); ap.add_argument("--replay-only", action="store_true"); a = ap.parse_args()
    out = os.path.abspath(a.out)
    if a.replay_only: write_pass(a.windows, out, "pass2"); return
    if os.path.exists(out): raise SystemExit("refused: output folder exists: " + out)
    os.makedirs(out); open(out + "/pid", "w").write("%d\n" % os.getpid()); t0 = time.time(); print("pid", os.getpid(), flush=True)
    before = fingerprint(a.windows); write_pass(a.windows, out, "pass1")
    n1 = sum(1 for _ in open(out + "/sighting_log.jsonl", encoding="utf-8"))
    subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--replay-only", "--windows", *a.windows, "--out", out], check=True)
    n2 = sum(1 for _ in open(out + "/sighting_log.jsonl", encoding="utf-8"))
    rows = [json.loads(l) for l in open(out + "/sighting_log.jsonl", encoding="utf-8")]
    # negative control: one row lacking each required field, offered to a separate log
    neg = Log(out + "/negative_log.jsonl"); base = dict(rows[0]); bad = [{**base, "ref": "neg-" + f, f: None} for f in NEED]; nn, nr = neg.add(bad)
    res = {"status": "PROVISIONAL rehearsal, same-code replay, not an independent check", "log_rows_pass1": n1, "log_rows_after_replay": n2, "replay_new_rows": n2 - n1,
           "negative_control": {"offered": len(bad), "refused": nr, "written": nn},
           "language_unknown": sum(r["language"] == "unknown" for r in rows), "date_kind_unknown": sum(r["date_kind"] == "unknown" for r in rows), "owner_unknown": sum(r["owner"] == "owner unknown" for r in rows), "rows": len(rows),
           "rows_lacking_a_field": sum(any(not r.get(f) for f in NEED) for r in rows), "counters": {}}
    eq = 0; tot = 0
    for w in a.windows:
        got = counters([r for r in rows if r["window"] == w]); sealed = json.load(open(trace_dir(w) + "/slow_consolidate/knowledge.json", encoding="utf-8"))["counters"]
        res["counters"][w] = {}
        for k in ("new", "reinforced", "contested", "bridging"):
            s = set(sealed[k]["evidence"]); g = got[k]; ok = s == g and sealed[k]["n"] == len(g); eq += ok; tot += 1
            res["counters"][w][k] = {"sealed_n": sealed[k]["n"], "sealed_ids": len(s), "log_n": len(g), "only_sealed": len(s - g), "only_log": len(g - s), "equal": ok}
    res["counters_equal"] = eq; res["counters_total"] = tot
    if len(a.windows) == 2:   # I8 rehearsal: second window looked up against the first window's rows
        w1, w2 = a.windows; A1, A2 = articles(trace_dir(w1)), articles(trace_dir(w2))
        S1 = [r for r in rows if r["window"] == w1 and r["kind"] == "story"]; ids = {r["art"] for r in S1}; tk = {r["title_key"] for r in S1 if r["title_key"]}; pk = {r["prefix_key"] for r in S1 if r["prefix_key"]}
        shown_new = {r["art"]: not (r["art"] in ids or r["title_key"] in tk or r["prefix_key"] in pk) for r in rows if r["window"] == w2 and r["kind"] == "story"}
        by_id = set(A1) & set(A2)   # in-store set taken straight from the trace inputs
        key = lambda x, n: ((x.get("journal") or {}).get("story_key") or {}).get(n)
        K = {n: {key(x, n) for x in A1.values()} - {None} for n in ("title", "prefix")}
        by_key = {i for i, x in A2.items() if i in A1 or key(x, "title") in K["title"] or key(x, "prefix") in K["prefix"]}
        def first(src):
            d = {}
            for anc, day in src:
                if day and (anc not in d or day < d[anc]): d[anc] = day
            return d
        R = [r for r in rows if r["kind"] == "assertion"]; got = first((r["anchor"], r["day"]) for r in R)
        pubd = {i: (x.get("published") or "")[:10] for A_ in (A2, A1) for i, x in A_.items()}
        ref = first((r["anchor"], pubd.get(r["art"])) for r in R)   # same anchor-article links, day read again from trace/a
        anchors = {r["anchor"] for r in R}
        res["i8"] = {"second_window_stories": len(A2), "in_store_by_id": len(by_id), "in_store_by_id_shown_new": sum(shown_new.get(i, True) for i in by_id), "in_store_by_id_or_key": len(by_key), "in_store_by_id_or_key_shown_new": sum(shown_new.get(i, True) for i in by_key),
                     "anchors": len(anchors), "anchors_first_seen_equal": sum(got.get(x) == ref.get(x) for x in anchors), "anchors_without_day": sum(x not in got for x in anchors),
                     "anchors_in_both_windows": len({r["anchor"] for r in R if r["window"] == w1} & {r["anchor"] for r in R if r["window"] == w2}), "note": "largely true by construction; cached-versus-uncached piles NOT RUN"}
    after = fingerprint(a.windows)
    res["files_fingerprinted"] = len(before); res["files_changed"] = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    res["sealed_knowledge_sha256"] = {w: after[trace_dir(w) + "/slow_consolidate/knowledge.json"] for w in a.windows}
    res["seconds"] = round(time.time() - t0, 1)
    json.dump(res, open(out + "/result.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
if __name__ == "__main__": main()
