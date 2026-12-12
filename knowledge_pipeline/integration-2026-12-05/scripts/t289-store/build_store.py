"""T289 step 3: four compact store forms from the 4,540 claims of T288 (window 107), size and loss. Counts, bytes only; no article text printed.
Run: CUDA_VISIBLE_DEVICES= venv-python -I -B build_store.py   Writes /workspace/data/probe-runs-v2/t289-store/store-{A,B,C,D}.json, store-A.sqlite, store-summary.json
Text bytes are RECOMPUTED from window 107 a/*.json (article text), not taken from the report."""
import json, glob, os, collections, sqlite3
WIN = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a"; OUT = "/workspace/data/probe-runs-v2/t289-store"
CL = "/workspace/data/probe-runs-v2/t288-claims-w107/claims.jsonl"
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
B = lambda s: len(s.encode("utf-8"))
texts = {}
for f in sorted(glob.glob(WIN + "/*.json"), key=lambda p: int(os.path.basename(p)[:-5])):
    d = json.load(open(f)); texts[d["article_line"]["id"]] = d["text"]
TEXT_B = sum(B(t) for t in texts.values())
arts = [json.loads(l) for l in open(CL)]
FL = ("attrs", "neg", "modal", "attrib", "said_by", "passive")
def flagged(c): return bool(c["attrs"] or c["neg"] or c["modal"] or c["attrib"] is not None or c["said_by"] or c["passive"])
# step 2c: literal check of every claim quote against the window text
chk = collections.Counter()
for a in arts:
    t = texts[a["id"]]
    for c in a["claims"]:
        chk["n"] += 1; chk["slice_equals_quote"] += t[c["qs"]:c["qe"]] == c["quote"]; chk["substring"] += c["quote"] in t
def sent_table(a, claims):
    """distinct sentences used by `claims` -> ({sent: new index}, [[qs,qe,quote], ...])"""
    ix = {}; tab = []
    for c in claims:
        if c["sent"] not in ix: ix[c["sent"]] = len(tab); tab.append([c["qs"], c["qe"], c["quote"]])
    return ix, tab
def full_row(c, ix): return [ix[c["sent"]], c["s"], c["p"], c["o"], c["attrs"], int(c["neg"]), c["modal"], c["attrib"], c["said_by"], int(c["passive"])]
def form_A(arts):   # full record: every claim, all fields, quote text once per distinct sentence
    out = []
    for a in arts:
        ix, tab = sent_table(a, a["claims"]); out.append({"id": a["id"], "sents": tab, "claims": [full_row(c, ix) for c in a["claims"]]})
    return out
def form_B(arts):   # subject+object claims only (both non-null), quote once per sentence, flags kept
    out = []
    for a in arts:
        cs = [c for c in a["claims"] if c["s"] and c["o"]]; ix, tab = sent_table(a, cs); out.append({"id": a["id"], "sents": tab, "claims": [full_row(c, ix) for c in cs]})
    return out
def form_C(arts):   # claim text (s,p,o) + sentence offsets only; no quote text, no flags; sentence table = offsets
    out = []
    for a in arts:
        cs = a["claims"]; ix = {}; tab = []
        for c in cs:
            if c["sent"] not in ix: ix[c["sent"]] = len(tab); tab.append([c["qs"], c["qe"]])
        out.append({"id": a["id"], "sents": tab, "claims": [[ix[c["sent"]], c["s"], c["p"], c["o"]] for c in cs]})
    return out
def select(a, n):
    """RULE D: keep at most n claims per article, chosen by CONNECTEDNESS: for each claim count the OTHER claims of the same article that share its subject or object string (case-folded, non-null);
    rank by that count descending, then claims with both subject and object first, then first mention (lowest claim index); keep top n, restore text order."""
    cs = a["claims"]; cnt = collections.Counter()
    for c in cs:
        for k in {(c["s"] or "").casefold(), (c["o"] or "").casefold()} - {""}: cnt[k] += 1
    def score(c):
        ks = {(c["s"] or "").casefold(), (c["o"] or "").casefold()} - {""}; conn = sum(cnt[k] - 1 for k in ks)
        return (-conn, 0 if (c["s"] and c["o"]) else 1, c["i"])
    return sorted(sorted(cs, key=score)[:n], key=lambda c: c["i"])
