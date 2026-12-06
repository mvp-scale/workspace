#!/usr/bin/env python3
"""F5: re-run every pipeline evaluation that has a public truth set on disk, on current code and models, and write one scoreboard.
    python3 knowledge_pipeline/integration-2026-12-05/foundation/f5/f5_run.py            (from /workspace; add --report-only to rebuild f5.md from saved outputs)
Existing scorers are reused. A scorer that writes into its old folder is copied to data/foundation/step5/scripts with only the output path (and the copy's own base folder) replaced.
Every job runs under `unshare -n` (no network), CUDA_VISIBLE_DEVICES= (CPU). No ledger write, no hosted call."""
import os, sys, json, re, time, shutil, subprocess, concurrent.futures as cf
WS_ROOT = "/workspace"; KP = WS_ROOT + "/knowledge_pipeline"; W = KP + "/projects/world-state"; SIM = KP + "/simulation"
OUT = WS_ROOT + "/data/foundation/step5"; SC = OUT + "/scripts"; F5 = KP + "/integration-2026-12-05/foundation"
PY = WS_ROOT + "/models/embed-zs/.venv/bin/python"
OLD = "/tmp/claude-0/-workspace/3ed8559b-0aa2-49c4-a429-a0452a913be2/scratchpad"   # inputs of two earlier rounds; copied into OUT on first run
T0 = time.time(); CAP_ALL = 2900; CAP_JOB = 1450

def keep(src, name):
    """copy an input that lives in an old scratch folder into OUT once; later runs use the copy"""
    d = OUT + "/inputs/" + name; os.makedirs(os.path.dirname(d), exist_ok=True)
    if not os.path.exists(d) and os.path.exists(src): shutil.copy(src, d)
    return d

def copy(src, name, subs):
    t = open(src, encoding="utf-8").read()
    for a, b in subs:
        assert a in t, "%s: text to redirect not found: %r" % (src, a); t = t.replace(a, b)
    open(SC + "/" + name, "w", encoding="utf-8").write(t); return SC + "/" + name

