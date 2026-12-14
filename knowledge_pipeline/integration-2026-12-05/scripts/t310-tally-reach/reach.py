"""T310: how much of each saved window reaches the world tally, and how old the newest story is. Counts and ages only; no article text.
Rule copied from simulation/index.html lgAdd and lgInd: a story counts if its state is 'traced' and it is independent (journal.dup kind not copy or republished; with no journal.dup, the title key of 5 or more words not seen before from another source counts as first). It reaches the tally if the topic_landing stage ran or abstained and has an l1_code that at least 1 condition row lists (specs/iptc_condition_v0.json), and that code reaches at least 1 resource.
Usage: python3 reach.py        -> one line per window, then a total. Age uses read_at (epoch seconds) against the clock now."""
import json, glob, os, time, collections
SPEC = json.load(open("/workspace/knowledge_pipeline/projects/world-state/specs/iptc_condition_v0.json")); BYCODE = {}
for r in SPEC["rows"]:
    for x in r["iptc"]: BYCODE.setdefault(x["code"], set()).add(r["resource"])
now = time.time(); tot = [0, 0, 0, 0]; DEC = collections.defaultdict(collections.Counter)
print("%-8s %7s %7s %12s %12s %10s" % ("window", "traced", "indep", "reach>=1res", "share_indep", "newest age"))
for d in sorted(glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-*/trace/a"), key=lambda p: int(p.split("runs-e2e-")[1].split("/")[0])):
    w = d.split("runs-e2e-")[1].split("/")[0]; seen = {}; traced = ind = reach = 0; newest = 0
    files = sorted(glob.glob(d + "/*.json"), key=lambda p: int(os.path.basename(p)[:-5]))
    for f in files:
        a = json.load(open(f)); al = a["article_line"]
        if al.get("state") != "traced": continue
        traced += 1; newest = max(newest, al.get("read_at") or 0)
        dup = (al.get("journal") or {}).get("dup")
        if dup: indep_ = dup.get("kind") not in ("copy", "republished")
        else:
            key = " ".join(str(al.get("title") or "").lower().split())
            if len(key.split()) < 5: indep_ = True
            else:
                S = seen.get(key); so = al.get("source") or ""
                if S is None: seen[key] = {so}; indep_ = True
                else: indep_ = False; S.add(so)
        if not indep_: continue
        ind += 1; ld = a["stages_full"]["topic_landing"] or {}; st = [s["state"] for s in al["stages"] if s["name"] == "topic_landing"]
        if st and st[0] in ("ran", "abstain") and ld.get("l1_code") and BYCODE.get(ld["l1_code"]): reach += 1; DEC[w][ld.get("decision")] += 1
    age = (now - newest) / 86400 if newest else float("nan")
    print("%-8s %7d %7d %12d %11.1f%% %8.1f d" % (w, traced, ind, reach, 100 * reach / ind if ind else 0, age)); tot[0] += traced; tot[1] += ind; tot[2] += reach
print("%-8s %7d %7d %12d %11.1f%%" % ("all", tot[0], tot[1], tot[2], 100 * tot[2] / tot[1] if tot[1] else 0))
print("unlinked top-level codes in the link table: %s" % SPEC.get("unlinked_l1"))
print("decision weight of the stories that reach (ANSWER_L1 weight 1, EVIDENCE_ONLY 0.5, ABSTAIN 0.25):")
allc = collections.Counter()
for w, c in DEC.items(): allc.update(c)
for w in ("107", "108"): print("  window %s: %s" % (w, dict(DEC[w])))
n = sum(allc.values()); print("  all windows: %s | mean weight %.2f | share at full weight %.1f%%" % (dict(allc), sum({"ANSWER_L1": 1, "EVIDENCE_ONLY": 0.5, "ABSTAIN": 0.25}.get(k, 1) * v for k, v in allc.items()) / n, 100 * allc.get("ANSWER_L1", 0) / n))
