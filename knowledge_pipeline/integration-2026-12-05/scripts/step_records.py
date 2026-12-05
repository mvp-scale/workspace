"""STEPREC: one World Engine note per method step 5,6,8,9,10,11; closes nothing. Run once; writes step-records.md."""
import json, subprocess, pathlib, re
R = pathlib.Path("/workspace"); OUT = R / "knowledge_pipeline/integration-2026-12-05/step-records.md"
assert not OUT.exists(), "already run"
method = (R / "docs/research/2026-10-18 Fable method.md").read_text().splitlines()
row = {n: next(l for l in method if l.startswith(f"| {n} | ")) for n in (5, 6, 8, 9, 10, 11)}
ev = [json.loads(l) for l in open(R / "ledger/ledger.jsonl")]
out = {d["rid"]: d for d in ev if d.get("ev") == "outcome"}
def r(i): return f"{i} ({out[i]['result']}): {out[i]['actual']}"
steps = {
 5: ("Offline only: count-corrected (ACC) daily rates from the 7-key student through the Step 1 tolerance harness. The engine does not read corrected counts (queue S05 is gated).", [r("R-0242")], "R-0242"),
 6: ("Confident-learning flags on the saved out-of-fold student scores (hand-rolled thresholds, not cleanlab). Re-asking Clef (queue S06r) not run.", [r("R-0234"), "N-0059, N-0060 (blind check of B4, B5)"], "R-0234, N-0059, N-0060"),
 8: ("CPU key student versions: more stories, more unused labels, a context encoder.", ["F-0139 first version", "N-0061 855 more stories, 0.425 to 0.491", r("R-0243"), r("R-0244"), "N-0063, N-0064 (119 extra training stories match frozen test titles)"], "F-0139, N-0061, N-0063, N-0064, R-0243, R-0244"),
 9: ("Per-key threshold maximising TPR minus FPR against a shared threshold, same out-of-fold scores.", [r("R-0235"), "N-0059, N-0060"], "R-0235, N-0059, N-0060"),
 10: ("Learning curve of the key student at 5 nested sizes.", [r("R-0240"), "N-0062 (blind check)"], "R-0240, N-0062"),
 11: ("Dry run of the comparison protocol, potion-8M vs potion-32M, against Clef. Not run on a reference set (queue S11 is gated).", [r("R-0241")], "R-0241")}
table = []
for n, (what, ids, short) in steps.items():
    body = (f"[S2] D66/D67. Agreement with Clef, not accuracy; closes no step and proves nothing. Step 3 reference set is not met (N-0056, N-0067). Ran: {what} Results: " + " | ".join(ids) +
            f" Method row, quoted (columns # | Step | Discipline | Tool choice | Reason; the row states no pass bar of its own): {row[n]}")
    p = subprocess.run(["node", "tools/ledger.mjs", "add", "note", f"Method step {n} work: agreement with Clef only, closes nothing", "--step", str(n), "--body", body, "--ref", "S-0003"], cwd=R, capture_output=True, text=True)
    m = re.search(r"N-\d{4}", p.stdout)
    assert p.returncode == 0 and m, p.stdout + p.stderr
    table.append(f"| {n} | {m.group(0)} | {short} | none stated in the method row |")
OUT.write_text("# STEPREC: World Engine records for method steps 5, 6, 8, 9, 10, 11 (2026-12-05, [S2])\n\nAll are agreement with Clef only, not closable. No step item added, nothing proven or closed.\n\n| Method step | Note | Records cited | Method pass bar |\n|---|---|---|---|\n" + "\n".join(table) + "\n")
print(OUT.read_text())
