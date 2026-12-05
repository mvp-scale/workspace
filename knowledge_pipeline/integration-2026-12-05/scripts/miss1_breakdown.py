"""MISS1: why the 7-key CPU student misses. Three tests on the same 880: label stability (Clef against itself), fit vs held-out gap, vote strength; plus a text-seen check.
AGREEMENT WITH CLEF, not accuracy; closes no step. CPU only; writes only into $OUT. Predictions are in the World Engine ledger under C-0011 before the run."""
import os, json, pathlib, time, numpy as np
from ks_common import *
from sklearn.metrics import average_precision_score as AP
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=False); T0 = time.time()
lab, src, reads, keys, main, pos, Y, W = load(); ids = [r["id"] for r in lab]; J = [keys.index(k) for k in main]
def rule(p, t): tp = int((p & t).sum()); fp = int((p & ~t).sum()); return {"tpr": round(tp / max(t.sum(), 1), 4), "fpr": round(fp / max((~t).sum(), 1), 5), "tp": tp, "positives": int(t.sum()), "fp": fp, "negatives": int((~t).sum())}
meets = lambda r: r["tpr"] >= 0.95 and r["fpr"] <= 0.0025
# a. Clef against itself: wording j vs the agreement of the other two; stories where the other two disagree are left out
a = {}
for j in range(3):
    o = [x for x in range(3) if x != j]; per = {}
    for k in main:
        pj = []; yes = []; no = []
        for r in lab:
            V = [v["votes"] for n, v in r["attributes"].items() if n.rsplit("|", 1)[0] == k]
            pj.append(any(v[j] for v in V)); yes.append(any(v[o[0]] and v[o[1]] for v in V)); no.append(not any(v[o[0]] or v[o[1]] for v in V))
        pj, yes, no = map(np.array, (pj, yes, no)); m = yes | no; per[k] = {**rule(pj[m], yes[m]), "left_out_stories": int((~m).sum())}
    a[f"wording_{j}"] = {"per_key": per, "keys_missing_target_of_7": sum(not meets(per[k]) for k in main), "mean_tpr": round(float(np.mean([per[k]["tpr"] for k in main])), 4), "mean_fpr": round(float(np.mean([per[k]["fpr"] for k in main])), 5)}
# b. fit vs held out (S08c arm a)
JL = lambda f: [json.loads(l) for l in open(f) if l.strip()]
code = open(pathlib.Path(__file__).with_name("s08c_unused.py")).read(); seg = code[code.index("lab, src, reads"):code.index("E2 = []")]
ns = dict(globals(), J=JL); exec("import re, collections\nfrom sklearn.model_selection import train_test_split\n" + seg, ns)
first, E = ns["first"], ns["E0"] + ns["E1"]; assert len(E) == 1586
SE = np.stack([single_rule(r["P"], keys) for r in E]); body = Body("potion-base-32M", first + E)
tr = np.arange(880); p_fit = body.fit_predict(np.r_[tr, 880 + np.arange(len(E))], tr, np.concatenate([Y, SE]), np.concatenate([W, np.ones_like(SE)]))
z = np.load("/workspace/knowledge_pipeline/projects/world-state/runs/pulse/q-s08c/oof_a.npz"); assert list(z["ids"]) == ids and list(z["keys"]) == keys; p = z["p"]
b = {k: {"fit_ap": round(float(AP(Y[:, j], p_fit[:, j])), 4), "held_out_ap": round(float(AP(Y[:, j], p[:, j])), 4), "positives": int(Y[:, j].sum())} for k, j in zip(main, J)}
bm = {x: round(float(np.mean([b[k][x] for k in main])), 4) for x in ("fit_ap", "held_out_ap")}
# c. vote strength
V = np.array([[max(sum(v["votes"]) for n, v in r["attributes"].items() if n.rsplit("|", 1)[0] == k) for k in keys] for r in lab])
c = {}; tot = {3: [0, 0], 2: [0, 0]}; fps = {1: 0, 0: 0}
for k, j in zip(main, J):
    n = int(Y[:, j].sum()); top = np.zeros(880, bool); top[np.argsort(-p[:, j], kind="stable")[:n]] = True; per = {}
    for s in (3, 2):
        m = (V[:, j] == s); h = int((top & m).sum()); per[f"{s}of3"] = {"hit": h, "of": int(m.sum())}; tot[s][0] += h; tot[s][1] += int(m.sum())
    neg = top & (Y[:, j] < 0.5); per["false_hits_with_one_yes_vote"] = int((neg & (V[:, j] == 1)).sum()); per["false_hits_with_no_yes_vote"] = int((neg & (V[:, j] == 0)).sum())
    per["share_of_negatives_with_one_yes_vote"] = round(float(((Y[:, j] < 0.5) & (V[:, j] == 1)).sum() / (Y[:, j] < 0.5).sum()), 4)
    fps[1] += per["false_hits_with_one_yes_vote"]; fps[0] += per["false_hits_with_no_yes_vote"]; c[k] = per
    clear = (V[:, j] == 3) | (V[:, j] == 0); per["ap_on_unanimous_stories_only"] = round(float(AP(Y[clear, j], p[clear, j])), 4)
cm = {"recall_at_n_3of3": round(tot[3][0] / tot[3][1], 4), "n_3of3": tot[3][1], "recall_at_n_2of3": round(tot[2][0] / tot[2][1], 4), "n_2of3": tot[2][1], "false_hits_one_yes_vote": fps[1], "false_hits_no_yes_vote": fps[0],
      "macro7_ap_unanimous_stories_only": round(float(np.mean([c[k]["ap_on_unanimous_stories_only"] for k in main])), 4)}
# d. text: the student encodes every window of title + stored text; the stored text is what Clef was asked about (label.py: first 1,200 words)
nw = body.nw[:880]; words = np.array([len(r["text"].split()) for r in first])
d = {"stored_words_p50_p90_max": [int(np.percentile(words, q)) for q in (50, 90, 100)], "stories_at_the_1200_word_cut": int((words >= 1200).sum()), "student_windows_min_p50_max": [int(nw.min()), int(np.median(nw)), int(nw.max())]}
q = np.quantile(words, [1 / 3, 2 / 3]); grp = np.digitize(words, q)
d["recall_at_n_by_length_third"] = {}
for g, name in enumerate(("short", "middle", "long")):
    h = t = 0
    for j in J:
        n = int(Y[:, j].sum()); top = np.zeros(880, bool); top[np.argsort(-p[:, j], kind="stable")[:n]] = True; m = (grp == g) & (Y[:, j] > 0.5); h += int((top & m).sum()); t += int(m.sum())
    d["recall_at_n_by_length_third"][name] = {"recall": round(h / t, 4), "positives": t}
res = {"what": "MISS1: agreement with Clef on 880 stories, not accuracy; closes no step", "main_keys": main, "a_clef_against_itself": a, "b_fit_vs_held_out": {"per_key": b, "macro7": bm}, "c_vote_strength": {"per_key": c, "pooled": cm}, "d_text": d, "seconds": round(time.time() - T0)}
json.dump(res, open(OUT / "result.json", "x"), indent=1)
for j in a: print(j, a[j]["keys_missing_target_of_7"], a[j]["mean_tpr"], a[j]["mean_fpr"], {k: (v["tpr"], v["fpr"], v["positives"]) for k, v in a[j]["per_key"].items()})
print(bm, b); print(cm); print(d)
