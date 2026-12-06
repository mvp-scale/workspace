#!/usr/bin/env python3
"""C2A mechanical base (read only): playbook headings, kit/lean/rust files, world-state modules reachable from the chain runners.
   python3 base.py            -> writes parts/base-headings.tsv and parts/base-files.tsv
   python3 base.py --check F  -> completeness of inventory F against the base: missing headings, missing files, cited paths not on disk"""
import ast, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; KP = HERE.parents[1]; WS = KP / "projects" / "world-state"
ROOTS = ["kit/live/chain_windows.py", "projects/world-state/live_trace.py", "projects/world-state/slow_clock.py",
         "projects/world-state/slow_consolidate.py", "projects/world-state/developments_v0.py", "projects/world-state/ladder_v0.py",
         "projects/world-state/concepts_v0.py", "simulation/server.py", "simulation/check-flow.py", "simulation/check-alignment.py"]

def headings():
    out = []
    for f in sorted((KP / "playbook").glob("*.md")):
        code = False
        for n, line in enumerate(f.read_text().splitlines(), 1):
            if line.startswith("```"): code = not code
            elif not code and re.match(r"#{2} ", line): out.append((f.name, n, line[3:].strip()))
    return out

def reach():
    dirs = [WS, KP / "kit" / "live", KP / "simulation"]
    mods = {p.stem: p for d in dirs for p in d.glob("*.py")}
    seen, todo = {}, [(KP / r, "root") for r in ROOTS if (KP / r).exists()]
    while todo:
        p, via = todo.pop(0)
        if p in seen: continue
        seen[p] = via; text = p.read_text(errors="replace")
        names = set(re.findall(r"[\"'/ ]([A-Za-z0-9_\-]+)\.py\b", text))
        try:
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.Import): names |= {a.name.split(".")[0] for a in node.names}
                elif isinstance(node, ast.ImportFrom) and node.module: names.add(node.module.split(".")[0])
        except SyntaxError: pass
        todo += [(mods[x], p.name) for x in sorted(names) if x in mods]
    return seen

def doc(p):
    try:
        t = p.read_text(errors="replace")
        if p.suffix == ".py": d = ast.get_docstring(ast.parse(t)) or ""
        else: d = next((l for l in t.splitlines() if l.strip().startswith(("/-", "--", "//", "#"))), "")
    except SyntaxError: d = ""
    return " ".join(d.split())[:200]

def files():
    rows = [(str(p.relative_to(KP)), "reach:" + via, doc(p)) for p, via in reach().items()]
    have = {r[0] for r in rows}
    for pat in ["kit/**/*.py", "kit/**/*.mjs", "kit/**/*.sh", "projects/world-state/lean/*.lean", "projects/world-state/rust_pulse/src/*.rs"]:
        for p in sorted(KP.glob(pat)):
            r = str(p.relative_to(KP))
            if r not in have and "__pycache__" not in r and "/tests/" not in r: rows.append((r, "listed", doc(p))); have.add(r)
    return sorted(rows)

def check(path):
    inv = pathlib.Path(path).read_text()
    mh = [h for h in headings() if "%s:%d" % (h[0], h[1]) not in inv]
    mf = [r[0] for r in files() if r[0] not in inv and pathlib.Path(r[0]).name not in inv]
    cited = set(re.findall(r"`((?:kit|projects|simulation|playbook|runs|integration-2026-12-0\d)/[A-Za-z0-9_./\-]+\.[a-z]+)", inv))
    bad = sorted(c for c in cited if not (KP / c).exists() and not (WS / c).exists())
    stages = [s for s in ["Read", "Understand", "Extract", "Connect", "Knowledge", "World state", "Decision"] if "## Stage: " + s not in inv]
    print("headings %d missing %d | files %d missing %d | cited paths %d not on disk %d | stage sections missing %d" % (len(headings()), len(mh), len(files()), len(mf), len(cited), len(bad), len(stages)))
    for x in mh[:40]: print(" H %s:%d %s" % x)
    for x in mf[:60]: print(" F", x)
    for x in bad[:40]: print(" P", x)
    for x in stages: print(" S", x)
    sys.exit(1 if mh or mf or bad or stages else 0)

if __name__ == "__main__":
    if sys.argv[1:2] == ["--check"]: check(sys.argv[2])
    (HERE / "parts" / "base-headings.tsv").write_text("".join("%s:%d\t%s\n" % h for h in headings()))
    (HERE / "parts" / "base-files.tsv").write_text("".join("%s\t%s\t%s\n" % r for r in files()))
    f = files(); print("headings", len(headings()), "files", len(f), "reachable", sum(r[1].startswith("reach") for r in f))
