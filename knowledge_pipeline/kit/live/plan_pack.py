#!/usr/bin/env python3
"""Build one shared context pack for a set of ledger tasks, so agents never re-read the ledger (token saver, owner 2026-12-12).
    python3 plan_pack.py <outdir> T152 T153 ...
Writes <outdir>/<task>.md (card + every note, each cut to 900 characters, MM3 ids, files named) and <outdir>/INDEX.md. Read only, no model call."""
import json, pathlib, re, sys
L = pathlib.Path("/workspace/knowledge_pipeline/.ledger/ledger.jsonl")
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
ids = sys.argv[2:]
rows = [json.loads(l) for l in open(L)]
index = ["# Plan pack index\n"]
for t in ids:
    mine = [r for r in rows if r.get("task") == t]
    card = next((r for r in mine if r["kind"] == "task"), {})
    lines = [f"# {t} {card.get('title','')}", f"why: {card.get('why','')}", f"acceptance: {card.get('acceptance')}", f"steps: {card.get('steps')}", ""]
    mm3, files = set(), set()
    for r in mine:
        if r["kind"] in ("task",): continue
        tx = (r.get("text") or "").replace("\n", " ")
        mm3 |= set(re.findall(r"MM3-\d{4}", tx))
        files |= set(re.findall(r"[\w./-]+\.(?:md|py|json|tsv|yaml|jsonl|mjs|html)", tx))
        lines.append(f"- {r['id']} {r['kind']} ({r.get('who')}): {tx[:900]}")
    lines += ["", "MM3 runs named: " + ", ".join(sorted(mm3)), "Files named (check with the ledger line before trusting): " + ", ".join(sorted(files)[:40])]
    (out / f"{t}.md").write_text("\n".join(lines) + "\n")
    index.append(f"- {t}.md: {card.get('title','')} ({len(mine)} ledger lines, {len(mm3)} MM3 runs)")
(out / "INDEX.md").write_text("\n".join(index) + "\n")
print("\n".join(index))
