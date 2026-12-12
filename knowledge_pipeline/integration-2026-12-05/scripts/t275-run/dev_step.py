"""T275 DEV step. CPU only. Run: cd /workspace && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t275-run/dev_step.py
Reads DEV ids only. Writes dev-choice.json, dev-curve.json. Prints ids/counts/rates only."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t275_common as C, numpy as np
DEV = "/workspace/data/probe-runs-v2/t274-freeze/dev.ids"
ids, rows = C.load_rows(DEV); assert len(ids) == len(set(ids)) == 1084
d = C.read(rows); print("n", len(ids), "encode_seconds", d["encode_seconds"], "line", d["line"], "model", d["model_sha16"], "cal_file", d["cal_sha16"])
hi = d["name"] == C.HI; nonhi = ~hi; print("human interest items", int(hi.sum()), "scored items", int(nonhi.sum()), "gold code missing (non-HI)", int((d["gold"][nonhi] == "").sum()))
base = C.two_guess_baseline(d); print("baseline without HI", base)
rng = np.random.default_rng(20261212); n = len(ids); B = rng.multinomial(n, np.ones(n) / n, size=1000).astype(float)   # 1,000 bootstrap resamples over items
def ci(v):
    v = v[~np.isnan(v)]
    if not len(v): return None
    return [round(float(np.percentile(v, 2.5)), 4), round(float(np.percentile(v, 97.5)), 4)]
allcuts = sorted(set(int(x) for x in d["pm"]) | {d["line"], 0, 1000})
pt = {c: C.curve_point(d, c) for c in allcuts}
def closest_cut(t): return min(allcuts, key=lambda c: (abs(pt[c][2] - t), -c))
need = sorted(set(range(0, 1001, 50)) | {d["line"], closest_cut(0.65), closest_cut(0.70), closest_cut(0.75)})
curve = []
for c in need:
    N, A, sh, rt = pt[c] if c in pt else C.curve_point(d, c); bs = np.array([C.curve_point(d, c, w)[2:] for w in B])
    curve.append(dict(cut=c, answered_n=int(A), answered_share=round(float(sh), 4), share_ci=ci(bs[:, 0]), right_on_answered=round(float(rt), 4) if A else None, right_ci=ci(bs[:, 1])))
def closest(t): return next(r for r in curve if r["cut"] == closest_cut(t))
choice = dict(cut_default=d["line"], at_default=next(r for r in curve if r["cut"] == d["line"]), target_0_70=closest(0.70), target_0_65=closest(0.65), target_0_75=closest(0.75),
              chosen_cut=closest(0.70)["cut"], rule="chosen = cut-off whose DEV answered share (human interest excluded) is closest to 0.70, ties to the higher cut-off; not tuned to any right-on-answered bar",
              baseline_without_human_interest=base, human_interest_items=int(hi.sum()), human_interest_answered_share=round(float((d["pm"][hi] >= closest(0.70)["cut"]).mean()), 4),
              overall_two_guess_right_all_items_no_HI=round(float(((d["top1"] == d["gold"]) | (d["top2"] == d["gold"]))[nonhi].mean()), 4), encode_seconds=d["encode_seconds"],
              model_sha16=d["model_sha16"], cal_sha16=d["cal_sha16"], bootstrap="1000 item resamples, seed 20261212, percentile 95%")
json.dump(choice, open(HERE + "/dev-choice.json", "w"), indent=1); json.dump(curve, open(HERE + "/dev-curve.json", "w"))
for k in ("at_default", "target_0_65", "target_0_70", "target_0_75"): print(k, choice[k])
print("chosen_cut", choice["chosen_cut"], "HI answered share", choice["human_interest_answered_share"], "two-guess right all non-HI", choice["overall_two_guess_right_all_items_no_HI"])
