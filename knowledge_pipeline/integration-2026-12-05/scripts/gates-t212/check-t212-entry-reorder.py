"""T212 Q47 + reorder check on one window trace folder. Prints counts, ids, pass/fail only (no article text).
Q47: every evidence member (row in development.know[*].evidence) carries its source statement (non-empty quote), publisher and an article_id that is a member of that development; denominator = evidence members.
Reorder: build() once in file order and with N shuffled arrival orders (shuffle_seed); report development ids, members equal, id collisions (duplicate ids inside one build). Denominator = development ids (developments + thin).
  python3 check-t212-entry-reorder.py [trace dir] [seeds]   CPU only, no model, no network. Reads developments_v0 only; edits nothing."""
import os, sys
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
WS = "/workspace/knowledge_pipeline/projects/world-state"; sys.path.insert(0, WS)
import developments_v0 as DV
td = sys.argv[1] if len(sys.argv) > 1 else "/workspace/demo/mockups/structure-live/runs-e2e-104/trace"
seeds = [int(x) for x in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["1", "2", "3"])]
os.chdir(WS)
base = DV.build(td)
if not base.get("exists"): print("FAIL no build", base.get("why")); sys.exit(1)
devs = (base.get("developments") or []) + (base.get("thin") or [])
n = ok = 0; bad_dev = set(); bad_kinds = {"no_quote": 0, "no_pub": 0, "art_not_member": 0}; n_know = 0
for d in devs:
    mem = {m["id"] for m in d["members"]}
    for k in d.get("know") or []:
        n_know += 1
        for r in k.get("evidence") or []:
            n += 1; good = True
            if not (isinstance(r.get("quote"), str) and r["quote"].strip()): bad_kinds["no_quote"] += 1; good = False
            if not r.get("publisher"): bad_kinds["no_pub"] += 1; good = False
            if r.get("article_id") not in mem: bad_kinds["art_not_member"] += 1; good = False
            if good: ok += 1
            else: bad_dev.add(d["id"])
print("window", td); print("developments", len(base.get("developments") or []), "thin", len(base.get("thin") or []), "assertions(know)", n_know)
print("Q47 n_in(evidence members)=%d n_pass=%d value=%.4f misses=%s bad_dev_ids=%s -> %s" % (n, ok, ok / n if n else 0, bad_kinds, sorted(bad_dev), "PASS" if n and ok == n else "FAIL"))
ids0 = [d["id"] for d in devs]; m0 = DV.members_of(base)
print("reorder base ids", len(ids0), "unique", len(set(ids0)), "collisions", len(ids0) - len(set(ids0)))
tot = same = coll = 0
for s in seeds:
    r = DV.build(td, shuffle_seed=s); ds = (r.get("developments") or []) + (r.get("thin") or []); ids = [d["id"] for d in ds]; m = DV.members_of(r)
    c = len(ids) - len(set(ids)); stable = [i for i in m0 if set(m.get(i) or []) == set(m0[i])]
    tot += len(m0); same += len(stable); coll += c
    print("seed %d ids %d stable_id_and_members %d of %d id_only_in_both %d collisions %d" % (s, len(ids), len(stable), len(m0), len(set(m0) & set(m)), c))
print("REORDER n_in(development ids x seeds)=%d n_stable=%d value=%.4f collisions=%d -> collisions %s (no pass bar for stability, reported)" % (tot, same, same / tot if tot else 0, coll, "0 OK" if coll == 0 else "NONZERO"))
