"""T211 / Q38 gates. Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python check-t211.py [--trace <trace folder>]
Counts, ids and pass/fail only. No article text printed. No model, no hosted call, no service touched; live code is imported read-only.
Gates: G1 each rule catches an injected violation | G2 real replay: 0 violations after every committed change | G3 live is_a committer under random proposals vs the independent validator | G4 capability layer and edge evidence | G5 typed-edge well-formedness (info)"""
import sys, os, glob, copy, random, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
WS = "/workspace/knowledge_pipeline/projects/world-state"; sys.path.insert(0, WS); ROOT = "/workspace/knowledge_pipeline"
import typed_graph as TG, consolidate as C
opt = lambda f: sys.argv[sys.argv.index(f) + 1] if f in sys.argv else None
TRACE = opt("--trace") or "/workspace/demo/mockups/structure-live/runs-e2e-104/trace"
bad = []
def gate(name, n_in, n_pass, ok, extra=""):
    print("%s %s | n_in %d n_pass %d value %d violations %s" % ("PASS" if ok else "FAIL", name, n_in, n_pass, n_in - n_pass, extra)); bad.extend([] if ok else [name])
def G(nodes, edges, **kw): return {"nodes": {n: {"status": "PROVISIONAL" if n.startswith("ours:") else None} for n in nodes}, "edges": edges, **kw}
E_ = lambda i, t, s, d, ev=("x",): {"id": i, "type": t, "src": s, "dst": d, "evidence": list(ev)}
# ---- G1 detector self-test: a clean graph gives 0, each injected fault is seen
clean = G(["a", "b", "c"], [E_("1", "is_a", "b", "a"), E_("2", "part_of", "c", "a"), E_("3", "enables", "a", "c"), E_("4", "same_as", "a", "b", ("x", "y")), E_("5", "contradicts", "a", "b")], refs={"x", "y"}, iptc_par={"a": None, "b": "a"})
inj = {"R1": lambda g: g["edges"].append(E_("9", "likes", "a", "b")), "R2 dangling": lambda g: g["edges"].append(E_("9", "related_to", "a", "zz")), "R2 self-loop": lambda g: g["edges"].append(E_("9", "is_a", "a", "a")),
       "R3 cycle": lambda g: g["edges"].append(E_("9", "is_a", "a", "b")), "R4": lambda g: g["edges"].append(E_("9", "part_of", "b", "a")), "R5 none": lambda g: g["edges"].append(E_("9", "enables", "a", "b", ())),
       "R5 unresolved": lambda g: g["edges"].append(E_("9", "supported_by", "a", "b", ("nope",))), "R6": lambda g: g["edges"].append(E_("9", "same_as", "a", "c", ("x",))), "R8 promoted": lambda g: (g["nodes"].update({"ours:z": {"status": "PROMOTED"}})),
       "R8 iptc moved": lambda g: g["edges"].append(E_("9", "is_a", "b", "c")), "R9": lambda g: g["edges"].append(E_("1", "related_to", "a", "b")), "R10": lambda g: g["edges"].extend([E_("9", "is_a", "c", "b"), E_("10", "is_a", "c", "a")])}
c0 = len(TG.violations(clean)); seen = 0
for k, f in inj.items():
    g = copy.deepcopy(clean); f(g); seen += bool(TG.violations(g))
r11 = bool(TG.grew_only(clean, G(["a", "b"], clean["edges"]))) and bool(TG.grew_only(clean, G(["a", "b", "c"], [E_("1", "is_a", "b", "c")] + clean["edges"][1:])))   # removed node; re-parented edge
gate("G1 validator: clean graph 0 violations and every injected fault (%d rules + R11) is seen" % len(inj), len(inj) + 2, seen + (c0 == 0) + r11, c0 == 0 and seen == len(inj) and r11, "clean %d" % c0)
# ---- G2 real replay: base IPTC + each committed candidate, validated after every commit
iptc_par, _ = C.load_iptc()
g4 = [ROOT + "/runs/g4/store.jsonl"] + sorted(glob.glob(ROOT + "/runs/g4/archive/store.jsonl-*")); stores = [C.load_g4(p) for p in g4 if os.path.exists(p)]
items = C.load_trace(TRACE); body = C.consolidate(items, stores, [], (iptc_par, C.load_iptc()[1]))
nodes = {n: {"status": None} for n in iptc_par}; edges = [{"id": "isa:" + n, "type": "is_a", "src": n, "dst": p, "evidence": []} for n, p in iptc_par.items() if p]
cur = {"nodes": nodes, "edges": edges, "refs": None, "iptc_par": iptc_par}; commits = [("base", None)] + [("cand%d" % i, c) for i, c in enumerate(body["candidates"])]
n_ok = 0; prev = None; detail = []
for name, c in commits:
    if c is not None:
        cur = copy.deepcopy(cur); cur["nodes"][c["id"]] = {"status": c["status"]}
        if c.get("is_a"): cur["edges"].append({"id": "isa:" + c["id"], "type": "is_a", "src": c["id"], "dst": c["is_a"], "evidence": []})
    v = TG.violations(cur) + (TG.grew_only(prev, cur) if prev else []); n_ok += not v; detail += [(name, r) for r, _ in v]; prev = cur
