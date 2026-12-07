"""t196_known (ledger T196, round I8): 'known before' read from the sighting store (sighting_store.py, T195). Pure functions, no model, no network, no article text.
Key fields: a story is known before when the log holds a row kind=story with the same `art` (= ref) under ANOTHER window label than this window (or, with `before`, one of the named earlier labels).
An anchor (kind=assertion, field `anchor`) / assertion id (field `ref`) has first_seen = the earliest window: `order` (list of labels, earliest first) when given, else by (smallest row `day`, label)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sighting_store as S

def known_articles(rows, window, before=None):
    """art ids with a story row under a window other than `window` (restricted to `before` labels when given)"""
    return {r["art"] for r in rows if r.get("kind") == "story" and r.get("window") != window and (before is None or r.get("window") in before)}

def article_first_seen(rows, window, before=None):
    """art id -> earliest other window label (label order = sorted `before` order if given, else label sort)"""
    out = {}
    for r in rows:
        if r.get("kind") != "story" or r.get("window") == window or (before is not None and r.get("window") not in before): continue
        w = r["window"]; k = r["art"]
        if k not in out or _rank(w, before) < _rank(out[k], before): out[k] = w
    return out

def _rank(w, order): return (order.index(w), w) if order and w in order else (len(order or []), w)

def first_seen(rows, field="anchor", kind="assertion", order=None):
    """value of `field` among rows of `kind` -> earliest window. Rows with no value in `field` are skipped."""
    best = {}
    for r in rows:
        if r.get("kind") != kind or not r.get(field): continue
        key = (_rank(r["window"], order), r.get("day") or "", r["window"]) if order else ((r.get("day") or "~"), r["window"])
        k = r[field]
        if k not in best or key < best[k][0]: best[k] = (key, r["window"])
    return {k: v[1] for k, v in best.items()}

def load(log, window=None): return S.read_rows(log, window)
