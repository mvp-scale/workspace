"""T312 compare: old code run vs new (add-only) code run on the same stories. Counts only.
Usage: python3 compare.py <old.json> <new.json>
Check 1: for each story, every stage's [name, state, n, out], the decider, and the landing's vote, voted, n_sent, l1_code are equal old vs new (ms are not in these fields).
Check 2: for each story that voted: (a) for every code in the saved vote top 3, the saved vote_sentences entries with that code number exactly its vote count; (b) the saved entries in total number exactly n_sent (every landed sentence is kept); (c) every entry has 0 <= start < end <= n_chars. Also reported: how many voted stories have the landing's own winning code inside the vote top 3 (if not, no sentence is claimed for it)."""
import json, sys, collections
old, new = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); diff = 0; voted = ok = win_in = 0; bad = []
for i in old:
    o, n = old[i], new[i]
    if o is None or n is None: diff += 1; continue
    same = o["state"] == n["state"] and o["stages"] == n["stages"] and o["decider"] == n["decider"] and all(o["landing_full"].get(k) == n["landing_full"].get(k) for k in ("vote", "voted", "n_sent", "l1_code", "landing_l1_code"))
    if not same: diff += 1; bad.append(i[:8])
    lf = n["landing_full"]
    if lf.get("voted"):
        voted += 1; code = lf.get("landing_l1_code") or lf.get("l1_code"); vs = lf.get("vote_sentences") or []; cnt = collections.Counter(c for _, _, c in vs)
        a_ = all(cnt.get(c, 0) == k for c, k in lf["vote"]); b_ = len(vs) == lf["n_sent"]; c_ = all(0 <= x < y <= n["n_chars"] for x, y, _ in vs); win_in += code in dict((c, k) for c, k in lf["vote"])
        ok += (a_ and b_ and c_)
        if not (a_ and b_ and c_): bad.append("vote:%s a=%s b=%s c=%s" % (i[:8], a_, b_, c_))
print("stories %d | stories whose existing fields differ old vs new: %d | voted stories %d | saved voting sentences match the vote counts, total n_sent, in range: %d of %d | landing winning code inside the vote top 3: %d of %d | problems %s" % (len(old), diff, voted, ok, voted, win_in, voted, bad[:6]))
