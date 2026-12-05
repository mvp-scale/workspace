"""I10b "tools check the teacher labels" (integration plan round I10b = migration plan M5): a deterministic label-checker run over the items both Sonnet and Haiku labelled.
CHECKER RULE (fixed from the written evidence before any agreement number was looked at):
  yes-label   one (item, teacher, condition) triple: the teacher's chosen label for the item names that condition (fable-migration-plan.md M5 'the dial's noun' = one per condition)
  flag        the yes-label is flagged when BOTH are true on the exact text that teacher read (text_sha256 match):
              (1) no asserted, non-negated change bundle anywhere in the text   (M5, section 2 row A and (b); analyze2.build_bundles on extract.sentence_tags, en_core_web_sm;
                  asserted = sentence tag not in analyze2.NOT_ASSERTED; any change type, any thing: the written checker asks for no direction or noun match)
              (2) no claim naming the condition's noun   (claims_v1.extract on en_core_web_lg; naming = direction_v1.link: every 5-letter stem of the condition's name is in claim subject + object)
  one-sided   a teacher 'no' is never flagged (playbook 14 rule 4); nothing is dropped or reweighted here; no label store row is changed
PAIRING (one Sonnet and one Haiku label per item): same prompt version and same text if possible, then same version, else best of each; second-pass and superseded runs (selfcons, retest, rerun399, p1,
  w9_old_guideline147) only when nothing else exists; then ws-v2-frozen, ws-v3b-nosize, other versions; then run name.
AGREEMENT (primary, per yes-label): share of yes-labels where the OTHER teacher also says some condition is present; flagged against unflagged; Wilson 95% on each, item-cluster bootstrap 95% on the gap.
STOP: more than 60% of yes-labels flagged -> no agreement is computed (ledger-task-list.yaml I10b abandon_rule). Agreement is not accuracy.
    cd /workspace/knowledge_pipeline/projects/world-state
    CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python i10b_teacher_check.py          full run -> runs/i10b/full/ ; run again to resume
    SMOKE=200 ... i10b_teacher_check.py                                                             flag count, runtime, schema checks only
Env: I10B_OUT (output folder), I10B_WORKERS (8), I10B_CHUNK (2000 items), I10B_CAP_MIN (55; the process stops itself), SMOKE (items).
Exit: 0 done, 2 stopped by the 60% rule, 3 time cap reached (run again)."""
import collections, glob, hashlib, json, math, os, pathlib, signal, sys, time
os.environ["CUDA_VISIBLE_DEVICES"] = ""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
sys.dont_write_bytecode = True
from multiprocessing import Pool
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
RULE = "i10b-checker-v1: flag = no asserted non-negated change bundle AND no claim naming the condition's noun"
FLAG_STOP, BAR_FLAG, BAR_GAP, UNINFORMATIVE = 0.60, 0.40, 15.0, 5.0
SMOKE = int(os.environ.get("SMOKE") or 0)
OUT = pathlib.Path(os.environ.get("I10B_OUT") or H / "runs/i10b" / ("smoke%d" % SMOKE if SMOKE else "full"))
WORKERS = int(os.environ.get("I10B_WORKERS") or 8); CHUNK = int(os.environ.get("I10B_CHUNK") or (50 if SMOKE else 2000)); CAP_MIN = min(float(os.environ.get("I10B_CAP_MIN") or 55), 59)
SECOND = ("selfcons", "retest", "rerun399", "runs/p1/", "old_guideline")
VPRI = {"ws-v2-frozen": 0, "ws-v3b-nosize": 1}
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()

