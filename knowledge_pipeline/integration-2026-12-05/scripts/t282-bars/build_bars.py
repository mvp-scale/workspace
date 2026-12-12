"""T282 builder: judge, measure, n, licence, guess baseline and bar for the 7 trained readers.
CPU only, no ledger write, no hosted call. Prints counts only, never article text. Never opens seal-a.ids or seal-b.ids.
Run: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B build_bars.py   (writes bars.json next to it)"""
import csv, json, math, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
D = "/workspace/data/anchors/"
J = "/workspace/knowledge_pipeline/integration-2026-12-05/t181-judges/judges.tsv"
DEV = "/workspace/data/probe-runs-v2/t274-freeze/dev.ids"   # the only freeze file this script opens
rows = list(csv.DictReader(open(J), delimiter="\t"))[:7]

def base(counter, n):
    lab, c = counter.most_common(1)[0]
    p = c / n; se = math.sqrt(p * (1 - p) / n)
    return {"majority_label": lab, "majority_count": c, "p": round(p, 4), "se": round(se, 4), "bar": round(p + 2 * se, 4)}

# --- SENTiVENT (pulse kinds, job_security): sentence has any Employment event, all 3 splits of unified_sentence
sv = collections.Counter(); sub = collections.Counter(); nsv = 0; per = {}
for sp in ("train", "validation", "test"):
    k = 0
    for l in open(D + "sentivent/data/sentivent_unified_sentence/%s.jsonl" % sp):
        r = json.loads(l); k += 1
        ev = [a for a in r["annotations"] if a.get("kind") == "event"]
        has = any(a.get("event_type") == "Employment" for a in ev)
        sv["employment_event" if has else "no_employment_event"] += 1
        for a in ev:
            if a.get("event_type") == "Employment": sub[str(a.get("event_subtype"))] += 1
    per[sp] = k; nsv += k
# --- CheckThat subjectivity: gold_T30.json (the file the T30 run used) plus per-split TSV counts
g30 = json.load(open(D + "checkthat_subj/gold_T30.json")); ct = collections.Counter(g30.values())
tsv = {}
for f in ("train_en", "dev_en", "dev_test_en", "test_en_labeled"):
    c = collections.Counter(r["label"] for r in csv.DictReader(open(D + "checkthat_subj/%s.tsv" % f), delimiter="\t", quoting=csv.QUOTE_NONE))
    tsv[f] = dict(c)
# --- MN-DS: DEV slice only (T274 freeze, 1084 ids); label = category_level_1 of first train.jsonl row with that data_id
dev = [l.strip() for l in open(DEV) if l.strip()]
first = {}
for l in open(D + "mn_ds/train.jsonl"):
    r = json.loads(l); first.setdefault(str(r["data_id"]), r["category_level_1"])
dl = [first[d] for d in dev if d in first]
mn = collections.Counter(dl)
# --- MAVEN-FACT: count only (not a reader's measure)
nmaven = sum(1 for _ in open(D + "maven_fact/valid.jsonl"))

R = {}
lic = {r["head"]: r["licence_or_unknown"] for r in rows}
H = [r["head"] for r in rows]
def row(i, **kw):
    kw.update({"reader": H[i], "licence_as_table_states": rows[i]["licence_or_unknown"], "table_judge": rows[i]["judge"], "table_covers": rows[i]["covers"], "table_gap": rows[i]["gap"]}); return kw
out = [
 row(0, status="REASON", judge="SENTiVENT (change direction only)", measure="direction of change (increase or decrease roles) of an event; does NOT label the dial or whether the condition is present",
     n=None, baseline=None, bar=None,
     reason="The only judge labels the direction of a change on finance text. It says nothing about which of the 11 dials fires or whether a condition is present (judges.tsv row 1, field_crosswalk v0 truth_caveat). Direction is the job of the direction tool, not this head.",
     covers="direction of change only (14 crosswalk v0 rows; v1 has 0)", never_measured="dial value; condition presence; any non-finance text"),
 row(1, status="FULL (one kind of six)", judge="SENTiVENT (unified_sentence, train+validation+test)",
     measure="job_security kind only: does the sentence carry an Employment event (any subtype)? MY WORKING DEFINITION, INFERRED from judges.tsv row 2 ('Employment events') and s04p_proxy.py:76 which maps job_security to Employment/Start; owner may fix a narrower one before any run",
     n=nsv, per_split_n=per, label_counts=dict(sv), employment_subtype_counts=dict(sub), baseline=base(sv, nsv),
     covers="job_security only", never_measured="air_pollution, biodiversity_loss, civil_unrest, cyber_insecurity, disruption: no judge named on disk"),
 row(2, status="REASON", judge="none", measure="none", n=None, baseline=None, bar=None,
     reason="No outside set is named for biodiversity_loss direction (judges.tsv row 3: path '-', 'no outside set').", covers="nothing", never_measured="everything"),
 row(3, status="REASON", judge="MAVEN-FACT (factuality; scoring only), on disk", measure="whether an event is factual (CT+ etc. on Wikipedia text); NOT any listed condition",
     n=None, n_of_judge_set_on_disk={"valid.jsonl documents": nmaven}, baseline=None, bar=None,
     reason="The judge labels event factuality, not whether a condition is present. It is not the listed conditions (judges.tsv row 4 gap) and no licence file is on disk. A baseline on its labels would score a different question.",
     covers="nothing of the condition presence head", never_measured="condition presence"),
 row(4, status="FULL (half of the measure)", judge="CheckThat! subjectivity (English), gold_T30.json",
     measure="subjective vs objective sentence, used as a proxy for the story types 'opinion' (SUBJ) and 'happened' (OBJ)",
     n=len(g30), label_counts=dict(ct), tsv_split_label_counts=tsv, baseline=base(ct, len(g30)),
     covers="happened and opinion, as a proxy only", never_measured="announced and forecast (none in the judge); subjectivity is not story type. Licence is non-commercial (CC BY-NC-SA 4.0). MAVEN-FACT (factuality) not used here: unknown licence, different question"),
 row(5, status="FULL", judge="MN-DS (IPTC level-1 topic), DEV slice of the T274 freeze",
     measure="IPTC level-1 topic of the article (category_level_1)", split_used="DEV (dev.ids, T274 freeze). This is NOT SEAL-A and NOT SEAL-B; seal-a.ids and seal-b.ids were never opened.",
     n=len(dl), dev_ids_in_file=len(dev), label_counts=dict(mn.most_common()), baseline=base(mn, len(dl)),
     covers="topic on 2019 news", never_measured="text terms unconfirmed; 2019 articles only; thin DEV topics (economy, lifestyle, arts, weather)"),
 row(6, status="REASON", judge="none", measure="none", n=None, baseline=None, bar=None,
     reason="judges.tsv row 7: no judge named for the 51 trait heads (path '-', 'candidates file names no judge').", covers="nothing", never_measured="all 51 traits"),
]
json.dump(out, open(os.path.join(HERE, "bars.json"), "w"), indent=1)
for o in out: print(o["status"], "|", o["reader"], "| n", o.get("n"), "| base", (o["baseline"] or {}))
