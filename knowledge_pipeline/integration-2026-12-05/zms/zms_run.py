"""ZMS: zero-model-server-call stream run. Card: zms/card.txt. Tools -> CPU models on disk -> router -> engine replay, one story at a time.
Reuses: I4 change-lexicon recipe (scripts/i4_tool_arm.py), BitMob engine reader classes (newsreader/bitmob/reader/engine_reader.py, imported, no server),
P0a router (projects/world-state/p0a_router_tolerance_d.py, same fit; frozen-set rows removed), engine replay (probes/world-engine/sensitivity.py, copied with timers).
Run: see zms/README.txt. NP=<n> limits stories (pilot); OUT=<dir> output dir."""
import os, sys, re, json, csv, time, socket, hashlib, pathlib, sqlite3, collections
T_PROC = time.time()
KP = pathlib.Path("/workspace/knowledge_pipeline"); WS = KP / "projects/world-state"; Z = KP / "integration-2026-12-05/zms"; B = "/workspace/data/"
OUT = pathlib.Path(os.environ.get("OUT", str(Z))); OUT.mkdir(parents=True, exist_ok=True); NP = int(os.environ.get("NP", 0))
os.environ.update(CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", WE_RULES="rules_v2", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", TOKENIZERS_PARALLELISM="false", PYTHONDONTWRITEBYTECODE="1")
sys.dont_write_bytecode = True
# ---- zero-call enforcement: every model address -> closed port; every socket connect / name lookup is counted and denied (the run is also under `unshare -n`)
CLOSED = "http://127.0.0.1:9"
for v in set(re.findall(r'_local\("([A-Z0-9_]+)"', open("/workspace/demo/backends.py").read())) | {"TYPESAFE_BASE_URL", "NEWSREADER_URL"}: os.environ[v] = CLOSED
os.environ.pop("TYPESAFE_API_KEY", None)
NET = collections.Counter(); NET_LOG = []
def audit(ev, args):
    if ev in ("socket.connect", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto", "socket.sendmsg"):
        NET[ev] += 1; NET_LOG.append((ev, repr(args[1:] if ev != "socket.getaddrinfo" else args[:2])[:120])); raise ConnectionRefusedError("ZMS: network call denied: " + ev)
    if ev in ("subprocess.Popen", "os.system"): NET[ev] += 1
sys.addaudithook(audit)
def net_calls(): return sum(v for k, v in NET.items() if k.startswith("socket."))
interfaces = [n for _, n in socket.if_nameindex()]
import numpy as np, torch
os.chdir(WS); sys.path.insert(0, str(WS)); sys.path.insert(0, "/workspace/probes/persona"); sys.path.insert(0, "/workspace/probes/world-engine")
import sensitivity as SN
C = SN.C
J = lambda f: [json.loads(l) for l in open(f) if l.strip()]
al = lambda t: re.sub(r"[\W_]+", "", (t or "").lower())
LOAD = {}; t = time.time()
def lap(name):
    global t; LOAD[name] = round(time.time() - t, 1); t = time.time(); print("load", name, LOAD[name], "s", flush=True)
# ---- input: the 750 newer stories (ids of q-s05h), publication order. Only id/title/text are given to the chain; Clef readings (P) are kept apart for the reference column.
ids = [str(i) for i in np.load(WS / "runs/pulse/q-s05h/scores.npz")["ids"]]; assert len(ids) == 750
ext = {r["id"]: r for r in J(B + "newsreader/labels/clef-q4km-ext.jsonl")}
db = sqlite3.connect(f"file:{B}newsreader/queue.sqlite?mode=ro", uri=True)
meta = {i: db.execute("select published, title, teaser from items where id=?", (i,)).fetchone() for i in ids}
assert all(meta[i] and meta[i][0] and i in ext for i in ids), "missing input"
ids = sorted(ids, key=lambda i: meta[i][0])
if NP: ids = ids[:NP]
inp = [{"id": i, "published": meta[i][0], "title": ext[i].get("title") or meta[i][1] or "", "text": ext[i].get("text") or "", "q_title": meta[i][1] or "", "teaser": meta[i][2] or ""} for i in ids]
REF = [ext[i]["P"] for i in ids]; del ext
N = len(inp); print("stories", N, inp[0]["published"], "->", inp[-1]["published"], "pid", os.getpid(), "interfaces", interfaces, flush=True)
lap("input")
# ---- engine
SN.build(); lap("engine_world_and_population")
keys = list(C.QS); assert len(keys) == 328; kix = {k: j for j, k in enumerate(keys)}
# ---- stage 1 tools (I4 recipe, unchanged)
import analyze2 as A2, facts_lib as FL, direction_v1 as DV
xw = {o["key"]: o for o in json.load(open(WS / "specs/field_crosswalk_v1.json"))["rows"]}
toolkeys = [k for k in keys if k.startswith("a|") and xw[k]["tool"] == "change-lexicon+dial-noun"]
ST = {"and", "the", "of", "in", "for", "from"}
stems = lambda s: {DV._stem(w) for w in re.findall(r"[a-z]+", s.lower()) if w not in ST}
cname = {c["condition"]: c["name"] for c in json.load(open(WS / "specs/iptc_condition_v0.json"))["rows"]}; rname = {x["id"]: x["name"] for x in csv.DictReader(open("/workspace/probes/persona/rules_v2/resources.csv"))}
names = {k: [s for s in (stems(cname.get(xw[k]["dial"], "")), stems(rname.get(xw[k]["resource_id"], ""))) if s] for k in toolkeys}
def tools(s):
    text = re.sub(r"\s+", " ", s["title"] + ". " + s["text"])[:12000]; bundles, _ = A2.build_bundles(FL.nlp(text), text, []); fired = set()
    for b in bundles:
        if not (b["asserted"] and b["direction"] in ("up", "down")): continue
        th = stems(b["thing"])
        fired |= {k for k in toolkeys if xw[k]["direction"] == b["direction"] and any(x <= th for x in names[k])}
    return fired
lap("tools_spacy_and_lexicon")
# ---- stage 2 CPU model: BitMob engine reader (D-0037), imported; no server, no systemone(), so no Clef path
sys.path.insert(0, "/workspace/newsreader/bitmob/reader")
import engine_reader as ER
assert not ER.MH, "reader config switched to multi-head; this script expects the single-head layout"
BM = ER.Reader(); lap("bitmob_reader")
def bitmob(s):
    r = BM.read_many([(s["q_title"] + ". " + s["teaser"]).strip()])[0]; cd = ER.conds(r); out = {}
    for k in keys:
        if k.startswith("a|"):
            _, d, dr, i, _w = k.split("|")
            if i != "0" or f"{d}|{dr}" not in cd: continue          # the reader's hard 0.0 zero-fill is NOT counted as an answer: left empty
        a = ER.answer_one(k, C.QS[k], r, cd)
        if a is not None: out[k] = float(a["noul"])
    return out
# ---- stage 3 router: P0a fit (v6b-student embedding, PCA 256, per-key logistic, lines at fp 0.001 / miss 0.05), rows of frozen test sets removed before the fit
from expert1_runtime import ExpertS
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold, train_test_split
frozen = J(B + "clef-labels/test_in.jsonl") + J(B + "trainset/testA.jsonl"); night = J(B + "trainset/night1.jsonl")
frozen += [night[i] for i in train_test_split(np.arange(len(night)), test_size=0.2, random_state=0)[1]]
fid = {r["id"] for r in frozen}; ft = {al(r.get("title")) for r in frozen} - {""}; del frozen, night
rows8 = []; seen = set(); isfz = []
for f in ("test", "r3", "r5", "c1", "r1_local", "r1b"):
    for l in open(B + "clef-labels/" + f + ".jsonl"):
        try: r = json.loads(l)
        except Exception: continue
        if "P" in r and len(r["P"]) == 328 and r["id"] not in seen:
            seen.add(r["id"]); rows8.append(r); isfz.append(f == "test" or r["id"] in fid or al(r.get("title")) in ft - {""})
X8 = np.load(WS / "runs/pulse/t209/t209_embeddings.npy"); assert len(X8) == len(rows8)
use_row = ~np.array(isfz); X8 = X8[use_row]; rows8 = [r for r, u in zip(rows8, use_row) if u]
assert not ({r["id"] for r in rows8} & set(ids)), "router training overlaps the scored stories"
rkeys = list(rows8[0]["P"]); assert set(rkeys) == set(keys)
Pm = np.array([[r["P"][k] for k in keys] for r in rows8], dtype=np.float32); Y = (Pm >= 0.5).astype(int); grp = np.array([r["id"] for r in rows8])
ex = ExpertS("runs/expert1/expert1_v6b_student.pkl"); lap("router_student_and_training_rows")
mu = X8.mean(0); pca = PCA(256, random_state=0).fit(X8 - mu); Z8 = pca.transform(X8 - mu).astype(np.float32); sd = Z8.std(0) + 1e-6; Z8 /= sd
use = [j for j in range(328) if keys[j].startswith("a|") and 10 <= Y[:, j].sum() < len(Y)]
def fitline(s, yy, fp, fn):
    neg = np.sort(s[yy == 0])[::-1]; hi = neg[int(np.floor(fp * len(neg)))]; pos = np.sort(s[yy == 1]); lo = pos[int(np.floor(fn * len(pos)))]; return lo, hi
medpos = np.array([float(np.median(Pm[Y[:, j] == 1, j])) if Y[:, j].sum() else 0.9 for j in range(328)])
from joblib import Parallel, delayed
def fit(j):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        y = Y[:, j]; oof = np.zeros(len(y))
        for a, b in GroupKFold(5).split(Z8, y, grp): oof[b] = LogisticRegression(C=0.3, max_iter=300).fit(Z8[a], y[a]).predict_proba(Z8[b])[:, 1]
        m = LogisticRegression(C=0.3, max_iter=300).fit(Z8, y)
        return m.coef_[0], float(m.intercept_[0]), fitline(oof, y, 0.001, 0.05)
fits = Parallel(n_jobs=8, prefer="threads")(delayed(fit)(j) for j in use)
W = np.stack([f[0] for f in fits]); b0 = np.array([f[1] for f in fits]); lo = np.array([f[2][0] for f in fits]); hi = np.array([f[2][1] for f in fits])
lap("router_fit_%d_heads_on_%d_rows" % (len(use), len(rows8)))
def router(s):
    v = ex.student((s["q_title"] + ". " + s["teaser"]).strip()).astype(np.float32)
    z = (pca.transform((v - mu)[None]) / sd)[0]; p = 1 / (1 + np.exp(-(W @ z.astype(np.float32) + b0)))
    return {keys[j]: (float(medpos[j]) if p[n] > hi[n] else 0.0) for n, j in enumerate(use) if p[n] > hi[n] or p[n] < lo[n]}
SRC_TOOL = "tool:change-lexicon+dial-noun (analyze2.build_bundles, spaCy en_core_web_sm)"
SRC_BM = {"a": "model:BitMob conditions (e5-base run4 + e5-small/tf-idf)", "g": "model:BitMob type (e5-base run4)", "s": "model:BitMob heads (e5-base run8)",
          "x|recent": "model:BitMob heads (e5-base run8)", "x|us_focus": "model:BitMob country (e5-base run8 + e5-small/tf-idf)", "x|foreign_focus": "model:BitMob country (e5-base run8 + e5-small/tf-idf)"}
bmsrc = lambda k: SRC_BM.get(k) or SRC_BM[k[0]]
SRC_RT = {True: "router:pca256-logreg on v6b-student, yes", False: "router:pca256-logreg on v6b-student, no"}
def read_story(s, tm):
    a = time.perf_counter(); f = tools(s); b = time.perf_counter(); m = bitmob(s); c = time.perf_counter(); r = router(s); d = time.perf_counter()
    P, src = {}, {}
    for k in keys:
        if k in f: P[k], src[k] = float(medpos[kix[k]]), SRC_TOOL
        elif k in m: P[k], src[k] = m[k], bmsrc(k)
        elif k in r: P[k], src[k] = r[k], SRC_RT[r[k] > 0]
    tm.update(tools=b - a, bitmob=c - b, router=d - c); return P, src, f, m, r
def to_engine(P):
    """empty key = contributes nothing (counts as 0 in the presence mean and in the type weight)"""
    F = {k: P.get(k, 0.0) for k in keys}; w, _, _ = C.type_weight(F["g|happened"], F["g|announced"], F["g|opinion"], F["g|forecast"]); return (SN.readings_of(SN.presence(F)), w)
import copy
def new_world():
    w = copy.deepcopy(SN.G["w0"]); w.rng = np.random.default_rng(0); w.noise = False; return w
def tick(w, i, rs, wt_):          # one iteration of sensitivity.replay
    t0 = w.tick
    for d, dirn, s in rs: w.add(t0, "WORLD:world", d, (0.10 if dirn == "up" else -0.10) * s * wt_ * SN.FEED_SCALE, f"s{i}")
    w.add(t0, "WORLD:world", "news_overload", 0.01, f"s{i}"); w.step()
    for n in w.delta: np.clip(w.delta[n], -SN.FEED_CAP, SN.FEED_CAP, out=w.delta[n])
    w.log = []
# ---- warm up (counted as load), then pin the whole process to one core, one thread everywhere
dummy = {"title": "Flood hits town", "text": "Water prices rose 5% after the flood hit the town on Monday, officials said.", "q_title": "Flood hits town", "teaser": "Water prices rose 5% after the flood."}
P, *_ = read_story(dummy, {}); w = new_world(); tick(w, 0, *to_engine(P)); SN.outputs(w.totals()); lap("warm_up")
CORE = int(os.environ.get("CORE", sorted(os.sched_getaffinity(0))[-1]))
from threadpoolctl import threadpool_limits, threadpool_info
limiter = threadpool_limits(1); torch.set_num_threads(1)
tids = os.listdir("/proc/self/task")
for tid in tids:
    try: os.sched_setaffinity(int(tid), {CORE})
    except OSError: pass
P, *_ = read_story(dummy, {}); lap("pin_one_core_and_second_warm_up")
load_total = round(time.time() - T_PROC, 1); net_load = net_calls()
# ---- the stream
world = new_world(); recs = []; V = []; times = collections.defaultdict(list); errors = []
bysrc = {k: collections.Counter() for k in keys}; arms = collections.defaultdict(list)
T_STREAM = time.time()
for i, s in enumerate(inp):
    tm = {}; a = time.perf_counter()
    try:
        P, src, f, m, r = read_story(s, tm); b = time.perf_counter(); rs = to_engine(P); tick(world, i, *rs); c = time.perf_counter(); out = SN.outputs(world.totals()); d = time.perf_counter()
    except Exception as e:
        errors.append({"id": s["id"], "error": f"{type(e).__name__}: {e}"}); continue
    tm.update(merge_and_engine_tick=c - b, engine_outputs=d - c, total=d - a)
    for k, v in tm.items(): times[k].append(v)
    V.append(rs); assert set(src) == set(P)
    for k in keys: bysrc[k][src.get(k, "empty")] += 1
    recs.append({"id": s["id"], "published": s["published"], "seconds": {k: round(v, 4) for k, v in tm.items()}, "type_weight": rs[1], "readings": rs[0], "answered": {k: [round(P[k], 4), src[k]] for k in P}})
    # descriptive arms, built from the same per-story reads (not timed)
    arms["tools_only"].append(to_engine({k: float(medpos[kix[k]]) for k in f}))
    arms["bitmob_only"].append(to_engine(m))
    arms["tools_then_router_no_bitmob"].append(to_engine({**r, **{k: float(medpos[kix[k]]) for k in f}}))
    mw = dict(P)          # empty wording takes the other wording's answer
    for k in keys:
        if k.startswith("a|") and k not in mw:
            o = k[:-1] + ("1" if k[-1] == "0" else "0")
            if o in P: mw[k] = P[o]
    arms["chain_empty_wording_ignored"].append(to_engine(mw))
    if i % 50 == 0: print("story", i, round(tm["total"], 3), "s  elapsed", round(time.time() - T_STREAM), flush=True)
stream_s = round(time.time() - T_STREAM, 1); affinity = sorted(os.sched_getaffinity(0)); pools = [{"lib": p.get("internal_api"), "threads": p.get("num_threads")} for p in threadpool_info()]
net_stream = net_calls() - net_load
# ---- engine replay of the whole stream and the reference column
for tid in os.listdir("/proc/self/task"):
    try: os.sched_setaffinity(int(tid), set(range(os.cpu_count())))
    except OSError: pass
streamed = SN.outputs(world.totals()); replayed = SN.replay(V); copy_diff = float(np.abs(streamed - replayed).max())
def story_ref(P):
    rd = C.read(P); w_, _, _ = C.type_weight(rd["gate"]["happened"], rd["gate"]["announced"], rd["gate"]["opinion"], P["g|forecast"]); return (SN.readings_of(SN.presence(P)), w_)
clean = SN.replay([story_ref(P) for P in REF[:N]])
q = np.load(B + "step1/self3.npz"); told = np.maximum(np.median(np.stack([np.abs(q[f"w{i}"] - q[f"w{j}"]) for i, j in ((0, 1), (0, 2), (1, 2))]), axis=0), np.load(B + "step1/noise.npz")["band"])
def score(o):
    x = np.abs(o - clean) / told; return {"outputs_inside_d": int((x <= 1).sum()), "of": int(x.size), "share_inside_d": round(float((x <= 1).mean()), 4), "median_ratio": round(float(np.median(x)), 4), "max_ratio": round(float(x.max()), 3)}
ref = {"chain": score(replayed), "descriptive": {k: score(SN.replay(v)) for k, v in arms.items()}, "descriptive_no_stories_content": score(SN.replay([([], v[1]) for v in V])),
       "note": "agreement with Clef readings of the same stories, not accuracy; tolerance (d) was derived on the 880 Step 1 stories and is borrowed; empty keys count as 0"}
# ---- tables
q_ = lambda v: {"p50": round(float(np.percentile(v, 50)), 4), "p95": round(float(np.percentile(v, 95)), 4), "max": round(float(np.max(v)), 4), "mean": round(float(np.mean(v)), 4)}
timing = {k: q_(v) for k, v in times.items()}
ans_per = [len(r["answered"]) for r in recs]; any_src = sum(1 for k in keys if sum(v for s, v in bysrc[k].items() if s != "empty"))
tot = collections.Counter()
for k in keys: tot.update(bysrc[k])
cols = sorted(set(tot) - {"empty"}) + ["empty"]
with open(OUT / "per_key_source.csv", "w", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["key", "crosswalk_tool", "stories", "answered_stories"] + cols)
    for k in keys: wr.writerow([k, xw[k]["tool"], len(recs), len(recs) - bysrc[k]["empty"]] + [bysrc[k][c] for c in cols])
with open(OUT / "per_story.jsonl", "w") as fh:
    for r in recs: fh.write(json.dumps(r) + "\n")
unsourced = sum(1 for r in recs for v in r["answered"].values() if not v[1])
p95 = timing["total"]["p95"]
card = {"every_selected_story_read": {"pass": len(recs) == N and not errors, "read": len(recs), "selected": N, "errors": errors[:10]},
        "zero_model_server_or_hosted_calls": {"pass": net_calls() == 0, "socket_calls_attempted": net_calls(), "during_load": net_load, "during_stream": net_stream, "network_interfaces_visible": interfaces, "events": dict(NET), "log": NET_LOG[:10], "bitmob_systemone_or_clef_path_used": False},
        "p95_seconds_per_story_le_1.5": {"pass": p95 <= 1.5, "p95": p95, "p50": timing["total"]["p50"], "core": CORE, "affinity_during_stream": affinity},
        "every_answered_key_records_source": {"pass": unsourced == 0, "answered_cells": sum(ans_per), "without_source": unsourced},
        "kill": {"p95_above_4.2": p95 > 4.2, "chain_needs_model_server": False}}
res = {"what": "ZMS zero-model-call stream run; card.txt; closes no step", "pass": bool(N == 750 and all(v["pass"] for k, v in card.items() if k != "kill") and not (card["kill"]["p95_above_4.2"])),
       "pilot": bool(NP), "input": {"set": "750 ext stories (ids of q-s05h), publication order", "n": N, "first": inp[0]["published"], "last": inp[-1]["published"]},
       "card": card, "card_sha256": hashlib.sha256((Z / "card.txt").read_bytes()).hexdigest(), "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
       "load_seconds": {"total": load_total, "parts": LOAD, "note": "router heads are refit from stored labels at load (no saved router file on disk), 8 threads; stream is one core"},
       "timing_seconds_per_story": timing, "stream_seconds": stream_s, "thread_pools_during_stream": pools,
       "router": {"training_rows": len(rows8), "rows_removed_as_frozen": int((~use_row).sum()), "heads": len(use)},
       "keys": {"questions": 328, "with_any_source_over_the_stream": any_src, "answered_per_story": {"p50": float(np.median(ans_per)), "mean": round(float(np.mean(ans_per)), 2), "min": min(ans_per), "max": max(ans_per)},
                "cells_by_source": dict(tot), "tool_keys_with_recipe": len(toolkeys), "tool_keys_that_fired": sum(1 for k in keys if bysrc[k][SRC_TOOL])},
       "text_seen": {"tools": "title + article text, first 12000 characters", "bitmob": "queue.sqlite title + teaser (96 word pieces)", "router": "queue.sqlite title + teaser (v6b-student)"},
       "not_run": {"validator tool (crosswalk, 10 keys)": "no firing rule recorded", "date-arith x|recent": "recipe named, no threshold recorded; key answered by the BitMob heads model", "story-type-map g keys": "needs a head; the 4 g keys are answered by the BitMob type head",
                   "place-linker": "its field (country) is not one of the 328 questions and the replay enters at WORLD:world", "t105 dial heads": "no saved model on disk (cross-validation results only)", "attributes 1+": "the BitMob reader has no per-attribute answer; its hard 0.0 is left empty"},
       "engine_copy_check_max_abs_diff": copy_diff, "reference": ref, "total_seconds": round(time.time() - T_PROC)}
json.dump(res, open(OUT / "result.json", "w"), indent=1)
print(json.dumps({k: res[k] for k in ("pass", "card", "load_seconds", "timing_seconds_per_story", "keys", "router", "reference", "engine_copy_check_max_abs_diff", "total_seconds", "thread_pools_during_stream")}, indent=1))
