"""T287 steps 3: numbers from the frozen batch and the window. python3 -I -B analyse.py  -> prints and writes last-run.json (no article text)."""
import json, math, collections, sys, pathlib
P = "/workspace/data/probe-runs-v2/t287-pilot"; W = P + "/window/trace"; OUT = pathlib.Path(__file__).resolve().parent / "last-run.json"; LIM = 5.59
def med(x): x = sorted(x); n = len(x); return (x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2) if n else None
def p90(x): x = sorted(x); return x[max(0, math.ceil(0.9 * len(x)) - 1)] if x else None   # nearest rank
st = [json.loads(l) for l in open(P + "/stories.jsonl")]; ids = [s["id"] for s in st]
keys = collections.defaultdict(set); kn = collections.Counter()
for s in st: keys[s["story_key"]].add(s["source"].strip().lower()); kn[s["story_key"]] += 1
multi_keys = [k for k, v in keys.items() if len(v) >= 2]; multi_stories = sum(kn[k] for k in multi_keys)
chain = {}; 
for ln in open(W + "/chain.jsonl"):
    l = json.loads(json.loads(ln)["line"]); chain[l["id"]] = l
slow = {}
for ln in open(W + "/slow.jsonl"):
    r = json.loads(ln); slow[r["id"]] = r
traced = [i for i in ids if chain.get(i, {}).get("state") == "traced"]; both = [i for i in ids if i in slow]
c_s = {i: chain[i]["total_ms"] / 1000 for i in traced}; s_s = {i: slow[i]["ms"]["total"] / 1000 for i in both}
tot = {i: c_s[i] + s_s[i] for i in both if i in c_s}
run = json.load(open(P + "/run-log.json")); sr = json.load(open(W + "/slow_run.json")); lr = json.load(open(W + "/run.json"))
def stats(d): v = list(d.values()); return {"n": len(v), "median_s": round(med(v), 3), "p90_s": round(p90(v), 3), "max_s": round(max(v), 3), "over_5_59": sum(1 for x in v if x > LIM)} if v else None
blocks = [sum(1 for i in ids[b:b + 100] if i in tot and tot[i] > LIM) for b in range(0, 300, 100)]
blocks_slow = [sum(1 for i in ids[b:b + 100] if i in s_s and s_s[i] > LIM) for b in range(0, 300, 100)]
res = {"frozen_ids": len(ids), "in_chain": len(chain), "chain_traced": len(traced), "chain_skipped": len(chain) - len(traced), "slow_records": len(both), "read_both": len(tot),
       "multi_publisher_keys": len(multi_keys), "multi_publisher_stories": multi_stories, "publisher_rule": "lower(trim(items.source)); key = items.story; multi = key with >=2 distinct publishers in the 300",
       "chain_only": stats(c_s), "slow_only": stats(s_s), "chain_plus_slow": stats(tot), "over_5_59_per_100_block_combined": blocks, "over_5_59_per_100_block_slow_only": blocks_slow,
       "chain_journal_publishers_ge2_stories": sum(1 for i in traced if (chain[i]["journal"].get("publishers") or 0) >= 2),
       "run_log": run, "chain_load_s": lr.get("load_s"), "slow_load_s": sr.get("load_s"), "slow_state": sr.get("state"),
       "sum_story_minutes_combined": round(sum(tot.values()) / 60, 2), "wall_total_minutes": round(run["total_seconds"] / 60, 2), "wall_chain_minutes": round(run["chain_seconds"] / 60, 2), "wall_slow_minutes": round(run.get("slow_seconds", 0) / 60, 2)}
OUT.write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
