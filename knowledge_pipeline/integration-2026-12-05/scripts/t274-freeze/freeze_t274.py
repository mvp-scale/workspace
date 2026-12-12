"""T274 freeze (CPU, no ledger write, no hosted call, ids and counts only).
Logic COPIED from t152-clean-slice/clean_slice.py (not imported: that file runs on import, prints and overwrites its result.json).
Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t274-freeze/freeze_t274.py"""
import json, random, re, collections, hashlib, os, sys
A = "/workspace/data/anchors/mn_ds/"; W = "/workspace/knowledge_pipeline/projects/world-state/"
OUT = "/workspace/data/probe-runs-v2/t274-freeze/"
tr = [json.loads(l) for l in open(A + "train.jsonl")]
did = lambda i: i.split(":")[-1]
def norm(s): return re.sub(r"\s+", " ", (s or "").lower()).strip()
ids_by_data = {}
for r in tr: ids_by_data.setdefault(str(r["data_id"]), r)
used = collections.defaultdict(set)
for f in ("T28", "T28b", "fresh", "fresh2"):
    for l in open(A + "items_%s.jsonl" % f): used["items_" + f].add(did(json.loads(l)["id"]))
    for k in json.load(open(A + "gold_%s.json" % f)): used["gold_" + f].add(did(k))
for k in json.load(open(A + "gold_T28_clean.json")): used["gold_T28_clean"].add(did(k))
sp = json.load(open(W + "specs/topic_loop_split_v1.json"))
for part in ("train", "select", "confirm"):
    for i in sp["ids"][part]: used["split_" + part].add(did(i))
file_used = set().union(*used.values())   # sets read straight from id files (before seeded redraws)
gl = {v["l1"] for v in json.load(open(A + "gold_T28b.json")).values()}
R = [r for r in tr if r.get("content") and r.get("title") and r["category_level_1"] in gl and len(r["content"]) >= 800]
rng = random.Random(20261105); by = collections.defaultdict(list)
for r in R: by[r["category_level_1"]].append(r)
for c in sorted(by): used["seed20261105_100_per_cat"] |= {str(x["data_id"]) for x in rng.sample(by[c], 100)}
random.seed(20261106)
for N in (100, 200): used["analyze.py seed20261106 N=%d" % N] |= {str(x["data_id"]) for x in random.sample(R, N)}
random.seed(20261107); used["golden_export.py seed20261107 N=200"] |= {str(x["data_id"]) for x in random.sample(R, 200)}
U_core = set().union(*used.values())
t60 = lambda r: norm(r["title"])[:60]; b200 = lambda r: norm(r["content"])[:200]
T = {t60(ids_by_data[d]) for d in U_core if d in ids_by_data}; B = {b200(ids_by_data[d]) for d in U_core if d in ids_by_data}
rows = []
for r in tr:
    d = str(r["data_id"])
    if d in U_core or not (r.get("title") or "").strip() or not (r.get("content") or "").strip(): continue
    if t60(r) in T or b200(r) in B: continue
    rows.append(r)
print("step1 clean remainder rows (A):", len(rows))
if len(rows) != 3741: print("STOP: expected 3741"); sys.exit(1)
lab = {}
for r in rows: lab.setdefault(str(r["data_id"]), r["category_level_1"])
ids = sorted(lab); print("distinct data_id in A:", len(ids))
sl = {"DEV": [], "SEAL-A": [], "SEAL-B": []}
for d in ids:
    h = int(hashlib.sha256(d.encode()).hexdigest(), 16) % 100
    sl["DEV" if h < 30 else "SEAL-A" if h < 65 else "SEAL-B"].append(d)
os.makedirs(OUT, exist_ok=True)
fn = {"DEV": "dev.ids", "SEAL-A": "seal-a.ids", "SEAL-B": "seal-b.ids"}
for k, v in sl.items():
    p = OUT + fn[k]
    if os.path.exists(p): os.chmod(p, 0o644)
    open(p, "w").write("\n".join(v) + "\n"); os.chmod(p, 0o444)
    print("step2", k, p, "lines", len(v), "sha256", hashlib.sha256(open(p, "rb").read()).hexdigest())
print("step3 overlaps with scored-run id sets (files+seeded draws; files-only in brackets):")
for k, v in sl.items(): print("  ", k, len(set(v) & U_core), "[%d]" % len(set(v) & file_used))
print("  slice-vs-slice overlaps:", len(set(sl["DEV"]) & set(sl["SEAL-A"])), len(set(sl["DEV"]) & set(sl["SEAL-B"])), len(set(sl["SEAL-A"]) & set(sl["SEAL-B"])))
print("step4 topic counts per slice:")
cs = {k: collections.Counter(lab[d] for d in v) for k, v in sl.items()}
for t in sorted({t for c in cs.values() for t in c}, key=lambda t: -cs["DEV"][t]): print("  %-45s DEV %4d  SEAL-A %4d  SEAL-B %4d" % (t, cs["DEV"][t], cs["SEAL-A"][t], cs["SEAL-B"][t]))
mc = cs["DEV"].most_common(); n = len(sl["DEV"])
print("DEV n", n, "majority", mc[0][0], round(mc[0][1] / n, 4), "two-guess", round((mc[0][1] + mc[1][1]) / n, 4), "(%s + %s)" % (mc[0][0], mc[1][0]))
