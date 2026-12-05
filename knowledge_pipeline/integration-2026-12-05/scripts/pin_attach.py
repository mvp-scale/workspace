"""PIN Steps B and C of evidence-hygiene.md: add evidence only; writes pin-log.md. Run once."""
import subprocess, hashlib, pathlib, re, sys
R = pathlib.Path("/workspace"); OUT = R / "knowledge_pipeline/integration-2026-12-05/pin-log.md"
assert not OUT.exists(), "already run"
L = "data/ledger-pins/"; rows = []
def add(i, src, note, why, extra=()):
    r = subprocess.run(["node", "tools/ledger.mjs", "evidence", i, *src, "--note", note, *extra], cwd=R, capture_output=True, text=True)
    m = re.search(r"E-\d{4}", r.stdout)
    path = src[1] if src[0] == "--file" else "(text)"
    h = hashlib.sha256((R / path).read_bytes()).hexdigest()[:12] if src[0] == "--file" else "-"
    rows.append(f"| {i} | {m.group(0) if m else 'FAILED'} | {path} | {h} | {why} |")
    if r.returncode: print(r.stdout, r.stderr); sys.exit(1)
def exact(ids, name, old, why, extra=()):
    for i in ids: add(i, ["--file", L + name], f"exact bytes of {old} (sha256 equal), recovered; HYG audit", why, extra)
exact(["F-0002", "F-0005", "C-0005"], "world_service2.E-0015.py", "E-0015/E-0020/E-0053", "restores the cited line numbers")
exact(["F-0003", "C-0013"], "classify.E-0016.py", "E-0016/E-0181", "pinned classify.py")
exact(["F-0004"], "clef-q4km.880.E-0017.jsonl", "E-0017", "the 880 stories are an exact prefix", ["--cmd", f"wc -l {L}clef-q4km.880.E-0017.jsonl"])
exact(["F-0009", "F-0011"], "budget.grid.E-0065.json", "E-0065/E-0068", "exact budget.json rebuild")
exact(["F-0012", "F-0013"], "budget.budget_stories.E-0076.json", "E-0076/E-0077", "exact budget.json rebuild")
exact(["F-0014"], "budget.bootstrap.E-0090.json", "E-0090", "exact budget.json rebuild")
exact(["F-0015"], "budget.morris.E-0095.json", "E-0095", "exact budget.json rebuild")
exact(["F-0016", "F-0017"], "budget.limit_c.E-0102.json", "E-0102/E-0103", "exact budget.json rebuild")
for i, e in [("F-0040", "E-0231"), ("F-0041", "E-0232"), ("F-0042", "E-0233"), ("F-0044", "E-0240"), ("F-0045", "E-0241")]:
    exact([i], f"tune.{e}.log", e, "exact tune.log prefix")
exact(["N-0002"], "label.E-0107.log", "E-0107", "exact label.log prefix")
exact(["N-0004"], "label.E-0148.log", "E-0148", "exact label.log prefix")
exact(["D-0037"], "engine_reader.E-0434.py", "E-0434", "pinned reader code")
exact(["D-0037"], "runs.E-0432.jsonl", "E-0432", "exact runs.jsonl prefix")
exact(["F-0114"], "ev4.E-0474.py", "E-0474", "pinned script")
exact(["T-0016"], "conditions-features.E-0269.json", "E-0269", "post-hoc variant removed")
exact(["F-0100"], "final.E-0418.json", "E-0418", "result before the topic rerun")
exact(["F-0100"], "final_candidates.E-0420.py", "E-0420", "script before the topic rerun")
add("F-0043", ["--file", "data/clef-tune/nvfp4-run2.log"], "surviving receipt of the cited run; NOT the E-0237 bytes (nvfp4.json run-2 per-question answers lost)", "pinned version lost")
for i, p, extra in [("D-0018", "newsreader/bitmob/scorecard.py", ""), ("T-0025", "newsreader/bitmob/suite.py", ""), ("T-0025", "newsreader/bitmob/ensemble_suite.py", ""),
                    ("T-0025", "data/scorecard/models_r2.json", ""), ("F-0088", "newsreader/bitmob/kaggle_score.py", "; speed and weight-class numbers not re-checked")]:
    add(i, ["--file", p], "LATER version than pinned (pinned bytes lost); claim re-read in HYG audit" + extra, "pinned version lost")
add("D-0035", ["--text", "HYG 2026-12-05: 0.8295 reproduces; TP-3 12->8 not reproduced from surviving script"], "integration-2026-12-05/evidence-hygiene.md", "part of the claim cannot be reproduced", ["--contradicts"])
for i in ["D-0015", "T-0013", "T-0030", "F-0001"]:
    add(i, ["--text", "pinned version not recoverable (HYG 2026-12-05)"], "marks the old pin as unverifiable; not evidence that the claim is false; item stays unproven", "pinned version not recoverable", ["--contradicts"])
OUT.write_text("# PIN: recovered evidence attached (2026-12-05, [S2])\n\nAdd-only. Nothing proved, unproved or edited. F-0016 sentence correction was already done (outcome R-0245). Copies in `data/ledger-pins/` (git-ignored, hold article text: never commit). "
    "Rebuild and sha check: `scripts/pin_rebuild.py` (27 of 27 old evidence rows matched). The old rows still show CHANGED in `ledger check`.\n\n| Item | New evidence | File | sha256 (12) | Reason |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print(len(rows), "rows")
