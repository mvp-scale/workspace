"""I5 (research ledger T193). Part 1: per engine key TPR/FPR of the CPU change tool against Clef's stored reading, from the I4 tool records (nothing re-run).
Part 2: draw 100 non-finance direction claims by the rule of L3238; ids and input sha256 saved, no claim text printed, no precision judged.
Agreement with Clef, never accuracy. Run: CUDA_VISIBLE_DEVICES= WORLD_GPU=0 WE_RULES=rules_v2 PYTHONDONTWRITEBYTECODE=1 timeout 3000 /workspace/models/embed-zs/.venv/bin/python i5_per_key_draw.py"""
import collections, csv, hashlib, json, math, pathlib, sys, time
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); sys.path.insert(0, str(WS))
OUT = WS / "runs/pulse/q-i5"; OUT.mkdir(parents=True, exist_ok=True)
LAB = pathlib.Path("/workspace/data/newsreader/labels"); FIRES = WS / "runs/pulse/q-i4-arm/per_story_fires.jsonl"; XW = WS / "specs/field_crosswalk_v1.json"; T105 = WS / "runs/pulse/t105/t105_engine_heads.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); hs = lambda s: hashlib.sha256(s.encode()).hexdigest()
MINPOS, REF_TPR, REF_FPR = 20, 0.95, 0.0025
def wilson(k, n, z=1.959964):
    if not n: return None
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 5), round(min(1.0, c + h), 5)]
R = {}
for fn in ("clef-q4km.jsonl", "clef-q4km-w3.jsonl"):
    for l in open(LAB / fn):
        r = json.loads(l); R.setdefault(r["id"], r)
F = {x["id"]: x for x in map(json.loads, open(FIRES))}
assert len(R) == 1736 and set(F) <= set(R)
xw = {o["key"]: o for o in json.load(open(XW))["rows"]}; keys = list(next(iter(R.values()))["P"]); assert len(keys) == 328
rec = sorted(F); table = []
for k in keys:
    pos_all = sum(R[i]["P"][k] >= 0.5 for i in R); pos = [i for i in rec if R[i]["P"][k] >= 0.5]; npos, nneg = len(pos), len(rec) - len(pos)
    tool = xw.get(k, {}).get("tool", "not in crosswalk"); has = tool == "change-lexicon+dial-noun"
    row = {"key": k, "crosswalk_tool": tool, "has_tool_records": has, "positives_1736": pos_all, "positives_in_record_stories": npos, "negatives_in_record_stories": nneg}
    for m, f in (("strict", "fires_primary"), ("any_stem", "fires_any_stem")):
        if has:
            fired = {i for i in rec if k in F[i][f]}; tp = len(fired & set(pos)); fp = len(fired) - tp
            row[m] = {"fires": len(fired), "tp": tp, "fp": fp, "tpr": round(tp / npos, 5) if npos else None, "tpr_wilson95": wilson(tp, npos), "fpr": round(fp / nneg, 5) if nneg else None, "fpr_wilson95": wilson(fp, nneg)}
    if npos < MINPOS: row["status"] = "too few"
    elif not has: row["status"] = "no tool records"
    else:
        s = row["strict"]
        row["fpr_le_ref"] = s["fpr"] <= REF_FPR; row["meets_f0020_reference"] = s["tpr"] >= REF_TPR and s["fpr"] <= REF_FPR
        row["status"] = "tool does not meet F-0020 reference" if not row["meets_f0020_reference"] else "meets F-0020 reference; head comparison unavailable"
    table.append(row)
sup = [r for r in table if r["positives_in_record_stories"] >= MINPOS]; rep = [r for r in sup if r["has_tool_records"]]
fire_any = [r for r in rep if r["strict"]["fires"] > 0]
summ = {"clef_read_stories": len(R), "stories_with_tool_records": len(rec), "stories_without_tool_records": len(R) - len(rec), "engine_keys": 328,
    "keys_with_change_tool_recipe": sum(r["has_tool_records"] for r in table),
    "keys_ge20_in_1736": sum(r["positives_1736"] >= MINPOS for r in table), "keys_ge20_in_1736_with_recipe": sum(r["positives_1736"] >= MINPOS and r["has_tool_records"] for r in table),
    "keys_ge20_in_record_stories": len(sup), "keys_ge20_in_record_stories_with_recipe": len(rep), "of_those_ever_firing_strict": len(fire_any), "of_those_ever_firing_any_stem": sum(r["any_stem"]["fires"] > 0 for r in rep),
    "keys_too_few_in_record_stories": 328 - len(sup), "keys_ge20_without_tool_records": len(sup) - len(rep),
    "reported_fpr_le_.0025": sum(r["fpr_le_ref"] for r in rep), "reported_tpr_ge_.95": sum(r["strict"]["tpr"] >= REF_TPR for r in rep), "reported_meeting_reference": sum(r["meets_f0020_reference"] for r in rep),
    "max_tpr_strict": max((r["strict"]["tpr"] for r in rep), default=None), "max_tpr_any_stem": max((r["any_stem"]["tpr"] for r in rep), default=None),
    "abandon_rule_fires": len(rep) < 10}
