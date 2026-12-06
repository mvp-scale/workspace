#!/usr/bin/env python3
"""G3: every label of the knowledge-raw page has a draft row.
  python3 page_views.py --emit     write parts/page-views.md from the page (labels by script) and the map below
  python3 page_views.py --check    every listed label has a complete row; exit 1 otherwise
  python3 page_views.py --negative drop one row in memory; the check must fail (exit 0 means the control worked)"""
import re, sys, pathlib
H = pathlib.Path(__file__).parent; PAGE = pathlib.Path("/workspace/demo/mockups/knowledge-raw/index.html"); PART = H / "parts" / "page-views.md"
# label -> (stage, data field the page reads, producing file, owning capability id). Producer files are those a grep showed holding the literal; capability ids are the session's reading.
M = {
 "Entities": ("extract", "items with spans and an entity kind", "projects/world-state/fewnerd_typing.py", "entity-resolution"),
 "Claims": ("extract", "claims_funnel.shown", "projects/world-state/raw_core.py", "assertion-extraction"),
 "Who said what": ("extract", "scan spots attribution and quote", "projects/world-state/scan_gate.py", "assertion-extraction"),
 "Negation & certainty": ("extract", "scan spots negation and modal", "projects/world-state/scan_gate.py", "assertion-extraction"),
 "Numbers & time": ("extract", "scan spots date, money, percent, quantity and items.span_rules", "projects/world-state/scan_gate.py", "structural-scan"),
 "Change signals": ("extract", "scan spots change (scan_gate.py) and items.bundles (carried by live_trace.py)", "projects/world-state/scan_gate.py", "structural-scan"),
 "Events": ("extract", "scan spots event", "projects/world-state/scan_gate.py", "structural-scan"),
 "Graph": ("knowledge", "domain, topic, concept with assertions as edges", "projects/world-state/concepts_v0.py", "concept-ladder"),
 "Relations": ("connect", "entities in rows, edges by source", "projects/world-state/g4_align.py", "evidence-alignment"),
 "Table": ("connect", "one row per assertion", "projects/world-state/slow_consolidate.py", "assertion-extraction"),
 "section:entities": ("connect", "entity ids across articles", "projects/world-state/g4_align.py", "entity-resolution"),
 "section:know": ("knowledge", "assertions of the development, read from the consolidated store (not produced by the development builder)", "projects/world-state/slow_consolidate.py", "developments"),
 "section:contradictions": ("connect", "contradiction pairs", "projects/world-state/slow_consolidate.py", "evidence-alignment"),
 "section:follow": ("knowledge", "follow: steps, stated_causes, connectives (developments_v0.py:296)", "projects/world-state/developments_v0.py", "developments"),
 "section:expect": ("knowledge", "forward statements with the speaker when named", "projects/world-state/developments_v0.py", "developments"),
 "section:since": ("knowledge", "since: cut_seq, articles after and before the cut (developments_v0.py:279)", "projects/world-state/developments_v0.py", "reader-state"),
 "certainty word": ("knowledge", "certainty_word and certainty_basis on a development", "projects/world-state/developments_v0.py", "developments"),
}
def labels():
    s = PAGE.read_text(errors="ignore").splitlines(); out = []
    for n, l in enumerate(s, 1):
        if "const XTABS=" in l:
            for m in re.findall(r'\["([^"]+)",\(\)=>', l): out.append((m, n))
        if "function viewSwitch" in l:
            for m in re.findall(r'\["(?:graph|rel|flat)","([^"]+)"', l): out.append((m, n))
        for m in re.findall(r'"data-sec":"([a-z]+)"', l): out.append(("section:" + m, n))
        if "x.certainty_word" in l and "data-word" in l and not any(a == "certainty word" for a, _ in out): out.append(("certainty word", n))
    return out
def rows():
    if not PART.exists(): return {}
    r = {}
    for l in PART.read_text().splitlines():
        if l.startswith("|") and not l.startswith("| label") and not set(l) <= set("|-: "):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) == 5: r[c[0]] = c
    return r
def emit():
    L = labels(); by = {}
    for lab, n in L: by.setdefault(M[lab][0], []).append((lab, n))
    out = ["# Page views of the Knowledge area (G3, 2026-12-06, [S2])", "Labels listed by script from demo/mockups/knowledge-raw/index.html. Producer files are those whose source holds the literal; capability ids are the session's reading, not a ceremony verdict.", ""]
    for st in ["extract", "connect", "knowledge"]:
        out += ["### Stage: " + st.capitalize(), "", "| label | page line | reads | producer file | capability |", "|---|---|---|---|---|"]
        for lab, n in by.get(st, []): out.append("| %s | index.html:%d | %s | %s | %s |" % (lab, n, M[lab][1], M[lab][2], M[lab][3]))
        out.append("")
    PART.write_text("\n".join(out)); print("labels", len(L), "rows written")
def check(drop=None):
    L = labels(); R = rows(); bad = []
    for lab, n in L:
        if lab == drop: continue
        if lab not in R or not all(R[lab]) or lab not in M: bad.append(lab)
    miss_map = [lab for lab, _ in L if lab not in M]
    print("labels listed", len(L), "complete", len(L) - len(bad) - (1 if drop else 0) if False else len(L) - len(bad), "bad", bad, "no map", miss_map)
    return not bad and not miss_map
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--check"
    if a == "--emit": emit()
    elif a == "--check": sys.exit(0 if check() else 1)
    elif a == "--negative":
        R = rows(); lab = labels()[0][0]; saved = dict(R)
        # drop one row from the check's view
        import builtins
        L = labels(); R.pop(lab, None)
        ok = all(l in R and all(R[l]) for l, _ in L)
        print("negative control: removed", lab, "-> check", "passes (control FAILED)" if ok else "fails (control works)"); sys.exit(1 if ok else 0)
