"""I10a (research ledger T198): condition as atomic fields (change type plus dial noun) as features beside the v6b-student embedding, t105 harness, 5-fold, 1,736 Clef-read stories.
Reference = Clef's stored reading: agreement, not accuracy. Copies of the label files; no pipeline, head or live file changed. Run: ... card   then   ... run"""
import os, sys, json, re, csv, time, shutil, hashlib, pathlib, collections
os.environ.setdefault("OMP_NUM_THREADS", "8")
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); os.chdir(WS); sys.path.insert(0, str(WS))
OUT = WS / "runs/pulse/q-i10a"; LAB = pathlib.Path("/workspace/data/newsreader/labels"); FILES = ("clef-q4km.jsonl", "clef-q4km-w3.jsonl")
ONNX = WS / "runs/embeds/student_v6b-student.onnx"; TOK = WS / "runs/embeds/leaf_tokenizer.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
CARD = {"round": "I10a / T198", "data": "1,736 Clef-read stories (union by id of the two clef-q4km label files, copies in copies/); 11 dial heads (50 or more stories) + presence head",
 "harness": "t105: StratifiedKFold(5, shuffle, random_state=7) per head, LogisticRegression(C=4.0, class_weight=balanced), out-of-fold; F1 at 0.5 and AUROC on pooled out-of-fold scores",
 "arms": {"sparse_1200": "t105 baseline reproduced: word and char TF-IDF, first 1200 words, max_iter 400 (the card's 'embedding-only' figures 0.54 / 0.95 / 0.856 are these sparse heads)", "v6b": "v6b-student ONNX embedding only, 64 word pieces of title + start of text (recipe of dial_heads_cv.py), max_iter 2000", "v6b_tools": "JUDGED ARM: v6b embedding + tool features, max_iter 2000", "sparse_1200_tools": "descriptive: sparse_1200 + tool features, max_iter 400"},
 "tool_features": "log1p counts per story from analyze2.build_bundles on facts_lib.nlp parse of title + '. ' + text (first 12000 chars): asserted up/down bundles whose thing matches a dial's condition or resource name, per 11 dials x up/down x strict(all stems)/any stem; counts per change type (5) asserted; counts of non-asserted bundles",
 "bar": "v6b_tools: macro F1 >= 0.59 AND macro AUROC >= 0.95 AND presence AUROC >= 0.87 (provisional bars)",
 "noise_and_abandon": "fold SD (ddof 1) of the per-fold macro F1 over the 11 dials, measured on the sparse_1200 baseline run; if it exceeds 0.05 record 'inconclusive' and claim no gain",
 "priority16_rule": "a priority key (dial|direction, evidence/step3-truth-recon.md) counts as expressible as atomic fields only if the crosswalk gives the change tool to at least one of its attributes AND a strict dial-noun bundle of that direction occurs in at least 1 of the 1,736 stories; any-stem count is descriptive",
 "one_run": "one feature set, no tuning after scores; no restricted set read (MAVEN-FACT, CheckThat, MN-DS not opened)", "comparisons_to_union_head": 0}
if sys.argv[1] == "card":
    for f in FILES: shutil.copyfile(LAB / f, OUT / "copies" / f)
    CARD["inputs_sha256"] = {**{f: sha(OUT / "copies" / f) for f in FILES}, "onnx": sha(ONNX), "tokenizer": sha(TOK), "script": sha(__file__), "t105_engine_heads.py": sha(WS / "t105_engine_heads.py"), "analyze2.py": sha(WS / "analyze2.py"), "extract.py": sha(WS / "extract.py"), "field_crosswalk_v1.json": sha(WS / "specs/field_crosswalk_v1.json"), "i5_per_key.csv": sha(WS / "runs/pulse/q-i5/i5_per_key.csv")}
    with open(OUT / "card.json", "x") as f: json.dump(dict(CARD, written=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())), f, indent=1)
    print("card", sha(OUT / "card.json")); sys.exit(0)
card = json.load(open(OUT / "card.json")); assert card["inputs_sha256"]["script"] == sha(__file__)
import numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score, f1_score
from scipy.sparse import hstack, csr_matrix
import analyze2 as A2, facts_lib as FL, direction_v1 as DV, extract as EX
T0 = time.time(); print("pid", os.getpid(), flush=True)
rows = {}
for fn in FILES:
    assert sha(OUT / "copies" / fn) == card["inputs_sha256"][fn]
    for l in open(OUT / "copies" / fn):
        r = json.loads(l); rows.setdefault(r["id"], r)
R = list(rows.values()); N = len(R); assert N == 1736
dc = collections.Counter(x["dial"] for r in R for x in (r.get("readings") or [])); dials = [d for d, n in dc.items() if n >= 50]; assert len(dials) == 11
# ---- embeddings
tk = Tokenizer.from_file(str(TOK)); tk.enable_truncation(max_length=64); tk.no_padding(); so = ort.SessionOptions(); so.intra_op_num_threads = 4; sess = ort.InferenceSession(str(ONNX), so, providers=["CPUExecutionProvider"])
def emb(t):
    e = tk.encode(re.sub(r"\s+", " ", t)[:1200]); i = np.array([e.ids], dtype=np.int64); return sess.run(None, {"input_ids": i, "attention_mask": np.ones_like(i)})[0][0]
