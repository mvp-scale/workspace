#!/usr/bin/env python3
"""Q44 entry check: every item in the trace carries a Read record id and a text hash.
Prints counts only. Usage: q44_entry.py <window_dir>   exit 0 pass, 1 fail.
Read record id = article_line.id (non-empty) and article_line.seq (int).
Text hash = article_line.input.text_sha1 (40 hex). Extra (info only): sha1 of saved text equals it."""
import json, glob, os, sys, hashlib
def load(win):
    fs = sorted(glob.glob(os.path.join(win, "trace", "a", "*.json")), key=lambda f: int(os.path.basename(f)[:-5]))
    return [json.load(open(f)) for f in fs]

import re
def main():
    win = sys.argv[1] if len(sys.argv) > 1 else "/workspace/demo/mockups/structure-live/runs-e2e-104"
    A = load(win); n = len(A)
    ok_id = ok_hash = ok_both = match = 0
    for a in A:
        al = a.get("article_line", {})
        i = bool(al.get("id")) and isinstance(al.get("seq"), int)
        h = bool(re.fullmatch(r"[0-9a-f]{40}", str((al.get("input") or {}).get("text_sha1") or "")))
        ok_id += i; ok_hash += h; ok_both += (i and h)
        t = a.get("text")
        if h and isinstance(t, str) and hashlib.sha1(t.encode("utf-8")).hexdigest() == al["input"]["text_sha1"]: match += 1
    ids = [a["article_line"].get("id") for a in A]
    print(f"Q44 window={win} n_in={n} with_read_id={ok_id} with_text_hash={ok_hash} n_pass={ok_both} unique_ids={len(set(ids))}")
    print(f"info: saved_text_sha1_matches_hash={match}/{n} (not part of the bar)")
    p = n > 0 and ok_both == n
    print(f"value={100*ok_both/max(n,1):.1f}% bar=100% {'PASS' if p else 'FAIL'} thin={'yes' if n < 100 else 'no'} (n={n})")
    sys.exit(0 if p else 1)
main()
