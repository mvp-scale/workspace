"""check-ladder.py: gate for the ladder (projects/world-state/ladder_v0.py, /api/raw/ladder) on one pile (ledger L3030). Every number is re-derived from chain.jsonl and the developments feed, not from the ladder itself.
Bars (stated before the run, L3030): row sums exact (domains, Areas, +N); every development listed once and none invented; top title is a real development title; first screen <= 300 words, one domain open <= 300 words (the open development card is the old prose card and is reported, not barred);
no horizontal scroll at 1440 and 390 px; 0 page errors. All bars are written by us: they show the page is exact and short, not that a person learns faster.
Run: /workspace/models/embed-zs/.venv/bin/python check-ladder.py --sim http://127.0.0.1:18771 --src trace:<dir> [--page http://127.0.0.1:18773/mockups/knowledge-raw/index.html] [--shots <dir>]"""
import sys, os, json, argparse, subprocess, urllib.request, urllib.parse, collections
ap = argparse.ArgumentParser(); ap.add_argument("--sim", default="http://127.0.0.1:18771"); ap.add_argument("--src", required=True); ap.add_argument("--page"); ap.add_argument("--shots", default="/tmp"); ap.add_argument("--cap", type=int, default=300)
a = ap.parse_args()
def get(path):
    with urllib.request.urlopen(a.sim + "/api/" + path, timeout=900) as r: return json.load(r)