E = np.array([emb(r["title"] + ". " + r["text"][:1100]) for r in R], dtype=np.float64); assert E.ndim == 2; print("embedded", E.shape, round(time.time() - T0), flush=True)
# ---- tool features
ST = {"and", "the", "of", "in", "for", "from"}
stems = lambda s: {DV._stem(w) for w in re.findall(r"[a-z]+", s.lower()) if w not in ST}
conds = {c["condition"]: c for c in json.load(open("specs/iptc_condition_v0.json"))["rows"]}; rname = {x["id"]: x["name"] for x in csv.DictReader(open("/workspace/probes/persona/rules_v2/resources.csv"))}
xw = json.load(open("specs/field_crosswalk_v1.json"))["rows"]; res_of = {o["dial"]: o.get("resource_id") for o in xw if o.get("dial")}
pr = re.findall(r"^\| \d+ \| (\w+)\\\|(\w+) \|", open("/workspace/knowledge_pipeline/integration-2026-12-03/evidence/step3-truth-recon.md").read(), re.M); assert len(pr) == 16
all_d = list(dict.fromkeys(dials + [d for d, _ in pr]))
def names(d): return [s for s in (stems(conds.get(d, {}).get("name", "")), stems(rname.get(res_of.get(d) or conds.get(d, {}).get("resource"), ""))) if s]
NM = {d: names(d) for d in all_d}; TYPES = list(EX.COND); F = []; seen = collections.defaultdict(lambda: {"strict": 0, "any_stem": 0}); cnt = collections.Counter()
for i, r in enumerate(R):
    text = re.sub(r"\s+", " ", (r["title"] or "") + ". " + (r["text"] or ""))[:12000]; bundles, _ = A2.build_bundles(FL.nlp(text), text, [])
    c = collections.Counter(); here = set()
    for b in bundles:
        if not b["asserted"]: c["nonasserted"] += 1; continue
        c["type_" + b["condition"]] += 1
        if b["direction"] not in ("up", "down"): continue
        th = stems(b["thing"]); cnt["asserted_directed"] += 1
        for d in all_d:
            for m, ok in (("strict", any(s <= th for s in NM[d])), ("any_stem", any(s & th for s in NM[d]))):
                if ok: c[(d, b["direction"], m)] += 1; here.add((d, b["direction"], m))
    for d, dr, m in here: seen[(d, dr)][m] += 1
    F.append([c[(d, dr, m)] for d in dials for dr in ("up", "down") for m in ("strict", "any_stem")] + [c["type_" + t] for t in TYPES] + [c["nonasserted"]])
    if i % 400 == 0: print("tools", i, round(time.time() - T0), flush=True)
F = np.log1p(np.array(F, dtype=np.float64)); B = np.hstack([E, F]); print("features", F.shape, "nonzero share", round(float((F > 0).mean()), 4), flush=True)
# ---- heads
def full(r): return " ".join(r["text"].split()[:1200])
txt = [full(r) for r in R]
def feats(tr, te):
    w = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True, max_features=60000); c = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=5, sublinear_tf=True, max_features=60000)
    return hstack([w.fit_transform(tr), c.fit_transform(tr)]).tocsr(), hstack([w.transform(te), c.transform(te)]).tocsr()
ARMS = ("sparse_1200", "v6b", "v6b_tools", "sparse_1200_tools")
def head(y):
    y = np.array(y); p = {a: np.zeros(N) for a in ARMS}; folds = []
    for a, b in StratifiedKFold(5, shuffle=True, random_state=7).split(txt, y):
        folds.append(b); Xa, Xb = feats([txt[i] for i in a], [txt[i] for i in b])
        for arm, (tr, te, mi) in {"sparse_1200": (Xa, Xb, 400), "sparse_1200_tools": (hstack([Xa, csr_matrix(F[a])]).tocsr(), hstack([Xb, csr_matrix(F[b])]).tocsr(), 400), "v6b": (E[a], E[b], 2000), "v6b_tools": (B[a], B[b], 2000)}.items():
            p[arm][b] = LogisticRegression(C=4.0, max_iter=mi, class_weight="balanced").fit(tr, y[a]).predict_proba(te)[:, 1]
    out = {}
    for arm in ARMS:
        q = p[arm]; out[arm] = {"auroc": float(roc_auc_score(y, q)), "f1": float(f1_score(y, q >= 0.5)), "fold_f1": [float(f1_score(y[b], q[b] >= 0.5)) for b in folds], "fold_auroc": [float(roc_auc_score(y[b], q[b])) for b in folds]}
    return int(y.sum()), out
pres = head([1 if r.get("readings") else 0 for r in R]); print("presence done", {a: round(pres[1][a]["auroc"], 4) for a in ARMS}, round(time.time() - T0), flush=True)
per = {}
for d in dials:
    per[d] = head([1 if any(x["dial"] == d for x in (r.get("readings") or [])) else 0 for r in R]); print(d, {a: round(per[d][1][a]["f1"], 3) for a in ARMS}, round(time.time() - T0), flush=True)
