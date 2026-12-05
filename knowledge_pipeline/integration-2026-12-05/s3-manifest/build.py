"""S3M (S-0003, C-0011): step-3 sample manifest. Ids and numbers only; no story text, no new labels. CPU, deterministic (seed below).
Run: python3 -I build.py  (writes manifest.tsv and counts.json next to this file)"""
import json, collections, random, pathlib
SEED = 20261205; N_NEG = 300; T = 0.5; VOTE = 0.65
H = pathlib.Path(__file__).resolve().parent; D = "/workspace/data/"
b = json.load(open(D + "step1/budget.json"))
L = [b["limit_b"]["top10"], b["limit_c"]["top10"], b["limit_d"]["top10"], b["limit_c"]["morris_top10"], b["limit_d"]["morris_top10"]]
c = collections.Counter(k for v in L for k in {x[0] for x in v}); K = sorted(k for k, n in c.items() if n >= 2); assert len(K) == 16
lab = {r["id"]: r for r in map(json.loads, open(D + "step2/labels.jsonl"))}
allP = {r["id"]: r["P"] for r in map(json.loads, open(D + "newsreader/labels/clef-q4km.jsonl"))}
S = {r["id"]: r["student_p"] for r in map(json.loads, open("/workspace/knowledge_pipeline/projects/world-state/runs/pulse/eng-c-keystudent/eng_c_oof_scores.jsonl"))}
ids = sorted(lab); assert len(ids) == 880 and set(ids) == set(S); SK = sorted(S[ids[0]]); assert set(SK) <= set(K)
def eng(p, k):
    i = 0; ms = []
    while f"a|{k}|{i}|0" in p: ms.append((p[f"a|{k}|{i}|0"] + p[f"a|{k}|{i}|1"]) / 2); i += 1
    return max(ms)
E = {(i, k): eng(allP[i], k) for i in ids for k in K}
MV = {(i, k): k in lab[i]["keys"] for i in ids for k in K}
EN = {x: E[x] >= VOTE for x in E}
ST = {(i, k) for i in ids for k in SK if S[i][k] >= T}
rank = {(i, k): n + 1 for k in SK for n, i in enumerate(sorted(ids, key=lambda i: (-S[i][k], i)))}
clef = {i for i in ids if any(MV[i, k] or EN[i, k] for k in K)}; stu = {i for i, _ in ST}
pool = sorted((i for i in ids if i not in clef | stu), key=lambda i: (max(S[i].values()), i))
n = len(pool); cut = [0, n // 2, n * 3 // 4, n * 9 // 10, n]; bands = [pool[cut[h]:cut[h + 1]] for h in range(4)]
rng = random.Random(SEED); left = N_NEG; neg = {}; bandinfo = []
for h in (3, 2, 1, 0):                      # equal allocation, top band first; a short band is taken whole and the rest redistributed
    m = min(len(bands[h]), left // (h + 1)); left -= m
    for i in rng.sample(bands[h], m): neg[i] = (h + 1, m / len(bands[h]))
    bandinfo.append({"band": h + 1, "N": len(bands[h]), "n": m, "max_student_p_lo": round(max(S[bands[h][0]].values()), 4), "max_student_p_hi": round(max(S[bands[h][-1]].values()), 4)})
rows = []
for i in ids:
    certain = i in clef | stu
    if not certain and i not in neg: continue
    pi = 1.0 if certain else neg[i][1]
    def row(k, s):
        one = k != "*"
        rows.append([i, k, s, f"{S[i][k]:.6f}" if one and k in SK else (f"{max(S[i].values()):.6f}" if not one else ""),
                     str(rank.get((i, k), "")), f"{E[i, k]:.4f}" if one else f"{max(E[i, q] for q in K):.4f}",
                     str(int(MV[i, k])) if one else "0", str(int(EN[i, k])) if one else "0", "" if certain else str(neg[i][0]), f"{pi:.6f}", f"{1 / pi:.6f}"])
    if certain:
        for k in K:
            if (i, k) in ST: row(k, "student-positive")
            if MV[i, k] and EN[i, k]: row(k, "clef-positive")
            elif MV[i, k] != EN[i, k]: row(k, "rule-disagreement")
    else: row("*", "negative-sample")
head = "story_id key stratum student_p student_rank_in_key clef_engine_p clef_mv clef_engine neg_band story_inclusion_prob story_weight".split()
(H / "manifest.tsv").write_text("".join("\t".join(r) + "\n" for r in [head] + rows))
per = {}
for k in K:
    cl = {i for i in ids if MV[i, k] or EN[i, k]}; st = {i for i, q in ST if q == k}
    per[k] = {"student_pos": len(st) if k in SK else None, "clef_either": len(cl), "clef_both": sum(MV[i, k] and EN[i, k] for i in ids),
              "disagree": sum(MV[i, k] != EN[i, k] for i in ids), "student_or_clef": len(cl | st),
              "student_or_clef_if_top100": len(cl | {i for i in ids if rank.get((i, k), 999) <= 100}),
              "engine_pos_in_all_1736": sum(eng(p, k) >= VOTE for p in allP.values())}
out = {"seed": SEED, "student_threshold": T, "pool_stories": 880, "clef_positive_stories": len(clef), "student_positive_stories": len(stu),
       "student_only_stories": len(stu - clef), "certainty_stories": len(clef | stu), "negative_pool": n, "negative_sample": len(neg), "manifest_stories": len({r[0] for r in rows}),
       "rows": len(rows), "rows_by_stratum": collections.Counter(r[2] for r in rows), "bands": bandinfo,
       "keys_ge_100_student_or_clef": sum(v["student_or_clef"] >= 100 for v in per.values()),
       "keys_ge_100_if_top100": sum(v["student_or_clef_if_top100"] >= 100 for v in per.values()),
       "stories_if_top100": len(clef | {i for (i, k), r in rank.items() if r <= 100}), "per_key": per}
json.dump(out, open(H / "counts.json", "w"), indent=1); print(json.dumps(out))
