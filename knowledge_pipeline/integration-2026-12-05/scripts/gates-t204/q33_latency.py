#!/usr/bin/env python3
"""Q33 latency tally from trace ms: p50 p90 p95 p99 of article_line.total_ms (per story).
Bar (PROVISIONAL, fixed): p50 <= 300 ms and p90 <= 600 ms. Counts and ms only.
Usage: q33_latency.py <window_dir>   exit 0 pass, 1 fail.
Percentile = linear interpolation (numpy default). Also prints sum of stage ms per story for cross-check."""
import json, glob, os, sys, hashlib
def load(win):
    fs = sorted(glob.glob(os.path.join(win, "trace", "a", "*.json")), key=lambda f: int(os.path.basename(f)[:-5]))
    return [json.load(open(f)) for f in fs]

def pct(xs, p):
    xs = sorted(xs); k = (len(xs) - 1) * p / 100; f = int(k); c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)
def main():
    win = sys.argv[1] if len(sys.argv) > 1 else "/workspace/demo/mockups/structure-live/runs-e2e-104"
    A = load(win); al = [a["article_line"] for a in A]
    tot = [x["total_ms"] for x in al if isinstance(x.get("total_ms"), (int, float))]
    ssum = [sum(s.get("ms") or 0 for s in x["stages"]) for x in al]
    n = len(al)
    print(f"Q33 window={win} n_in={n} n_with_total_ms={len(tot)} n_over_budget_flag={sum(bool(x.get('over_budget')) for x in al)}")
    P = {p: pct(tot, p) for p in (50, 90, 95, 99)}
    print("total_ms p50=%.0f p90=%.0f p95=%.0f p99=%.0f max=%.0f" % (P[50], P[90], P[95], P[99], max(tot)))
    print("stage_ms_sum p50=%.0f p90=%.0f (cross-check)" % (pct(ssum, 50), pct(ssum, 90)))
    n300 = sum(t <= 300 for t in tot); n600 = sum(t <= 600 for t in tot)
    print(f"items<=300ms={n300}/{n} items<=600ms={n600}/{n}")
    p = len(tot) == n and n > 0 and P[50] <= 300 and P[90] <= 600
    print(f"p50<=300: {'PASS' if P[50]<=300 else 'FAIL'}  p90<=600: {'PASS' if P[90]<=600 else 'FAIL'}  overall {'PASS' if p else 'FAIL'} thin={'yes' if n < 100 else 'no'} (n={n})")
    print("note: the bar says no model server and no network; this script measures the saved ms only and does not prove that")
    sys.exit(0 if p else 1)
main()
