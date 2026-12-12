"""T301 step 2b: score store-E.json ONCE on (a) the 142 body-fact questions of questions.py and (b) the 53 headline-slot questions of t299 rival.py. Rule, questions and copy reused by exec, unchanged. Counts only."""
import json, os, re, random, math
os.environ["T299_FILL"] = "1"; H = "/workspace/knowledge_pipeline/integration-2026-12-05/scripts/"
n1 = {"__file__": H + "t301-selection/questions.py"}; exec(open(H + "t301-selection/questions.py").read().split("json.dump(S, open(OUT")[0], n1)
n2 = {"__file__": H + "t299-retention/rival.py"}; exec(open(H + "t299-retention/rival.py").read().split("Q = []; skipped = 0")[0], n2)
E = {x["id"]: " ".join(q for _, _, q in x["sents"]) for x in json.load(open("/workspace/data/probe-runs-v2/t301/store-E.json"))}
Q, has, ids, texts = n1["Q"], n1["has"], n1["ids"], n1["texts"]; n = len(Q); se = lambda k, m: round(math.sqrt(k / m * (1 - k / m) / m), 4)
ke = [has(E[q["id"]], q["c"]) for q in Q]; kc = [has(q["rival"], q["c"]) for q in Q]; ks = [has(q["store"], q["c"]) for q in Q]
rng = random.Random(301); neg = 0
for q in Q:
    o = rng.choice([i for i in ids if i != q["id"]]); neg += has(E[o], q["c"])
A = {"n": n, "E": {"k": sum(ke), "share": round(sum(ke) / n, 4), "se": se(sum(ke), n)}, "copy_k": sum(kc), "old_store_k": sum(ks), "bar": 122, "bar_met": sum(ke) >= 122, "hard_neg_E": neg,
     "E_vs_copy": {"both": sum(a and b for a, b in zip(ke, kc)), "E_only": sum(a and not b for a, b in zip(ke, kc)), "copy_only": sum(b and not a for a, b in zip(ke, kc)), "neither": sum(not a and not b for a, b in zip(ke, kc))}}
A["E_vs_copy"]["discordant"] = A["E_vs_copy"]["E_only"] + A["E_vs_copy"]["copy_only"]
slots, has2, rival, body, D8, arts = (n2[k] for k in ("slots", "has", "rival", "body", "D8", "arts"))
stext = n1["stext"]; store = n1["store"]; R = []
for id_, ti, tx, s_, k in arts:
    s = slots(ti)
    if s: R.append((s, E[id_], rival(body(ti, tx), D8[id_]), stext(store[id_])))
m = len(R); both = lambda t, s: has2(t, s[0]) and has2(t, s[1]); re_ = sum(both(e, s) for s, e, c, o in R)
B = {"n": m, "E": {"k": re_, "share": round(re_ / m, 4), "se": se(re_, m)}, "copy_k": sum(both(c, s) for s, e, c, o in R), "old_store_k": sum(both(o, s) for s, e, c, o in R)}
S = {"a_body_fact": A, "b_headline_slot": B, "bytes_store_E_json": os.path.getsize("/workspace/data/probe-runs-v2/t301/store-E.json"), "cap_bytes": 69310}
json.dump(S, open("/workspace/data/probe-runs-v2/t301/store-E-score.json", "w"), indent=1); print(json.dumps(S, indent=1))
