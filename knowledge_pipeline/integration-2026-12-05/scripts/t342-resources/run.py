"""T342: where do the 20 resource: concepts of the World news Gulf concepts feed (src area:mix) keep their evidence?
READ-ONLY, CPU only, no hosted calls, no article text printed or written. Run once, no tuning.
Writes /workspace/data/probe-runs-v2/t342/sheet.json (ids, marks, file paths, counts only).

PLACES SEARCHED (written before any search; fixed list):
  1. feed (local viewer): http://localhost:18766/sim/concepts?src=area:mix  (ids, display names, edge_ids)  [read only to get the 20 ids]
  2. feed: .../sim/developments?src=area:mix  (checked for the resource id text)
  3. /workspace/demo/mockups/structure-live/area-mix/trace/slow_consolidate/  (consolidated.json, knowledge.json, resource_state.json,
     resource_snapshot.json, ticks.jsonl, evolved.json, truth.json, educate_index.json, slow_consolidate_run.json) = stores that consolidate.py reads/writes
  4. /workspace/demo/mockups/structure-live/area-mix/trace/ (chain.jsonl, slow.jsonl, run.json, slow_run.json, g4/, a/)
  5. /workspace/knowledge_pipeline/simulation/fixtures/knowledge/ (every file: areas, ecbplus-*, c1, ce1, mix, u1)
  6. /workspace/probes/persona/rules_v2/resources.csv (the resource names table concepts_v0.py reads)
Marks: SOURCED = a stored record of that resource that carries a link to an article (fragment art id / tick article id);
       NAMED = the display name (feed label) is stored as text in a searched FILE (not counting the feed itself);
       BOTH / NOT STORED otherwise. One mark per resource."""
import json, os, urllib.request, urllib.parse, collections
BASE = "http://localhost:18766/sim/"; SRC = "area:mix"
SC = "/workspace/demo/mockups/structure-live/area-mix/trace/slow_consolidate/"
TR = "/workspace/demo/mockups/structure-live/area-mix/trace/"
FX = "/workspace/knowledge_pipeline/simulation/fixtures/knowledge/"
CSV = "/workspace/probes/persona/rules_v2/resources.csv"
OUT = "/workspace/data/probe-runs-v2/t342/sheet.json"
def api(p): return json.load(urllib.request.urlopen(BASE + p + "?src=" + urllib.parse.quote(SRC, safe=":"), timeout=60))
cn = api("concepts"); dev = json.dumps(api("developments"))
R = [c for c in cn["concepts"] if c["id"].startswith("resource:")]
ids = [c["id"] for c in R]; lab = {c["id"]: c["label"] for c in R}
files = []
for root in (SC, TR, FX):
    for dp, dn, fn in os.walk(root):
        for f in fn: files.append(os.path.join(dp, f))
files.append(CSV); files = sorted(set(files))
txt = {}
for f in files:
    try: txt[f] = open(f, "rb").read().decode("utf-8", "ignore")
    except Exception: pass
low = {f: t.lower() for f, t in txt.items()}
sourced = collections.defaultdict(set); named = collections.defaultdict(set); idtext = collections.defaultdict(set)
def jl(f): return json.load(open(f))
C = jl(SC + "consolidated.json"); K = jl(SC + "knowledge.json")
for e in C["edges"]:
    if e.get("subj") in ids and any(fr.get("art") for fr in e.get("fragments") or []): sourced[e["subj"]].add(SC + "consolidated.json")
for e in K["edges"].values():
    if e.get("subject") in ids and any(fr.get("art") for fr in e.get("fragments") or []): sourced[e["subject"]].add(SC + "knowledge.json")
for l in open(SC + "ticks.jsonl", encoding="utf-8"):
    t = json.loads(l)
    for ev in t.get("events") or []:
        if "resource:" + str(ev[0]) in ids and t.get("id"): sourced["resource:" + str(ev[0])].add(SC + "ticks.jsonl")
for i in ids:
    for f, t in txt.items():
        if i in t: idtext[i].add(f)
        if lab[i].lower() in low[f]: named[i].add(f)
    if i in dev: idtext[i].add("feed:developments")
feed_in_K = {i: sum(1 for x in next(c for c in R if c["id"] == i)["edge_ids"] if x in K["edges"]) for i in ids}
rows = []; cnt = collections.Counter()
for i in ids:
    s, n = bool(sourced[i]), bool(named[i]); m = "BOTH" if s and n else "SOURCED" if s else "NAMED" if n else "NOT STORED"; cnt[m] += 1
    rows.append({"id": i, "mark": m, "sourced_in": sorted(sourced[i]), "named_in": sorted(named[i]), "id_text_in": sorted(idtext[i]), "feed_edge_ids": len(next(c for c in R if c["id"] == i)["edge_ids"]), "feed_edge_ids_found_in_knowledge_json": feed_in_K[i]})
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump({"src": SRC, "files_searched": len(txt), "counts": dict(cnt), "rows": rows}, open(OUT, "w"), indent=1)
print("resource concepts:", len(ids), "files searched:", len(txt))
for m in ("SOURCED", "NAMED", "BOTH", "NOT STORED"): print(m, cnt[m])
print("feed edge_ids of resources found in knowledge.json edges:", sum(feed_in_K.values()), "of", sum(r["feed_edge_ids"] for r in rows))
