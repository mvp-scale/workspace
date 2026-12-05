"""I4 (research ledger T192): tool arm in the P0a replay harness, 880 Step 1 stories. Rules L3226/L3244. No pass verdict, no new bar.
Router arm = p0a_router_tolerance_d.py executed unchanged up to its bootstrap section (source prefix exec), output redirected here.
Run from projects/world-state:  ... i4_tool_arm.py card   (writes card.json, no arm is run)   then   ... i4_tool_arm.py run"""
import os, sys, json, time, csv, re, hashlib, pathlib, collections
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); OUTD = WS / "runs/pulse/q-i4-arm"; os.chdir(WS); sys.path.insert(0, str(WS))
P0A = WS / "p0a_router_tolerance_d.py"; XW = WS / "specs/field_crosswalk_v1.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
CARD = {"round": "I4 / T192", "rules": ["L3226", "L3244"], "written_before_any_tool_arm": True,
 "data": "880 Step 1 stories (clef-q4km.jsonl ids that are in clef-q4km-w3.jsonl); 180 engine outputs; tolerance (d) as in p0a_router_tolerance_d.py",
 "arms": ["router_only", "tools_only", "tools_then_router"],
 "primary_setting": {"fp_quota": 0.001, "miss_quota": 0.05},
 "metrics": ["share of 180 outputs inside tolerance (d)", "median ratio", "max ratio", "answered share of the 328 keys (cells over 880 stories)", "Clef requests removed per story at the engine's own grouping (classify.ask: 20 keys per request in key order, 17 requests; a request is removed only if all its keys are answered)"],
 "abandon_rule": "router_only share inside outside 0.667 +/- 0.03: stop, tool arms not read",
 "tool_recipe": "fable-migration-plan.md M1(b): non-negated, asserted change bundle (analyze2.build_bundles on facts_lib.nlp parse) whose direction equals the key's direction and whose thing stem-matches the dial's condition or resource name; only keys with tool 'change-lexicon+dial-noun' in specs/field_crosswalk_v1.json",
 "noun_rule_primary": "direction_v1 link rule, unchanged: EVERY 5-letter stem of the condition name (iptc_condition_v0.json) or of the resource name (resources.csv) is present in the bundle's thing",
 "noun_rule_descriptive": "any_stem: ANY stem of either name is in the thing (looser reading by the builder, descriptive only)",
 "tool_answer": "fire = yes at the key's median positive value (same value the router uses). No fire = NOT answered (never 'no'). Unanswered keys keep Clef's own reading in the replay, as in the router arm",
 "tools_then_router": "tool yes where it fires, else router yes/no, else Clef",
 "not_answered_by_tools": "validator keys (no firing rule recorded), story-type-map g keys (a head; the replay replaces attribute keys only), x|recent date-arith, all keys with tool none",
 "text_seen": {"tools": "title + '. ' + article text field of clef-q4km.jsonl, whitespace collapsed, first 12000 characters; no boilerplate removal", "router": "title + teaser (queue.sqlite)", "clef_reference": "stored readings in clef-q4km.jsonl (article text per L2566)"},
 "reading": "descriptive; a pass would read only 'inside Step 1 tolerance on the reused 880', never accuracy or GPU relief; no worth-using bar, no engine change, no regrouping",
 "units": "p0a harness gives engine outputs only; no per-story or daily-rate tolerance units",
 "inputs_sha256": {"p0a_router_tolerance_d.py": sha(P0A), "field_crosswalk_v1.json": sha(XW), "this_script": sha(__file__)}}
if sys.argv[1] == "card":
    with open(OUTD / "card.json", "x") as f: json.dump(dict(CARD, written=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())), f, indent=1)
    print("card written", sha(OUTD / "card.json")); sys.exit(0)
assert sys.argv[1] == "run"; card = json.load(open(OUTD / "card.json")); assert card["inputs_sha256"] == CARD["inputs_sha256"], "inputs changed after the card"
T = time.time(); print("pid", os.getpid(), flush=True)
os.environ["OUT"] = str(OUTD / "router_repro")
src = open(P0A).read(); cut = src.index("# bootstrap over stories"); G = {"__name__": "p0a_prefix", "__file__": str(P0A)}
exec(compile(src[:cut], str(P0A), "exec"), G)
np = G["np"]; res0 = G["res"]; r = res0["router_vs_clean"]
repro = {"share_inside_d": r["share_inside_d"], "median_ratio": r["median_ratio_to_d"], "max_ratio": r["max_ratio"], "answered_share": res0["answered_cell_share_router"], "recorded": {"share_inside_d": 0.667, "median_ratio": 0.732, "max_ratio": 1.501, "answered_share": 0.651}}
repro["within_noise"] = abs(r["share_inside_d"] - 0.667) <= 0.03; print("REPRO", repro, flush=True)
if not repro["within_noise"]:
    json.dump({"stopped": "abandon rule", "reproduction": repro}, open(OUTD / "i4_result.json", "w"), indent=1); sys.exit(3)
# ---- tool evidence (existing chain tools) ----
import analyze2 as A2, facts_lib as FL, direction_v1 as DV
rows, stories, keys, SN = G["rows"], G["stories"], G["keys"], G["SN"]; medpos, yes_, no_, akeys, told = G["medpos"], G["yes_"], G["no_"], G["akeys"], G["told"]
assert list(SN.C.QS) == keys == list(rows[0]["P"]), "key order differs from the engine's question order"
xw = {o["key"]: o for o in json.load(open(XW))["rows"]}; toolkeys = [j for j in akeys if xw[keys[j]]["tool"] == "change-lexicon+dial-noun"]
ST = {"and", "the", "of", "in", "for", "from"}
stems = lambda s: {DV._stem(w) for w in re.findall(r"[a-z]+", s.lower()) if w not in ST}
cname = {c["condition"]: c["name"] for c in json.load(open("specs/iptc_condition_v0.json"))["rows"]}; rname = {x["id"]: x["name"] for x in csv.DictReader(open("/workspace/probes/persona/rules_v2/resources.csv"))}
names = {}
for j in toolkeys:
    o = xw[keys[j]]; names[j] = [s for s in (stems(cname.get(o["dial"], "")), stems(rname.get(o["resource_id"], ""))) if s]
