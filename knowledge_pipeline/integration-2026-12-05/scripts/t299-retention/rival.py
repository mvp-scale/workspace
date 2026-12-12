"""T299 step 1: same-byte rival on window 107; rival only, no store scoring. Prints counts only.
RULE (written before counting): slot terms = first and last content token of the headline (alphabetic, 4+ chars, not in STOP).
Question = headline with those two terms hidden. Rival = first sentences of the BODY (article text with the leading headline removed), whole sentences while
total UTF-8 bytes <= the bytes of the story's entry in store-D8.json (cut inside the first sentence if it alone is larger). A question is answered if BOTH terms
appear as whole words (case-insensitive) in the rival. Hard negative: story i's question against story j's rival, j drawn by random.Random(299) from the others."""
import json, glob, os, re, random, collections, math
W = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a/*.json"; OUT = "/workspace/data/probe-runs-v2/t299"
STOP = set("this that with from have has had will would could should about after before over under into onto what when where which while their there these those they them than then been being were does did are and the for not but its his her how why who whom also just more most some such only very says said say amid".split())
tok = lambda s: re.findall(r"[A-Za-z][A-Za-z'’-]*", s)
D8 = {x["id"]: len(json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode()) for x in json.load(open("/workspace/data/probe-runs-v2/t289-store/store-D8.json"))}
arts = []
for f in glob.glob(W):
    d = json.load(open(f)); a = d["article_line"]; arts.append((a["id"], a["title"], d["text"], a["source"].strip().lower(), a["journal"]["story_key"]["title"]))
arts.sort()
def body(title, text): return text[len(title):].lstrip(" .\n") if text.startswith(title) else text
FILL = os.environ.get('T299_FILL') == '1'
def rival(text, budget):
    ss = re.split(r"(?<=[.!?])\s+", text.strip()); out = []; used = 0
    for s in ss:
        b = len((s + " ").encode())
        if used + b > budget:
            if not out: out.append(s.encode()[:budget].decode("utf-8", "ignore"))
            break
        out.append(s); used += b
    else: return " ".join(out)
    if FILL and out:  # fill the remaining bytes with the start of the next sentence (cut at a byte limit)
        rem = budget - used - 0
        if rem > 0: out.append(s.encode()[:rem].decode("utf-8", "ignore"))
    return " ".join(out)
def slots(title):
    c = [t.lower() for t in tok(title) if len(t) >= 4 and t.lower() not in STOP]
    return (c[0], c[-1]) if len(set(c)) >= 2 else None
def has(txt, w): return re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", txt, re.I) is not None
Q = []; skipped = 0
for id_, ti, tx, src, key in arts:
    s = slots(ti)
    if not s: skipped += 1; continue
    Q.append({"id": id_, "slots": s, "rival": rival(body(ti, tx), D8[id_]), "rival_with_title": rival(tx, D8[id_]), "budget": D8[id_]})
n = len(Q); rng = random.Random(299)
def stat(k):
    hit = sum(has(q[k], q["slots"][0]) and has(q[k], q["slots"][1]) for q in Q); p = hit / n
    return {"hits": hit, "n": n, "p": round(p, 4), "se": round(math.sqrt(p * (1 - p) / n), 4)}
neg = 0
for q in Q:
    o = rng.choice([x for x in Q if x["id"] != q["id"]]); neg += has(o["rival"], q["slots"][0]) and has(o["rival"], q["slots"][1])
one = lambda i: sum(has(q["rival"], q["slots"][i]) for q in Q)
pub = collections.defaultdict(set)
for id_, ti, tx, src, key in arts: pub[key].add(src)
S = {"articles": len(arts), "skipped_no_two_content_terms": skipped, "n_questions": n, "rival_body_only": stat("rival"), "rival_with_headline_variant": stat("rival_with_title"),
     "first_term_hits": one(0), "last_term_hits": one(1), "hard_negatives_n": n, "hard_negative_hits": neg,
     "store_D8_bytes_total": sum(D8[q["id"]] for q in Q), "rival_bytes_total": sum(len(q["rival"].encode()) for q in Q), "rival_bytes_over_budget": sum(len(q["rival"].encode()) > q["budget"] for q in Q),
     "story_keys": len(pub), "story_keys_with_2plus_publishers": sum(len(v) >= 2 for v in pub.values()), "distinct_sources": len({a[3] for a in arts}), "discordant_d": "not measured (needs store scoring)"}
json.dump(S, open(OUT + "/rival-summary%s.json" % ("-fill" if FILL else "") + "", "w"), indent=1)
json.dump([{"id": q["id"], "slots": q["slots"], "budget": q["budget"], "rival_bytes": len(q["rival"].encode())} for q in Q], open(OUT + "/questions-meta.json", "w"))
print(json.dumps(S, indent=1))
