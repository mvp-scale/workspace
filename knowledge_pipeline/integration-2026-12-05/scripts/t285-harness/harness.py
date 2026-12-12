"""T285 harness: grouping on the ECB+ test split. Reuses check-developments-ecb.py (executed unchanged, no flags) and developments_v0.py (imported by it); nothing rewritten.
Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B harness.py
Per method prints: groups out, pairwise F1, bytes ratio, slot retention.
 bytes ratio   = utf-8 bytes of the compact output / utf-8 bytes of all sentences of the same 206 docs (raw).
 compact output= per group: the title of its lowest-index doc + the sorted union of the 'person:'/'place:' entity strings (ents) of its member docs. INFERRED definition (no registered one exists).
 slot retention= over (gold event, slot, distinct lowercase value) triples for who/where/when, the share whose value string occurs (substring, lowercase) in the compact output of a group holding a doc that has a mention of that event.
                 Slot questions: F5 in integration-2026-12-05/plan-pack-2026-12-12/frontrun/F5.md (ecbplus-join.json mentions key; who/where/when/gold fields)."""
import os, sys, io, json, contextlib, collections
os.environ["CUDA_VISIBLE_DEVICES"] = ""
SIM = "/workspace/knowledge_pipeline/simulation"
JOIN = SIM + "/fixtures/knowledge/ecbplus-join.json"
src = open(SIM + "/check-developments-ecb.py").read()
G = {"__name__": "ecb_check", "__file__": SIM + "/check-developments-ecb.py"}
sys.argv = [SIM + "/check-developments-ecb.py"]; buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf): exec(compile(src, SIM + "/check-developments-ecb.py", "exec"), G)
except SystemExit: pass      # the check script ends with sys.exit(0|1) on its own bar; we only want its objects
docs = G["split"]["test"]; S = G["S"]; R = G["R"]; avg = G["avg"]; prf = G["prf"]; single = G["single"]
thr_frozen = R["frozen_thr"]; thr_tuned = R["tuned_thr"]["developments"]; thr_head_tuned = R["tuned_thr"]["headline"]
assert len(docs) == 206 and len({d["sub"] for d in docs}) == 20, "test split is not 206 docs / 20 groups"

mentions = json.load(open(JOIN))["mentions"]; di = {d["id"]: i for i, d in enumerate(docs)}
assert all(m["art"] in di for m in mentions), "a mention is outside the 206 test docs"
raw_bytes = sum(len(s.encode()) for d in docs for s in d["sentences"])
# slot values: (event, slot) -> {lowercase value -> set of doc indexes holding a mention of that event}
slots = collections.defaultdict(lambda: collections.defaultdict(set))
for m in mentions:
    for sl in ("who", "where", "when"):
        for v in m[sl]: slots[(m["gold"], sl)][v.lower()].add(di[m["art"]])
def compact(groups):
    return [(g, (docs[g[0]]["title"] + "\n" + "\n".join(sorted({e for i in g for e in docs[i]["ents"]}))).lower()) for g in groups]
def retention(groups, rawmode=False):
    out = compact(groups); where = {i: t for g, t in out for i in g}
    raw = {i: " ".join(docs[i]["sentences"]).lower() for i in range(len(docs))}
    tot = collections.Counter(); ok = collections.Counter()
    for (ev, sl), vals in slots.items():
        for v, ds in vals.items():
            tot[sl] += 1; tot["all"] += 1
            hit = any(v in (raw[i] if rawmode else where[i]) for i in ds)
            ok[sl] += hit; ok["all"] += hit
    return {k: round(ok[k] / tot[k], 4) for k in ("who", "where", "when", "all")}, tot["all"]
def row(name, groups, rawmode=False):
    f1 = prf(groups, docs)["f1"]; out = compact(groups)
    cb = raw_bytes if rawmode else sum(len(t.encode()) for g, t in out)
    ret, n = retention(groups, rawmode)
    return {"method": name, "groups": len(groups), "f1": f1, "bytes_ratio": round(cb / raw_bytes, 4), "retention": ret, "n_values": n}
rows = [
 row("raw (every doc its own group, full text)", [[i] for i in range(len(docs))], True),
 row("developments @ frozen thr %.2f" % thr_frozen, avg(S[("test", True)], thr_frozen)),
 row("headline-only @ frozen thr %.2f" % thr_frozen, avg(S[("test", False)], thr_frozen)),
 row("developments @ tuned thr %.2f (tuned on train; test scored 4 times already (L3020, L3039, L3041, L3043))" % thr_tuned, avg(S[("test", True)], thr_tuned)),
 row("headline-only @ train-tuned thr %.2f (same caveat)" % thr_head_tuned, avg(S[("test", False)], thr_head_tuned)),
 row("single-link developments @ frozen thr (check-script baseline)", single(S[("test", True)], thr_frozen)),
]
print("test docs %d, true groups %d, raw bytes %d, slot values %d" % (len(docs), len({d["sub"] for d in docs}), raw_bytes, rows[0]["n_values"]))
print("%-100s %6s %7s %7s %7s  retention who/where/when/all" % ("method", "groups", "F1", "bytesR", ""))
for r in rows: print("%-100s %6d %7.4f %7.4f         %s" % (r["method"][:100], r["groups"], r["f1"], r["bytes_ratio"], "/".join("%.3f" % r["retention"][k] for k in ("who", "where", "when", "all"))))
T = {"dev": (0.6357, 11, rows[1]), "head": (0.7776, 27, rows[2]), "tuned": (0.8537, None, rows[3])}
bad = []
for k, (want, grp, r) in T.items():
    ok = abs(r["f1"] - want) <= 0.005 and (grp is None or r["groups"] == grp); print("%s: got %.4f want %.4f groups %d %s" % (k, r["f1"], want, r["groups"], "PASS" if ok else "FAIL")); ok or bad.append(k)
json.dump({"rows": rows}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "last-run.json"), "w"), indent=1)
print("PASS LINE:", "PASS" if not bad else "FAIL " + ",".join(bad)); sys.exit(1 if bad else 0)
