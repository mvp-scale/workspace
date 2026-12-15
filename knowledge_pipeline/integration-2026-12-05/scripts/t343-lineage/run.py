"""T343 read-only diagnosis: why do assertion edges carry fewer lineage lines than claim records (ledger Q36, check-consolidate.py --trace runs-e2e-104)?
Run: /workspace/models/embed-zs/.venv/bin/python run.py
CAUSE LIST (written before counting; one cause per short record, first match wins; 'other' is not counted as named):
  self_loop_guard      : merge_assertions skips the record because subj == obj (consolidate.py 'self-loop guard'), so it never gets a lineage line
  lost_in_slot_merge   : the record has a lineage line in the pre-join edges but none in the final (post slot_merge) edges
  not_a_claim_or_key   : the record is counted but has no key / is unreadable so no edge can hold it
  other                : none of the above (NOT named)
Nothing is written except the sheet; no store, trace or code is modified. Ticks are not loaded: they only feed resource edges, not assertion lineage."""
import sys, os, json, glob, collections
ROOT = "/workspace/knowledge_pipeline"; WS = ROOT + "/projects/world-state"; sys.path.insert(0, WS)
import consolidate as C
TRACE = "/workspace/demo/mockups/structure-live/runs-e2e-104/trace"
g4 = [ROOT + "/runs/g4/store.jsonl"] + sorted(glob.glob(ROOT + "/runs/g4/archive/store.jsonl-*"))
items = C.load_trace(TRACE); stores = [C.load_g4(p) for p in g4 if os.path.exists(p)]
IPTC = C.load_iptc()
ST = C.Stories(list(items), stores)
pre = C.finish(C.merge_assertions(stores, ST), ST)
pre_l = {(l["file"], l["ref"]) for e in pre for l in e["lineage"]}
a = C.consolidate(items, stores, [], IPTC)
post_l = {(l["file"], l["ref"]) for e in a["edges"] if e["kind"] == "assertion" for l in e["lineage"]}
got = sum(len(e["lineage"]) for e in a["edges"] if e["kind"] == "assertion")
recs = [(S["file"], aid, r) for S in stores for aid, r in S["asr"].items() if r.get("kind") == "claim"]
exp = len(recs)
print("true counts now: claim records %d, lineage lines %d, stores %d (expected 5414 / 5395 / 107: %s)" % (exp, got, len(stores), "same" if (exp, got, len(stores)) == (5414, 5395, 107) else "DIFFERENT"))
sheet = []; causes = collections.Counter()
for f, aid, r in recs:
    if (f, aid) in post_l: continue
    if not r.get("key"): c = "not_a_claim_or_key"
    elif r.get("subj") == r.get("obj"): c = "self_loop_guard"
    elif (f, aid) in pre_l: c = "lost_in_slot_merge"
    else: c = "other"
    missing = "1 lineage line (%s)" % ("absent before and after join" if (f, aid) not in pre_l else "dropped at join")
    causes[c] += 1; sheet.append({"store": os.path.basename(f), "id": str(aid)[:10], "missing": missing, "cause": c})
short = len(sheet); named = short - causes.get("other", 0)
out = {"claim_records": exp, "lineage_lines": got, "stores": len(stores), "short_count": short, "count_gap": exp - got, "causes": dict(causes), "named": named, "share_named": (named / short) if short else None, "records": sheet}
json.dump(out, open("/workspace/data/probe-runs-v2/t343/sheet.json", "w"), indent=1)
print("records %d, lineage lines %d, short %d (gap %d)" % (exp, got, short, exp - got)); print("causes", dict(causes)); print("share named", out["share_named"])
