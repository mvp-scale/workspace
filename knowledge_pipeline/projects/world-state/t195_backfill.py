"""t195_backfill: build the sighting log for ONE finished window from its TRACE inputs (chain.jsonl, the window's own G4 store via slow_consolidate.find_g4, the journal), never from knowledge.json.
    python3 t195_backfill.py --trace <window trace folder> --log <sighting_log.jsonl> [--window <label>]
Read-only on the window; writes only the log (append-only, idempotent: run it twice, the second run writes 0 rows). CPU only. Needs numpy only if consolidate needs it (use the embed-zs venv)."""
import os, sys, json, time, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import consolidate as C, slow_consolidate as SC, sighting_store as SS
def build(trace, window):
    chain = os.path.join(trace, "chain.jsonl")
    items = C.load_trace(chain); jitems = C.load_journal(os.path.join(SC.ROOT, "runs", "journal", "journal.jsonl")); allitems = items + jitems   # as slow_consolidate.main does
    g4p, missing = SC.find_g4([], trace); stores = [C.load_g4(p) for p in g4p]
    body = C.consolidate(allitems, stores, (), C.load_iptc())   # no ticks: they make resource edges only and no counter reads those
    ST = C.Stories(list(allitems), stores); A = [e for e in body["edges"] if e["kind"] == "assertion"]; by_id = {e["id"]: e for e in A}
    pairs, dropped = SC.contested_pairs(body, stores, g4p, by_id, ST)
    rows = SS.rows_of(window, items, jitems, stores, body["edges"], pairs, SS.read_chain_lang(chain))
    return rows, {"trace_items": len(items), "journal_items": len(jitems), "g4_stores": len(g4p), "g4_missing": len(missing), "contested_pairs": len(pairs)}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--trace", required=True); ap.add_argument("--log", required=True); ap.add_argument("--window"); a = ap.parse_args()
    trace = os.path.abspath(a.trace); window = a.window or SS.window_label(trace)
    if not os.path.exists(os.path.join(trace, "chain.jsonl")): raise SystemExit("no chain.jsonl in " + trace)
    t = time.time(); rows, info = build(trace, window); new, refused, dup = SS.SightingLog(a.log).add(rows)
    print(json.dumps({"window": window, **info, "rows_built": len(rows), "rows_new": new, "rows_refused": refused, "rows_already_there": dup, "stats": SS.stats(rows), "seconds": round(time.time() - t, 1)}, sort_keys=True))
if __name__ == "__main__": main()
