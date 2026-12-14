"""T317: how many saved stories state an amount near the top (the first 600 characters), and how many of those amounts pass all four text checks (status 'stated' in the facts layer). Counts only; no article text.
facts.items entries: kind, s, e, text, status. Uses the saved traces of every window with a trace folder.
Usage: python3 count.py"""
import json, glob, os, collections
print("%-6s %7s %10s %9s | %9s %9s %9s" % ("window", "traced", "with amount", "share", "amounts", "stated", "share"))
T = [0, 0, 0, 0]; kinds = collections.Counter()
for d in sorted(glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-*/trace/a"), key=lambda p: int(p.split("runs-e2e-")[1].split("/")[0])):
    w = d.split("runs-e2e-")[1].split("/")[0]; tr = wa = na = ns = 0
    for f in glob.glob(d + "/*.json"):
        a = json.load(open(f))
        if a["article_line"].get("state") != "traced": continue
        tr += 1; am = [x for x in a["stages_full"]["facts"]["items"] if x["kind"] == "amount" and x["s"] < 600]
        if am: wa += 1
        na += len(am); ns += sum(1 for x in am if x["status"] == "stated")
        for x in am: kinds[x["status"]] += 1
    print("%-6s %7d %10d %8.1f%% | %9d %9d %8.1f%%" % (w, tr, wa, 100 * wa / tr if tr else 0, na, ns, 100 * ns / na if na else 0)); T[0] += tr; T[1] += wa; T[2] += na; T[3] += ns
print("%-6s %7d %10d %8.1f%% | %9d %9d %8.1f%%" % ("all", T[0], T[1], 100 * T[1] / T[0], T[2], T[3], 100 * T[3] / T[2]))
print("status of the counted amounts:", dict(kinds))
