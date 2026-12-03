"""check-coverage-per-word: round V2-B (ledger prediction L3065). What share of a window's facts does the ladder's first screen show, per word, against a headline list of the same word count.
Unit = the distinct assertion anchors (the entity an assertion is about, e.g. 'person:carter gordon' -> 'carter gordon') of the window's knowledge.json; all assertions, and the reinforced ones (2 or more independent sources).
Screen arm = for each ladder domain row its name and the title of its top development (the content words of the first screen). Baseline arm = development titles, largest source group first, until the screen's word count is used.
Ceiling = every development title listed on the ladder. An anchor is covered when its name appears (whole words, lower case) in the arm's text. No model, no network, CPU, read only.
Bars (L3065): PASS only if (1) screen coverage of all anchors >= 1.5 x baseline on BOTH windows, (2) screen words <= baseline words, (3) screen coverage >= 0.20 x ceiling coverage on both.
    python3 check-coverage-per-word.py <trace dir> [<trace dir> ...]"""
import os, sys, re, json, subprocess
KP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); WS = os.path.join(KP, "projects", "world-state")
PY = "/workspace/models/embed-zs/.venv/bin/python"
def words(t): return re.findall(r"[a-z0-9’'-]+", t.lower())
def covered(names, text):
    w = " " + " ".join(words(text)) + " "
    return sum(1 for n in names if (" " + " ".join(words(n)) + " ") in w)
def one(td):
    L = json.loads(subprocess.run([PY, os.path.join(WS, "ladder_v0.py"), td, "--json"], capture_output=True, text=True).stdout)
    K = json.load(open(os.path.join(td, "slow_consolidate", "knowledge.json")))
    anc_all, anc_re = set(), set()
    for e in (K.get("edges") or {}).values():
        if e.get("kind") != "assertion" or not e.get("anchor"): continue
        n = e["anchor"].split(":", 1)[-1].strip().lower()
        if len(n) < 3: continue
        anc_all.add(n)
        if ((e.get("independent") or {}).get("n") or 0) >= 2: anc_re.add(n)
    devs = {}; screen = []
    for r in L["rows"]:
        if r.get("top"): screen.append(r["name"] + " " + r["top"]["title"])
        for a in r.get("areas") or []:
            for d in a.get("developments") or []: devs[d["id"]] = d
    screen_txt = " ".join(screen); W = len(words(screen_txt))
    order = sorted(devs.values(), key=lambda d: (-d["articles"], d["title"])); base = []; bw = 0
    for d in order:
        if bw >= W: break
        base.append(d["title"]); bw += len(words(d["title"]))
    base_txt = " ".join(base); ceil_txt = " ".join(d["title"] for d in devs.values())
    out = {"window": td, "anchors_all": len(anc_all), "anchors_reinforced": len(anc_re), "developments_listed": len(devs), "screen_words": W, "baseline_words": len(words(base_txt)), "ceiling_words": len(words(ceil_txt))}
    for nm, S in (("all", anc_all), ("reinforced", anc_re)):
        c = {a: covered(S, t) / len(S) if S else 0.0 for a, t in (("screen", screen_txt), ("baseline", base_txt), ("ceiling", ceil_txt))}
        out[nm] = {k: round(v, 4) for k, v in c.items()}
    return out
R = [one(a) for a in sys.argv[1:]]
for r in R: print(json.dumps(r))
ok1 = all(r["all"]["screen"] >= 1.5 * r["all"]["baseline"] for r in R)
ok2 = all(r["screen_words"] <= r["baseline_words"] for r in R)   # the baseline stops at the first title that reaches the screen word count, so it never has fewer words
ok3 = all(r["all"]["screen"] >= 0.20 * r["all"]["ceiling"] for r in R)
print("bar1 screen >= 1.5 x baseline (all anchors): %s | bar2 screen words <= baseline words: %s | bar3 screen >= 0.20 x ceiling: %s" % (ok1, ok2, ok3))
print("PASS" if ok1 and ok2 and ok3 else "FAIL")
