"""Queue S08d (method row 8) on CPU: S08b key student with frozen context-reading encoder features instead of static word vectors.
Arms and rules: runs/pulse/q-s08d/card.txt, written before the run. AGREEMENT WITH CLEF, not accuracy; closes no step. Writes only into $OUT (new files)."""
import os, re, json, glob, time, pathlib, collections, numpy as np
from ks_common import *
from transformers import AutoModel, AutoTokenizer
from sklearn.model_selection import KFold, train_test_split
from sklearn.metrics import average_precision_score
OUT = pathlib.Path(os.environ["OUT"]); assert (OUT / "card.txt").exists() and not (OUT / "result.json").exists(); T0 = time.time()
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
lab, src, reads, keys, main, pos, Y, W = load(); first = [src[r["id"]] for r in lab]; ids880 = {r["id"] for r in lab}
# S08b arm B extras, exactly as S08b chose them
titles_n = {norm(r["title"]).lower() for r in first}; texts_n = {norm(r["text"]).lower() for r in first}
E0 = [r for r in reads if r["id"] not in ids880 and norm(r["title"]).lower() not in titles_n and norm(r["text"]).lower() not in texts_n]; assert len(E0) == 855
al = lambda t: re.sub(r"[\W_]+", "", (t or "").lower())
night = J(B + "trainset/night1.jsonl")
frozen = {"test_in": J(B + "clef-labels/test_in.jsonl"), "testA": J(B + "trainset/testA.jsonl"), "night1_heldout": [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]}
allf = [r for v in frozen.values() for r in v]
fid = {r["id"] for r in allf}; ft = {al(r["title"]) for r in allf} - {""}
teasers = [al(r.get("description") or r.get("text")) for r in allf]; whole = {t for t in teasers if t}; pre = {t[:80] for t in teasers if len(t) >= 80}
def why(r):
    if r["id"] in fid: return "id"
    if al(r["title"]) in ft: return "title"
    if al(r["text"]) in whole: return "whole_text"
    b = al(r["title"] + r["text"])
    if any(b[i:i + 80] in pre for i in range(len(b) - 79)): return "teaser_80_inside_text"
reason = [why(r) for r in E0]; keep = [i for i, w in enumerate(reason) if w is None]
excl = {"extras_before": len(E0), "kept": len(keep), "excluded_by_first_matching_rule": dict(collections.Counter(w for w in reason if w)),
        "excluded_matching_by_set_title_or_id": {n: sum(r["id"] in {x["id"] for x in v} or al(r["title"]) in ({al(x["title"]) for x in v} - {""}) for r in E0) for n, v in frozen.items()},
        "of_880_matching_by_title_or_id_not_removed": sum(r["id"] in fid or al(r["title"]) in ft for r in first)}
print(json.dumps(excl), flush=True)
records = first + E0; static = Body("potion-base-32M", records)
def window_strings(body):
    tk = body_tk; wins = []
    for s in records:
        t = norm(s["title"] + ". " + s["text"]); off = tk.encode(t, add_special_tokens=False).offsets
        for a in range(0, max(len(off), 1), 128):
            part = off[a:a + 128]; wins.append(t[part[0][0]:part[-1][1]] if part else t)
    return wins
sm = StaticModel.from_pretrained(static.snapshot); body_tk = sm.tokenizer; body_tk.no_truncation(); body_tk.no_padding()
wins = window_strings(static); assert len(wins) == len(static.X)
def story_wins(r):
    t = norm(r["title"] + ". " + r["text"]); off = body_tk.encode(t, add_special_tokens=False).offsets
    return [t[off[a:a + 128][0][0]:off[a:a + 128][-1][1]] for a in range(0, len(off), 128)] or [t]
def timing(fn, rs):
    ms = []
    for r in rs:
        t = time.perf_counter(); fn(story_wins(r)); ms.append((time.perf_counter() - t) * 1000)
    return {"stories": len(ms), "mean_ms": round(float(np.mean(ms)), 2), "median_ms": round(float(np.median(ms)), 2), "p95_ms": round(float(np.quantile(ms, 0.95)), 2)}
def timings(fn):
    torch.set_num_threads(8); a = timing(fn, first); torch.set_num_threads(1); b = timing(fn, first[:100]); torch.set_num_threads(8)
    return {"threads8_all880": a, "threads1_first100": b}
