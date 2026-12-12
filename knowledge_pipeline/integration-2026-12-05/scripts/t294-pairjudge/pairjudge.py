"""T294 same-event pair judge, leave-one-topic-out on ECB+ TRAIN ONLY. The test split is never scored (features.py drops test docs right after loading the fixture).
Run: cd <this folder> && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B pairjudge.py
Registered before the run (L4366 pass line; choices fixed here before any result):
 - Model: sklearn RandomForestClassifier(n_estimators=100, max_depth=8, min_samples_leaf=20, class_weight="balanced_subsample", random_state=294, n_jobs=-1). class_weight balances the 3,314 positive vs 161,137 negative shared-window pairs by per-tree bootstrap class frequency.
 - Training pool per fold: (a) pairs of the shared 574-doc window whose two docs are both outside the held-out topic (n=574 features), (b) the own-window pairs of every non-held-out topic (n=14..39). One model per fold serves both designs; window size n is a feature.
 - Cut-off (probability threshold of average-link merge, = distance cut 1-p): chosen on the TRAINING topics only by inner grouped 4-fold (topics of the 24 split by index mod 4): out-of-fold probabilities, cluster each training topic's docs with its design's features (own window: own-window pairs; shared: pairs from the 574 window), pick p from PGRID maximising pooled micro pairwise F1, ties to the higher p (fewer merges). Separate p per design.
 - Grouping: developments_v0._agglo (the same average-link routine T290 used) on S = probability, merge while average >= p.
 - Scoring: same as T290: pairs inside the held-out topic, pooled micro F1 over 25 folds.
"""
import os, sys, json, time, pickle, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import features as FT
from sklearn.ensemble import RandomForestClassifier
HERE = os.path.dirname(os.path.abspath(__file__))
DV, train = FT.DV, FT.train
PGRID = [round(0.05 * k, 2) for k in range(1, 20)]
topics = sorted({d["topic"] for d in train}, key=int)
T0 = time.time()
def log(*a): print("%6.0fs" % (time.time() - T0), *a, flush=True)

def counts(groups, docs):
    lab = {}
    for c, g in enumerate(groups):
        for i in g: lab[i] = c
    tp = fp = fn = 0
    for i in range(len(docs)):
        for j in range(i):
            p = lab[i] == lab[j]; t = docs[i]["sub"] == docs[j]["sub"]
            tp += p and t; fp += p and not t; fn += (not p) and t
    return tp, fp, fn
def f1(c):
    tp, fp, fn = c; P = tp / (tp + fp) if tp + fp else 0.0; R = tp / (tp + fn) if tp + fn else 0.0
    return 2 * P * R / (P + R) if P + R else 0.0

# ---------- features
log("verify blended similarity vs original sim_matrix:", FT.verify_against_sim_matrix())
idx_of = {d["id"]: k for k, d in enumerate(train)}; tp_of = np.array([d["topic"] for d in train])
Xs, ys, Is, Js = FT.pair_rows(train)                 # shared 574 window
S0 = np.array(FT.sim_matrix(train, True)); m = FT.window_matrices(train, True); np.fill_diagonal(m["S"], 0.0)
log("shared window blended similarity max abs diff vs original sim_matrix: %.2e" % np.abs(S0 - m["S"]).max())
log("shared pairs", len(ys), "positives", int(ys.sum()))
assert len(ys) == 164451 and ys.sum() == 3314
Tis, Tjs = tp_of[Is], tp_of[Js]
own = {}
for t in topics:
    gi = [k for k, d in enumerate(train) if d["topic"] == t]; docs = [train[k] for k in gi]
    X, y, I, J = FT.pair_rows(docs); own[t] = dict(gi=np.array(gi), docs=docs, X=X, y=y, I=I, J=J)
log("own-window pair rows", sum(len(o["y"]) for o in own.values()))
# per-topic rows of the shared window (both docs in the topic), in a matrix form usable for clustering
shared_rows = {}
for t in topics:
    sel = np.where((Tis == t) & (Tjs == t))[0]; gi = own[t]["gi"]; pos = {g: k for k, g in enumerate(gi)}
    shared_rows[t] = dict(sel=sel, I=np.array([pos[g] for g in Is[sel]]), J=np.array([pos[g] for g in Js[sel]]))
    assert len(sel) == len(gi) * (len(gi) - 1) // 2

def pool(excluded):
    """training rows whose two docs are both outside the `excluded` topics"""
    ex = set(excluded); keep = np.array([(a not in ex) and (b not in ex) for a, b in zip(Tis, Tjs)])
    Xl, yl = [Xs[keep]], [ys[keep]]
    for t in topics:
        if t not in ex: Xl.append(own[t]["X"]); yl.append(own[t]["y"])
    return np.vstack(Xl), np.concatenate(yl)
def fit(excluded):
    X, y = pool(excluded)
    return RandomForestClassifier(n_estimators=100, max_depth=8, min_samples_leaf=20, class_weight="balanced_subsample", random_state=294, n_jobs=-1).fit(X, y)

