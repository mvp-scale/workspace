#!/usr/bin/env python3
"""C2B pass line (L3378). Replays a COPY of the research ledger with the draft released as v2.0 in a scratch folder; never writes .ledger.
   python3 check_draft.py <empty scratch folder>"""
import pathlib, re, shutil, subprocess, sys
import yaml

H = pathlib.Path(__file__).resolve().parent; KP = H.parents[1]; L = KP / ".ledger"; C = H / "draft" / "contract"
S = pathlib.Path(sys.argv[1]).resolve(); P = S / "project"
assert not P.exists() and L not in P.parents, "give an empty scratch folder"
P.mkdir(parents=True)
for f in ["cp.mjs", "engine.mjs", "package.json", "ledger.jsonl"]:
    if (L / f).exists(): shutil.copy(L / f, P / f)
for d in L.iterdir():
    if d.is_dir() and d.name == "node_modules": (P / d.name).symlink_to(d)
if not (P / "node_modules").exists():
    up = next((p / "node_modules" for p in L.parents if (p / "node_modules").exists()), None)
    if up: (P / "node_modules").symlink_to(up)
shutil.copytree(L / "contract" / "v1.0", P / "contract" / "v1.0"); shutil.copytree(C, P / "contract" / "v2.0")
bad = []
def run(*a):
    r = subprocess.run(["node", "cp.mjs", *a], cwd=P, capture_output=True, text=True, timeout=300)
    print("$ cp.mjs", " ".join(a), "-> rc", r.returncode, "|", (r.stdout + r.stderr).strip()[:600])
    if r.returncode or "refused" in r.stdout: bad.append("cp.mjs " + a[0])
    return r.stdout
run("release", "v2.0", "--by", "draft-check-copy-only"); run("verify"); run("check")
if "v2.0" not in run("versions"): bad.append("v2.0 not listed")

def ids(d):
    j = yaml.safe_load((d / "journey.yaml").read_text())
    return {s["id"] for s in j["stages"]} | {x["id"] for x in j["domains"]} | {c for x in j["domains"] for c in x["capabilities"]}, j
old, _ = ids(L / "contract" / "v1.0"); new, j = ids(C)
print("v1.0 ids", len(old), "present", len(old & new)); old - new and bad.append("missing old ids")
RUN = ["read", "understand", "extract", "connect", "knowledge", "world-state", "decision"]
for s in RUN:
    caps = [c for x in j["domains"] if x["stage"] == s for c in x["capabilities"]]
    ok = any(g.get("acceptance") for c in caps for g in yaml.safe_load((C / "capabilities" / (c + ".yaml")).read_text())["goals"])
    if not ok: bad.append("stage %s has no goal with acceptance" % s)
print("run-time stages checked", len(RUN))
tool = yaml.safe_load((C / "toolchain.yaml").read_text())["rows"]
n = sum(r["from"].startswith("playbook.md") for r in tool); print("playbook rows in toolchain", n, "of 163")
if n != 163: bad.append("toolchain playbook rows %d" % n)
hits = []
for f in [C / "journey.yaml", C / "quality.yaml", C / "north-star.yaml", *sorted((C / "capabilities").glob("*.yaml"))]:
    hits += ["%s:%d" % (f.name, i) for i, l in enumerate(f.read_text().splitlines(), 1) if re.search(r"clef|world engine|\b328\b|tolerance", l, re.I)]
print("old-frame word hits", len(hits), hits[:10]); hits and bad.append("old-frame words")
print("PASS" if not bad else "FAIL: " + "; ".join(bad)); sys.exit(1 if bad else 0)
