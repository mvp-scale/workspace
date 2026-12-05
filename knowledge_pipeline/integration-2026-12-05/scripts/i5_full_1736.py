"""I5 (research ledger T193, D65, prediction L3299). CPU tool records for the Clef-read stories without any, then the per-key table over all 1,736.
Tool loop = the source slice of i4_tool_arm.py executed unchanged except the array row count (880 -> len(rows)); router cells are not part of tool records and are dropped.
Table = the per-key code of i5_per_key_draw.py. Step 'verify' must reproduce all 880 I4 records and the q-i5 table exactly, else stop. No claim draw. Agreement with Clef, never accuracy.
Run: CUDA_VISIBLE_DEVICES= WORLD_GPU=0 WE_RULES=rules_v2 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 timeout 3000 taskset -c 0-3 /workspace/models/embed-zs/.venv/bin/python -u i5_full_1736.py"""
import os, sys, json, time, csv, re, math, hashlib, pathlib, collections
import numpy as np
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); os.chdir(WS)
sys.path.insert(0, "/workspace/probes/world-engine"); sys.path.insert(0, str(WS)); import sensitivity as SN
HERE = pathlib.Path(__file__).resolve().parent; OUT = WS / "runs/pulse/q-i5-full"; OUT.mkdir(parents=True, exist_ok=True)
LAB = pathlib.Path("/workspace/data/newsreader/labels"); I4 = WS / "runs/pulse/q-i4-arm"; I5 = WS / "runs/pulse/q-i5"; XW = WS / "specs/field_crosswalk_v1.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
R = {}
for fn in ("clef-q4km.jsonl", "clef-q4km-w3.jsonl"):
    for l in open(LAB / fn):
        r = json.loads(l); R.setdefault(r["id"], r)
w3ids = {json.loads(l)["id"] for l in open(LAB / "clef-q4km-w3.jsonl")}
base = [json.loads(l) for l in open(LAB / "clef-q4km.jsonl")]
old = {x["id"]: x for x in map(json.loads, open(I4 / "per_story_fires.jsonl"))}
rows880 = [r for r in base if r["id"] in w3ids]; rest = [r for r in base if r["id"] not in old]
keys = list(base[0]["P"]); akeys = [j for j, k in enumerate(keys) if k.startswith("a|")]
assert len(R) == len(base) == 1736 and len(rows880) == len(old) == 880 and set(old) == {r["id"] for r in rows880} and len(rest) == 856 and len(keys) == 328
assert all(list(r["P"]) == keys for r in base)
i4src = (HERE / "i4_tool_arm.py").read_text()
a = i4src.index("import analyze2 as A2"); b = i4src.index('with open(OUTD / "per_story_fires.jsonl"'); loop = i4src[a:b]
assert loop.count("np.zeros((880, len(keys)), bool)") == 1
loop = loop.replace("np.zeros((880, len(keys)), bool)", "np.zeros((len(rows), len(keys)), bool)")
def run_tools(rows):
    z = np.zeros((len(rows), len(keys)), bool)
    G = {"rows": rows, "stories": None, "keys": keys, "SN": SN, "medpos": None, "yes_": z, "no_": z, "akeys": akeys, "told": None}
    ns = {"G": G, "np": np, "WS": WS, "XW": XW, "json": json, "re": re, "csv": csv, "collections": collections, "time": time, "os": os, "sys": sys, "pathlib": pathlib, "T": time.time()}
    exec(compile(loop, "i4_tool_arm_slice", "exec"), ns)
    recs = [{k: v for k, v in x.items() if not k.startswith("router_")} for x in ns["recs"]]
    recs = json.loads(json.dumps(recs))  # same JSON types as the stored records
    return recs, ns["fire"], dict(ns["nb"]), ns["toolkeys"]
T0 = time.time(); print("pid", os.getpid(), flush=True)
# ---- verify: all 880 existing records
new880, _, nb880, toolkeys = run_tools(rows880)
bad = [x["id"] for x in new880 if x != {k: v for k, v in old[x["id"]].items() if not k.startswith("router_")}]
i4res = json.load(open(I4 / "i4_result.json"))
ver = {"records_compared": len(new880), "records_differing": len(bad), "fields_compared": "id, text_chars, usable_bundles, fires_primary, fires_any_stem (with evidence); router cell counts are not tool output", "bundle_counts_new": nb880, "bundle_counts_i4": i4res["mapping_coverage"]["bundles"], "differing_ids": bad[:20]}
print("VERIFY", json.dumps(ver), flush=True)
if bad or nb880 != ver["bundle_counts_i4"]:
    json.dump({"stopped": "reproduction failed", "verify": ver}, open(OUT / "i5_full.json", "w"), indent=1); sys.exit(3)
# ---- per-key table: code of i5_per_key_draw.py, parameterised by the record set
src5 = (HERE / "i5_per_key_draw.py").read_text()
s = src5.index("xw = {o[\"key\"]"); e = src5.index("sup = [r for r in table"); tcode = src5[s:e]
wa = src5.index("MINPOS, REF_TPR"); wb = src5.index("R = {}\nfor fn in"); helpers = src5[wa:wb]
def table_of(F):
    ns = {"json": json, "math": math, "XW": XW, "R": R, "F": F}
    exec(helpers, ns)
    code = tcode.replace("assert", "assert", 1)
    exec(compile(code, "i5_table_slice", "exec"), ns)
    return ns["table"]