# the replay of the body is_a summary must agree with the rebuilt graph
agree = body["is_a"]["nodes"] == len(cur["nodes"]) and body["is_a"]["ours"] == sum(n.startswith("ours:") for n in cur["nodes"]) and body["is_a"]["acyclic"]
gate("G2 real replay (trace %s): validator after every committed change, base + candidates" % os.path.basename(os.path.dirname(TRACE)), len(commits), n_ok, n_ok == len(commits) and agree, "candidates %d, graph nodes %d, edges %d, agrees with consolidate is_a summary %s, THIN (denominator tiny, mostly the IPTC base)" % (len(body["candidates"]), len(cur["nodes"]), len(cur["edges"]), agree) + (" " + str(detail[:5]) if detail else ""))
# ---- G3 live is_a committer under random proposals; the independent validator runs after EVERY accepted commit (and R11: nothing removed)
acc = 0; okc = 0; refused = 0; q = sorted(iptc_par); seeds = 5
def asg(g): return {"nodes": {n: {"status": "PROVISIONAL" if n.startswith("ours:") else None} for n in g.par}, "edges": [{"id": "isa:" + n, "type": "is_a", "src": n, "dst": p, "evidence": []} for n, p in g.par.items() if p], "refs": None, "iptc_par": iptc_par}
for seed in range(seeds):
    rnd = random.Random(1000 + seed); g = C.IsA(iptc_par); ours = []; prev = asg(g)
    for k in range(1000):
        c = rnd.choice(ours) if ours and rnd.random() < 0.5 else "ours:n%d" % rnd.randrange(300); par = rnd.choice(ours + q + [None]) if rnd.random() < 0.9 else "nowhere"
        if not g.add(c, par): refused += 1; continue
        if c not in ours: ours.append(c)
        acc += 1; cu = asg(g); okc += not (TG.violations(cu) + TG.grew_only(prev, cu)); prev = cu
gate("G3 live IsA.add: %d seeds x 1000 random proposals, validator after every accepted commit" % seeds, acc, okc, acc > 0 and okc == acc, "refused proposals %d (cycle/unknown parent); synthetic proposals, not real changes; violations are R11: IsA.add re-parents an existing ours: node and overwrites its old is_a edge with no history kept (live candidates() never re-adds, so 0 in G2)" % refused)
# ---- G4 consolidated edges and capability layer on the real inputs
by = {i["id"] for i in items}; arts = {a for S in stores for a in S["arts"]}; refs = by | arts
E = body["edges"]; cap = body["capabilities"]; capids = {n["id"] for n in cap["nodes"]}
rules = [("edge ids unique", len({e["id"] for e in E}) == len(E)),
         ("every edge has >= 1 fragment and >= 1 lineage line", sum(1 for e in E if e["fragments"] and e["lineage"]) == len(E)),
         ("every fragment art resolves to a trace item or a G4 article record", sum(1 for e in E if all(f["art"] in refs for f in e["fragments"])) == len(E)),
         ("fragments_n equals the fragments listed", sum(1 for e in E if e["fragments_n"] == len(e["fragments"])) == len(E)),
         ("every edge capability id is a capability node", sum(1 for e in E if set(e.get("capabilities") or []) <= capids) == len(E)),
         ("every placement points at a capability node", sum(1 for p in cap["placements"] if p["capability"] in capids) == len(cap["placements"])),
         ("every capability node and candidate is PROVISIONAL", sum(1 for n in cap["nodes"] if n["status"] == "PROVISIONAL") + sum(1 for c in body["candidates"] if c["status"] == "PROVISIONAL") == len(cap["nodes"]) + len(body["candidates"])),
         ("capability ids are cap: ids and unique", len(capids) == len(cap["nodes"]) and all(i.startswith("cap:") for i in capids)),
         ("candidate ids unique, ours: prefix, parent is a known is_a node", len({c["id"] for c in body["candidates"]}) == len(body["candidates"]) and all(c["id"].startswith("ours:") and (c["is_a"] is None or c["is_a"] in iptc_par) and not c["is_a_refused"] for c in body["candidates"]))]
print("INFO G4 sizes: edges %d, capability nodes %d, placements %d, candidates %d, refs %d" % (len(E), len(capids), len(cap["placements"]), len(body["candidates"]), len(refs)))
for nm, ok in rules: print("%s G4 %s" % ("PASS" if ok else "FAIL", nm)); bad.extend([] if ok else ["G4 " + nm])
gate("G4 all structural rules on real consolidated output", len(rules), sum(ok for _, ok in rules), all(ok for _, ok in rules), "edges %d" % len(E))
# ---- G5 info: typed relation coverage (the consolidated edges carry raw predicates, not the eight typed relations)
unk = sum(1 for e in E if (e["subj"] or "").startswith("unk:") or str(e.get("obj") or "").startswith("unk:"))
print("INFO G5 typed relations present in the real graph: is_a only (%d edges); part_of/enables/requires/related_to/same_as/supported_by/contradicts: 0 committed, so R4-R7 are proven on injected cases only. Assertion edges with an unk: endpoint: %d of %d" % (len(edges) + sum(1 for c in body["candidates"] if c.get("is_a")), unk, len(E)))
print("ALL PASS" if not bad else "FAILED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