# ---- load
def rank(r): return (any(s in r["run"] + "/" for s in SECOND), VPRI.get(r["version"], 2), r["version"], r["run"], r["model"])
def load():
    """-> list of items [{id, pair: {family: {version, run, model, kinds, text}}, same_version, same_text}] in a fixed hash order, and schema counts"""
    rows = collections.defaultdict(lambda: {"sonnet": [], "haiku": []})
    for l in open(H / "runs/label_store/labels.jsonl"):
        r = json.loads(l)
        if r["family"] in ("sonnet", "haiku"): rows[r["item_id"]][r["family"]].append(r)
    rows = {i: v for i, v in rows.items() if v["sonnet"] and v["haiku"]}
    want = json.load(open(H / "runs/label_store/coverage.json"))["sonnet_and_haiku"]
    assert len(rows) == want, "paired items %d, coverage.json says %d" % (len(rows), want)
    prov = {}   # (item, model, version, run) -> (text sha, kinds); first line per key, as build_label_store.py does
    for run in sorted({r["run"] for v in rows.values() for f in v.values() for r in f}):
        for l in open(H / run / "labels.jsonl"):
            try: r = json.loads(l)
            except Exception: continue
            lab = r.get("label") or {}; pv = r.get("provenance") or {}
            if r.get("item_id") not in rows or "story_type" not in lab or "topic" not in lab: continue
            prov.setdefault((r["item_id"], pv.get("model", "?"), pv.get("prompt_version", "?"), run), (pv.get("text_sha256"), [c.get("condition") for c in (lab.get("conditions") or [])]))
    texts = collections.defaultdict(dict)
    for f in sorted(glob.glob(str(H / "runs/**/*.jsonl"), recursive=True) + glob.glob(str(H / "data/*.jsonl"))):
        if "label_store" in f or "/runs/i10b/" in f or f.endswith(("labels.jsonl", "spend.jsonl", "rejects.jsonl", "log.jsonl")): continue
        try:
            with open(f) as fh:
                first = fh.readline(); j = json.loads(first)
                if not (isinstance(j, dict) and "id" in j and "text" in j): continue
                for l in [first, *fh]:
                    j = json.loads(l)
                    if j.get("id") in rows: texts[j["id"]][sha(j["text"])] = j["text"]
        except (ValueError, UnicodeDecodeError): continue
    items = []; sc = collections.Counter()
    for i in sorted(rows, key=lambda x: hashlib.sha1(x.encode()).hexdigest()):   # hash order: any prefix is a random sample
        c = {}
        for fam in ("sonnet", "haiku"):
            c[fam] = []
            for r in rows[i][fam]:
                p = prov.get((i, r["model"], r["version"], r["run"]))
                if p is None: sc["store_row_without_source_line"] += 1; continue
                if p[1] != r["kinds"]: sc["store_kinds_differ_from_source"] += 1; continue
                if p[0] not in texts[i]: sc["label_row_without_matching_text"] += 1; continue
                c[fam].append({**r, "sha": p[0]})
        if not (c["sonnet"] and c["haiku"]): sc["items_unpaired_after_checks"] += 1; continue
        s, h = min(((a, b) for a in c["sonnet"] for b in c["haiku"]), key=lambda ab: (ab[0]["version"] != ab[1]["version"], rank(ab[0])[0] + rank(ab[1])[0], ab[0]["sha"] != ab[1]["sha"], rank(ab[0]), rank(ab[1])))
        pair = {f: {"version": r["version"], "run": r["run"], "model": r["model"], "kinds": sorted({k for k in r["kinds"] if k}), "sha": r["sha"], "text": texts[i][r["sha"]]} for f, r in (("sonnet", s), ("haiku", h))}
        items.append({"id": i, "pair": pair, "same_version": s["version"] == h["version"], "same_text": s["sha"] == h["sha"]})
    return items, {"paired_items_coverage_json": want, "paired_items_loaded": len(items), **sc}

# ---- checker
def init():
    global A2, DV, NS, NL, IDS
    import spacy, analyze2 as A2, direction_v1 as DV
    NS = spacy.load("en_core_web_sm"); NL = DV._nlp(); IDS = {c[0] for c in DV.COND}
def evidence(text):
    """-> (number of asserted non-negated change bundles, set of condition ids some claim names)"""
    t = " ".join(text.split())
    bundles, _ = A2.build_bundles(NS(t), t, [])
    named = {c[0] for claim in DV.v1().extract(t, NL) for c in DV.link(claim)[0]}
    return sum(1 for b in bundles if b["asserted"]), named
def check_item(it):
    cache = {}; labs = []
    for fam, p in it["pair"].items():
        if not p["kinds"]: continue
        if p["sha"] not in cache: cache[p["sha"]] = evidence(p["text"])
        n, named = cache[p["sha"]]
        for k in p["kinds"]: labs.append({"teacher": fam, "condition": k, "has_bundle": n > 0, "claim_names_noun": k in named, "flag": n == 0 and k not in named, "condition_known": k in IDS})
    return {"id": it["id"], "corpus": it["id"].split(":", 1)[0], "same_version": it["same_version"], "same_text": it["same_text"],
            "teachers": {f: {"version": p["version"], "run": p["run"], "present": bool(p["kinds"]), "kinds": p["kinds"]} for f, p in it["pair"].items()}, "labels": labs}

# ---- score
def wilson(k, n, z=1.959964):
    if not n: return [None, None]
    p = k / n; d = 1 + z * z / n; m = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(m - h, 4), round(m + h, 4)]
