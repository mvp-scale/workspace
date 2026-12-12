"""T288: run claims_v1 offline on the 54 texts of window 107 (read only), write to a new folder.
python -I -B run_claims.py   (CPU only; CUDA_VISIBLE_DEVICES= )"""
import sys, os, json, glob, time, math
os.environ["CUDA_VISIBLE_DEVICES"] = ""
WIN = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a"
OUT = "/workspace/data/probe-runs-v2/t288-claims-w107"
WS = "/workspace/knowledge_pipeline/projects/world-state"
sys.path.insert(0, WS)
import claims_units as CU
def pct(xs, p):   # nearest rank, no library
    xs = sorted(xs); return xs[max(0, math.ceil(p / 100 * len(xs)) - 1)] if xs else None
def med(xs):
    xs = sorted(xs); n = len(xs); return None if not n else (xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2)
B = lambda s: len((s or "").encode("utf-8"))
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
nlp = CU.claims_nlp(); t0 = time.time()
files = sorted(glob.glob(WIN + "/*.json"), key=lambda f: int(os.path.basename(f)[:-5]))
rows = []; per = []; allc = []
for f in files:
    d = json.load(open(f)); text = d["text"]; al = d["article_line"]; aid = al["id"]
    title = al["title"]; inp = al["input"]
    claims = CU.extract_claims(text)
    doc = nlp(text); sents = [(s.start_char, s.end_char) for s in doc.sents]   # same nlp and text as inside extract
    recs = []; seen = {}
    for i, c in enumerate(claims):
        vs, ve = c["v_span"]; si = next((k for k, (a, b) in enumerate(sents) if a <= vs < b), None)
        a, b = sents[si]; quote = text[a:b].strip(); qa = text.find(quote, a)
        trip = " ".join(x for x in (c["s"], c["p"], c["o"]) if x)
        full = {k: c.get(k) for k in ("s", "p", "o", "attrs", "neg", "modal", "attrib", "said_by", "passive")}
        r = {"i": i, "sent": si, "qs": qa, "qe": qa + len(quote), "claim_bytes": B(trip), "claim_json_bytes": B(J(full)), "quote_bytes": B(quote), "quote_literal": quote in text and text[qa:qa + len(quote)] == quote,
             "s_in_quote": (not c["s"]) or c["s"] in quote, "o_in_quote": (not c["o"]) or c["o"] in quote, "p_in_quote": c["p"] in quote, "verb_in_quote": text[vs:ve] in quote, **full, "quote": quote}
        recs.append(r); seen[si] = B(quote)
    # compact record: id8 + per claim [s,p,o,sentence id] + each distinct sentence once as [start,end,quote]; variant per-claim-own-quote too
    cs = [[r["s"], r["p"], r["o"], r["sent"]] for r in recs]; qs = {r["sent"]: [r["qs"], r["qe"], r["quote"]] for r in recs}
    compact = {"id": aid[:8], "c": cs, "q": [qs[k] for k in sorted(qs)]}
    own = {"id": aid[:8], "c": [[r["s"], r["p"], r["o"], r["quote"]] for r in recs]}
    tb = B(text); tt = B(title); bodyb = tb - tt - 2   # build_text: title + ". " + body (or teaser)
    per.append({"id8": aid[:8], "seq": al["seq"], "claims": len(recs), "quote_bytes_sum": sum(r["quote_bytes"] for r in recs), "quote_bytes_unique": sum(seen.values()), "claim_bytes_sum": sum(r["claim_bytes"] for r in recs),
                "text_bytes": tb, "title_bytes": tt, "body_or_teaser_bytes": bodyb, "has_body": inp["has_body"], "capped": inp["capped"], "compact_dedup_bytes": B(J(compact)), "compact_own_quote_bytes": B(J(own)), "text_sha1_ok": None})
    for r in recs: allc.append({**r, "id8": aid[:8]})
    with open(OUT + "/claims.jsonl", "a" if rows else "w") as fo:
        fo.write(J({"id": aid, "seq": al["seq"], "text_bytes": tb, "claims": recs}) + "\n")
    rows.append(aid)
print("%-9s %4s %7s %7s %7s %7s %8s" % ("id8", "seq", "claims", "quoteB", "claimB", "textB", "compactB"))
for p in per: print("%-9s %4d %7d %7d %7d %7d %8d" % (p["id8"], p["seq"], p["claims"], p["quote_bytes_sum"], p["claim_bytes_sum"], p["text_bytes"], p["compact_dedup_bytes"]))
n = len(per); wc = sum(1 for p in per if p["claims"] > 0)
S = {"articles": n, "articles_with_claims": wc, "claims_total": len(allc), "elapsed_s": round(time.time() - t0, 1), "spacy_model": "en_core_web_lg 3.8.0 (ner excluded)",
 "claim_bytes_median": med([c["claim_bytes"] for c in allc]), "claim_bytes_p90": pct([c["claim_bytes"] for c in allc], 90), "claim_json_bytes_median": med([c["claim_json_bytes"] for c in allc]), "claim_json_bytes_p90": pct([c["claim_json_bytes"] for c in allc], 90),
 "quote_bytes_median": med([c["quote_bytes"] for c in allc]), "quote_bytes_p90": pct([c["quote_bytes"] for c in allc], 90),
 "quote_bytes_sum_per_claim": sum(c["quote_bytes"] for c in allc), "quote_bytes_unique_sentences": sum(p["quote_bytes_unique"] for p in per), "claim_bytes_total": sum(c["claim_bytes"] for c in allc),
 "text_bytes_total": sum(p["text_bytes"] for p in per), "title_bytes_total": sum(p["title_bytes"] for p in per), "body_or_teaser_bytes_total": sum(p["body_or_teaser_bytes"] for p in per),
 "text_chars_total": None, "articles_without_body": sum(1 for p in per if not p["has_body"]), "articles_capped": sum(1 for p in per if p["capped"]),
 "quote_literal_pass": sum(c["quote_literal"] for c in allc), "quote_literal_miss": sum(not c["quote_literal"] for c in allc),
 "s_in_quote_pass": sum(c["s_in_quote"] for c in allc), "o_in_quote_pass": sum(c["o_in_quote"] for c in allc), "p_in_quote_pass": sum(c["p_in_quote"] for c in allc), "verb_in_quote_pass": sum(c["verb_in_quote"] for c in allc),
 "compact_dedup_bytes_total": sum(p["compact_dedup_bytes"] for p in per), "compact_dedup_median_per_article": med([p["compact_dedup_bytes"] for p in per]), "compact_dedup_p90_per_article": pct([p["compact_dedup_bytes"] for p in per], 90),
 "compact_own_quote_bytes_total": sum(p["compact_own_quote_bytes"] for p in per), "compact_own_quote_median_per_article": med([p["compact_own_quote_bytes"] for p in per]),
 "claims_per_article_min": min(p["claims"] for p in per), "claims_per_article_median": med([p["claims"] for p in per]), "claims_per_article_max": max(p["claims"] for p in per)}
S["compact_dedup_over_text"] = round(S["compact_dedup_bytes_total"] / S["text_bytes_total"], 4); S["compact_own_over_text"] = round(S["compact_own_quote_bytes_total"] / S["text_bytes_total"], 4)
json.dump({"summary": S, "per_article": per}, open(OUT + "/summary.json", "w"), indent=1)
print(json.dumps(S, indent=1))