fire = {m: np.zeros((880, len(keys)), bool) for m in ("strict", "any_stem")}; recs = []; nb = collections.Counter()
for i, row in enumerate(rows):
    text = re.sub(r"\s+", " ", (row["title"] or "") + ". " + (row["text"] or ""))[:12000]; doc = FL.nlp(text); bundles, info = A2.build_bundles(doc, text, [])
    use_ = [b for b in bundles if b["asserted"] and b["direction"] in ("up", "down")]; nb["bundles"] += len(bundles); nb["asserted_directed"] += len(use_); nb["stories_with_usable_bundle"] += bool(use_)
    ev = {"strict": {}, "any_stem": {}}
    for b in use_:
        th = stems(b["thing"])
        for j in toolkeys:
            if xw[keys[j]]["direction"] != b["direction"]: continue
            for m, ok in (("strict", any(s <= th for s in names[j])), ("any_stem", any(s & th for s in names[j]))):
                if ok: fire[m][i, j] = True; ev[m].setdefault(keys[j], {"thing": b["thing"], "word": b["text"], "span": b["span"], "factuality": b["factuality"]})
    recs.append({"id": row["id"], "text_chars": len(text), "usable_bundles": len(use_), "fires_primary": ev["strict"], "fires_any_stem": ev["any_stem"], "router_yes_cells": int(yes_[i, akeys].sum()), "router_no_cells": int(no_[i, akeys].sum())})
    if i % 200 == 0: print("tools", i, round(time.time() - T), flush=True)
with open(OUTD / "per_story_fires.jsonl", "w") as f:
    for x in recs: f.write(json.dumps(x) + "\n")
# ---- arms ----
none = np.zeros_like(yes_)
def arm(f, router):
    y = f | (yes_ if router else none); n = (no_ & ~f) if router else none; ans = np.zeros_like(yes_); ans[:, akeys] = (y | n)[:, akeys]
    V = []
    for i in range(880):
        P = dict(rows[i]["P"])
        for j in akeys:
            if y[i, j]: P[keys[j]] = float(medpos[j])
            elif n[i, j]: P[keys[j]] = 0.0
        V.append((SN.readings_of(SN.presence(P)), stories[i]["w"]))
    d = np.abs(SN.replay(V) - G["clean"]) / told
    chunks = [list(range(k, min(k + 20, len(keys)))) for k in range(0, len(keys), 20)]; rem = np.array([ans[:, c].all(axis=1) for c in chunks])
    return {"outputs_inside_d": int((d <= 1).sum()), "n_outputs": int(d.size), "share_inside_d": round(float((d <= 1).mean()), 4), "median_ratio": round(float(np.median(d)), 4), "max_ratio": round(float(d.max()), 3),
            "answered_cells": int(ans.sum()), "answered_share_328": round(float(ans.sum() / (880 * len(keys))), 5), "clef_requests_per_story": len(chunks), "clef_requests_removed_per_story_mean": round(float(rem.sum(axis=0).mean()), 4), "stories_with_any_request_removed": int(rem.any(axis=0).sum())}
def toolstats(f):
    clef = np.zeros_like(yes_)
    for j in akeys: clef[:, j] = [(rows[i]["P"][keys[j]] >= 0.5) for i in range(880)]
    c = f[:, akeys]; return {"fired_cells": int(c.sum()), "stories_with_a_fire": int(c.any(axis=1).sum()), "keys_that_ever_fire": int(c.any(axis=0).sum()), "fired_cells_where_clef_wording_p_ge_0.5": int((f & clef)[:, akeys].sum()), "fired_cells_router_said_no": int((f & no_)[:, akeys].sum())}
A = {"router_only": arm(none, True), "tools_only": arm(fire["strict"], False), "tools_then_router": arm(fire["strict"], True)}
D = {"any_stem_tools_only": arm(fire["any_stem"], False), "any_stem_tools_then_router": arm(fire["any_stem"], True)}
assert abs(A["router_only"]["share_inside_d"] - r["share_inside_d"]) < 1e-9 and abs(A["router_only"]["max_ratio"] - r["max_ratio"]) < 1e-3, "arm code differs from p0a router"
cov = {"engine_keys": len(keys), "attribute_keys": len(akeys), "keys_with_change_tool_recipe_in_crosswalk": len(toolkeys), "crosswalk_tool_counts": dict(collections.Counter(o["tool"] for k, o in xw.items() if k in set(keys))),
       "primary": toolstats(fire["strict"]), "any_stem": toolstats(fire["any_stem"]), "bundles": dict(nb)}
out = {"card_sha256": sha(OUTD / "card.json"), "reproduction": repro, "arms_primary": A, "descriptive": D, "mapping_coverage": cov, "controls_from_p0a_prefix": {k: res0[k] for k in ("cpu_only_vs_clean", "clef_w0_vs_w1")},
       "units": "engine outputs only; the harness gives no per-story or daily-rate tolerance units; no bootstrap intervals in this run", "seconds": round(time.time() - T)}
json.dump(out, open(OUTD / "i4_result.json", "w"), indent=1); print(json.dumps(out, indent=1))