def form_D(arts, n):   # selection form: <= n claims per article by rule above; full record fields + quote once per sentence
    out = []
    for a in arts:
        cs = select(a, n); ix, tab = sent_table(a, cs); out.append({"id": a["id"], "sents": tab, "claims": [full_row(c, ix) for c in cs]})
    return out
def size(o): return B(J(o))
S = {"text_bytes": TEXT_B, "articles": len(arts), "claims_total": chk["n"], "quote_check": dict(chk), "forms": {}}
forms = {"A": form_A(arts), "B": form_B(arts), "C": form_C(arts), "D8": form_D(arts, 8), "D5": form_D(arts, 5), "D10": form_D(arts, 10)}
n_flag = sum(flagged(c) for a in arts for c in a["claims"]); n_so = sum(1 for a in arts for c in a["claims"] if c["s"] and c["o"])
for k, o in forms.items():
    nc = sum(len(x["claims"]) for x in o); b = size(o); open("%s/store-%s.json" % (OUT, k), "w", encoding="utf-8").write(J(o))
    assert os.path.getsize("%s/store-%s.json" % (OUT, k)) == b
    kept_flag = None
    S["forms"][k] = {"bytes": b, "ratio_to_text": round(b / TEXT_B, 3), "claims_kept": nc, "claims_dropped": chk["n"] - nc, "passes_1.0": b <= TEXT_B, "meets_0.50_target": b <= 0.5 * TEXT_B, "articles_with_claims": sum(1 for x in o if x["claims"])}
S["flagged_claims_total"] = n_flag; S["claims_with_subject_and_object"] = n_so
# flagged claims kept in D8 (flags are kept in D, dropped in C, kept in B for the s+o claims)
ids_D = {(a["id"], c["i"]) for a in arts for c in select(a, 8)}
S["flagged_claims_kept_D8"] = sum(1 for a in arts for c in a["claims"] if flagged(c) and (a["id"], c["i"]) in ids_D)
S["distinct_sentences_total"] = sum(len({c["sent"] for c in a["claims"]}) for a in arts)
S["articles_over_8_claims"] = sum(1 for a in arts if len(a["claims"]) > 8)
S["per_article_D8_claims"] = {"min": min(len(x["claims"]) for x in forms["D8"]), "max": max(len(x["claims"]) for x in forms["D8"])}
# SQLite FTS5 test on form A rows: plain table + contentless FTS5 (columnsize=0) over s/p/o, and quote table
p = OUT + "/store-A.sqlite"
if os.path.exists(p): os.remove(p)
db = sqlite3.connect(p); db.execute("pragma journal_mode=off")
db.execute("create table sents(art text, k integer, qs integer, qe integer, quote text, primary key(art,k)) without rowid")
db.execute("create table claims(art text, sent integer, s text, p text, o text, attrs text, neg integer, modal text, attrib text, said_by text, passive integer)")
db.execute("create virtual table fts using fts5(s, p, o, content='', columnsize=0)")
for x in forms["A"]:
    for k, (qs, qe, q) in enumerate(x["sents"]): db.execute("insert into sents values (?,?,?,?,?)", (x["id"], k, qs, qe, q))
    for r in x["claims"]:
        cur = db.execute("insert into claims values (?,?,?,?,?,?,?,?,?,?,?)", (x["id"], r[0], r[1], r[2], r[3], J(r[4]), r[5], J(r[6]), r[7], r[8], r[9]))
        db.execute("insert into fts(rowid,s,p,o) values (?,?,?,?)", (cur.lastrowid, r[1] or "", r[2] or "", r[3] or ""))
db.commit(); hit = db.execute("select count(*) from fts where fts match 'tariffs'").fetchone()[0]; db.close()
S["sqlite_fts5_formA"] = {"bytes": os.path.getsize(p), "ratio_to_text": round(os.path.getsize(p) / TEXT_B, 3), "sample_match_hits_tariffs": hit}
json.dump(S, open(OUT + "/store-summary.json", "w"), indent=1)
print(json.dumps(S, indent=1))