q = "src=" + urllib.parse.quote(a.src)
L = get("raw/ladder?" + q); D = get("raw/developments?" + q)
res = []
def bar(name, ok, detail=""): res.append((name, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + name + ("  " + detail if detail else ""))
if not L.get("exists") or not D.get("exists"): print("FAIL no ladder or developments for", a.src, L.get("why"), D.get("why")); sys.exit(1)
td = a.src[6:]; td = td if os.path.exists(os.path.join(td, "chain.jsonl")) else os.path.join(td, "trace")
topics = {}; seqs = {}
for l in open(os.path.join(td, "chain.jsonl"), encoding="utf-8"):
    x = json.loads(l); ln = json.loads(x["line"]) if isinstance(x.get("line"), str) else x
    if not ln.get("id"): continue
    t = ((ln.get("journal") or {}).get("ids") or {}).get("topic") or {}; ans = (((ln.get("decider") or {}).get("topic") or {}).get("answer_or_proposed")) or ""
    topics[ln["id"]] = (t.get("l1"), ans.split(" / ")[0].strip() if ans and ans != "not run" else "other"); seqs[ln["id"]] = ln.get("seq")
cut = D["cut"]["seq"]; n = len(topics); after = sum(1 for i in topics if seqs[i] is not None and seqs[i] > cut)
T = L["totals"]; R = L["rows"]
bar("articles: ladder total = chain lines", T["articles"] == n and sum(r["articles"] for r in R) == n, "%d / %d" % (T["articles"], n))
bar("+N: ladder total = chain articles after the cut", T["after"] == after == sum(r["after"] for r in R) == D["cut"]["articles_after"], "%d / %d / feed %d" % (T["after"], after, D["cut"]["articles_after"]))
cd = collections.Counter(v[0] for v in topics.values()); ca = collections.Counter(v for v in topics.values())
bar("domain rows: each count equals the chain's count of that IPTC code", all(r["articles"] == cd[r["code"]] for r in R) and len(R) == len(cd), "%d domains" % len(R))
bar("Area rows: each count equals the chain's (code, Area) count", all(ar["articles"] == ca[(r["code"], ar["area"])] for r in R for ar in r["areas"]) and sum(len(r["areas"]) for r in R) == len(ca))
ids = [h["id"] for r in R for ar in r["areas"] for h in ar["developments"]]; feed = {x["id"]: x for x in D["developments"] + D["thin"]}
bar("developments: listed once, none invented, none missing", len(ids) == len(set(ids)) == len(feed) and set(ids) == set(feed), "%d listed / %d in the feed" % (len(ids), len(feed)))
allm = [m["id"] for x in feed.values() for m in x["members"]]
bar("every article sits in exactly one development or thin group (no overlap, none lost)", len(allm) == len(set(allm)) == n and set(allm) == set(topics), "%d members / %d articles" % (len(allm), n))
def top_ok(r):   # independent: the row's top development is the one with the most articles after the cut among its listed developments (recomputed from the feed's members)
    devs = [feed[h["id"]] for ar in r["areas"] for h in ar["developments"] if h["kind"] == "dev"]
    if not devs: return r["top"] is None
    best = max(sum(1 for m in x["members"] if m.get("seq") is not None and m["seq"] > cut) for x in devs)
    return r["top"] is not None and sum(1 for m in feed[r["top"]["id"]]["members"] if m.get("seq") is not None and m["seq"] > cut) == best
bar("top development of each row has the most articles after the cut in that row", all(top_ok(r) for r in R))
# placement honesty (verifier note 2026-11-26): recompute each development's domain split from the chain and check the 'mixed' flag
bad = 0; nmix = 0; ndev = 0; place = {h["id"]: (r["code"], h) for r in R for ar in r["areas"] for h in ar["developments"]}
for i, (code, h) in place.items():
    ms = feed[i]["members"]; c = collections.Counter(topics[m["id"]][0] for m in ms); strict = c[code] * 2 > len(ms)
    if h["mixed"] == strict or c[code] != max(c.values()): bad += 1
    if h["kind"] == "dev": ndev += 1; nmix += 1 if h["mixed"] else 0
bar("placement honesty: each development sits under a plurality domain and is flagged mixed exactly when no strict majority of its articles carries it", bad == 0, "%d wrong flags" % bad)
print("INFO placement: %d of %d developments (2+ articles) are mixed (no strict majority domain); the row text says so" % (nmix, ndev))
unm = next((r["articles"] for r in R if r["code"] is None), 0); print("INFO unmapped domain: %d of %d articles (%.0f%%); days %d; domains %d; Areas %d; developments %d (+%d thin); compression %s" % (unm, n, 100 * unm / n, T["n_days"], T["domains"], T["areas"], T["developments"], T["thin"], D["counts"].get("compression")))
cov = sum(r["articles"] for r in R[:10]); print("INFO top-10 domain rows cover %.0f%% of articles" % (100 * cov / n))
if a.page:
    os.makedirs(a.shots, exist_ok=True); env = dict(os.environ, NODE_PATH="/root/.npm/_npx/7d92d9a2d2ccc630/node_modules")
    o = subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-ladder-page.js"), a.page + "?src=" + a.src, os.path.join(a.shots, "ladder")], capture_output=True, text=True, timeout=700, env=env)
    P = [json.loads(l) for l in o.stdout.splitlines() if l.startswith("{")]
    if not P: bar("page ran", False, (o.stderr or o.stdout)[-300:])
    else:
        by = {(p["name"], p["w"]): p for p in P if "name" in p}
        for w in (1440, 390):
            c, op, dv = by.get(("1-closed", w)), by.get(("2-domain-open", w)), by.get(("3-development-open", w))
            bar("page %d px: first screen <= %d words" % (w, a.cap), c and c["words"] <= a.cap, "%s words" % (c and c["words"]))
            bar("page %d px: one domain open <= %d words" % (w, a.cap), op and op["words"] <= a.cap, "%s words" % (op and op["words"]))
            bar("page %d px: no horizontal scroll" % w, all(p["sw"] <= p["cw"] for p in P if p.get("w") == w and "sw" in p))
            print("INFO %d px: development open = %s words (old prose card, not barred)" % (w, dv and dv["words"]))
        bar("page: ladder drawn, 0 page errors", all(p.get("ladder") for p in P if "ladder" in p) and not any("errors" in p for p in P))
f = [r for r in res if not r[1]]; print("check-ladder: %d of %d bars passed" % (len(res) - len(f), len(res))); sys.exit(1 if f else 0)
