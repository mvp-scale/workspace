"""T211 / Q38 typed-graph validator. Independent of projects/world-state/consolidate.py (it re-derives every rule from the playbook table, 00 section 9, lines 313-324).
graph = {"nodes": {id: {"status": str|None, "kind": str|None}}, "edges": [{"id","type","src","dst","evidence":[refs]}], "refs": set of valid evidence refs or None, "iptc_par": {id: parent} or None}
violations(graph) -> list of (rule, id). Prints nothing."""
TYPES = {"is_a", "part_of", "enables", "requires", "related_to", "same_as", "supported_by", "contradicts"}   # playbook 00 section 9
EXT = {"causes", "affects_resource", "opposes", "precedes"}                                                  # concept-delta-design.md 1.2 (design extensions)
NEED_EVIDENCE = {"enables", "supported_by", "same_as", "causes"}                                             # 'Requires evidence', 'Authorized valid reference', 'Strong identity evidence'
def _cycle(par):
    state = {}
    for n in par:
        path = []; x = n
        while x is not None and x not in state: state[x] = 1; path.append(x); x = par.get(x)
        if x is not None and state.get(x) == 1 and x in path: return n
        for p in path: state[p] = 2
    return None
def violations(g):
    v = []; N = g["nodes"]; E = g["edges"]
    ids = [e["id"] for e in E]
    if len(ids) != len(set(ids)): v.append(("R9 edge ids unique", "dup"))
    for e in E:
        i = e["id"]; t = e["type"]
        if t not in TYPES | EXT: v.append(("R1 relation type is one of the defined set", i))
        if e["src"] not in N or e["dst"] not in N: v.append(("R2 no dangling endpoint", i))
        if t in ("is_a", "part_of", "contradicts") and e["src"] == e["dst"]: v.append(("R2 no self-loop on %s" % t, i))
        if t in NEED_EVIDENCE:
            ev = e.get("evidence") or []
            if not ev: v.append(("R5 %s carries evidence" % t, i))
            elif g.get("refs") is not None and any(r not in g["refs"] for r in ev): v.append(("R5 evidence reference resolves", i))
            if t == "same_as" and len(set(ev)) < 2: v.append(("R6 same_as needs >= 2 distinct evidence refs (our reading of 'strong')", i))
    par = {}
    for e in E:
        if e["type"] == "is_a":
            if e["src"] in par and par[e["src"]] != e["dst"]: v.append(("R10 is_a single parent per node", e["id"]))
            par[e["src"]] = e["dst"]
    for n in N:
        if n not in par: par[n] = None
    c = _cycle(par)
    if c is not None: v.append(("R3 is_a acyclic", c))
    isa = {(e["src"], e["dst"]) for e in E if e["type"] == "is_a"}
    for e in E:
        if e["type"] == "part_of" and ((e["src"], e["dst"]) in isa or (e["dst"], e["src"]) in isa): v.append(("R4 part_of not interchangeable with is_a", e["id"]))
    for n, r in N.items():
        if n.startswith("ours:") and r.get("status") != "PROVISIONAL": v.append(("R8 ours: node stays PROVISIONAL (nothing promoted)", n))
    ip = g.get("iptc_par")
    if ip is not None:
        for n, p in ip.items():
            if n not in N: v.append(("R8 IPTC node kept", n))
            elif par.get(n) != p: v.append(("R8 IPTC node parent unchanged", n))
    return v
def grew_only(prev, cur):
    """R11 history preserved: a committed change never removes a committed node or edge (the playbook 'preserved history', P5)."""
    k = lambda e: (e["type"], e["src"], e["dst"]); ce = {k(x) for x in cur["edges"]}   # an edge is its (type, src, dst): a re-parent removes the old edge, so history is lost unless the old one stays recorded
    return [("R11 node removed by a commit", n) for n in prev["nodes"] if n not in cur["nodes"]] + [("R11 edge removed by a commit", e["id"]) for e in prev["edges"] if k(e) not in ce]
