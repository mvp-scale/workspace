"""T301 step 1: body-fact questions by rule (window 107), measured on the same-byte copy and the OLD store (store-D8.json). No new selection rule. Counts only.
RULE (fixed before counting): body = article text minus the leading headline; sentences = regex split after . ! ? (as t299 rival.py).
Candidates = in sentences 2, 3, ... (never sentence 1): (a) numbers = tokens with a digit, trailing . , stripped; (b) capitalised words = [A-Z][a-z]{2,} NOT the first word of its sentence.
Per article take the first 5 DISTINCT (case-insensitive) candidates in text order; fewer if fewer exist. Question = the sentence with the first occurrence hidden.
Answered by a text if the candidate appears as a whole word (not inside a longer letter/digit run), case-insensitive.
Copy = t299 rival.py fill variant (body first sentences up to the story's store-D8 bytes), code reused by exec. Old store text = s,p,o + quote texts of kept claims.
Hard negative = for each question, the candidate checked against the text of one other article drawn by random.Random(301) (a hit can be a true repeat of a common word; counted as is).
Bar for a new store = ceil(n*(p_copy + 2*SE_copy))."""
import json, re, random, math, os
os.environ["T299_FILL"] = "1"
D = "/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t299-retention/rival.py"; OUT = "/workspace/data/probe-runs-v2/t301"
ns = {"__file__": D}; exec(open(D).read().split("Q = []; skipped = 0")[0], ns)
arts, rival, body, D8 = ns["arts"], ns["rival"], ns["body"], ns["D8"]
store = {x["id"]: x for x in json.load(open("/workspace/data/probe-runs-v2/t289-store/store-D8.json"))}
def stext(x): return " ".join([q for _, _, q in x["sents"]] + [t for r in x["claims"] for t in r[1:4] if t])
def has(t, w): return re.search(r"(?<![A-Za-z0-9])" + re.escape(w) + r"(?![A-Za-z0-9])", t, re.I) is not None
def cands(b):
    ss = re.split(r"(?<=[.!?])\s+", b.strip()); seen = set(); out = []
    for si, s in enumerate(ss):
        if si == 0: continue
        for wi, m in enumerate(re.finditer(r"\S+", s)):
            w = m.group().lstrip("\"'([\u201c\u2018"); first = wi == 0
            if re.search(r"\d", w): c = w.strip(".,;:!?()\"'’“”").rstrip(".,")
            else:
                m2 = re.match(r"[A-Z][a-z]{2,}", w); c = m2.group() if m2 and not first and not re.match(r"[A-Z][a-z]{2,}[A-Za-z]", w) else None
            if c and re.search(r"[A-Za-z0-9]", c) and c.lower() not in seen:
                seen.add(c.lower()); out.append((si, c))
            if len(out) >= 5: return out
    return out
Q = []; no_c = 0
for id_, ti, tx, s_, k in arts:
    b = body(ti, tx); cs = cands(b)
    if not cs: no_c += 1
    r = rival(b, D8[id_]); st = stext(store[id_])
    for si, c in cs: Q.append({"id": id_, "c": c, "rival": r, "store": st})
n = len(Q); ids = sorted({a[0] for a in arts}); texts = {a[0]: (rival(body(a[1], a[3 - 1]), D8[a[0]]), stext(store[a[0]])) for a in arts}
rng = random.Random(301); nr = nst = 0
for q in Q:
    o = rng.choice([i for i in ids if i != q["id"]]); nr += has(texts[o][0], q["c"]); nst += has(texts[o][1], q["c"])
def sh(k): p = k / n; return {"k": k, "n": n, "share": round(p, 4), "se": round(math.sqrt(p * (1 - p) / n), 4)}
kc = sum(has(q["rival"], q["c"]) for q in Q); ks = sum(has(q["store"], q["c"]) for q in Q)
c = sh(kc); S = {"articles": len(arts), "articles_without_candidates": no_c, "articles_with_questions": len({q["id"] for q in Q}), "n_questions": n, "numbers": sum(bool(re.search(r"\d", q["c"])) for q in Q),
     "copy": c, "old_store": sh(ks), "bar_new_store_count": math.ceil(n * (c["share"] + 2 * c["se"]) - 1e-9), "bar_new_store_share": round(math.ceil(n * (c["share"] + 2 * c["se"]) - 1e-9) / n, 4),
     "hard_negatives_n": n, "hard_neg_answered_copy": nr, "hard_neg_answered_store": nst,
     "bytes": {"store_D8_json": sum(D8.values()), "copy": sum(len(texts[i][0].encode()) for i in ids), "store_text": sum(len(texts[i][1].encode()) for i in ids)}}
json.dump(S, open(OUT + "/step1-summary.json", "w"), indent=1); print(json.dumps(S, indent=1))
