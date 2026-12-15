"""T340: score where noun terms land on the IPTC top-level topics, against editor labels (HuffPost News Category, CC BY 4.0).
Read-only on the pack code. CPU only. Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python score_placement.py [per_category]
Pass line fixed in the ledger before the run (T340 prediction): A >= 0.50 and A >= 1.5 x control. Writes /workspace/data/probe-runs-v2/t340/result.json."""
import sys, json, random, collections, time
sys.path.insert(0, "/workspace/knowledge_pipeline/projects/world-state")
import facts_lib as FL
from structure_pack import Pack
# label map pinned BEFORE running: HuffPost category -> IPTC top-level topic (label text, as Pack.lab gives it)
MAP = {"POLITICS": "politics and government", "BUSINESS": "economy, business and finance", "CRIME": "crime, law and justice", "RELIGION": "religion",
       "SCIENCE": "science and technology", "TECH": "science and technology", "EDUCATION": "education", "COLLEGE": "education",
       "ENVIRONMENT": "environment", "GREEN": "environment", "SPORTS": "sport", "WELLNESS": "health",
       "ENTERTAINMENT": "arts, culture, entertainment and media", "ARTS": "arts, culture, entertainment and media", "COMEDY": "arts, culture, entertainment and media"}
PER = int(sys.argv[1]) if len(sys.argv) > 1 else 120
rows = collections.defaultdict(list)
for l in open("/workspace/data/external/news_category/data.json"):
    r = json.loads(l)
    if r["category"] in MAP and r["short_description"].strip(): rows[r["category"]].append(r)
rng = random.Random(7); stories = []
for c in sorted(rows): stories += [(c, r) for r in rng.sample(rows[c], min(PER, len(rows[c])))]
pk = Pack(FL.nlp); l1 = {}
for q in pk.node:
    if not pk.par.get(q): l1[pk.lab(q)] = q
truthq = {c: l1.get(MAP[c]) for c in MAP}; missing = {c: MAP[c] for c in MAP if truthq[c] is None}
if missing: print("LABELS NOT IN TREE", missing); sys.exit(1)
t0 = time.time(); per = []
for c, r in stories:
    doc = FL.nlp(r["headline"] + ". " + r["short_description"]); terms = pk.terms(doc); placed = []
    for w in terms:
        cand = pk.place(w)
        if cand: placed.append([pk.chain(x[1])[0] for x in cand])   # top-level topic of every candidate, in rank order
    per.append({"c": c, "truth": truthq[c], "n_terms": len(terms), "placed": placed})
def share(items, truth_of):
    n = a = anyc = 0
    for it in items:
        for ch in it["placed"]:
            n += 1; t = truth_of(it); a += ch[0] == t; anyc += t in ch
    return n, a, anyc
n, a, anyc = share(per, lambda it: it["truth"])
ctrl = random.Random(11); na = aa = ay = 0
for it in per:   # control: this story's truth, another story's (other category) terms
    while True:
        o = ctrl.choice(per)
        if o["c"] != it["c"] and MAP[o["c"]] != MAP[it["c"]]: break
    for ch in o["placed"]: na += 1; aa += ch[0] == it["truth"]; ay += it["truth"] in ch
tot = sum(i["n_terms"] for i in per)
bycat = {}
for c in sorted({p["c"] for p in per}):
    sub = [p for p in per if p["c"] == c]; nn, aa_, _ = share(sub, lambda it: it["truth"]); bycat[c] = {"stories": len(sub), "placed_terms": nn, "A": round(aa_ / nn, 3) if nn else None}
res = {"stories": len(per), "terms": tot, "placed_terms": n, "placed_share": round(n / tot, 3), "A_first_choice": round(a / n, 3), "A_any_candidate": round(anyc / n, 3),
       "control_first_choice": round(aa / na, 3), "control_any_candidate": round(ay / na, 3), "ratio_first_choice": round((a / n) / (aa / na), 2),
       "line1_A_at_least_0.50": a / n >= 0.5, "line2_ratio_at_least_1.5": (a / n) / (aa / na) >= 1.5, "by_category": bycat, "seconds": round(time.time() - t0, 1), "per_category": PER, "seed": 7}
json.dump(res, open("/workspace/data/probe-runs-v2/t340/result.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "by_category"}, indent=1))
