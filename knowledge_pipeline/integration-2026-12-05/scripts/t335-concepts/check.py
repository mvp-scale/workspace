"""T335 check: concept map + cards on the World news Knowledge stage. Reads the saved Gulf window (area-mix) through the local viewer feeds
(/sim/concepts, /sim/knowledge, /sim/developments: same stored data the page draws) and the saved files on disk. CPU only, no hosted calls.
Writes /workspace/data/probe-runs-v2/t335/check.json with ids and counts only (no article text).
The page rule mirrored here: one tile per concept in the feed (openable when it has an id, a label and a state); a card shows
'what it did' (did list, else facts where it is the subject), 'who opposes it' (opponents field; explicit empty list = 'none recorded'),
'source articles' (the concept's facts -> fragments -> articles)."""
import json, random, urllib.request, urllib.parse, os
BASE = "http://localhost:18766/sim/"; SRC = "area:mix"; OUT = "/workspace/data/probe-runs-v2/t335/check.json"
DISK = "/workspace/demo/mockups/structure-live/area-mix/trace/slow_consolidate/"
def api(p): return json.load(urllib.request.urlopen(BASE + p + "?src=" + urllib.parse.quote(SRC, safe=":"), timeout=60))
cn, kn = api("concepts"), api("knowledge"); K = kn["knowledge"]; E = K["edges"]; cs = cn["concepts"]
subj = {}
for i, e in E.items(): subj.setdefault(e["subject"], []).append(i)
def what(c): return bool(c["card"].get("did")) or bool(subj.get(c["id"]))
def opp_field(c): return "opponents" in c["card"]
def opp_content(c): return bool(c["card"].get("opponents"))
def srcs(c): return {f["art"] for i in c["edge_ids"] for f in (E.get(i) or {}).get("fragments", [])}
openable = [c for c in cs if c.get("id") and c.get("label") and c.get("state")]
res = lambda c: c["kind"] == "resource"
rnd = random.Random(20261215); pick = rnd.sample(cs, 20)
disk = {f: open(DISK + f, encoding="utf-8").read().lower() for f in ("knowledge.json", "consolidated.json")}
found = [c for c in pick if any(c["label"].lower() in t for t in disk.values())]
n = len(cs)
out = {"source": SRC, "concepts_stored": n, "funnel_concepts_counter": K["funnel"]["concepts"], "funnel_counter_meaning": cn and "concepts_iptc_nodes_used (IPTC topic nodes), not the concept cards",
       "non_resource": sum(1 for c in cs if not res(c)), "resource": sum(1 for c in cs if res(c)),
       "openable_from_map": len(openable), "what_it_did_present": sum(what(c) for c in cs), "opposing_field_present": sum(opp_field(c) for c in cs), "opposing_with_content": sum(opp_content(c) for c in cs),
       "sources_present": sum(bool(srcs(c)) for c in cs), "labels_picked": 20, "labels_found_in_saved_data": len(found),
       "missing_ids": {"not_openable": [c["id"] for c in cs if c not in openable], "no_what_it_did": [c["id"] for c in cs if not what(c)], "no_sources": [c["id"] for c in cs if not srcs(c)], "no_opposing_field": [c["id"] for c in cs if not opp_field(c)], "labels_not_found": [c["id"] for c in pick if c not in found]},
       "picked_ids": [c["id"] for c in pick], "state_counts": {s: sum(1 for c in cs if c["state"] == s) for s in sorted({c["state"] for c in cs})}}
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(out, open(OUT, "w"), indent=1)
print(f"concepts stored: {n} (the funnel counter says {out['funnel_concepts_counter']}: IPTC topic nodes, not concept cards; {out['non_resource']} entities + {out['resource']} resources)")
print(f"openable from the map: {len(openable)} of {n}")
print(f"cards with what it did: {out['what_it_did_present']} of {n}; opposing field present: {out['opposing_field_present']} of {n} (with content {out['opposing_with_content']}); source articles: {out['sources_present']} of {n}")
print(f"20 random labels (seed 20261215) found in saved data: {len(found)} of 20")
print("by kind, no sources:", sorted({c['id'].split(':')[0] for c in cs if not srcs(c)}))