q5 = json.load(open(I5 / "i5_per_key.json"))
t880 = json.loads(json.dumps(table_of(old)))
diff = [x["key"] for x, y in zip(t880, q5["keys"]) if x != y]
ver["q_i5_table_rows_differing"] = len(diff); assert len(t880) == len(q5["keys"]) == 328
print("VERIFY table rows differing", len(diff), flush=True)
if diff:
    json.dump({"stopped": "table reproduction failed", "verify": ver}, open(OUT / "i5_full.json", "w"), indent=1); sys.exit(3)
# ---- the 856
new856, _, nb856, _ = run_tools(rest)
with open(OUT / "per_story_fires_856.jsonl", "x") as f:
    for x in new856: f.write(json.dumps(x) + "\n")
ALL = dict(old); ALL.update({x["id"]: x for x in new856}); assert set(ALL) == set(R) and len(ALL) == 1736
table = table_of(ALL)
def summarise(table, n):
    sup = [r for r in table if r["positives_in_record_stories"] >= 20]; rep = [r for r in sup if r["has_tool_records"]]
    ever = [r for r in rep if r["strict"]["fires"] > 0]
    best = max(rep, key=lambda r: r["strict"]["tpr"], default=None)
    return {"stories_with_tool_records": n, "keys_ge20": len(sup), "keys_too_few": 328 - len(sup), "keys_with_change_tool_recipe": sum(r["has_tool_records"] for r in table),
        "keys_ge20_with_recipe": len(rep), "keys_ge20_without_recipe": len(sup) - len(rep),
        "of_those_ever_firing_strict": len(ever), "keys_ever_firing_strict_names": [r["key"] for r in ever], "of_those_ever_firing_any_stem": sum(r["any_stem"]["fires"] > 0 for r in rep),
        "fpr_le_.0025_strict": sum(r["fpr_le_ref"] for r in rep), "fpr_le_.0025_and_firing_strict": sum(r["fpr_le_ref"] for r in ever), "tpr_ge_.95_strict": sum(r["strict"]["tpr"] >= .95 for r in rep),
        "meeting_reference_strict": sum(r["meets_f0020_reference"] for r in rep), "meeting_reference_any_stem": sum(r["any_stem"]["tpr"] >= .95 and r["any_stem"]["fpr"] <= .0025 for r in rep),
        "max_tpr_strict": best and best["strict"]["tpr"], "best_key_strict": best and {"key": best["key"], **best["strict"]},
        "max_tpr_any_stem": max((r["any_stem"]["tpr"] for r in rep), default=None),
        "abandon_reading_has_recipe": {"count": len(rep), "fires": len(rep) < 10}, "abandon_reading_ever_fires_strict": {"count": len(ever), "fires": len(ever) < 10},
        "abandon_rule_as_written_support_only": {"count": len(sup), "fires": len(sup) < 10}}
S = {"all_1736": summarise(table, 1736), "old_880": summarise(t880, 880), "new_856": summarise(table_of({x["id"]: x for x in new856}), 856)}
def fstats(recs):
    return {m: {"fired_cells": sum(len(x[f]) for x in recs), "stories_with_a_fire": sum(bool(x[f]) for x in recs), "keys_that_ever_fire": len({k for x in recs for k in x[f]})} for m, f in (("strict", "fires_primary"), ("any_stem", "fires_any_stem"))}
fires = {"old_880": fstats(list(old.values())), "new_856": fstats(new856), "all_1736": fstats(list(ALL.values()))}
inp = [LAB / "clef-q4km.jsonl", LAB / "clef-q4km-w3.jsonl", I4 / "per_story_fires.jsonl", I5 / "i5_per_key.json", XW, HERE / "i4_tool_arm.py", HERE / "i5_per_key_draw.py", pathlib.Path(__file__), WS / "analyze2.py", WS / "facts_lib.py", WS / "direction_v1.py", WS / "specs/iptc_condition_v0.json", pathlib.Path("/workspace/probes/persona/rules_v2/resources.csv")]
res = {"item": "I5 per-key table over 1,736", "ref": "T193 / L3299", "reading": "agreement with Clef, never accuracy", "positive": "Clef stored P >= 0.5", "primary_rule": "strict noun rule; any_stem descriptive; no fire counted as not fired",
    "head_comparison": "t105 stores no per-engine-key head TPR; 'tool passes' not computable", "claim_draw": "not redrawn, not rescored", "verify": ver, "bundles_856": nb856, "fires": fires, "summary": S,
    "inputs_sha256": {str(p): sha(p) for p in inp}, "keys": table, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "i5_full.json", "x"), indent=1)
with open(OUT / "i5_full_per_key.csv", "x", newline="") as f:
    w = csv.writer(f); w.writerow(["key", "tool", "positives_1736", "status", "fires", "tp", "fp", "tpr", "tpr_lo", "tpr_hi", "fpr", "fpr_lo", "fpr_hi", "any_stem_fires", "any_stem_tp", "any_stem_fp"])
    for r in table:
        use = r["status"] != "too few" and r["has_tool_records"]; s_ = r.get("strict"); y = r.get("any_stem")
        w.writerow([r["key"], r["crosswalk_tool"], r["positives_1736"], r["status"]] + ([s_["fires"], s_["tp"], s_["fp"], s_["tpr"], *s_["tpr_wilson95"], s_["fpr"], *s_["fpr_wilson95"], y["fires"], y["tp"], y["fp"]] if use else [""] * 12))
print(json.dumps({"fires": fires, "summary": S, "bundles_856": nb856, "seconds": res["seconds"]}, indent=1))
