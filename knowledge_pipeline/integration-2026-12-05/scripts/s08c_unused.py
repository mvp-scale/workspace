"""Queue S08c (method row 8) on CPU: key student plus unused compatible Clef-labelled stories. Arms and rules: runs/pulse/q-s08c/card.txt, written before the run.
AGREEMENT WITH CLEF, not accuracy; closes no step. Writes only into $OUT (new files)."""
import os, re, json, time, pathlib, collections, numpy as np
from ks_common import *
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import average_precision_score
OUT = pathlib.Path(os.environ["OUT"]); assert (OUT / "card.txt").exists() and not (OUT / "result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
lab, src, reads, keys, main, pos, Y, W = load(); first = [src[r["id"]] for r in lab]; ids880 = {r["id"] for r in lab}; QK = set(first[0]["P"])
al = lambda t: re.sub(r"[\W_]+", "", t.lower()); tkey = lambda r: al(r["title"]); xkey = lambda r: al(r["text"])
t880 = {tkey(r) for r in first}; x880 = {xkey(r) for r in first}; blob = "\n".join(al(r["title"] + r["text"]) for r in first)
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r["title"]) for r in frozen} - {""}
titles = {}
for f in ("train_in", "r1_local_in", "r1_kaggle_in", "c1_in", "r3_in", "r5_in", "r5_in_v1", "country_in", "prelabelled_in", "prelabelled2_in"):
    for r in J(B + f"clef-labels/{f}.jsonl"): titles.setdefault(r["id"], []).append(r["title"])
seen_id, seen_t, seen_x, report = set(), set(), set(), {}
def take(name, rows):
    kept = []; c = collections.Counter(read=len(rows))
    for r in rows:
        assert set(r["P"]) == QK
        t, x = tkey(r), xkey(r)
        if r["id"] in ids880 or (t and t in t880) or x in x880 or (len(x) >= 80 and x[:80] in blob) or (len(t) >= 40 and t in blob): c["dup_of_880"] += 1
        elif r["id"] in fid or (t and t in ft): c["in_frozen_test"] += 1
        elif r["id"] in seen_id or (t and t in seen_t) or (x and x in seen_x): c["dup_among_extras"] += 1
        else: kept.append(r); seen_id.add(r["id"]); seen_t.add(t); seen_x.add(x); c["used"] += 1
    report[name] = dict(c); return kept
# S08b arm B extras, exactly as S08b chose them
titles_n = {norm(r["title"]).lower() for r in first}; texts_n = {norm(r["text"]).lower() for r in first}
E0 = [r for r in reads if r["id"] not in ids880 and norm(r["title"]).lower() not in titles_n and norm(r["text"]).lower() not in texts_n]; assert len(E0) == 855
for r in E0: seen_id.add(r["id"]); seen_t.add(tkey(r)); seen_x.add(xkey(r))
overlap_E0_frozen = sum(r["id"] in fid or tkey(r) in ft for r in E0)
E1 = take("clef-q4km-ext", J(B + "newsreader/labels/clef-q4km-ext.jsonl"))
E2 = []
for f in ("c1", "r1_local", "r1b", "r3", "r5", "pilot50", "pilot_w4", "pilot_w8", "pilots_train", "kaggle_pilot2_train"):
    rows = []
    for r in J(B + f"clef-labels/{f}.jsonl"):
        assert r["teacher"] == "clef-flash-q4km"; s = r["state_text"]
        m = [t for t in titles.get(r["id"], []) if s.startswith(t + ". ")]
        title, text = (m[0], s[len(m[0]) + 2:]) if m else s.partition(". ")[::2]
        rows.append({"id": r["id"], "P": r["P"], "title": title, "text": text})
    E2 += take(f, rows)
extra = E0 + E1 + E2; n0, n1, n2 = len(E0), len(E0) + len(E1), len(extra)
assert not ({r["id"] for r in E1 + E2} & (fid | ids880))
SE = np.stack([single_rule(r["P"], keys) for r in extra]); body = Body("potion-base-32M", first + extra)
print(json.dumps(report), "extras", n0, n1, n2, "E0 in frozen", overlap_E0_frozen, flush=True)
arms = {"R": n0, "a": n1, "b": n2}; oof = {}; cut = {}
def fit(tr, te, n):
    return body.fit_predict(np.r_[tr, 880 + np.arange(n)], te, np.concatenate([Y[tr], SE[:n]]), np.concatenate([W[tr], np.ones_like(SE[:n])]))
def thresholds(y, p):
    out = {"fpr_cap": np.full(len(keys), np.inf), "max_f1": np.full(len(keys), np.inf)}
    for j in range(len(keys)):
        c = np.unique(p[:, j])[::-1]; hit = p[:, j][None, :] >= c[:, None]; t = y[:, j] > 0.5
        tp = (hit & t).sum(1); fp = (hit & ~t).sum(1)
        ok = np.where((fp / (~t).sum() <= 0.0025) & (tp > 0))[0]
        if len(ok): out["fpr_cap"][j] = c[ok[tp[ok] == tp[ok].max()][0]]
        if tp.max() > 0: out["max_f1"][j] = c[np.argmax(2 * tp / (tp + fp + t.sum()))]
    return out
