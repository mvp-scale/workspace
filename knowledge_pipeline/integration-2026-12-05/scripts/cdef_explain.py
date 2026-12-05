#!/usr/bin/env python3
"""CDEF (T195, prediction L3340): walk from the G4-only reader to the log counters one rule at a time, on the q-t195-copy copies. Reads copies only; writes cdef-explain.json here."""
import sys, re, json, hashlib, collections
KP = "/workspace/knowledge_pipeline"; WS = KP + "/projects/world-state"; OUT = WS + "/runs/pulse/q-t195-copy"; HERE = KP + "/integration-2026-12-05"
sys.path.insert(0, WS); sys.path.insert(0, HERE + "/scripts"); sys.dont_write_bytecode = True
import consolidate as C
import t195_sighting_independent as I
rows = [json.loads(l) for l in open(OUT + "/sighting_log.jsonl", encoding="utf-8")]
def logsets(w):
    A = collections.defaultdict(set); new = set(); con = set(); cap = collections.defaultdict(set); capart = collections.defaultdict(dict)
    for r in rows:
        if r["window"] != w: continue
        if r["kind"] == "assertion":
            new.add(r["ref"])
            if r.get("pub"): A[r["ref"]].add(r["source_owner"])
        elif r["kind"] == "contested": con.add(r["ref"])
        elif r["kind"] == "capability":
            capart[r["ref"]][r["art"]] = r.get("area")
            if r.get("area"): cap[r["ref"]].add(r["area"])
    return {"new": new, "reinforced": {e for e, o in A.items() if len(o) >= 2}, "contested": con, "bridging": {c for c, a in cap.items() if len(a) >= 2}}, capart
res = {}
for w in I.W:
    copies = OUT + "/copies"; t = I.td(copies, w); G, ginfo = I.g4_counters(copies, w); L, capart = logsets(w); R = res[w] = {}
    K = json.load(open(t + "/slow_consolidate/knowledge.json", encoding="utf-8"))
    S = C.load_g4(t + "/g4/store.jsonl"); claims = [r for r in S["asr"].values() if r.get("kind") == "claim"]
    member = {}
    for sid, e in K["edges"].items():
        for m in ((e.get("slot") or {}).get("members") or []): member[m["edge"]] = sid
    slot = lambda i: member.get(i, i)
    # ---- new
    final = {C.h(r["key"]) for r in claims}; loops = {C.h(r["key"]) for r in claims if r["subj"] == r["obj"]} - {C.h(r["key"]) for r in claims if r["subj"] != r["obj"]}
    kept = final - loops; mapped = {slot(i) for i in kept}
    R["new"] = {"g4_reader": len(G["new"]), "after_last_record_wins": len(final), "ids_superseded": len(G["new"] - final), "self_loops_dropped": len(loops), "after_self_loop_drop": len(kept),
                "keys_folded_into_slots": len({i for i in kept if i in member}), "slots_made": len({member[i] for i in kept if i in member}), "after_slot_join": len(mapped), "log": len(L["new"]), "unexplained": len(mapped ^ L["new"])}
    # ---- reinforced
    two = lambda d: {k for k, v in d.items() if len(v - {None, ""}) >= 2}
    def pubs(field, fn):
        d = collections.defaultdict(set)
        for r in claims:
            i = C.h(r["key"])
            if i in loops or r["subj"] == r["obj"]: continue
            d[fn(i)] |= set((r.get("arts") or {}).values()) if field == "arts" else {ev["pub"] for ev in r["evid"]}
        return d
    s1 = two(pubs("arts", lambda i: i)); s2 = two(pubs("evid", lambda i: i)); s3 = two(pubs("evid", slot))
    log = L["reinforced"]; lost = s3 - log; why = collections.Counter()
    for i in lost:
        ind = K["edges"].get(i, {}).get("independent") or {}; src = ind.get("sources") or []
        why["copied sentence or same story: one source left" if len(src) < 2 else "two or more sources, one owner"] += 1
    start = {slot(i) for i in G["reinforced"] - loops}
    R["reinforced"] = {"g4_reader": len(G["reinforced"]), "g4_ids_that_are_slot_members": len({i for i in G["reinforced"] if i in member}), "last_record_wins_self_loops_out": len(s1), "publisher_from_evidence_rows": len(s2),
                       "after_slot_join": len(s3), "gained_only_by_slot_join": len(s3 - {slot(i) for i in s2}), "removed_by_independence_rules": len(lost), "removed_why": dict(why), "added_by_log_rules": len(log - s3), "log": len(log), "unexplained": len(log - s3)}
    # ---- contested
    cj = {}
    for ln in open(t + "/g4/store.jsonl", encoding="utf-8"):
        for k, v in json.loads(ln).get("edges", []):
            e = I.dec(v)
            if e.get("via") == "contradiction": cj[json.dumps(k, sort_keys=True)] = e
    asr = {a: C.h(r["key"]) for a, r in S["asr"].items() if r.get("kind") == "claim"}
    det = []
    for e in cj.values():
        a, b = (asr.get(re.sub(r"#[+-]$", "", e[x])) for x in "ab")
        det.append({"kind": e.get("kind"), "g4_ids": [a, b], "slot_ids": [a and slot(a), b and slot(b)], "same_slot_edge": bool(a and slot(a) == slot(b or "")), "kept": bool(a and b and {slot(a), slot(b)} <= L["contested"])})
    expl = {x for d in det if d["kept"] for x in d["slot_ids"]}
    R["contested"] = {"g4_reader": len(G["contested"]), "pairs": det, "dropped_by_rule": K["join"]["contested_dropped"], "log": len(L["contested"]), "unexplained": len(expl ^ L["contested"])}
    # ---- bridging
    items = C.load_trace(t + "/chain.jsonl"); closed = {c["id"] for it in items for c in it.get("caps") or []}
    gcaps = collections.defaultdict(set)
    for ln in open(t + "/g4/store.jsonl", encoding="utf-8"):
        for k, v in json.loads(ln).get("edges", []):
            e = I.dec(v)
            if e.get("via") == "capability": gcaps["cap:" + "-".join(e["b"][2:].lower().split())] |= {e["art"], *(e.get("arts") or {})}
    ol = L["bridging"] - G["bridging"]; og = G["bridging"] - L["bridging"]; a = collections.Counter(); b = collections.Counter()
    for c in ol:
        if c not in gcaps: a["not a G4 capability node: " + ("closed list from the chain" if c in closed else "open verb-object pair from claims")] += 1
        else: a["G4 node, but its G4 articles cover fewer than 2 areas (log adds articles or areas)"] += 1
    for c in og:
        if c not in capart: b["no log capability row under this id"] += 1
        else: b["log has the id but under fewer than 2 areas"] += 1
    absent = sum(v for k, v in a.items() if k.startswith("not a G4"))
    R["bridging"] = {"g4_reader": len(G["bridging"]), "g4_capability_nodes": len(gcaps), "log": len(L["bridging"]), "both": len(L["bridging"] & G["bridging"]), "only_log": len(ol), "only_log_why": dict(a), "only_log_absent_from_g4_share": round(absent / len(ol), 4) if ol else None,
                     "only_g4": len(og), "only_g4_why": dict(b), "only_g4_ids": sorted(og), "closed_list_ids": len(closed)}
    print(w, json.dumps(R, indent=1), flush=True)
json.dump(res, open(HERE + "/cdef-explain.json", "w"), indent=1)
