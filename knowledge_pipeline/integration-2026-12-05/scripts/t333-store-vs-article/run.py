"""T333: T301 rule E and question rule on window 109, fixed budget per story. Counts only; no text printed."""
import json, glob, re, random, math, sys
W = "/workspace/demo/mockups/structure-live/runs-e2e-109/trace/a/*.json"; OUT = sys.argv[1]; BUDGET = 1283
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); B = lambda o: len(J(o).encode("utf-8"))
def ntok(s):
    ws = s.split(); seen = set()
    for i, w in enumerate(ws):
        w = w.lstrip("\"'([“‘")
        if re.search(r"\d", w): t = w.strip(".,;:!?()\"'’“”")
        else:
            m = re.match(r"[A-Z][a-z]{2,}", w); t = m.group() if m and i > 0 and not re.match(r"[A-Z][a-z]{2,}[A-Za-z]", w) else None
        if t: seen.add(t.lower())
    return len(seen)
def has(t, w): return re.search(r"(?<![A-Za-z0-9])" + re.escape(w) + r"(?![A-Za-z0-9])", t, re.I) is not None
def cands(b):
    ss = re.split(r"(?<=[.!?])\s+", b.strip()); seen = set(); out = []
    for si, s in enumerate(ss):
        if si == 0: continue
        for wi, m in enumerate(re.finditer(r"\S+", s)):
            w = m.group().lstrip("\"'([“‘"); first = wi == 0
            if re.search(r"\d", w): c = w.strip(".,;:!?()\"'’“”").rstrip(".,")
            else:
                m2 = re.match(r"[A-Z][a-z]{2,}", w); c = m2.group() if m2 and not first and not re.match(r"[A-Z][a-z]{2,}[A-Za-z]", w) else None
            if c and re.search(r"[A-Za-z0-9]", c) and c.lower() not in seen:
                seen.add(c.lower()); out.append(c)
            if len(out) >= 5: return out
    return out
arts = []
for f in glob.glob(W):
    d = json.load(open(f)); a = d["article_line"]; arts.append((a["id"], a["title"], d["text"]))
arts.sort(); store = {}; copy = {}; Q = []; nobody = 0
for id_, ti, tx in arts:
    base = len(tx) - len(tx[len(ti):].lstrip(" .\n")) if tx.startswith(ti) else 0
    body = tx[base:]; ss = [(base + m.start(), base + m.end()) for m in re.finditer(r"\S.*?(?:[.!?](?=\s)|$)", body, re.S)]
    if not ss: store[id_] = ""; copy[id_] = ""; nobody += 1; continue
    el = lambda s, e: [s, e, tx[s:e]]
    s0, e0 = ss[0]
    while B({"id": id_, "sents": [el(s0, e0)]}) > BUDGET and e0 > s0 + 1: e0 -= 1
    kept = {0: (s0, e0)}; total = lambda k: B({"id": id_, "sents": [el(*k[i]) for i in sorted(k)]})
    rank = sorted(range(1, len(ss)), key=lambda i: (-ntok(tx[ss[i][0]:ss[i][1]]) / len(J(el(*ss[i])).encode("utf-8")), i))
    for i in rank:
        t = dict(kept); t[i] = ss[i]
        if total(t) <= BUDGET: kept = t
    store[id_] = " ".join(tx[kept[i][0]:kept[i][1]] for i in sorted(kept))
    ck = {}; 
    for i in range(len(ss)):
        t = dict(ck); t[i] = ss[i] if i else (s0, e0)
        if total(t) <= BUDGET: ck = t
        else: break
    copy[id_] = " ".join(tx[ck[i][0]:ck[i][1]] for i in sorted(ck))
    for c in cands(body): Q.append({"id": id_, "c": c})
ids = sorted(store); n = len(Q); rng = random.Random(333)
ke = sum(has(store[q["id"]], q["c"]) for q in Q); kc = sum(has(copy[q["id"]], q["c"]) for q in Q)
neg = sum(has(store[rng.choice([i for i in ids if i != q["id"]])], q["c"]) for q in Q)
share = ke / n; se = math.sqrt(share * (1 - share) / n)
S = {"stories": len(arts), "stories_with_questions": len({q["id"] for q in Q}), "n_questions": n, "article_answers": n, "store_answers": ke, "store_share": round(share, 4), "se": round(se, 4), "bar_86_per_100_count": math.ceil(0.86 * n - 1e-9),
     "copy_answers": kc, "hard_negative_store": neg, "budget_bytes_per_story": BUDGET, "store_bytes_total": sum(len(v.encode()) for v in store.values())}
json.dump(S, open(OUT, "w"), indent=1); print(json.dumps(S))
