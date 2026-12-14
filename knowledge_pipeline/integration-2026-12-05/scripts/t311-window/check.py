"""T311 scoring helper. Counts only; never prints article text.
Usage: python3 check.py <window>      e.g. 109
Prints: stories traced; placed spans total; spans that lack the 'text' field; spans whose 'text' differs from the article slice text[start:end]; p50 and p90 of total_ms; stories over 600 ms; newest read_at age in days; and whether the run folder has a verified chain note (verify.json or run.json if present)."""
import json, glob, os, sys, statistics as st, time
w = sys.argv[1]; base = "/workspace/demo/mockups/structure-live/runs-e2e-%s" % w; files = glob.glob(base + "/trace/a/*.json")
n = spans = missing = differ = over = 0; tms = []; newest = 0
for f in files:
    a = json.load(open(f)); al = a["article_line"]
    if al.get("state") != "traced": continue
    n += 1; t = a["text"]; tms.append(al.get("total_ms") or 0); over += (al.get("total_ms") or 0) > 600; newest = max(newest, al.get("read_at") or 0)
    for x in a["stages_full"]["structure_pack"]["placed_spans"]:
        spans += 1
        if "text" not in x: missing += 1
        elif t[x["start"]:x["end"]] != x["text"]: differ += 1
q = st.quantiles(tms, n=10) if len(tms) >= 10 else [0] * 9
print("window %s: traced %d | placed spans %d | missing surface text %d | surface text differs from slice %d | p50 %.0f ms, p90 %.0f ms | over 600 ms: %d | newest story %.2f days old" % (w, n, spans, missing, differ, st.median(tms) if tms else 0, q[8], over, (time.time() - newest) / 86400 if newest else float("nan")))
for nm in ("verify.json", "run.json", "verify.txt"):
    p = os.path.join(base, nm)
    if os.path.exists(p): print(nm, "exists", os.path.getsize(p), "bytes")