cpu = {"windows_per_story_mean_880": round(float(static.nw[:880].mean()), 2)}; info = {}
cpu["static"] = timings(lambda w: sm.encode(w, max_length=None))
def encoder(name):
    snap = glob.glob(B + f"hf/hub/models--intfloat--{name}/snapshots/*"); assert len(snap) == 1
    tk = AutoTokenizer.from_pretrained(snap[0]); m = AutoModel.from_pretrained(snap[0]).float().eval()
    def enc(texts):
        with torch.inference_mode():
            x = tk(["query: " + t for t in texts], padding=True, truncation=True, max_length=512, return_tensors="pt")
            h = m(**x).last_hidden_state; k = x["attention_mask"][..., None]
            return torch.nn.functional.normalize((h * k).sum(1) / k.sum(1), dim=1).numpy()
    def run(ws): return np.concatenate([enc(ws[i:i + 32]) for i in range(0, len(ws), 32)])
    lens = np.array([len(i) for i in tk(["query: " + w for w in wins])["input_ids"]])
    cpu[name] = timings(run)
    torch.set_num_threads(8); t = time.time(); order = np.argsort(lens, kind="stable"); X = None
    for i in range(0, len(order), 32):
        v = enc([wins[j] for j in order[i:i + 32]])
        if X is None: X = np.zeros((len(wins), v.shape[1]), dtype=np.float32)
        X[order[i:i + 32]] = v
        if (i // 32) % 100 == 0: print(name, i, len(order), round(time.time() - T0), flush=True)
    np.save(OUT / f"features_{name}.npy", X)
    info[name] = {"snapshot": snap[0], "dim": int(X.shape[1]), "windows": len(wins), "windows_truncated_at_512": int((lens > 512).sum()), "max_tokens": int(lens.max()), "encode_all_seconds": round(time.time() - t)}
    b = Body.__new__(Body); b.X = X; b.start = static.start; b.nw = static.nw; return b
SE = np.stack([single_rule(r["P"], keys) for r in E0])
oof, cut = {}, {}
RULES = ("fpr_cap", "tpr_floor", "max_f1")
def thresholds(y, p):
    out = {r: np.full(len(keys), np.inf) for r in RULES}
    for j in range(len(keys)):
        c = np.unique(p[:, j])[::-1]; hit = p[:, j][None, :] >= c[:, None]; t = y[:, j] > 0.5
        tp = (hit & t).sum(1); fp = (hit & ~t).sum(1)
        ok = np.where((fp / (~t).sum() <= 0.0025) & (tp > 0))[0]
        if len(ok): out["fpr_cap"][j] = c[ok[tp[ok] == tp[ok].max()][0]]
        ok = np.where(tp / t.sum() >= 0.95)[0]
        if len(ok): out["tpr_floor"][j] = c[ok[0]]
        if tp.max() > 0: out["max_f1"][j] = c[np.argmax(2 * tp / (tp + fp + t.sum()))]
    return out
def run_arm(a, body, idx, with_cuts=True):
    torch.set_num_threads(4); ex = 880 + np.asarray(idx)
    def fit(tr, te): return body.fit_predict(np.r_[tr, ex], te, np.concatenate([Y[tr], SE[idx]]), np.concatenate([W[tr], np.ones_like(SE[idx])]))
    oof[a] = np.zeros_like(Y); cut[a] = {r: np.zeros_like(Y, dtype=bool) for r in RULES}
    for f, (tr, te) in enumerate(KFold(5, shuffle=True, random_state=0).split(Y)):
        oof[a][te] = fit(tr, te)
        if with_cuts:
            inner = np.zeros((len(tr), len(keys)), dtype=np.float32)
            for itr, ite in KFold(4, shuffle=True, random_state=0).split(tr): inner[ite] = fit(tr[itr], tr[ite])
            for r, th in thresholds(Y[tr], inner).items(): cut[a][r][te] = oof[a][te] >= th[None, :]
        print(a, "fold", f, round(time.time() - T0), flush=True)
    np.savez_compressed(OUT / f"oof_{a}.npz", p=oof[a], keys=keys, ids=[r["id"] for r in lab], **(cut[a] if with_cuts else {}))
AP = lambda y, p: float(average_precision_score(y, p))
run_arm("R", static, list(range(855)), False); run_arm("V", static, keep)
old = np.load("/workspace/knowledge_pipeline/projects/world-state/runs/pulse/q-s08b/oof.npz")
assert list(old["ids"]) == [r["id"] for r in lab] and list(old["keys"]) == keys
repro = {"s08b_B_macro7": round(float(np.mean([AP(Y[:, keys.index(k)], old["B"][:, keys.index(k)]) for k in main])), 4), "R_max_abs_prob_diff": float(np.abs(old["B"] - oof["R"]).max())}
print(json.dumps(repro), flush=True)
run_arm("E", encoder("e5-small-v2"), keep)
S = np.stack([single_rule(src[r["id"]]["P"], keys) for r in lab]); C = boot_counts(880, 10000)
def chunked(y, p): return np.concatenate([wap(y, p, C[i:i + 2000]) for i in range(0, len(C), 2000)])
def report(path, arms, pairs):
    res = {}
    for name, T in (("against_MV", Y), ("against_SINGLE", S)):
        bs = {a: {k: chunked(T[:, j], oof[a][:, j]) for j, k in enumerate(keys)} for a in arms}
        ap = {a: {k: AP(T[:, j], oof[a][:, j]) for j, k in enumerate(keys)} for a in arms}
        ci = lambda d: [round(float(v), 4) for v in np.nanquantile(d, [0.025, 0.975])]
        mac = {a: float(np.mean([ap[a][k] for k in main])) for a in arms}; mb = {a: np.mean([bs[a][k] for k in main], axis=0) for a in arms}
        out = {"macro7": {"ap": {a: round(v, 4) for a, v in mac.items()}, "ci95": {a: ci(mb[a]) for a in arms}, **{f"{x}_minus_{z}": {"delta": round(mac[x] - mac[z], 4), "ci95": ci(mb[x] - mb[z])} for x, z in pairs}}, "per_key": {}}
        for j, k in enumerate(keys):
            out["per_key"][k] = {"positives": int(T[:, j].sum()), "in_macro7": k in main, "ap": {a: round(ap[a][k], 4) for a in arms}, **{f"{x}_minus_{z}": {"delta": round(ap[x][k] - ap[z][k], 4), "ci95": ci(bs[x][k] - bs[z][k])} for x, z in pairs}}
        res[name] = out
    thr = {}
    for r in RULES:
        thr[r] = {}
        for a in [a for a in arms if a != "R"]:
            per = {}
            for j, k in enumerate(keys):
                t = Y[:, j] > 0.5; h = cut[a][r][:, j]; tp, fp = int((h & t).sum()), int((h & ~t).sum())
                per[k] = {"tp": tp, "positives": int(t.sum()), "fp": fp, "negatives": int((~t).sum()), "tpr": round(tp / t.sum(), 4), "fpr": round(fp / (~t).sum(), 5), "meets_target": bool(tp / t.sum() >= 0.95 and fp / (~t).sum() <= 0.0025)}
            thr[r][a] = {"per_key": per, "keys_meeting_both_of_7": sum(per[k]["meets_target"] for k in main), "mean_tpr_7": round(float(np.mean([per[k]["tpr"] for k in main])), 4), "mean_fpr_7": round(float(np.mean([per[k]["fpr"] for k in main])), 5)}
    d = res["against_MV"]["macro7"]["E_minus_V"]
    json.dump({"what": "S08d, method step 8: agreement with Clef labels on 880 out-of-fold stories, not accuracy; closes no step", "card": "card.txt", "prediction": "macro7 AP against MV, E minus V >= 0.05",
      "prediction_met": bool(d["delta"] >= 0.05), "arms": {"R": "static, 855 extras", "V": "static, filtered extras", "E": "e5-small-v2, filtered extras", "F": "e5-base-v2, filtered extras (descriptive)"},
      "exclusion": excl, "reference_reproduction": repro, "encoders": info, "cpu_ms_per_story": cpu, "extra_positives_per_key": {k: {"R": int(SE[:, j].sum()), "filtered": int(SE[keep, j].sum())} for j, k in enumerate(keys)},
      **res, "thresholds_against_MV": thr, "seconds": round(time.time() - T0)}, open(path, "x"), indent=1)
    for n in res: print(n, json.dumps(res[n]["macro7"]))
    for k, v in res["against_MV"]["per_key"].items(): print(k, v["positives"], v["ap"], "E-V", v["E_minus_V"], {r: {a: (thr[r][a]["per_key"][k]["tpr"], thr[r][a]["per_key"][k]["fpr"]) for a in thr[r]} for r in RULES})
    for r in thr: print(r, {a: {x: y for x, y in thr[r][a].items() if x != "per_key"} for a in thr[r]})
    print(json.dumps(cpu), json.dumps(info), flush=True)
report(OUT / "result.json", ["R", "V", "E"], (("E", "V"), ("V", "R")))
print("PRIMARY DONE", round(time.time() - T0), flush=True)
run_arm("F", encoder("e5-base-v2"), keep)
report(OUT / "result_with_e5base.json", ["R", "V", "E", "F"], (("E", "V"), ("F", "V"), ("F", "E"), ("V", "R")))
print("DONE", round(time.time() - T0))
