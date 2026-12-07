#!/usr/bin/env python3
"""Q32 per-field table from one window's saved trace: coverage, abstention share, reasons.
Fields = the 6 decider fields + every stage name. Coverage = answered/n_items, abstention = abstain/n_items.
Truth: a field is scored only if a truth file is listed in a --truth json map {field: path}; none given or
file missing -> 'unmeasured' (counts as NOT passed). No truth is scored here (none read). Counts only.
Usage: fields_table.py <window_dir> [--truth map.json]   exit 1 if any field unmeasured."""
import json, glob, os, sys, hashlib
def load(win):
    fs = sorted(glob.glob(os.path.join(win, "trace", "a", "*.json")), key=lambda f: int(os.path.basename(f)[:-5]))
    return [json.load(open(f)) for f in fs]

import collections as C
def main():
    args = sys.argv[1:]
    truth = {}
    if "--truth" in args:
        i = args.index("--truth"); truth = json.load(open(args[i + 1])); del args[i:i + 2]
    win = args[0] if args else "/workspace/demo/mockups/structure-live/runs-e2e-104"
    A = load(win); al = [a["article_line"] for a in A]; n = len(al)
    rows = []
    for f in al[0]["decider"].keys():
        c = C.Counter(); r = C.Counter()
        for x in al:
            d = x["decider"][f]; o = str(d.get("outcome"))
            c["answer" if o.startswith("ANSWER") else "abstain" if o.startswith("ABSTAIN") else "other"] += 1
            if o.startswith("ABSTAIN"): r[o + ("|" + str(d["reason"])[:40] if d.get("reason") else "")] += 1
        rows.append(("decider." + f, c, r))
    names = []
    for x in al:
        for s in x["stages"]:
            if s["name"] not in names: names.append(s["name"])
    for nm in names:
        c = C.Counter(); r = C.Counter()
        for x in al:
            ss = [s for s in x["stages"] if s["name"] == nm]
            st = ss[0]["state"] if ss else "missing"
            c["answer" if st == "ran" else "abstain" if st == "abstain" else st] += 1
            if st != "ran": r[st] += 1
        rows.append(("stage." + nm, c, r))
    unm = 0
    print(f"Q32 window={win} n_items={n} fields={len(rows)}")
    print("field | answered | abstain | other(state:count) | coverage | abstention_share | abstain_reasons | truth")
    for nm, c, r in rows:
        ok = nm in truth and os.path.exists(truth[nm])
        t = "scored-elsewhere" if ok else "unmeasured"
        unm += (not ok)
        oth = ",".join(f"{k}:{v}" for k, v in c.items() if k not in ("answer", "abstain"))
        print(f"{nm} | {c['answer']} | {c['abstain']} | {oth or '-'} | {c['answer']/n:.2f} | {c['abstain']/n:.2f} | {';'.join(f'{k}:{v}' for k,v in r.items()) or '-'} | {t}")
    print(f"fields={len(rows)} measured={len(rows)-unm} unmeasured={unm} (unmeasured counts as not passed) -> Q32 {'FAIL' if unm else 'PASS'} thin={'yes' if n < 100 else 'no'} (n={n})")
    print("note: coverage/abstention are shares of items, not accuracy; stage 'ran' = produced output, 'empty' counted other")
    sys.exit(1 if unm else 0)
main()