for a, n in arms.items():
    oof[a] = np.zeros_like(Y); cut[a] = {r: np.zeros_like(Y, dtype=bool) for r in ("fpr_cap", "max_f1")}
    for f, (tr, te) in enumerate(KFold(5, shuffle=True, random_state=0).split(Y)):
        oof[a][te] = fit(tr, te, n); inner = np.zeros((len(tr), len(keys)), dtype=np.float32)
        for itr, ite in KFold(4, shuffle=True, random_state=0).split(tr): inner[ite] = fit(tr[itr], tr[ite], n)
        for r, th in thresholds(Y[tr], inner).items(): cut[a][r][te] = oof[a][te] >= th[None, :]
        print(a, "fold", f, round(time.time() - T0), flush=True)
    np.savez_compressed(OUT / f"oof_{a}.npz", p=oof[a], keys=keys, ids=[r["id"] for r in lab], **cut[a])
old = np.load(B.replace("/data/", "/knowledge_pipeline/projects/world-state/runs/pulse/q-s08b/oof.npz"))
assert list(old["ids"]) == [r["id"] for r in lab] and list(old["keys"]) == keys
S = np.stack([single_rule(src[r["id"]]["P"], keys) for r in lab]); C = boot_counts(880, 10000)
def chunked(y, p): return np.concatenate([wap(y, p, C[i:i + 2000]) for i in range(0, len(C), 2000)])
AP = lambda y, p: float(average_precision_score(y, p)); pairs = (("a", "R"), ("b", "R"), ("b", "a")); res = {}
for name, T in (("against_MV", Y), ("against_SINGLE", S)):
    bs = {a: {k: chunked(T[:, j], oof[a][:, j]) for j, k in enumerate(keys)} for a in arms}
    ap = {a: {k: AP(T[:, j], oof[a][:, j]) for j, k in enumerate(keys)} for a in arms}
    ci = lambda d: [round(float(v), 4) for v in np.nanquantile(d, [0.025, 0.975])]
    mac = {a: float(np.mean([ap[a][k] for k in main])) for a in arms}
    mb = {a: np.mean([bs[a][k] for k in main], axis=0) for a in arms}
    out = {"macro7": {"ap": {a: round(v, 4) for a, v in mac.items()}, "ci95": {a: ci(mb[a]) for a in arms}, **{f"{x}_minus_{z}": {"delta": round(mac[x] - mac[z], 4), "ci95": ci(mb[x] - mb[z])} for x, z in pairs}}, "per_key": {}}
    for j, k in enumerate(keys):
        out["per_key"][k] = {"positives": int(T[:, j].sum()), "in_macro7": k in main, "ap": {a: round(ap[a][k], 4) for a in arms}, **{f"{x}_minus_{z}": {"delta": round(ap[x][k] - ap[z][k], 4), "ci95": ci(bs[x][k] - bs[z][k])} for x, z in pairs}}
    res[name] = out
thr = {}
for r in ("fpr_cap", "max_f1"):
    thr[r] = {}
    for a in arms:
        per = {}
        for j, k in enumerate(keys):
            t = Y[:, j] > 0.5; h = cut[a][r][:, j]; tp, fp = int((h & t).sum()), int((h & ~t).sum())
            per[k] = {"tp": tp, "positives": int(t.sum()), "fp": fp, "negatives": int((~t).sum()), "tpr": round(tp / t.sum(), 4), "fpr": round(fp / (~t).sum(), 5), "meets_target": bool(tp / t.sum() >= 0.95 and fp / (~t).sum() <= 0.0025)}
        thr[r][a] = {"per_key": per, "keys_meeting_both_of_7": sum(per[k]["meets_target"] for k in main), "mean_tpr_7": round(float(np.mean([per[k]["tpr"] for k in main])), 4), "mean_fpr_7": round(float(np.mean([per[k]["fpr"] for k in main])), 5)}
extra_pos = {a: {k: int(SE[:n, j].sum()) for j, k in enumerate(keys)} for a, n in arms.items()}
json.dump({"what": "S08c, method step 8: agreement with Clef labels on 880 out-of-fold stories, not accuracy; closes no step", "card": "card.txt", "prediction": "macro7 AP against MV >= 0.56",
  "prediction_met": {a: bool(res["against_MV"]["macro7"]["ap"][a] >= 0.56) for a in ("a", "b")}, "extras_used": arms, "sources": report, "S08b_extras_matching_a_frozen_set": overlap_E0_frozen,
  "reference_reproduction": {"s08b_B_macro7": round(float(np.mean([AP(Y[:, keys.index(k)], old["B"][:, keys.index(k)]) for k in main])), 4), "max_abs_prob_diff": float(np.abs(old["B"] - oof["R"]).max())},
  "extra_positives_per_key": extra_pos, **res, "thresholds_against_MV": thr, "seconds": round(time.time() - T0)}, open(OUT / "result.json", "x"), indent=1)
m = res["against_MV"]; print(json.dumps(m["macro7"])); print(json.dumps(res["against_SINGLE"]["macro7"]))
for k, v in m["per_key"].items(): print(k, v["positives"], v["ap"], "b-R", v["b_minus_R"], extra_pos["b"][k], "cap", [(thr["fpr_cap"][a]["per_key"][k]["tpr"], thr["fpr_cap"][a]["per_key"][k]["fpr"]) for a in arms], "f1", [(thr["max_f1"][a]["per_key"][k]["tpr"], thr["max_f1"][a]["per_key"][k]["fpr"]) for a in arms])
for r in thr: print(r, {a: {x: y for x, y in thr[r][a].items() if x != "per_key"} for a in arms})
print(open(OUT / "result.json").read().split('"reference_reproduction"')[1][:150]); print("DONE", round(time.time() - T0))
