"""Q29 (T249, T256 ship half): clean-environment run against the evaluation harness is identical.
usage: q29_clean_env.py   (read only; runs no install, starts nothing)
Harness = kit/student/ship_check.py (needs a model dir, fixture.jsonl, expected.jsonl; writes ship_log.json).
PASS LINE (fixed before the first run): PASS only if a ship_log.json exists with identical=true and its package_sha256 matches the
current kit/student files; identical=false = FAIL; no such log = UNMEASURED, listing what is missing."""
import sys, os, json, hashlib
KP = "/workspace/knowledge_pipeline"; ST = KP + "/kit/student"
def main():
    found = {"ship_log.json": [], "fixture.jsonl": [], "expected.jsonl": []}; shipdirs = []
    for root in (KP, "/workspace/data"):
        for base, dirs, files in os.walk(root):
            dirs[:] = [x for x in dirs if x not in ("node_modules", ".venv", ".git", "__pycache__")]
            for f in files:
                if f in found: found[f].append(os.path.join(base, f))
            if os.path.basename(base) == "ship": shipdirs.append(base)
    stale = 0
    for p in found["ship_log.json"]:
        log = json.load(open(p)); sha = log.get("package_sha256") or {}
        cur = sha and all(hashlib.sha256(open(os.path.join(ST, f), "rb").read()).hexdigest().startswith(h) for f, h in sha.items())
        if not cur: stale += 1; continue
        v = "PASS" if log.get("identical") is True else "FAIL"; print("Q29 %s (log %s identical=%s)" % (v, p, log.get("identical"))); return 0 if v == "PASS" else 1
    print("harness_present=%s ship_logs=%d stale_or_unmatched=%d fixtures=%d expected_files=%d ship_dirs=%d" % (os.path.exists(ST + "/ship_check.py"), len(found["ship_log.json"]), stale, len(found["fixture.jsonl"]), len(found["expected.jsonl"]), len(shipdirs)))
    print("missing to measure:\n - a released ship dir (model dir) to pass as --model-dir\n - a licence-clear fixture.jsonl and expected.jsonl written in the harness env (ship_check.py --write-expected)\n - a ship_check.py run in a fresh venv (pip install of pinned requirements, needs network)")
    print("install steps a clean clone lacks (ledger L4187, not re-run here):\n - `npm install` in knowledge_pipeline/.ledger before `node cp.mjs verify` (node_modules is git-ignored)\n - untracked data and models behind hard-coded /workspace paths: models/embed-zs, data/anchors, data/newsreader, data/hf, data/ccnews, data/ontology_src, data/step1, data/diag, data/clef-labels, models/gemma4-26b-nvfp4, data/geo, models/liquid-pkgs\n - no README step lists either")
    print("Q29 UNMEASURED (n_in=0: no ship log)"); return 2
if __name__ == "__main__": sys.exit(main())