def share(k, n): return {"k": k, "n": n, "share": round(k / n, 4) if n else None, "ci95_wilson": wilson(k, n)}
def other(f): return "haiku" if f == "sonnet" else "sonnet"
def compare(rows, hit, keep=lambda r, x: True):
    """rows -> flagged vs unflagged share of yes-labels where hit(row, label); gap = unflagged minus flagged, in points; item-cluster bootstrap"""
    import numpy as np
    A = np.zeros((len(rows), 4))
    for i, r in enumerate(rows):
        for x in r["labels"]:
            if keep(r, x): j = 0 if x["flag"] else 2; A[i, j] += hit(r, x); A[i, j + 1] += 1
    kf, nf, ku, nu = (int(v) for v in A.sum(0)); res = {"flagged": share(kf, nf), "unflagged": share(ku, nu), "gap_points": None, "gap_ci95_item_bootstrap": None}
    if nf and nu:
        A = A[A[:, 1] + A[:, 3] > 0]; g = np.random.default_rng(0); b = []
        for _ in range(2000):
            s = A[g.integers(0, len(A), len(A))].sum(0)
            if s[1] and s[3]: b.append(100 * (s[2] / s[3] - s[0] / s[1]))
        res["gap_points"] = round(100 * (ku / nu - kf / nf), 2); res["gap_ci95_item_bootstrap"] = [round(float(v), 2) for v in np.percentile(b, [2.5, 97.5])]
    return res
def item_view(rows, flagged):
    c = collections.Counter()
    for r in rows:
        if not r["labels"]: continue
        f = "flagged" if flagged(x["flag"] for x in r["labels"]) else "unflagged"; c[f, "n"] += 1; c[f, "k"] += all(t["present"] for t in r["teachers"].values())
    res = {f: share(c[f, "k"], c[f, "n"]) for f in ("flagged", "unflagged")}
    res["gap_points"] = round(100 * (res["unflagged"]["share"] - res["flagged"]["share"]), 2) if c["flagged", "n"] and c["unflagged", "n"] else None
    return res
def flag_counts(rows):
    L = [x for r in rows for x in r["labels"]]
    return {"items": len(rows), "items_with_a_yes_label": sum(1 for r in rows if r["labels"]), "yes_labels": len(L), "flagged": share(sum(x["flag"] for x in L), len(L)),
            "flagged_by_teacher": {f: share(sum(x["flag"] for x in L if x["teacher"] == f), sum(x["teacher"] == f for x in L)) for f in ("sonnet", "haiku")},
            "yes_labels_with_a_bundle": sum(x["has_bundle"] for x in L), "yes_labels_with_a_claim_naming_noun": sum(x["claim_names_noun"] for x in L), "yes_labels_with_unknown_condition_id": sum(not x["condition_known"] for x in L)}
def score(rows):
    presence = lambda r, x: r["teachers"][other(x["teacher"])]["present"]; same = lambda r, x: x["condition"] in r["teachers"][other(x["teacher"])]["kinds"]
    p = compare(rows, presence); gap = p["gap_points"]
    res = {"primary_presence_agreement_per_yes_label": p,
           "baseline_all_items_presence_agreement": share(sum(r["teachers"]["sonnet"]["present"] == r["teachers"]["haiku"]["present"] for r in rows), len(rows)),
           "same_condition_agreement_per_yes_label": compare(rows, same),
           "by_teacher_saying_yes": {f: compare(rows, presence, lambda r, x, f=f: x["teacher"] == f) for f in ("sonnet", "haiku")},
           "same_prompt_version_and_text_only": compare(rows, presence, lambda r, x: r["same_version"] and r["same_text"]),
           "by_corpus": {c: compare(rows, presence, lambda r, x, c=c: r["corpus"] == c) for c in sorted({r["corpus"] for r in rows})},
           "item_level_both_say_yes_among_items_with_a_yes": {"item_flagged_if_all_labels_flagged (both-yes items have more labels, so this leans to a larger gap)": item_view(rows, all),
                                                              "item_flagged_if_any_label_flagged (leans to a smaller gap)": item_view(rows, any)}}
    res["bars"] = {"flag_share_at_most": BAR_FLAG, "gap_points_at_least": BAR_GAP, "gap_points": gap, "gap_met": gap is not None and gap >= BAR_GAP,
                   "not_informative (gap under 5 points, migration plan section 7)": gap is None or gap < UNINFORMATIVE}
    return res

# ---- run
def write(path, text):
    tmp = path.with_name(path.name + ".tmp"); tmp.write_text(text); os.replace(tmp, path)
