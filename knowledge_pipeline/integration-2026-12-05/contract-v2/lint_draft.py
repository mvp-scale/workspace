#!/usr/bin/env python3
"""G4 (2026-12-06, [S2]): a content lint for the C2B draft that can fail.
  python3 lint_draft.py            lint draft/contract; exit 1 on any failure
  python3 lint_draft.py --controls three negative controls; exit 0 only if all three are rejected"""
import re, sys, yaml, pathlib, copy
H = pathlib.Path(__file__).resolve().parent; KP = H.parents[1]; C = H / "draft" / "contract"
OK_TS = re.compile(r"^(validator|replay-equality|none-PROVISIONAL|outside-gold:[\w.+-]+|agreement:[\w.+-]+)$")
OLD = re.compile(r"clef|world engine|\b328\b|tolerance", re.I)
def gates():
    out = []
    for l in (C / "quality.yaml").read_text().splitlines():
        m = re.match(r"  - \{id: \"?(Q\d+)\"?,", l)
        if m:
            t = re.search(r"truth_source: ([^,}]+)", l); out.append((m.group(1), t.group(1).strip() if t else None, l))
    return out
def run_caps():
    j = yaml.safe_load((C / "journey.yaml").read_text()); ids = []
    for d in j["domains"]:
        if d["id"] in ["D%02d" % i for i in range(9, 16)]: ids += d["capabilities"]
    return ids
def lint(G, caps, gate_text=None):
    bad = []
    for i, t, l in G:
        if t is None: bad.append("gate %s has no truth_source" % i)
        elif not OK_TS.match(t): bad.append("gate %s truth_source %r not in the list" % (i, t))
        if OLD.search(l): bad.append("gate %s holds an old-frame word" % i)
    for cid, doc in caps.items():
        for k in ("status", "truth_source", "measured"):
            if not doc.get(k): bad.append("capability %s lacks %s" % (cid, k))
        if not doc.get("files") and doc.get("status") != "none": bad.append("capability %s lacks files and its status is not none" % cid)
        for f in doc.get("files") or []:
            if not (KP / f).exists(): bad.append("capability %s names a missing file %s" % (cid, f))
    return bad
def load_caps():
    return {c: yaml.safe_load((C / "capabilities" / (c + ".yaml")).read_text()) for c in run_caps()}
if __name__ == "__main__":
    G = gates(); caps = load_caps()
    if "--controls" in sys.argv:
        g1 = [(i, None if n == 0 else t, l) for n, (i, t, l) in enumerate(G)]
        c2 = copy.deepcopy(caps); k = next(iter(c2)); c2[k]["files"] = list(c2[k]["files"]) + ["projects/world-state/no_such_file_g4.py"]
        g3 = [(i, t, l + " clef") if n == 0 else (i, t, l) for n, (i, t, l) in enumerate(G)]
        res = [bool(lint(g1, caps)), bool(lint(G, c2)), bool(lint(g3, caps))]
        print("controls rejected", sum(res), "of 3", res); sys.exit(0 if all(res) else 1)
    bad = lint(G, caps)
    if len(caps) != 15: bad.append("run-time capabilities in the journey: %d, the plan names 15" % len(caps))
    if len(G) != 49: bad.append("gates in quality.yaml: %d, the plan names 49" % len(G))
    n_ts = sum(1 for _, t, _ in G if t and OK_TS.match(t)); n_prov = sum(1 for _, t, _ in G if t == "none-PROVISIONAL")
    print("gates with a valid truth_source", n_ts, "of", len(G), "| none-PROVISIONAL", n_prov, "| run-time capabilities", len(caps), "| problems", len(bad))
    for b in bad[:20]: print(" ", b)
    sys.exit(1 if bad else 0)