summ["retire_list"] = "none: abandon rule, table is descriptive" if summ["abandon_rule_fires"] else "empty: no key can be marked 'tool passes' (t105 stores per-dial presence/AUROC/F1 only, no per-engine-key head TPR at FPR .0025)"
res = {"item": "I5 part 1", "ref": "T193", "reading": "agreement with Clef, never accuracy", "positive": "Clef stored P >= 0.5 for that engine key (each wording is its own key), as in I4 toolstats", "negatives": "all other record stories", "tool": "I4 records unchanged (noun rule strict = primary, any_stem descriptive); no fire counts as not fired here, for TPR/FPR only", "min_positives": MINPOS, "reference": {"tpr": REF_TPR, "fpr": REF_FPR},
    "t105_head_tpr_at_fpr": "not stored per engine key; 'tool passes' comparison not computable", "inputs_sha256": {str(p): sha(p) for p in (LAB / "clef-q4km.jsonl", LAB / "clef-q4km-w3.jsonl", FIRES, XW, T105, pathlib.Path(__file__))}, "summary": summ, "keys": table}
json.dump(res, open(OUT / "i5_per_key.json", "w"), indent=1)
with open(OUT / "i5_per_key.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["key", "tool", "positives_1736", "positives_records", "status", "fires", "tp", "fp", "tpr", "tpr_lo", "tpr_hi", "fpr", "fpr_lo", "fpr_hi"])
    for r in table:
        s = r.get("strict") if r["status"] not in ("too few",) else None
        w.writerow([r["key"], r["crosswalk_tool"], r["positives_1736"], r["positives_in_record_stories"], r["status"]] + ([s["fires"], s["tp"], s["fp"], s["tpr"], *s["tpr_wilson95"], s["fpr"], *s["fpr_wilson95"]] if s else [""] * 9))
print("PART1", json.dumps(summ), flush=True)
# ---- part 2: draw (L3238). Claim text is hashed, never printed or stored.
import direction_v1 as dv
T = pathlib.Path("/workspace/demo/mockups/structure-live/runs-v7/trace"); FIN = "medtop:04000000"; chain = {}
for l in open(T / "chain.jsonl"):
    d = json.loads(json.loads(l)["line"]); chain[d["id"]] = d
nlp = dv._nlp(); pool = {}; n_rows = 0; files = sorted((T / "a").glob("*.json"), key=lambda p: int(p.stem))
for f in files:
    a = json.load(open(f)); aid = a["article_line"]["id"]; d = chain.get(aid)
    l1 = (((d or {}).get("journal") or {}).get("ids", {}).get("topic") or {}).get("l1")
    if l1 is None or l1 == FIN: continue
    fired = [r for r in dv.read_text(a["text"], nlp) if r["direction"] != "unknown"]
    if fired:
        assert aid not in pool; pool[aid] = (f, a["text"], fired); n_rows += len(fired)
print("pool", len(pool), n_rows, flush=True); assert (len(pool), n_rows) == (1184, 6780), "pool differs from q-i5prep"
draw = []; seen = {}; dups = []
for aid in sorted(pool, key=lambda i: hs("i5-draw-v1|" + i)):
    if len(draw) == 100: break
    f, text, fired = pool[aid]; r = min(fired, key=lambda r: hs(f"{aid}|{r['i']}"))
    th = hs(json.dumps(r["claim"], sort_keys=True, ensure_ascii=False))
    if th in seen: dups.append({"id": aid, "claim_index": r["i"], "claim_sha256": th, "same_as_id": seen[th]}); continue
    seen[th] = aid
    draw.append({"n": len(draw) + 1, "id": aid, "claim_index": r["i"], "trace_file": f.name, "trace_file_sha256": sha(f), "article_text_sha256": hs(text), "claim_sha256": th, "claim_row_sha256": hs(json.dumps(r, sort_keys=True, ensure_ascii=False))})
code = {n: sha(WS / n) for n in ("direction_v1.py", "claims_v1.py", "claims-v1.py", "direction_gate.py", "specs/iptc_condition_v0.json")}; code["resources.csv"] = sha("/workspace/probes/persona/rules_v2/resources.csv"); code["chain.jsonl"] = sha(T / "chain.jsonl"); code["this_script"] = sha(__file__)
out = {"item": "I5 part 2 draw", "rule": "L3238", "saved_before_any_claim_was_read": True, "written": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pool_stories": len(pool), "pool_claim_rows": n_rows, "drawn": len(draw),
    "claim_text_definition": "claim_sha256 = sha256 of the sorted-key JSON of {s,p,o}; an exact duplicate skips that story and takes the next in order", "duplicates_skipped": dups, "inputs_sha256": code, "claims": draw,
    "precision": None, "not_judged": "no validator in code applies literal and binding checks to direction claim rows: facts_lib.check_literal compares a stored span text with the source slice (facts, bundles) and the 'bound' check is inside facts_lib.facts_for for amounts/dates; claim rows carry no verdict from either and neither tests direction. Precision not judged by the builder; 0.80 bar unscored."}
with open(OUT / "i5_draw100.json", "x") as f: json.dump(out, f, indent=1)
print("PART2", len(draw), "dups", len(dups), sha(OUT / "i5_draw100.json"))