def main():
    t0 = time.time(); OUT.mkdir(parents=True, exist_ok=True)
    def stop(*_):
        print("time cap %.0f min reached (pid %d): finished chunks are kept, run the same command again" % (CAP_MIN, os.getpid()), flush=True)
        for p in __import__("multiprocessing").active_children(): p.terminate()
        os._exit(3)
    signal.signal(signal.SIGALRM, stop); signal.alarm(int(CAP_MIN * 60))
    items, schema = load()
    if SMOKE: items = items[:SMOKE]
    meta = {"rule": RULE, "script_sha256": sha(pathlib.Path(__file__).read_text()), "items": len(items), "chunk": CHUNK, "inputs_sha256": sha("".join(i["id"] + i["pair"]["sonnet"]["run"] + i["pair"]["haiku"]["run"] + i["pair"]["sonnet"]["sha"] + i["pair"]["haiku"]["sha"] for i in items))}
    mf = OUT / "manifest.json"
    if mf.exists(): assert json.loads(mf.read_text()) == meta, "%s holds chunks from another script version or input set; set I10B_OUT to a new folder" % OUT
    else: write(mf, json.dumps(meta, indent=1))
    t_load = time.time() - t0; print("loaded", json.dumps(schema), "in %.1f s; out %s; pid %d" % (t_load, OUT, os.getpid()), flush=True)
    rows = []; fresh = 0; t1 = time.time(); early = False
    with Pool(WORKERS, initializer=init) as P:
        for n, a in enumerate(range(0, len(items), CHUNK)):
            f = OUT / ("flags_%04d.jsonl" % n)
            if f.exists(): part = [json.loads(l) for l in open(f)]
            else:
                part = P.map(check_item, items[a:a + CHUNK], chunksize=10); fresh += len(part); write(f, "".join(json.dumps(r) + "\n" for r in part))
            rows += part; L = [x["flag"] for r in rows for x in r["labels"]]
            if not SMOKE: print("chunk %d: %d/%d items, flagged %d of %d yes-labels, %.0f s" % (n, len(rows), len(items), sum(L), len(L), time.time() - t0), flush=True)
            if not SMOKE and len(L) >= 2000 and wilson(sum(L), len(L))[0] > FLAG_STOP: early = len(rows) < len(items); break
    counts = flag_counts(rows); over = bool(counts["yes_labels"]) and counts["flagged"]["share"] > FLAG_STOP
    res = {"script": "i10b_teacher_check.py", "rule": RULE, "smoke": SMOKE or None, "schema": schema, "counts": counts,
           "pairing": {"same_prompt_version": sum(r["same_version"] for r in rows), "same_text": sum(r["same_text"] for r in rows)},
           "stopped_over_60_percent_flagged": over, "stopped_early": early, "runtime_s": {"load": round(t_load, 1), "check_this_run": round(time.time() - t1, 1), "items_checked_this_run": fresh, "workers": WORKERS}}
    if SMOKE:
        bad = [r["id"] for r in rows if set(r) != {"id", "corpus", "same_version", "same_text", "teachers", "labels"} or len(r["labels"]) != sum(len(t["kinds"]) for t in r["teachers"].values())]
        res["schema_check"] = {"rows": len(rows), "bad_rows": len(bad)}
    elif not over:
        res["agreement"] = score(rows); res["bars"] = {"flag_share_met": counts["flagged"]["share"] <= BAR_FLAG, "gap_met": res["agreement"]["bars"]["gap_met"]}
    write(OUT / "result.json", json.dumps(res, indent=1))
    if SMOKE:
        print("SMOKE %d items: flagged %d of %d yes-labels; %d items with a yes-label; schema rows %d bad %d; load %.1f s, check %.1f s on %d new items (%d workers)" % (
            len(rows), counts["flagged"]["k"], counts["yes_labels"], counts["items_with_a_yes_label"], len(rows), res["schema_check"]["bad_rows"], t_load, res["runtime_s"]["check_this_run"], fresh, WORKERS))
        print("unknown condition ids:", counts["yes_labels_with_unknown_condition_id"], "| yes-labels with a bundle:", counts["yes_labels_with_a_bundle"], "| with a claim naming the noun:", counts["yes_labels_with_a_claim_naming_noun"])
        print("agreement skipped (SMOKE)")
    else: print(json.dumps(res, indent=1))
    if over: print("STOP: more than 60%% of yes-labels flagged (%d of %d); no agreement computed" % (counts["flagged"]["k"], counts["yes_labels"]))
    sys.exit(2 if over and not SMOKE else 0)
if __name__ == "__main__": main()
