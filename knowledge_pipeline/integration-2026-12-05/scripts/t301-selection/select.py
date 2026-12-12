"""T301 step 2a: build store-E.json by RULE.md. Builds only; no scoring, no question lists read.
Run: CUDA_VISIBLE_DEVICES= venv-python -I -B select.py   Writes /workspace/data/probe-runs-v2/t301/store-E.json and store-E-summary.json (counts and bytes only)."""
import json, glob, re
W = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a/*.json"; OUT = "/workspace/data/probe-runs-v2/t301"
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); B = lambda o: len(J(o).encode("utf-8"))
D8 = {x["id"]: B(x) for x in json.load(open("/workspace/data/probe-runs-v2/t289-store/store-D8.json"))}
def ntok(s):
    ws = s.split(); seen = set()
    for i, w in enumerate(ws):
        w = w.lstrip("\"'([“‘")
        if re.search(r"\d", w): t = w.strip(".,;:!?()\"'’“”")
        else:
            m = re.match(r"[A-Z][a-z]{2,}", w); t = m.group() if m and i > 0 and not re.match(r"[A-Z][a-z]{2,}[A-Za-z]", w) else None
        if t: seen.add(t.lower())
    return len(seen)
arts = []
for f in glob.glob(W):
    d = json.load(open(f)); a = d["article_line"]; arts.append((a["id"], a["title"], d["text"]))
arts.sort(); out = []; stats = {"sent1_cut": 0, "over_budget": 0}
for id_, ti, tx in arts:
    base = len(tx) - len(tx[len(ti):].lstrip(" .\n")) if tx.startswith(ti) else 0
    body = tx[base:]; budget = D8[id_]; ss = [(base + m.start(), base + m.end()) for m in re.finditer(r"\S.*?(?:[.!?](?=\s)|$)", body, re.S)]
    # sentence spans: from first non-space to sentence end (. ! ? before whitespace) or end of text
    if not ss: out.append({"id": id_, "sents": []}); continue
    el = lambda s, e: [s, e, tx[s:e]]
    kept = {0: ss[0]}
    entry = lambda ks: {"id": id_, "sents": [el(*ss[i]) if i not in (0,) or True else None for i in sorted(ks)]}
    s0, e0 = ss[0]
    while B({"id": id_, "sents": [el(s0, e0)]}) > budget and e0 > s0 + 1: e0 -= 1; stats["sent1_cut"] += (e0 == ss[0][1] - 1)
    kept = {0: (s0, e0)}
    def total(k): return B({"id": id_, "sents": [el(*k[i]) for i in sorted(k)]})
    rank = sorted(range(1, len(ss)), key=lambda i: (-ntok(tx[ss[i][0]:ss[i][1]]) / len(J(el(*ss[i])).encode("utf-8")), i))
    for i in rank:
        t = dict(kept); t[i] = ss[i]
        if total(t) <= budget: kept = t
    out.append({"id": id_, "sents": [el(*kept[i]) for i in sorted(kept)]})
    stats["over_budget"] += total(kept) > budget
for x in out: assert all(tx_[s:e] == q for tx_ in [dict((a[0], a[2]) for a in arts)[x["id"]]] for s, e, q in x["sents"])
txt = J(out); open(OUT + "/store-E.json", "w", encoding="utf-8").write(txt)
S = {"articles": len(out), "bytes_store_E_json": len(txt.encode("utf-8")), "bytes_old_D8_json": sum(D8.values()), "per_entry_bytes_sum": sum(B(x) for x in out), "sentences_kept": sum(len(x["sents"]) for x in out), **stats}
json.dump(S, open(OUT + "/store-E-summary.json", "w"), indent=1); print(json.dumps(S, indent=1))