def prepare():
    for d in (SC, OUT + "/logs", OUT + "/tmp", OUT + "/topic", OUT + "/claims", OUT + "/direction", OUT + "/resource", OUT + "/fewnerd", OUT + "/function"): os.makedirs(d, exist_ok=True)
    J = {}
    # Few-NERD
    t = keep(OLD + "/nerd/test.spacy", "fewnerd-test.spacy"); lt = keep(OLD + "/nerd/live-texts.json", "live-texts.json")
    s = copy(W + "/runs/pulse/names_fewnerd_v2/score-and-bootstrap.py", "fewnerd_score.py", [("'" + OLD + "/nerd/live-texts.json'", repr(lt))])
    J["fewnerd"] = [[PY, s, W + "/runs/pulse/names_fewnerd_v1/model" + ("-best" if os.path.isdir(W + "/runs/pulse/names_fewnerd_v1/model-best") else ""), W + "/runs/pulse/names_fewnerd_v2/model", t, OUT + "/fewnerd/scores.json"]]
    # CaRB claims
    s = copy(W + "/claims-round.py", "claims_round.py", [('HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE / "runs" / "pulse" / "t158-claims"', 'HERE = pathlib.Path(%r); OUT = pathlib.Path(%r)' % (W, OUT + "/claims"))])
    J["claims"] = [[PY, s, "test", "base", "v1", "v0"], [PY, s, "dev", "base", "v1", "v0"]]
    # ECB+ fact join (read only)
    pq = keep(OLD + "/ecbplus/test.parquet", "ecbplus-test.parquet")
    J["join_fixture"] = [[PY, W + "/fact_join.py", "--eval", SIM + "/fixtures/knowledge/ecbplus-join.json"]]
    J["join_full"] = [[PY, W + "/fact_join.py", "--eval", pq]]
    # ECB+ developments (read only: the fixture exists)
    for n, a in (("dev_const", []), ("dev_decay", ["--rule"]), ("dev_sim", ["--rule-sim"]), ("dev_nn", ["--rule-nn"])): J[n] = [[PY, SIM + "/check-developments-ecb.py", "--json"] + a]
    # SENTiVENT direction
    shutil.copy(W + "/runs/pulse/t173-direction/t158_split.json", OUT + "/direction/t158_split.json")
    s = copy(W + "/direction_v1.py", "direction_copy.py", [("H0 = pathlib.Path(__file__).resolve().parent", "H0 = pathlib.Path(%r)" % W), ('out = H0 / "runs/pulse/t173-direction"', "out = pathlib.Path(%r)" % (OUT + "/direction"))])
    J["direction"] = [[PY, s, "select"], [PY, s, "confirm"], [PY, s, "sentivent"]]
    # CheckThat function head: the recorded scorer (cached features), and the live loader (features encoded now)
    s = copy(W + "/h1-eval-function.py", "function_eval.py", [('open("runs/pulse/function_head_v1/h1_eval.json", "w")', 'open(%r, "w")' % (OUT + "/function/h1_eval.json"))])
    J["function_cached"] = [[PY, "-I", s]]
    fresh = SC + "/function_fresh.py"
    open(fresh, "w").write('''import sys, csv, json, importlib.util, numpy as np
sys.path.insert(0, %r)
sp = importlib.util.spec_from_file_location("sh", %r); SH = importlib.util.module_from_spec(sp); sp.loader.exec_module(SH)
R = list(csv.DictReader(open("/workspace/data/anchors/checkthat_subj/test_en_labeled.tsv"), delimiter="\\t"))
H = SH.SavedHeads(function=True, factuality=False)
h = np.array(H.score([r["sentence"] for r in R])["function_p"]); g = np.array([1 if r["label"] == "SUBJ" else 0 for r in R])
P, N = h[g == 1], h[g == 0]; auc = float(sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N)))
bal = lambda t: float((np.mean(h[g == 1] >= t) + np.mean(h[g == 0] < t)) / 2)
print(json.dumps({"n": len(R), "n_subj": int(g.sum()), "auc": round(auc, 3), "bal_0_5": round(bal(0.5), 3), "bal_0_8": round(bal(0.8), 3)}))
''' % (W, W + "/saved-heads.py"))
    J["function_fresh"] = [[PY, fresh]]
    # MAVEN-FACT factuality: grouped CV, scorer takes OUT from the environment; SAVE unset so no model is written
    J["factuality"] = [[PY, "-I", W + "/t178_factuality_student.py"]]
    # MN-DS topic: cached landing features re-encoded now, the saved fit re-used (no retraining)
    for f in ("prereg.json", "primary_fit_cache.pkl"): shutil.copy(W + "/runs/pulse/topic_loop/r1/" + f, OUT + "/topic/" + f)
    s = copy(W + "/topic_loop.py", "topic_copy.py", [("HERE = pathlib.Path(__file__).resolve().parent", "HERE = pathlib.Path(%r); sys.path.insert(0, str(HERE))" % W), ('OUT = HERE / "runs/pulse/topic_loop/r1"', "OUT = pathlib.Path(%r)" % (OUT + "/topic"))])
    J["topic"] = [[PY, s, "cache"], [PY, s, "score"]]
    # GeoNames contained names (earlier round's script, prints only)
    s = keep(OLD + "/val/place_contained_test.py", "place_contained_test.py"); J["places"] = [[PY, s]]
    # Wikipedia current events + Wikidata identity
    J["resource_saved"] = [[PY, W + "/resource_truth.py", "--json", OUT + "/resource/saved.json"]]
    s = copy(W + "/weight_grid.py", "weight_grid_copy.py", [("H = os.path.dirname(os.path.abspath(__file__)); sys.path", "H = %r; sys.path" % W), ("os.makedirs(H + '/runs/pulse/weight_grid', exist_ok=True)", "os.makedirs(%r, exist_ok=True)" % (OUT + "/resource")), ("open(H + '/runs/pulse/weight_grid/weight_grid.json', 'w')", "open(%r, 'w')" % (OUT + "/resource/weight_grid.json"))])
    J["resource_grid"] = [[PY, s]]
    s = copy(W + "/resource_rule.py", "resource_rule_copy.py", [("H = os.path.dirname(os.path.abspath(__file__)); R", "H = %r; R" % W), ("'/workspace/data/anchors/truth/resource-truth-v7.json'", repr(OUT + "/resource/saved.json")), ("open(H + '/specs/resource_rule_v1.json', 'w')", "open(%r, 'w')" % (OUT + "/resource/rule.json")), ("open(H + '/specs/resource_status_v1.json', 'w')", "open(%r, 'w')" % (OUT + "/resource/status.json"))])
    J["resource_rule"] = [[PY, "-I", s]]
    return J

