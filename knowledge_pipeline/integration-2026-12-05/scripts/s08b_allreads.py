"""Queue S08b (method row 8) on CPU: potion-base-32M key student trained with all 1,736 Clef-read stories. AGREEMENT WITH CLEF, not accuracy; closes no step.
Label rules: MV = majority of 3 wordings per attribute (data/step2, 880 stories only); SINGLE = the engine's rule, mean of wordings 0 and 1 >= 0.65 per attribute,
key present if any attribute (sensitivity.presence). The other 856 stories have SINGLE only. Which rule is closer to truth is unknown (C-0009).
Fixed before running: same 8 keys, same 5 folds (seed 0) over the 880, held-out stories never in training. Extra stories whose normalised title or text equals one of the 880 are dropped.
Arms: A = 704 MV (baseline); B (primary) = 704 MV + extras SINGLE; C = 704 SINGLE + extras SINGLE; D = 704 SINGLE.
Weights: MV rows max(n,3-n)/3 (as before); SINGLE rows 1. Scores: out-of-fold AP against MV (primary) and against SINGLE on the same 880. Paired story bootstrap, 10,000."""
import os, json, time, pathlib, numpy as np
from ks_common import *
from sklearn.model_selection import KFold
from sklearn.metrics import average_precision_score
OUT = pathlib.Path(os.environ["OUT"]); OUT.mkdir(parents=True, exist_ok=False); T0 = time.time()
lab, src, reads, keys, main, pos, Y, W = load()
first = [src[r["id"]] for r in lab]; ids = {r["id"] for r in lab}
titles = {norm(r["title"]).lower() for r in first}; texts = {norm(r["text"]).lower() for r in first}
rest = [r for r in reads if r["id"] not in ids]
extra = [r for r in rest if norm(r["title"]).lower() not in titles and norm(r["text"]).lower() not in texts]
assert len(reads) == 1736 and len(rest) == 856 and len({r["id"] for r in reads}) == 1736
S = np.stack([single_rule(src[r["id"]]["P"], keys) for r in lab]); SE = np.stack([single_rule(r["P"], keys) for r in extra]); one = lambda a: np.ones_like(a)
body = Body("potion-base-32M", first + extra); ex = np.arange(880, 880 + len(extra))
oof = {a: np.zeros_like(Y) for a in "ABCD"}
for f, (tr, te) in enumerate(KFold(5, shuffle=True, random_state=0).split(Y)):
    both = np.r_[tr, ex]
    oof["A"][te] = body.fit_predict(tr, te, Y[tr], W[tr])
    oof["B"][te] = body.fit_predict(both, te, np.concatenate([Y[tr], SE]), np.concatenate([W[tr], one(SE)]))
    oof["C"][te] = body.fit_predict(both, te, np.concatenate([S[tr], SE]), np.concatenate([one(S[tr]), one(SE)]))
    oof["D"][te] = body.fit_predict(tr, te, S[tr], one(S[tr]))
    print("fold", f, round(time.time() - T0), flush=True)
np.savez_compressed(OUT / "oof.npz", **oof, keys=keys, ids=[r["id"] for r in lab])
C = boot_counts(880, 10000)
def chunked(y, p): return np.concatenate([wap(y, p, C[i:i + 2000]) for i in range(0, len(C), 2000)])
out = {}
for name, T in (("against_MV", Y), ("against_SINGLE", S)):
    per = {}; bs = {a: {} for a in "ABCD"}
    for j, k in enumerate(keys):
        ap = {a: float(average_precision_score(T[:, j], oof[a][:, j])) for a in "ABCD"}
        for a in "ABCD": bs[a][k] = chunked(T[:, j], oof[a][:, j])
        per[k] = {"positives": int(T[:, j].sum()), "extra_positives_SINGLE": int(SE[:, j].sum()), "in_macro_of_7": k in main, "ap": {a: round(v, 4) for a, v in ap.items()}}
        for x, z in (("B", "A"), ("C", "D")):
            d = bs[x][k] - bs[z][k]; per[k][f"{x}_minus_{z}"] = {"delta": round(ap[x] - ap[z], 4), "ci95": [round(float(v), 4) for v in np.nanquantile(d, [0.025, 0.975])]}
    mac = {"ap": {a: round(float(np.mean([average_precision_score(T[:, keys.index(k)], oof[a][:, keys.index(k)]) for k in main])), 4) for a in "ABCD"}}
    for x, z in (("B", "A"), ("C", "D")):
        d = np.mean([bs[x][k] - bs[z][k] for k in main], axis=0)
        mac[f"{x}_minus_{z}"] = {"delta": round(mac["ap"][x] - mac["ap"][z], 4), "ci95": [round(float(v), 4) for v in np.nanquantile(d, [0.025, 0.975])]}
    out[name] = {"macro7": mac, "per_key": per}
json.dump({"what": "key student with all Clef-read stories; out-of-fold agreement with Clef labels on the same 880 folds, not accuracy; closes no method step",
  "label_rule": "arm B: 880-fold training rows MV-of-3 (weighted by agreement); extra rows the engine's single rule (mean of wordings 0 and 1 >= 0.65), weight 1",
  "arms": {"A": "704 MV", "B": "704 MV + extra SINGLE (primary)", "C": "704 SINGLE + extra SINGLE", "D": "704 SINGLE"}, "stories_read": 1736, "extra_available": len(rest), "extra_used": len(extra), "extra_dropped_duplicates": len(rest) - len(extra),
  "label_cells_differing_MV_vs_SINGLE_on_880": int((Y != S).sum()), "epochs": EPOCHS, **out, "seconds": round(time.time() - T0)}, open(OUT / "keystudent.json", "x"), indent=1)
for n in out: print(n, json.dumps(out[n]["macro7"])); [print(" ", k, v["ap"], v["B_minus_A"]) for k, v in out[n]["per_key"].items()]
print("extra used", len(extra), "DONE", round(time.time() - T0))