summ = {}
for arm in ARMS:
    ff = np.array([per[d][1][arm]["fold_f1"] for d in dials]).mean(0); fa = np.array([per[d][1][arm]["fold_auroc"] for d in dials]).mean(0)
    summ[arm] = {"macro_f1": round(float(np.mean([per[d][1][arm]["f1"] for d in dials])), 4), "macro_auroc": round(float(np.mean([per[d][1][arm]["auroc"] for d in dials])), 4), "presence_auroc": round(pres[1][arm]["auroc"], 4),
                 "fold_macro_f1": [round(float(x), 4) for x in ff], "fold_sd_macro_f1": round(float(ff.std(ddof=1)), 4), "fold_sd_macro_auroc": round(float(fa.std(ddof=1)), 4), "fold_sd_presence_auroc": round(float(np.std(pres[1][arm]["fold_auroc"], ddof=1)), 4)}
J = summ["v6b_tools"]; sd = summ["sparse_1200"]["fold_sd_macro_f1"]
crit = {"macro_f1_ge_0.59": J["macro_f1"] >= 0.59, "macro_auroc_ge_0.95": J["macro_auroc"] >= 0.95, "presence_auroc_ge_0.87": J["presence_auroc"] >= 0.87}
verdict = "inconclusive (fold SD above 0.05)" if sd > 0.05 else ("bar met" if all(crit.values()) else "bar not met")
i5 = list(csv.DictReader(open("runs/pulse/q-i5/i5_per_key.csv")))
def i5d(d):
    ks = [x for x in i5 if x["key"].startswith("a|" + d + "|")]; big = [x for x in ks if x["status"] != "too few"]
    tp = [float(x[c]) for x in big for c in x if "tpr" in c.lower() and "lo" not in c.lower() and "hi" not in c.lower() and x[c] and c.lower().endswith("tpr")]
    return {"attribute_keys": len(ks), "keys_with_20_positives": len(big), "best_tool_tpr": max(tp) if tp else None}
table = {d: {"positives": per[d][0], **{a: {"f1": round(per[d][1][a]["f1"], 4), "auroc": round(per[d][1][a]["auroc"], 4)} for a in ARMS}, "delta_f1_tools_on_v6b": round(per[d][1]["v6b_tools"]["f1"] - per[d][1]["v6b"]["f1"], 4), "i5_tool": i5d(d)} for d in dials}
p16 = []
for d, dr in pr:
    tool = any(o.get("dial") == d and o.get("direction") == dr and o.get("tool") == "change-lexicon+dial-noun" for o in xw); s = seen[(d, dr)]
    p16.append({"key": d + "|" + dr, "crosswalk_change_tool": tool, "stories_strict": s["strict"], "stories_any_stem": s["any_stem"], "expressible_strict": tool and s["strict"] > 0, "expressible_any_stem": tool and s["any_stem"] > 0})
# check against the I4 tool records on the 880
fires = {x["id"]: x for x in map(json.loads, open("runs/pulse/q-i4-arm/per_story_fires.jsonl"))}
base = {"recorded_t105_first_1200_words": {"macro_f1": 0.5407, "macro_auroc": 0.9505, "presence_auroc": 0.8556}}
out = {"round": "I10a / T198", "reference": "Clef's stored reading: agreement with Clef, not accuracy (no outside truth for conditions, L192)", "stories": N, "dial_heads": len(dials), "judged_arm": "v6b_tools", "arms": summ, **base,
       "criteria": crit, "baseline_fold_sd_macro_f1": sd, "verdict": verdict, "tools_gain_on_v6b_macro_f1": round(J["macro_f1"] - summ["v6b"]["macro_f1"], 4), "tools_gain_on_sparse_macro_f1": round(summ["sparse_1200_tools"]["macro_f1"] - summ["sparse_1200"]["macro_f1"], 4),
       "per_dial": table, "priority16": p16, "priority16_expressible_strict": sum(x["expressible_strict"] for x in p16), "priority16_expressible_any_stem": sum(x["expressible_any_stem"] for x in p16), "priority16_with_crosswalk_tool": sum(x["crosswalk_change_tool"] for x in p16),
       "tool_feature_count": F.shape[1], "asserted_directed_bundles": cnt["asserted_directed"], "stories_with_i4_records": len([r for r in R if r["id"] in fires]), "copies_unchanged": all(sha(OUT / "copies" / f) == card["inputs_sha256"][f] for f in FILES), "card_sha256": sha(OUT / "card.json"), "seconds": round(time.time() - T0)}
with open(OUT / "result.json", "x") as f: json.dump(out, f, indent=1)
print(json.dumps({k: out[k] for k in ("arms", "criteria", "verdict", "tools_gain_on_v6b_macro_f1", "tools_gain_on_sparse_macro_f1", "priority16_expressible_strict", "priority16_expressible_any_stem", "priority16_with_crosswalk_tool", "asserted_directed_bundles", "seconds")}))