def run(name, cmds):
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="", WORLD_GPU="0", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="6", OPENBLAS_NUM_THREADS="6", TMPDIR=OUT + "/tmp", OUT=OUT + "/factuality")
    env.pop("SAVE", None); env.pop("TL_FAST", None); t = time.time(); log = open(OUT + "/logs/%s.log" % name, "w"); rcs = []
    for c in cmds:
        left = min(CAP_JOB - (time.time() - t), CAP_ALL - (time.time() - T0))
        if left <= 5: rcs.append("time cap"); break
        log.write("$ " + " ".join(c) + "\n"); log.flush()
        try: rcs.append(subprocess.run(["unshare", "-n"] + c, cwd=W, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=left).returncode)
        except subprocess.TimeoutExpired: rcs.append("timeout"); break
    r = {"rc": rcs, "seconds": round(time.time() - t)}; print(name, r, flush=True); return r

def last_json(name, key):
    """the last JSON value in a job log that holds `key`"""
    t = open(OUT + "/logs/%s.log" % name).read(); dec = json.JSONDecoder(); found = None; i = 0
    while True:
        m = re.compile(r"^\{", re.M).search(t, i)
        if not m: break
        try:
            o, e = dec.raw_decode(t, m.start())
            if key in o: found = o
            i = e
        except ValueError: i = m.start() + 1
    if found is None: raise ValueError("no result with %r" % key)
    return found

def jload(p):
    if os.path.getmtime(p) < STAMP: raise ValueError("stale output " + p)
    return json.load(open(p))

