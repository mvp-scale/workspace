"""SUBC (T179, L3236): offline coverage of IPTC level 2 as a provisional sub-concept on windows 101 and 102. Read only on the windows; no model call.
Run: PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= WORLD_GPU=0 timeout 900 /workspace/kev/.venv/bin/python coverage.py"""
import os, sys, json, collections, pathlib
sys.dont_write_bytecode = True
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, "/workspace/knowledge_pipeline/projects/world-state")
import developments_v0 as DV, ladder_v0 as LD
def share(k, n): return {"count": k, "of": n, "share": round(k / n, 4) if n else None}
def records(td):
    out = {}
    for l in open(os.path.join(td, "chain.jsonl"), encoding="utf-8"):
        x = json.loads(l); ln = x.get("line"); ln = json.loads(ln) if isinstance(ln, str) else (ln if isinstance(ln, dict) else x)
        if not ln.get("id"): continue
        t = ((ln.get("journal") or {}).get("ids") or {}).get("topic") or {}
        st = next((s for s in ln.get("stages") or [] if s.get("name") == "topic_landing"), {})
        out[ln["id"]] = {"l1": t.get("l1"), "l2": t.get("l2"), "decision": (st.get("out") or {}).get("decision"), "same": (st.get("out") or {}).get("l1_code") == t.get("l1")}
    return out
res = {"what": "coverage only, not accuracy. level-2 child = journal.ids.topic.l2; abstention = topic_landing decision ABSTAIN (the only gate; it is a level-1 gate, level 2 has none of its own)", "windows": {}}
for w in (101, 102):
    td = "/workspace/demo/mockups/structure-live/runs-e2e-%d/trace" % w
    R = records(td); lad = LD.build(td); dev = DV.build(td); assert lad["exists"] and dev["exists"]
    ok = lambda i: bool(R[i]["l2"]) and R[i]["l2"] != R[i]["l1"] and R[i]["decision"] not in (None, "ABSTAIN")
    n = len(R)
    homes = {h["id"]: h for r in lad["rows"] for a in r["areas"] for h in a["developments"]}
    o = {"articles": n, "articles_with_any_l2_code": share(sum(bool(r["l2"]) for r in R.values()), n), "articles_with_l2_not_abstained": share(sum(ok(i) for i in R), n),
         "decisions": dict(collections.Counter(r["decision"] for r in R.values())), "stage_l1_matches_journal_l1": share(sum(r["same"] for r in R.values()), n),
         "distinct_l2_codes_answered": len({R[i]["l2"] for i in R if ok(i)})}
    for name, lst in (("developments", dev["developments"]), ("thin", dev["thin"])):
        N = len(lst); c = collections.Counter(); kids = []
        for d in lst:
            ms = [m["id"] for m in d["members"]]; dom = homes[d["id"]]["domain"]
            ans = [R[i]["l2"] for i in ms if ok(i)]; und = collections.Counter(R[i]["l2"] for i in ms if ok(i) and R[i]["l1"] == dom)
            top = max(und.values(), default=0)
            c["any_member"] += bool(ans); c["under_listed_domain"] += bool(und); c["two_members_same_l2_under_domain"] += top >= 2; c["strict_majority_of_members_same_l2_under_domain"] += top * 2 > len(ms)
            c["tied_top_l2"] += bool(und) and sum(v == top for v in und.values()) > 1
            if und: kids.append(len(und))
        o[name] = {k: share(c[k], N) for k in ("any_member", "under_listed_domain", "two_members_same_l2_under_domain", "strict_majority_of_members_same_l2_under_domain")}
        o[name]["total"] = N; o[name]["of_those_with_a_child_top_is_tied"] = share(c["tied_top_l2"], c["under_listed_domain"])
    res["windows"][str(w)] = o
def pool(path):
    k = n = 0
    for o in res["windows"].values():
        x = o
        for p in path: x = x[p]
        k += x["count"]; n += x["of"]
    return share(k, n)
res["pooled"] = {"articles_with_l2_not_abstained": pool(["articles_with_l2_not_abstained"]), **{"developments_" + k: pool(["developments", k]) for k in ("any_member", "under_listed_domain", "two_members_same_l2_under_domain", "strict_majority_of_members_same_l2_under_domain")}}
json.dump(res, open(H / "coverage.json", "w"), indent=1); print(json.dumps(res))
