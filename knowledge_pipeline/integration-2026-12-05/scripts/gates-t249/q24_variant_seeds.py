"""Q24 (T249): seeds behind any claim that one variant beats another.
usage: q24_variant_seeds.py   (read only)
Claims = training.json audit rows whose 'Beats old head' or 'Beats live head' cell has status ok.
PASS LINE (fixed before the first run): every claim has >= 3 distinct recorded seeds AND gap > 2 x spread, where
spread = max - min of the variant's score over its run files and gap = mean(variant) - baseline (best stated baseline).
Any claim short of this = FAIL. A claim with no run files to recompute from = UNMEASURED (if none fails). No claims = UNMEASURED."""
import sys, json, os
ROOT = "/workspace/knowledge_pipeline/"; P = ROOT + "projects/world-state/runs/pulse/"
def load(n): return json.load(open(P + n)) if os.path.exists(P + n) else None
def main():
    d = json.load(open(ROOT + "training/training.json")); cols = d["audit"]["columns"]
    seed_of = {r.get("file"): r.get("seed") for r in d["runs"]}
    enc = ["finetune_cpu2.json", "finetune3_r0.json", "finetune3_r1.json", "finetune3_r2.json"]
    kinds = ["heademb_kinds_s%d.json" % s for s in (7, 11, 13)]
    claims = []
    for row in d["audit"]["rows"]:
        cells = dict(zip(cols, row["cells"]))
        for col in ("Beats old head", "Beats live head"):
            if cells[col].get("s") == "ok": claims.append((row["model"], col))
    res = []
    for model, col in claims:
        key = {"Domain (topic, 49)": "topic", "Function (story type, 4)": "story_type"}.get(model)
        if col == "Beats old head" and key:
            runs = [(f, load(f)) for f in enc]; runs = [(f, r) for f, r in runs if r]
            vals = [r["sealed"][key] for _, r in runs]; base = max(r["sparse_default_sealed"][key] for _, r in runs) if runs else None
            seeds = {seed_of.get(f) for f, _ in runs} - {None}
        elif col == "Beats old head" and model == "Condition (per kind)":
            runs = [(f, load(f)) for f in kinds]; runs = [(f, r) for f, r in runs if r]
            vals = [r["sealed"]["micro_f1"] for _, r in runs]; base = max(max(r["sealed"]["baseline_most_common_kind"], r["sealed"]["baseline_top3_kinds"]) for _, r in runs) if runs else None
            seeds = {r.get("seed") for _, r in runs} - {None}
        else: vals = []
        if not vals: res.append("unmeasured"); print("%s | %s: no run files mapped: unmeasured" % (model, col)); continue
        spread = max(vals) - min(vals); gap = sum(vals) / len(vals) - base; ok = len(seeds) >= 3 and gap > 2 * spread
        res.append("ok" if ok else "short")
        print("%s | %s: runs=%d distinct_seeds=%d %s gap=%.4f spread=%.4f gap_over_2spread=%s %s" % (model, col, len(vals), len(seeds), sorted(seeds), gap, spread, gap > 2 * spread, "ok" if ok else "short"))
    v = "FAIL" if "short" in res else "UNMEASURED" if "unmeasured" in res or not res else "PASS"
    print("Q24 %s (%d/%d claims have >=3 seeds and gap > 2 x spread)" % (v, res.count("ok"), len(res))); return {"PASS": 0, "FAIL": 1}.get(v, 2)
if __name__ == "__main__": sys.exit(main())
