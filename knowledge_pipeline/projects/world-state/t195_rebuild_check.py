"""t195_rebuild_check: recompute the four knowledge counters from the sighting log ALONE and compare each with the sealed knowledge.json counters of the window.
    python3 t195_rebuild_check.py --trace <window trace folder> --log <sighting_log.jsonl> [--window <label>] [--sealed <knowledge.json>]
Exit 0 only when 4 of 4 counters are equal (n and the evidence id set) and 0 rows lack language, date_kind or owner. The sealed file is opened only here, after the counters are computed from the log."""
import os, sys, json, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sighting_store as SS
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--trace", required=True); ap.add_argument("--log", required=True); ap.add_argument("--window"); ap.add_argument("--sealed"); a = ap.parse_args()
    trace = os.path.abspath(a.trace); window = a.window or SS.window_label(trace)
    rows = SS.read_rows(a.log, window); got = SS.counters(rows)
    sealed = json.load(open(a.sealed or os.path.join(trace, "slow_consolidate", "knowledge.json"), encoding="utf-8"))["counters"]
    res = {"window": window, "stats": SS.stats(rows), "counters": {}}; eq = 0
    for k in ("new", "reinforced", "contested", "bridging"):
        s = set(sealed[k]["evidence"]); g = got[k]; ok = bool(rows) and s == g and sealed[k]["n"] == len(g); eq += ok
        res["counters"][k] = {"sealed_n": sealed[k]["n"], "log_n": len(g), "only_sealed": len(s - g), "only_log": len(g - s), "equal": ok}
    res["counters_equal"] = eq; res["counters_total"] = 4; res["pass"] = eq == 4 and res["stats"]["rows_lacking_a_field"] == 0
    print(json.dumps(res, sort_keys=True)); sys.exit(0 if res["pass"] else 1)
if __name__ == "__main__": main()
