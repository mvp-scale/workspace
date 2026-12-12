"""T294 pair features on ECB+ TRAIN ONLY (574 docs). The test split is never scored or used here.
Header reuse: executes lines 1-92 of simulation/check-developments-ecb.py UNCHANGED (as T290 did), asserting line 93 starts "R = {".
Replicates the internals of developments_v0._group (lines 105-123) with sparse matrices so the components can be kept apart; verify_against_sim_matrix() proves the blended rule similarity equals the original.
Per document pair (i,j) inside one window of n docs (window = the docs whose idf and hub filter are computed together):
  cos_title   cosine of tf-idf headline vectors (hub tokens > 40% of docs dropped)             [headline similarity]
  cos_evt     cosine of tf-idf evidence-text vectors (all mention sentences, same filter)    [evidence similarity]
  sh_person   sum of idf of persons shared by the two docs (entities of type person:, hub-filtered, idf as in _group)
  sh_place    same for places
  n           window size
  rank_min    smaller of the two directional neighbour ranks (rank of j among i's neighbours, and i among j's) by the blended rule similarity, 1 = nearest, ties averaged
  rank_max    larger of the two
  len_min     smaller of the two evidence token counts (tokens after DV.toks)
  len_max     larger
"""
import os, sys, math, collections, numpy as np
import scipy.sparse as sp
from scipy.stats import rankdata
os.environ["CUDA_VISIBLE_DEVICES"] = ""
SIM = "/workspace/knowledge_pipeline/simulation"
src = open(SIM + "/check-developments-ecb.py").read().split("\n")
assert src[92].startswith("R = {"), "line 93 is not the test-scoring start; script changed"
G = {"__name__": "ecb_check", "__file__": SIM + "/check-developments-ecb.py"}
sys.argv = [SIM + "/check-developments-ecb.py"]
exec(compile("\n".join(src[:92]), SIM + "/check-developments-ecb.py", "exec"), G)
DV, F, sim_matrix = G["DV"], G["F"], G["sim_matrix"]
P = DV.PARAMS
FEATS = ["cos_title", "cos_evt", "sh_person", "sh_place", "n", "rank_min", "rank_max", "len_min", "len_max"]
train = [d for d in F["docs"] if d["split"] == "train"]
assert len(train) == 574 and all(d["split"] == "train" for d in train)
del F["docs"]   # nothing below can reach test docs
G["F"] = None

def _tv(sets, n):
    w2, df2 = DV.idf(sets, n); vocab = {}; r, c, v = [], [], []
    for i, T in enumerate(sets):
        for k, cnt in collections.Counter(T).items():
            if df2[k] / n <= P["hub"]:
                r.append(i); c.append(vocab.setdefault(k, len(vocab))); v.append((1 + math.log(cnt)) * w2[k])
    return sp.csr_matrix((v, (r, c)), shape=(n, max(1, len(vocab))))
def _cosm(M):
    nr = np.sqrt(np.asarray(M.multiply(M).sum(1)).ravel()); nr[nr == 0] = 1.0
    D = sp.diags(1.0 / nr) @ M; return (D @ D.T).toarray()
def _cast(ents, n, typ):
    w, df = DV.idf(ents, n); vocab = {}; r, c, v = [], [], []
    for i, S in enumerate(ents):
        for x in sorted(set(S)):
            if df[x] / n <= P["hub"] and (typ is None or x.startswith(typ)):
                r.append(i); c.append(vocab.setdefault(x, len(vocab))); v.append(w[x])
    return sp.csr_matrix((v, (r, c)), shape=(n, max(1, len(vocab))))

def window_matrices(docs, with_evidence=True):
    n = len(docs)
    title = _tv([DV.toks(d["title"]) for d in docs], n)
    ct = _cosm(title)
    if with_evidence:
        evs = [[t for s in d["sentences"] for t in DV.toks(s)] for d in docs]
        ce = _cosm(_tv(evs, n)); ents = [list(d["ents"]) for d in docs]
        W = _cast(ents, n, None); cc = _cosm(W)
        Wp, Wl = _cast(ents, n, "person:"), _cast(ents, n, "place:")
        shp = (Wp @ (Wp > 0).astype(float).T).toarray(); shl = (Wl @ (Wl > 0).astype(float).T).toarray()
        ln = np.array([len(e) for e in evs], float)
    else:
        ce = np.zeros((n, n)); cc = np.zeros((n, n)); shp = np.zeros((n, n)); shl = np.zeros((n, n)); ln = np.zeros(n)
    S = P["wt"] * (ct + ce) / 2 + P["wc"] * cc      # decay is exactly 1.0 (published "" for all docs)
    return dict(n=n, ct=ct, ce=ce, S=S, shp=shp, shl=shl, ln=ln)

def pair_rows(docs):
    """features for every pair i>j of the window `docs`; returns X (pairs, 9), y, i, j (indices into docs)"""
    m = window_matrices(docs, True); n = m["n"]
    Sd = m["S"].copy(); np.fill_diagonal(Sd, -1.0)
    rk = np.vstack([rankdata(-Sd[i], method="average") for i in range(n)]); rk = rk - 0.0   # the diagonal (-1) ranks last, so ranks of the n-1 others are unaffected
    I, J = np.tril_indices(n, -1)
    # rank of j in i's list is rk[I, J]; rank of i in j's list is rk[J, I]
    a, b = rk[I, J], rk[J, I]
    ln = m["ln"]
    X = np.column_stack([m["ct"][I, J], m["ce"][I, J], m["shp"][I, J], m["shl"][I, J], np.full(len(I), n, float), np.minimum(a, b), np.maximum(a, b), np.minimum(ln[I], ln[J]), np.maximum(ln[I], ln[J])])
    sub = np.array([d["sub"] for d in docs]); y = (sub[I] == sub[J]).astype(int)
    return X, y, I, J

def verify_against_sim_matrix():
    """the blended similarity here must equal the original sim_matrix (captured from developments_v0._group); max abs difference over two windows"""
    out = {}
    for name, docs in (("topic-1 own", [d for d in train if d["topic"] == "1"]), ("topic-3 own", [d for d in train if d["topic"] == "3"])):
        for w in (True, False):
            S0 = np.array(sim_matrix(docs, w)); m = window_matrices(docs, w); np.fill_diagonal(m["S"], 0.0)  # original S has 0 on the diagonal
            out[name + (" evidence" if w else " headline-only")] = float(np.abs(S0 - m["S"]).max())
    return out

if __name__ == "__main__":
    import time; t = time.time(); print("verify max abs diff:", verify_against_sim_matrix(), "%.1fs" % (time.time() - t))
