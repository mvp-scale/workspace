"""T299 step 2: score store-D8.json on the same 53 questions (rule and code of rival.py unchanged: same slots, same whole-word test, same negative draw random.Random(299)).
Store text per story = s, p, o of each kept claim + quote text of the kept sentences. Rival = fill variant (as step 1 primary). Counts only."""
import json, glob, re, random, math
W = "/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a/*.json"; OUT = "/workspace/data/probe-runs-v2/t299"
src = open(__file__.rsplit("/", 1)[0] + "/rival.py").read()
# reuse rival.py's definitions verbatim (everything before the question loop), with the fill variant on
ns = {"__file__": "rival.py"}; import os; os.environ["T299_FILL"] = "1"
exec(src.split("Q = []; skipped = 0")[0], ns)
arts, rival, slots, has, body, D8 = ns["arts"], ns["rival"], ns["slots"], ns["has"], ns["body"], ns["D8"]
store = {x["id"]: x for x in json.load(open("/workspace/data/probe-runs-v2/t289-store/store-D8.json"))}
def stext(x): return " ".join([q for _, _, q in x["sents"]] + [t for r in x["claims"] for t in r[1:4] if t])
Q = []
for id_, ti, tx, s_, k in arts:
    s = slots(ti)
    if s: Q.append({"id": id_, "slots": s, "rival": rival(body(ti, tx), D8[id_]), "store": stext(store[id_])})
n = len(Q); both = lambda t, s: has(t, s[0]) and has(t, s[1])
r = [both(q["rival"], q["slots"]) for q in Q]; st = [both(q["store"], q["slots"]) for q in Q]
rng = random.Random(299); nr = ns_ = 0
for q in Q:
    o = rng.choice([x for x in Q if x["id"] != q["id"]]); nr += both(o["rival"], q["slots"]); ns_ += both(o["store"], q["slots"])
p = sum(st) / n; pr = sum(r) / n
S = {"n": n, "store_hits": sum(st), "store_p": round(p, 4), "store_se": round(math.sqrt(p * (1 - p) / n), 4), "rival_hits": sum(r), "rival_p": round(pr, 4),
     "both": sum(a and b for a, b in zip(st, r)), "store_only": sum(a and not b for a, b in zip(st, r)), "rival_only": sum(b and not a for a, b in zip(st, r)), "neither": sum(not a and not b for a, b in zip(st, r)),
     "discordant": sum(a != b for a, b in zip(st, r)), "d_share": round(sum(a != b for a, b in zip(st, r)) / n, 4),
     "hard_negative_hits_store": ns_, "hard_negative_hits_rival": nr, "bar_37_of_53_met": sum(st) >= 37,
     "store_text_bytes_total": sum(len(q["store"].encode()) for q in Q), "store_D8_json_bytes_total": sum(D8[q["id"]] for q in Q), "multi_publisher_articles": 0}
json.dump(S, open(OUT + "/store-score.json", "w"), indent=1); print(json.dumps(S, indent=1))