def topic_probs(model, t, design):
    """probability matrix over the docs of topic t for one design"""
    docs = own[t]["docs"]; n = len(docs); Pm = np.zeros((n, n))
    if design == "own": X, I, J = own[t]["X"], own[t]["I"], own[t]["J"]
    else: sel = shared_rows[t]["sel"]; X, I, J = Xs[sel], shared_rows[t]["I"], shared_rows[t]["J"]
    p = model.predict_proba(X)[:, 1]; Pm[I, J] = p; Pm[J, I] = p
    return Pm
def group(Pm, p): return DV._agglo(len(Pm), Pm.tolist(), p)

def choose_cut(train_topics, outer_excl):
    """inner grouped 4-fold over train_topics (index mod 4); one set of inner models serves both designs; returns {design: (best p, sweep)} maximising pooled micro F1 over the training topics' out-of-fold probabilities"""
    oof = {"own": {}, "shared": {}}
    for g in range(4):
        hold = [t for k, t in enumerate(train_topics) if k % 4 == g]
        mdl = fit(list(outer_excl) + hold)
        for t in hold:
            for design in oof: oof[design][t] = topic_probs(mdl, t, design)
    out = {}
    for design in oof:
        res = {}
        for p in PGRID:
            c = [0, 0, 0]
            for t in train_topics:
                cc = counts(group(oof[design][t], p), own[t]["docs"]); c = [x + y for x, y in zip(c, cc)]
            res[p] = f1(c)
        out[design] = (max(PGRID, key=lambda p: (round(res[p], 12), p)), res)
    return out

rows = {"own": [], "shared": []}; imps = []; fit_s = []
for k, t in enumerate(topics):
    rest = [x for x in topics if x != t]; t1 = time.time()
    mdl = fit([t]); fit_s.append(time.time() - t1); imps.append(mdl.feature_importances_)
    cuts = choose_cut(rest, [t])
    for design in ("own", "shared"):
        p, sweep = cuts[design]
        Pm = topic_probs(mdl, t, design); g = group(Pm, p); c = counts(g, own[t]["docs"])
        # also at fixed p for the record: best possible p on the held-out topic is NOT used for scoring
        rows[design].append(dict(topic=t, docs=len(own[t]["docs"]), true_groups=len({d["sub"] for d in own[t]["docs"]}), p_cut=p, groups=len(g), tp=c[0], fp=c[1], fn=c[2], f1=round(f1(c), 4)))
    log("fold", k + 1, "topic", t, "own p %.2f F1 %.3f | shared p %.2f F1 %.3f" % (rows["own"][-1]["p_cut"], rows["own"][-1]["f1"], rows["shared"][-1]["p_cut"], rows["shared"][-1]["f1"]))

summ = {}
for d in ("own", "shared"):
    c = [sum(r[x] for r in rows[d]) for x in ("tp", "fp", "fn")]
    summ[d] = dict(pooled_f1=round(f1(c), 4), tp=c[0], fp=c[1], fn=c[2], groups_out=sum(r["groups"] for r in rows[d]), true_groups=sum(r["true_groups"] for r in rows[d]), mean_fold_f1=round(float(np.mean([r["f1"] for r in rows[d]])), 4), p_cut_counts=dict(collections.Counter(r["p_cut"] for r in rows[d])))

# ---------- final model on all 25 train topics (for size, speed and importances only; scores nothing)
final = fit([]); pickle.dump(final, open(os.path.join(HERE, "pairjudge-final.pkl"), "wb"))
t1 = time.time(); final.predict_proba(Xs[:20000]); dt = time.time() - t1
final.set_params(n_jobs=1); t1 = time.time(); final.predict_proba(Xs[:20000]); dt1 = time.time() - t1
R = dict(features=FT.FEATS, pgrid=PGRID, rows=rows, summary=summ, importances_mean_over_folds=dict(zip(FT.FEATS, np.round(np.mean(imps, 0), 4).tolist())), importances_final=dict(zip(FT.FEATS, np.round(final.feature_importances_, 4).tolist())),
         final_model_bytes=os.path.getsize(os.path.join(HERE, "pairjudge-final.pkl")), n_trees=len(final.estimators_), total_nodes=int(sum(e.tree_.node_count for e in final.estimators_)),
         infer_us_per_pair_njobs_all=round(dt / 20000 * 1e6, 2), infer_us_per_pair_1thread=round(dt1 / 20000 * 1e6, 2), fit_seconds_mean=round(float(np.mean(fit_s)), 2), seconds=round(time.time() - T0))
json.dump(R, open(os.path.join(HERE, "last-run.json"), "w"), indent=1)
log(json.dumps(R["summary"])); log("importances", R["importances_mean_over_folds"], "bytes", R["final_model_bytes"], "us/pair", R["infer_us_per_pair_njobs_all"], R["infer_us_per_pair_1thread"])
