"""T152 clean-slice count (read-only, CPU, prints counts only, no article text).
Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t152-clean-slice/clean_slice.py
Item key = data_id of train.jsonl (ids mn:<data_id>, mn2:<rowpos>:<data_id>, mn3:<data_id>, mn4:<data_id>)."""
import json, random, re, collections, hashlib
A = "/workspace/data/anchors/mn_ds/"; W = "/workspace/knowledge_pipeline/projects/world-state/"
tr = [json.loads(l) for l in open(A + "train.jsonl")]
did = lambda i: i.split(":")[-1]
def norm(s): return re.sub(r"\s+", " ", (s or "").lower()).strip()
ids_by_data = {}
for r in tr: ids_by_data.setdefault(str(r["data_id"]), r)
used = collections.defaultdict(set)   # reason -> data_ids
for f in ("T28", "T28b", "fresh", "fresh2"):
    for l in open(A + "items_%s.jsonl" % f): used["items_" + f].add(did(json.loads(l)["id"]))
    for k in json.load(open(A + "gold_%s.json" % f)): used["gold_" + f].add(did(k))
for k in json.load(open(A + "gold_T28_clean.json")): used["gold_T28_clean"].add(did(k))
sp = json.load(open(W + "specs/topic_loop_split_v1.json"))
for part in ("train", "select", "confirm"):
    for i in sp["ids"][part]: used["split_" + part].add(did(i))
# scripts that draw rows from train.jsonl with a fixed seed (same filters as the scripts)
gl = {v["l1"] for v in json.load(open(A + "gold_T28b.json")).values()}
R = [r for r in tr if r.get("content") and r.get("title") and r["category_level_1"] in gl and len(r["content"]) >= 800]
rng = random.Random(20261105); by = collections.defaultdict(list)
for r in R: by[r["category_level_1"]].append(r)
for c in sorted(by): used["seed20261105_100_per_cat(fulltext_*,sparse_topic_*,topic_gate_fulltext,variants_build)"] |= {str(x["data_id"]) for x in rng.sample(by[c], 100)}
random.seed(20261106)
for N in (100, 200): used["analyze.py seed20261106 N=%d" % N] |= {str(x["data_id"]) for x in random.sample(R, N)}
random.seed(20261107); used["golden_export.py seed20261107 N=200"] |= {str(x["data_id"]) for x in random.sample(R, 200)}
# tools_to_training.py: 20% of rows by publisher scored as held-out test
rows = [r for r in tr if (r.get("title") or "").strip() and (r.get("content") or "").strip() and r.get("category_level_1") and r.get("category_level_2")]
src = collections.Counter(r["source"] for r in rows); pubs = sorted(src); rg = random.Random(20261107); rg.shuffle(pubs); tp = set(); n = 0
for p in pubs:
    if n >= 0.2 * len(rows): break
    tp.add(p); n += src[p]
used["tools_to_training test publishers"] = {str(r["data_id"]) for r in rows if r["source"] in tp}
core_keys = [k for k in used if not k.startswith("tools_to_training")]
U_core = set().union(*[used[k] for k in core_keys]); U_all = U_core | used["tools_to_training test publishers"]
# duplicate guard: a remainder row sharing title60 or body200 with a used row is treated as used
t60 = lambda r: norm(r["title"])[:60]; b200 = lambda r: norm(r["content"])[:200]
def dupkeys(U): return ({t60(ids_by_data[d]) for d in U if d in ids_by_data}, {b200(ids_by_data[d]) for d in U if d in ids_by_data})
split_pubs = set(sp["publishers"])
def rem(U, pub_clean=False):
    T, B = dupkeys(U); out = collections.defaultdict(list)
    for r in tr:
        d = str(r["data_id"])
        if d in U or not (r.get("title") or "").strip() or not (r.get("content") or "").strip(): continue
        if t60(r) in T or b200(r) in B: continue
        if pub_clean and r["source"] in split_pubs: continue
        out[r["category_level_1"]].append(r)
    return out
rate = 238 / 372   # L3675: registered reader (re-ranker + calibrated line 633) answered 238 of 372 held-out
print("rows in train.jsonl", len(tr), "distinct data_id", len(ids_by_data))
for k in sorted(used): print("used", k, len(used[k]))
print("U_core", len(U_core), "U_all(with tools_to_training test)", len(U_all))
res = {"rows": len(tr), "used_by_reason": {k: len(v) for k, v in used.items()}, "U_core": len(U_core), "U_all": len(U_all), "answered_rate": round(rate, 3)}
for name, U, pc in (("A item-clean (core used removed)", U_core, False), ("B item-clean + tools_to_training test removed", U_all, False), ("C publisher-clean (also drop every publisher in the 200 split publishers)", U_core, True)):
    o = rem(U, pc); tot = sum(len(v) for v in o.values()); print("\n==", name, "remainder", tot)
    ok = 0; per = {}
    for c in sorted(o):
        n = len(o[c]); half = n // 2; exp = half * rate; per[c] = (n, round(exp, 1)); ok += exp >= 30
        print("  %-45s n=%4d  per half %3d  expected answered/half %5.1f  %s" % (c, n, half, exp, "OK" if exp >= 30 else "no"))
    print("  topics with >=30 expected answered per half:", ok, "of", len(o)); res[name] = {"remainder": tot, "topics_ok": ok, "topics": len(o), "per_topic": per}
json.dump(res, open("/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t152-clean-slice/result.json", "w"), indent=1)
