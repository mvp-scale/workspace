#!/usr/bin/env python3
"""Merge the three C2A parts into inventory.md, grouped by stage. Content is copied unchanged."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
STAGES = ["Read", "Understand", "Extract", "Connect", "Knowledge", "World state", "Decision", "Cross-stage"]
PARTS = [("playbook", "From the playbook (what is required)"), ("stage-code", "Stage code (projects/world-state)"), ("kit-proofs-draft", "Kit, simulation checks, Lean proofs, ledger rules")]
def sections(text):
    out, key = {}, None
    for line in text.splitlines():
        m = re.match(r"(#{2,3}) (.*)", line)
        if m:
            t = m.group(2)
            s = next((s for s in STAGES if t.startswith("Stage: " + s) or (s == "Cross-stage" and t.startswith(s))), None)
            if s: key = s
            elif len(m.group(1)) == 2: key = "## " + t
            if s or len(m.group(1)) == 2: out.setdefault(key, []); continue
        if key: out[key].append(line)
    return out
P = {n: sections((H / "parts" / (n + ".md")).read_text()) for n, _ in PARTS}
body = []
for s in STAGES:
    body.append("## Stage: " + s if s != "Cross-stage" else "## Cross-stage")
    for n, title in PARTS:
        body += ["", "### %s: %s" % (s, title), "\n".join(P[n].get(s, ["(no rows)"])).strip(), ""]
for n, title in PARTS:
    for k, v in P[n].items():
        if k.startswith("## ") and "".join(v).strip(): body += ["", k + " [" + n + "]", "\n".join(v).strip()]
    # the draft review keeps its own sub-headings
head = (H / "inventory-head.md").read_text() if (H / "inventory-head.md").exists() else "# Contract v2 inventory\n"
(H / "inventory.md").write_text(head.rstrip() + "\n\n" + "\n".join(body) + "\n")
