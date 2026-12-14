"""T316 compare: old vs new on the same stories. Counts only.
Line 1: share of stories over 600 ms, old and new (total_ms of the run). Line 2: for every story, every stage other than structure_pack has equal state, n and out, and the decider is equal; list stage names that differ. Also: median and p90 of total_ms and of structure_pack ms, old and new.
Usage: python3 compare2.py <old.json> <new.json>"""
import json, sys, statistics as st, collections
o, n = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); ids = [i for i in o if o[i] and n.get(i) and o[i]["state"] == "traced" and n[i]["state"] == "traced"]
def share(d): return 100 * sum(1 for i in ids if (d[i]["total_ms"] or 0) > 600) / len(ids)
def q(v): v = sorted(v); return (st.median(v), v[int(len(v) * .9) - 1])
def sp(d, i): return next((s[4] or 0 for s in d[i]["stages"] if s[0] == "structure_pack"), 0)
diff = collections.Counter(); dec = 0
for i in ids:
    a = {s[0]: s[1:4] for s in o[i]["stages"]}; b = {s[0]: s[1:4] for s in n[i]["stages"]}
    for k in a:
        if k != "structure_pack" and a[k] != b.get(k): diff[k] += 1
    dec += o[i]["decider"] != n[i]["decider"]
sp_diff = sum(1 for i in ids if {s[0]: s[1:4] for s in o[i]["stages"]}["structure_pack"] != {s[0]: s[1:4] for s in n[i]["stages"]}["structure_pack"])
print("stories compared %d | over 600 ms: old %.1f%%, new %.1f%% | total_ms median/p90 old %.0f/%.0f new %.0f/%.0f | structure_pack ms median/p90 old %.0f/%.0f new %.0f/%.0f" % (len(ids), share(o), share(n), *q([o[i]["total_ms"] or 0 for i in ids]), *q([n[i]["total_ms"] or 0 for i in ids]), *q([sp(o, i) for i in ids]), *q([sp(n, i) for i in ids])))
print("stages other than structure_pack that differ (stage: stories): %s | decider differs: %d | structure_pack output differs on %d stories (expected: the long ones)" % (dict(diff), dec, sp_diff))
