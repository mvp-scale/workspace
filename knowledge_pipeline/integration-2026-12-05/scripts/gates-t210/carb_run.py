#!/usr/bin/env python3
"""T210 line 2: CaRB relation F1 of the pipeline's claims v1 extractor (claims-v1.py, en_core_web_lg, NER off; recorded 0.563 at L2863).
Scorer: the in-house CaRB-style token-overlap scorer. carb_score.py runs at import and writes a file, so it cannot be imported;
this script uses the identical pr() / sent_stats() / prf() from claims-round.py (its docstring: 'identical to carb_score.py').
Official CaRB matcher is not on disk. Reads /workspace/data/anchors/carb/<split>.tsv only; writes nothing. Prints counts and F1 only.
  CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python carb_run.py [--limit N] [--split test|dev] [--extractor v1|base]"""
import sys, os, time, argparse, importlib.util, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--split", default="test"); ap.add_argument("--extractor", default="v1", choices=["v1", "base"])
a = ap.parse_args()
W = "/workspace/knowledge_pipeline/projects/world-state"
sp = importlib.util.spec_from_file_location("claims_round", W + "/claims-round.py"); CR = importlib.util.module_from_spec(sp); sys.argv = [sys.argv[0]]; sp.loader.exec_module(CR)
if a.extractor == "v1":
    s2 = importlib.util.spec_from_file_location("claims_v1", W + "/claims-v1.py"); V1 = importlib.util.module_from_spec(s2); s2.loader.exec_module(V1)
    nlp = CR.lg(); fn = lambda s: [CR.conv(x["s"], x["p"], x["o"]) for x in V1.extract(s, nlp)]
else:
    fn = CR.ex_base
gold = CR.load_gold(a.split); sents = list(gold)
if a.limit: sents = sents[:a.limit]
st = []; t0 = time.perf_counter()
for s in sents: st.append(CR.sent_stats(fn(s), gold[s]))
dt = time.perf_counter() - t0; r = CR.prf(st)
print("extractor %s split %s sentences %d gold_triples %d predicted %d" % (a.extractor, a.split, len(sents), r["gold"], r["predicted"]))
print("precision %.3f recall %.3f F1 %.3f partial_share %.3f" % (r["precision"], r["recall"], r["f1"], r["partial_share"]))
print("seconds %.1f (%.1f ms per sentence)" % (dt, dt * 1000 / max(len(sents), 1)))
