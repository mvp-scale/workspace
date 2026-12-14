"""T309: which steps make a story slow. Reads article_line.stages[].ms and total_ms from saved traces (counts and times only, no article text).
Usage: python3 shares.py <window> [<window> ...]    e.g. 105 107 108
Prints per step: median ms, share of summed time for stories over 600 ms and for the rest; and how much of total_ms the listed steps cover."""
import json, glob, os, sys, collections, statistics as st
slow = collections.defaultdict(float); fast = collections.defaultdict(float); med = collections.defaultdict(list); n_slow = n_fast = 0; cov_s = []; tot_slow = tot_fast = 0.0
for w in sys.argv[1:]:
    for f in glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-%s/trace/a/*.json" % w):
        al = json.load(open(f))["article_line"]; tm = al.get("total_ms")
        if tm is None: continue
        listed = sum(s.get("ms") or 0 for s in al["stages"]); tgt, cnt = (slow, 1) if tm > 600 else (fast, 0)
        if tm > 600: n_slow += 1; tot_slow += tm; cov_s.append(listed / tm)
        else: n_fast += 1; tot_fast += tm
        for s in al["stages"]: tgt[s["name"]] += s.get("ms") or 0; med[s["name"]].append(s.get("ms") or 0)
print("stories over 600 ms: %d, others: %d; total_ms summed: slow %.0f, others %.0f; listed steps cover %.1f percent of total_ms on slow stories (median per story %.1f)" % (n_slow, n_fast, tot_slow, tot_fast, 100 * sum(slow.values()) / tot_slow if tot_slow else 0, 100 * st.median(cov_s) if cov_s else 0))
ss = sum(slow.values()); sf = sum(fast.values())
print("%-22s %9s %12s %12s" % ("step", "median ms", "share slow", "share others"))
for k, v in sorted(slow.items(), key=lambda x: -x[1])[:12]: print("%-22s %9.1f %11.1f%% %11.1f%%" % (k, st.median(med[k]), 100 * v / ss, 100 * fast.get(k, 0) / sf if sf else 0))
top3 = sorted(slow.items(), key=lambda x: -x[1])[:3]; print("top 3 on slow stories:", [k for k, _ in top3], "holding %.1f%% of listed time" % (100 * sum(v for _, v in top3) / ss))
# what drives the two big steps: rank correlation of step time with article length and sentence count
def rank(v): o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); [r.__setitem__(i, k) for k, i in enumerate(o)]; return r
def rho(a, b):
    ra, rb = rank(a), rank(b); ma, mb = st.mean(ra), st.mean(rb); num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)); den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5; return num / den if den else 0
L = []; SP = []; TL = []; NS = []; TOT = []
for w in sys.argv[1:]:
    for f in glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-%s/trace/a/*.json" % w):
        a = json.load(open(f)); al = a["article_line"]; ss = {s["name"]: s for s in al["stages"]}
        if "structure_pack" in ss and "topic_landing" in ss and al.get("total_ms") is not None:
            L.append(len(a["text"])); SP.append(ss["structure_pack"].get("ms") or 0); TL.append(ss["topic_landing"].get("ms") or 0); NS.append((a["stages_full"]["topic_landing"] or {}).get("n_sent") or 0); TOT.append(al["total_ms"])
print("n=%d | rank correlation: structure_pack ms vs text length %.2f | topic_landing ms vs sentences %.2f | total ms vs text length %.2f" % (len(L), rho(SP, L), rho(TL, NS), rho(TOT, L)))
over = [i for i in range(len(L)) if TOT[i] > 600]; under = [i for i in range(len(L)) if TOT[i] <= 600]
print("median text length: slow %d chars, others %d chars; median sentences voted: slow %d, others %d" % (st.median([L[i] for i in over]), st.median([L[i] for i in under]), st.median([NS[i] for i in over]), st.median([NS[i] for i in under])))