def report(status):
    ev = []   # (id, stage, measure, truth set, job, getter, recorded, ledger line, tolerance)
    def add(i, stage, what, truth, job, get, rec, line, tol=0.01):
        why = None; now = None; rc = status.get(job, {}).get("rc")
        try:
            if rc is None: raise ValueError("job not run")
            ok = (0, 1) if job.startswith("dev_") else (0,)   # the developments check exits 1 when its bar fails
            if any(x not in ok for x in rc): raise ValueError("job ended %s, see logs/%s.log" % (rc, job))
            now = get()
        except Exception as e: why = str(e)[:140]
        ev.append((i, stage, what, truth, now, rec, line, tol, why))
    fn = lambda lv, k: (lambda: jload(OUT + "/fewnerd/scores.json")[lv][k])
    add("E1", "Extract G2", "entity types v2, coarse F1", "Few-NERD test (37,648 sent)", "fewnerd", fn("coarse8", "v2_f1"), 0.7126, "L2883")
    add("E2", "Extract G2", "entity types v2, fine F1", "Few-NERD test", "fewnerd", fn("fine66", "v2_f1"), 0.5657, "L2883")
    add("E3", "Extract G2", "entity types v1, coarse F1", "Few-NERD test", "fewnerd", fn("coarse8", "v1_f1"), 0.6908, "L2883")
    add("E4", "Extract G2", "entity types v1, fine F1", "Few-NERD test", "fewnerd", fn("fine66", "v1_f1"), 0.5372, "L2883")
    for i, sp, n, rec in (("C1", "test", "v1", 0.563), ("C2", "test", "base", 0.402), ("C3", "test", "v0", 0.136), ("C4", "dev", "v1", 0.595), ("C5", "dev", "base", 0.424), ("C6", "dev", "v0", 0.150)):
        add(i, "Extract G2", "claims %s F1, %s" % (n, sp), "CaRB %s, in-house scorer" % sp, "claims", (lambda sp=sp, n=n: jload(OUT + "/claims/%s-%s.json" % (sp, n))["result"]["f1"]), rec, "L2863")
    def places(which):
        t = open(OUT + "/logs/places.log").read(); m = re.search(r"test names (\d+) answered \(one country\) (\d+) MISLINKS[^:]*: (\d+)", t); return int(m.group(which))
    add("P1", "Extract G1", "contained-name mislinks, count", "GeoNames admin1/city names", "places", lambda: places(3), 0, "L2852", 0)
    add("P2", "Extract G1", "names answered with one country, count", "GeoNames (125 names)", "places", lambda: places(2), 122, "L2852", 0)
    rs = lambda *k: (lambda: __import__("functools").reduce(lambda a, b: a[b], k, jload(OUT + "/resource/saved.json")))
    add("I1", "Extract L3", "identity alias conflicts / resolved pairs", "Wikidata cache (frozen plan)", "resource_saved", rs("identity", "conflict_rate"), 0.904, "L2885")
    mn = lambda o, k: (lambda: jload(OUT + "/topic/results.json")["confirm"][o][k]["option"])
    add("T1", "Understand G3a", "topic re-ranker top-1", "MN-DS confirm half (872)", "topic", mn("P1", "top1"), 0.696, "L2754")
    add("T2", "Understand G3a", "topic re-ranker macro recall", "MN-DS confirm", "topic", mn("P1", "macro_recall"), 0.714, "L2754")
    add("T3", "Understand G3a", "topic re-ranker top-2", "MN-DS confirm", "topic", mn("P1", "top2"), 0.850, "L2754")
    add("T4", "Understand G3a", "topic landing alone top-1", "MN-DS confirm", "topic", lambda: jload(OUT + "/topic/results.json")["confirm"]["landing_alone"]["top1"], 0.523, "L2754")
    fc = lambda k: (lambda: jload(OUT + "/function/h1_eval.json")["test"][k])
    add("F1", "Understand G3a", "function head AUC, cached features", "CheckThat test (300); non-commercial, proxy (L3309)", "function_cached", fc("head_auc_vs_human"), 0.791, "L2795")
    add("F2", "Understand G3a", "function head balanced acc @0.5, cached", "CheckThat test", "function_cached", fc("head_bal_0_5"), 0.704, "L2795")
    add("F3", "Understand G3a", "function head balanced acc @0.8, cached", "CheckThat test", "function_cached", fc("head_bal_0_8"), 0.722, "L2795")
    ff = lambda k: (lambda: last_json("function_fresh", "auc")[k])
    add("F4", "Understand G3a", "function head AUC, encoded now by the live loader", "CheckThat test", "function_fresh", ff("auc"), 0.791, "L2795")
    add("F5", "Understand G3a", "function head balanced acc @0.5, encoded now", "CheckThat test", "function_fresh", ff("bal_0_5"), 0.704, "L2795")
    fa = lambda k: (lambda: jload(OUT + "/factuality/t178_factuality_student.json")["variants"]["bge_small_C1.0"][k])
    add("M1", "Understand G3a", "factuality head CV AUC", "MAVEN-FACT (1,818); scoring only, proxy (L3309)", "factuality", fa("auc_vs_gold"), 0.758, "L2795")
    add("M2", "Understand G3a", "factuality head CV balanced acc @0.5", "MAVEN-FACT", "factuality", fa("bal_at_0_5"), 0.56, "L2795")
    add("M3", "Understand G3a", "factuality head CV balanced acc @train line", "MAVEN-FACT", "factuality", fa("bal_at_train_line_mean_over_folds"), 0.632, "L2795")
    def dr(f, sec, k): return lambda: jload(OUT + "/direction/" + f)["sentivent"][sec][k]
    for i, sub, k, rec in (("D1", "confirm", "accuracy_over_all_abstain_is_miss", 0.859), ("D2", "confirm", "accuracy_over_answered", 0.959), ("D3", "confirm", "coverage", 0.896), ("D4", "select", "accuracy_over_all_abstain_is_miss", 0.953), ("D5", "select", "accuracy_over_answered", 0.968), ("D6", "select", "coverage", 0.984)):
        add(i, "Understand G3a", "direction ext, %s, %s" % (sub, {"accuracy_over_all_abstain_is_miss": "all items", "accuracy_over_answered": "answered", "coverage": "coverage"}[k]), "SENTiVENT %s half; finance text, scoring only" % sub, "direction", dr("t158_direction_%s.json" % sub, "direction_v1_ext_T158", k), rec, "L2895")
    for i, k, rec in (("D7", "coverage", 0.597), ("D8", "accuracy_over_answered", 0.949), ("D9", "accuracy_over_all_abstain_is_miss", 0.567)):
        add(i, "Understand G3a", "direction v1 blind, %s" % {"coverage": "coverage", "accuracy_over_answered": "answered", "accuracy_over_all_abstain_is_miss": "all items"}[k], "SENTiVENT 263 sentences", "direction", dr("t173_direction.json", "direction_v1_blind_sentence_level", k), rec, "L2879")
    add("J1", "Connect G4", "fact join F1, fixture", "ECB+ test topics 37/43/44/45", "join_fixture", lambda: last_json("join_fixture", "f1")["f1"], 0.5133, "L2956")
    add("J2", "Connect G4", "fact join F1, full test", "ECB+ test (1,780 mentions)", "join_full", lambda: last_json("join_full", "f1")["f1"], 0.506, "L2956")
    dv = lambda j, *k: (lambda: __import__("functools").reduce(lambda a, b: a[b], k, last_json(j, "bar")))
    for i, j, label, line, d, h in (("V1", "dev_const", "constant threshold", "L3020", 0.6357, 0.7776), ("V2", "dev_decay", "decay rule", "L3039", 0.6357, 0.7404), ("V3", "dev_sim", "similarity rule", "L3041", 0.5145, 0.7776), ("V4", "dev_nn", "neighbour rule", "L3043", 0.7049, 0.7776)):
        add(i + "a", "Knowledge L5", "developments F1, " + label, "ECB+ test documents (206)", j, dv(j, "test_developments_frozen", "pooled", "f1"), d, line)
        add(i + "b", "Knowledge L5", "headline-only baseline F1, " + label, "ECB+ test documents", j, dv(j, "test_headline_frozen", "pooled", "f1"), h, line)
    add("V5", "Knowledge L5", "developments F1, train-tuned threshold", "ECB+ test documents", "dev_const", dv("dev_const", "test_developments_tuned", "pooled", "f1"), 0.8537, "L3020")
    add("W1", "World state s10", "event-peak hit rate, saved snapshot", "Wikipedia Current Events (122 units)", "resource_saved", rs("event_peak", "hit_rate"), 0.205, "L2885")
    add("W2", "World state s10", "chance rate, saved snapshot", "Wikipedia Current Events", "resource_saved", rs("event_peak", "secondary", "chance_rate"), 0.206, "L2885")
    gr = lambda f: (lambda: f(jload(OUT + "/resource/weight_grid.json")))
    add("W3", "World state s10", "hits, default weights, snapshot rebuilt now", "Wikipedia Current Events", "resource_grid", gr(lambda g: g["default"]["hits"]), 25, "L3130", 0)
    add("W4", "World state s10", "27-cell grid, fewest hits", "Wikipedia Current Events", "resource_grid", gr(lambda g: g["hits_range"][0]), 21, "L3130", 0)
    add("W5", "World state s10", "27-cell grid, most hits", "Wikipedia Current Events", "resource_grid", gr(lambda g: g["hits_range"][1]), 28, "L3130", 0)
    def met():
        s = jload(OUT + "/resource/status.json")["rows"]; return sum(x["met"] == 4 for x in s)
    add("W6", "World state s10", "resources meeting 4 of 4 conditions (of 26)", "Wikipedia Current Events", "resource_rule", met, 0, "L3153", 0)
    add("W7", "World state s10", "resources with >= 5 checkable units", "Wikipedia Current Events", "resource_rule", lambda: sum(x["meets_units"] for x in jload(OUT + "/resource/status.json")["rows"]), 12, "L3153", 0)
    L = ["# F5 scoreboard: public-truth re-scores on current code", "", "Command (from /workspace; CPU, each job under `unshare -n`):", "", "    python3 knowledge_pipeline/integration-2026-12-05/foundation/f5/f5_run.py", "",
         "Outputs and logs: /workspace/data/foundation/step5/ (git-ignored). Reproduced: |now - recorded| <= tolerance (0.01 absolute; 0 for counts).", "", "## Scores", "",
         "| Id | Stage | Measure | Truth set | Score now | Recorded | Line | Reproduced |", "|---|---|---|---|---|---|---|---|"]
    yes = no = nr = 0
    for i, stage, what, truth, now, rec, line, tol, why in ev:
        if why: v = "not re-run: " + why; s = "none"; nr += 1
        else:
            s = ("%d" % now) if isinstance(now, int) else "%.4f" % now
            if rec is None: v = "no recorded figure parsed"; nr += 1
            elif abs(now - rec) <= tol + 1e-9: v = "yes"; yes += 1
            else: v = "no"; no += 1
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (i, stage, what, truth, s, rec, line, v.replace("|", "/")))
    L += ["", "Totals: %d figures; reproduced %d, not reproduced %d, not re-run or not comparable %d." % (len(ev), yes, no, nr),
          "Reproduced means equal to the recorded figure; it is not a pass (developments V1-V4 stay below headline-only; W1 stays at chance).", "",
          "## How each was re-run", "",
          "- Topic (T1-T4): 5,855 MN-DS items and the runs-v6 articles re-encoded now; the saved 2026-11-20 fit is reused, nothing is refitted on new features.",
          "- Factuality (M1-M3): the recorded cross-validation fits its folds again in memory; no model is written. The saved head has no separate held-out set.",
          "- Function F1-F3 use the cached features of the original scorer; F4-F5 encode the 300 sentences now.",
          "- Identity (I1) scores the frozen merge list of 2026-11-21, not the current identity rules. World state W1-W2 use the saved snapshot; W3-W5 rebuild it now.",
          "- Two inputs come from earlier scratch folders, copied once to step5/inputs: the converted Few-NERD test file and the ECB+ test parquet (also the GeoNames check script and 20 timing texts).",
          "- ECB+ and SENTiVENT held-out parts are scored again with unchanged rules; nothing was tuned or selected on them.", "", "## Every row of foundation-map section 2", "", "| Stage | Item | Public truth result |", "|---|---|---|"]
    NONE = "no public truth on disk"
    ids = lambda *p: ", ".join(x[0] for x in ev if x[0].startswith(p))
    def got(*p):
        r = [x for x in ev if x[0].startswith(p)]; k = sum(1 for x in r if not x[8] and x[5] is not None and abs(x[4] - x[5]) <= x[7] + 1e-9); return "%d of %d figures reproduced" % (k, len(r))
    def pick(i):
        x = next(x for x in ev if x[0] == i); return "not re-run" if x[8] else (("%d" % x[4]) if isinstance(x[4], int) else "%.3f" % x[4])
    M = {
     "**G0**": NONE, "**Level 0**": NONE,
     "**G1**": "places: mislinks %s, answered %s (P1, P2; %s). Dates and spans: %s" % (pick("P1"), pick("P2"), got("P"), NONE),
     "**Level 1**": NONE,
     "**G2**": "entity types %s / %s (E1-E4); claims test F1 %s (C1-C6); %s. Official CaRB matcher: not on disk" % (pick("E1"), pick("E2"), pick("C1"), got("E", "C")),
     "**Level 2**": "claims test F1 %s (C1-C6, as G2). Who-did-it: %s" % (pick("C1"), NONE),
     "**Level 3**": "entity types as G2; identity conflict rate %s on the frozen merge list (I1; %s). Real-wrong-merge rate (L2900): not re-run: internal review, not public truth" % (pick("I1"), got("I")),
     "**G3a**": "topic top-1 %s (T1-T4); function AUC %s cached, %s encoded now (F1-F5); factuality CV AUC %s (M1-M3); direction confirm all items %s (D1-D9); %s. Topic forward gain (L2850): not re-run: live publisher sections, not a public set. Condition dial and pulse kinds against SENTiVENT: not re-run: no scorer or recorded score (L3309). Time, novelty, area roll-up: %s" % (pick("T1"), pick("F1"), pick("F4"), pick("M1"), pick("D1"), got("T", "F", "M", "D"), NONE),
     "**G3b**": NONE + " (decider replay is rule consistency)",
     "**00 section 13**": "heads as G3a. Forward test (L2850): not re-run: not a public truth set",
     "**G4**": "fact join F1 %s fixture, %s full test (J1, J2; %s). Contradictions: %s" % (pick("J1"), pick("J2"), got("J"), NONE),
     "**Level 4**": "fact join as G4. Independence, reinforced precision: " + NONE,
     "**G5**": NONE,
     "**00 section 8**": "fact join as G4",
     "**00 section 9**": NONE,
     "**Level 5**": "developments F1 %s constant, %s neighbour rule, headline-only %s (V1-V5; %s). Ladder, concepts: %s" % (pick("V1a"), pick("V4a"), pick("V1b"), got("V"), NONE),
     "**Level 6**": NONE, "**00 section 18**": NONE,
     "**00 section 10**": "event-peak hit rate %s against chance %s (W1-W7; %s)" % (pick("W1"), pick("W2"), got("W")),
     "**Level 9**": NONE + " (L3119 compares our own windows)",
     "**G6**": NONE, "**Level 7**": NONE, "**Level 8**": NONE, "**Level 10**": NONE, "**Level 11**": NONE,
     "**00 section 11**": NONE + " (proofs)", "**00 section 12**": NONE, "**00 section 14**": NONE, "**00 section 15**": NONE,
     "**00 section 16**": "covered by the rows above",
    }
    sec = open(F5 + "/foundation-map.md").read().split("## 2. The map")[1].split("\nWhat one real story gets")[0]; seen = set()
    for l in sec.split("\n"):
        c = [x.strip() for x in l.split("|")]
        if len(c) < 5 or c[1] in ("Stage", "") or c[1].startswith("-"): continue
        k = next((k for k in M if c[2].startswith(k)), None); assert k, "section 2 row without an entry: " + c[2]; seen.add(k)
        L.append("| %s | %s | %s |" % (c[1], c[2].replace("*", ""), M[k]))
    assert seen == set(M), "entries without a row: %s" % (set(M) - seen)
    L += ["", "Rows: %d of %d." % (len(seen), len(M)), "", "## Not re-run", "",
          "| Evaluation | Line | Reason |", "|---|---|---|",
          "| Hosted Jev figures (function AUC 0.878; MN-DS pilots) | L2795, L2743, L2745 | hosted call |",
          "| Topic forward gain 10.71 points | L2850 | live publisher sections, not a public set; draws new windows |",
          "| Publisher-section agreement of the re-ranker | L2754 | not a public truth set |",
          "| Qwen3-Embedding-4B landing | L2754 | GPU |",
          "| MN-DS router and student rounds | L2690, L2698, L2724, L2747 | superseded or never wired; scripts in old scratch folders |",
          "| Claims paired bootstrap interval | L2863 | point scores only re-run |",
          "| Fact join baselines and logistic variant | L2956 | printed only by the training path, which writes the model file |",
          "| Identity after the later rules, 1 of 61 | L2900 | internal review, not public truth |",
          "", "## Jobs", "", "| Job | Exit codes | Seconds |", "|---|---|---|"]
    for k, v in sorted(status.items()): L.append("| %s | %s | %s |" % (k, " ".join(map(str, v["rc"])), v["seconds"]))
    open(F5 + "/f5.md", "w").write("\n".join(L) + "\n"); print("figures %d: reproduced %d, not %d, not re-run %d; wrote %s" % (len(ev), yes, no, nr, F5 + "/f5.md"))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); sf = OUT + "/status.json"
    if "--report-only" in sys.argv: S = json.load(open(sf))
    else:
        J = prepare(); only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
        S = json.load(open(sf)) if only and os.path.exists(sf) else {"_start": T0}
        if "_start" not in S: S["_start"] = T0
        order = ["topic", "fewnerd", "resource_saved", "resource_grid", "claims", "factuality", "direction", "dev_const", "dev_decay", "dev_sim", "dev_nn", "join_fixture", "join_full", "function_cached", "function_fresh", "places"]
        order = [n for n in order if not only or n in only]
        with cf.ThreadPoolExecutor(3) as ex:
            fut = {ex.submit(run, n, J[n]): n for n in order}
            for f in cf.as_completed(fut): S[fut[f]] = f.result()
        if not only or "resource_rule" in only or "resource_saved" in only: S["resource_rule"] = run("resource_rule", J["resource_rule"])
        S["_wall_seconds"] = round(time.time() - T0); json.dump(S, open(sf, "w"), indent=1)
    STAMP = S.pop("_start") - 5; wall = S.pop("_wall_seconds", None)
    report(S); print("wall seconds of the last run", wall)
