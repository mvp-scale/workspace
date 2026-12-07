"""Q43 (T203 step 2): 100% of items in a saved trace name an adapter and a permission value. Prints counts and ids only.
usage: q43_adapter_permission.py <trace folder>   (read only)
An item names an adapter when its chain line (line.adapter or line.journal.adapter) carries a non-empty string; run.json adapter is reported separately as run-level only (does not count per item).
It names a permission when line.journal.permission is a non-empty string."""
import sys, os, json
def main(folder):
    run = json.load(open(folder + "/run.json")); n = ad = ad_run = pm = 0; bad = []; vals = {}
    run_ad = run.get("adapter") if isinstance(run.get("adapter"), str) and run.get("adapter") else None
    for i, l in enumerate(open(folder + "/chain.jsonl")):
        al = json.loads(json.loads(l)["line"]); j = al.get("journal") or {}; n += 1
        a = al.get("adapter") or j.get("adapter"); p = j.get("permission")
        a_ok = isinstance(a, str) and a.strip() != ""; p_ok = isinstance(p, str) and p.strip() != ""
        ad += a_ok; pm += p_ok; ad_run += bool(run_ad)
        if p_ok: vals[p] = vals.get(p, 0) + 1
        if not (a_ok and p_ok): bad.append((al.get("id"), "adapter" if not a_ok else "", "permission" if not p_ok else ""))
    both = n - len(bad)
    print("n_in=%d adapter_named_per_item=%d permission_named=%d both=%d run_level_adapter=%s permission_values=%s" % (n, ad, pm, both, run_ad, json.dumps(vals)))
    print("failing item ids (first 5): %s" % [b[0] for b in bad[:5]])
    ok = n > 0 and both == n; print("Q43 %s (%d/%d)" % ("PASS" if ok else "FAIL", both, n)); return 0 if ok else 1
if __name__ == "__main__": sys.exit(main(sys.argv[1].rstrip("/")))
