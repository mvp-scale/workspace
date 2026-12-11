"""Q21 (T249): training loss curve falls and does not collapse.
usage: q21_loss_curves.py   (read only: training/training.json lists runs, kinds_runs, area_runs)
PASS LINE (fixed before the first run): per run with train_loss: falls = last < first; no collapse = every loss finite and > 0,
last <= 1.5 x lowest loss, and last dev score >= 0.9 x best dev score. Any failing run = FAIL; else any listed run without
train_loss = UNMEASURED; else PASS. No runs = UNMEASURED."""
import sys, json, math
SRC = "/workspace/knowledge_pipeline/training/training.json"
def main():
    d = json.load(open(SRC)); n = good = 0; bad = []; unread = []
    for lst in ("runs", "kinds_runs", "area_runs"):
        for r in d.get(lst, []):
            name = r.get("id") or "%s-%s-s%s" % (r.get("task"), r.get("family"), r.get("seed")); n += 1
            pts = r.get("points") or []; loss = [p.get("train_loss") for p in pts]
            dev = [p.get("composite", p.get("dev")) for p in pts]
            if len(pts) < 2 or None in loss or None in dev: unread.append(name); print("%s points=%d no train_loss or dev recorded: unread" % (name, len(pts))); continue
            falls = loss[-1] < loss[0]
            ok = falls and all(math.isfinite(x) and x > 0 for x in loss) and loss[-1] <= 1.5 * min(loss) and dev[-1] >= 0.9 * max(dev)
            good += ok; bad += [] if ok else [name]
            print("%s points=%d loss first=%.4f last=%.4f min=%.4f dev last=%.4f best=%.4f %s" % (name, len(pts), loss[0], loss[-1], min(loss), dev[-1], max(dev), "ok" if ok else "FAIL"))
    v = "FAIL" if bad else "UNMEASURED" if unread or not n else "PASS"
    print("Q21 %s (%d/%d runs read ok; failing=%s; no loss recorded=%s)" % (v, good, n, bad, unread)); return {"PASS": 0, "FAIL": 1}.get(v, 2)
if __name__ == "__main__": sys.exit(main())
