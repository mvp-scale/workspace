"""T324: run the LIVE extractor settings (newsreader/nr/fetch.py line 52: trafilatura.extract(html, url=url, output_format='markdown', include_comments=False, include_tables=True)) on the 181 saved benchmark pages and score against the human-marked article bodies. Offline: saved html only. Counts, scores and page ids only; never prints page text.
Usage: /workspace/newsreader/.venv/bin/python -I run.py"""
import sys, json, gzip, glob, os, statistics, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import metric, trafilatura
B = "/workspace/data/external/scrapinghub-article-extraction-benchmark/"
gt = json.load(open(B + "ground-truth.json")); pred = {}; t0 = time.time(); errs = 0
for k, v in gt.items():
    html = gzip.open(B + "html/%s.html.gz" % k).read().decode("utf-8", "replace")
    try: md = trafilatura.extract(html, url=v["url"], output_format="markdown", include_comments=False, include_tables=True) or ""
    except Exception: md = ""; errs += 1
    pred[k] = {"articleBody": md}
s = metric.score(gt, pred); empty = sum(1 for k in pred if not pred[k]["articleBody"].strip())
print("trafilatura %s, live settings: pages %d, extractor errors %d, empty results %d, seconds %.0f" % (trafilatura.__version__, len(gt), errs, empty, time.time() - t0))
print("F1 %.3f  precision %.3f  recall %.3f  accuracy %.3f" % (s["f1"], s["precision"], s["recall"], s["accuracy"]))
rows = []
for k in gt:
    tp, fp, fn = metric.tpfpfn(gt[k]["articleBody"], pred[k]["articleBody"]); p = metric.prec(tp, fp, fn); r = metric.rec(tp, fp, fn); f = 0 if p + r == 0 else 2 * p * r / (p + r)
    rows.append((f, k[:8], round(p, 2), round(r, 2), len(metric.tokens(gt[k]["articleBody"])), len(metric.tokens(pred[k]["articleBody"]))))
rows.sort(); print("10 lowest pages (page F1, id prefix, precision, recall, gold tokens, predicted tokens):")
for r in rows[:10]: print("  ", r)
print("median page F1 %.3f; pages with F1 under 0.5: %d" % (statistics.median(r[0] for r in rows), sum(1 for r in rows if r[0] < 0.5)))
json.dump({"f1": s["f1"], "precision": s["precision"], "recall": s["recall"], "accuracy": s["accuracy"], "empty": empty, "errors": errs, "version": trafilatura.__version__}, open("/workspace/data/probe-runs-v2/t324-read-score.json", "w"))
