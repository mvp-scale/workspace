"""T275 SEAL-A run. DO NOT RUN until the main session creates SEAL-A-RUN-AUTHORISED. One run only: writes seal-a-SPENT.
Run: cd /workspace && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t275-run/run_seal_a.py
Cut-off comes from dev-choice.json (written by dev_step.py); prints ids/counts/rates only."""
import os, sys, json, hashlib, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
D = "/workspace/data/probe-runs-v2/t274-freeze/"; IDS = D + "seal-a.ids"; AUTH = D + "SEAL-A-RUN-AUTHORISED"; SPENT = D + "seal-a-SPENT"
SHA = "677b68470d2f5cca7fe81d036e6bfa2c2e6defce56a22deb2f183e93d23b2bee"
if os.path.exists(SPENT): sys.exit("REFUSED: seal-a-SPENT exists; SEAL-A was already scored once.")
if not os.path.exists(AUTH): sys.exit("REFUSED: " + AUTH + " does not exist.")
if hashlib.sha256(open(IDS, "rb").read()).hexdigest() != SHA: sys.exit("REFUSED: seal-a.ids sha256 differs from the frozen value.")
ch = json.load(open(HERE + "/dev-choice.json")); cut = int(ch["chosen_cut"])
open(SPENT, "w").write(json.dumps(dict(spent_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), cut=cut, status="started")) + "\n")   # spend first: a crash must not allow a retune-and-rerun
import t275_common as C, numpy as np
ids, rows = C.load_rows(IDS); assert len(ids) == len(set(ids)) == 1257
d = C.read(rows); assert d["model_sha16"] == ch["model_sha16"] and d["cal_sha16"] == ch["cal_sha16"]
N, A, sh, rt = C.curve_point(d, cut); n = len(ids); rng = np.random.default_rng(20261212); B = rng.multinomial(n, np.ones(n) / n, size=1000).astype(float)
bs = np.array([C.curve_point(d, cut, w)[2:] for w in B]); pc = lambda v: [round(float(np.percentile(v, 2.5)), 4), round(float(np.percentile(v, 97.5)), 4)]
hi = d["name"] == C.HI; base = C.two_guess_baseline(d)
res = dict(slice="SEAL-A", n=n, cut=cut, scored_non_HI=int(N), answered_n=int(A), answered_share=round(float(sh), 4), share_ci=pc(bs[:, 0]), right_on_answered=round(float(rt), 4), right_ci=pc(bs[:, 1]),
           human_interest_items=int(hi.sum()), human_interest_answered_share=round(float((d["pm"][hi] >= cut).mean()), 4) if hi.any() else None, two_guess_chance_without_HI=base,
           bar="right_on_answered >= 0.80 AND answered_share >= 0.70 (RULE.md item 3)", pass_bar=bool(rt >= 0.80 and sh >= 0.70))
json.dump(res, open(HERE + "/seal-a-result.json", "w"), indent=1); print(json.dumps(res, indent=1))
open(SPENT, "w").write(json.dumps(dict(spent_at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), cut=cut, status="done", result="seal-a-result.json")) + "\n")
