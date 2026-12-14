"""T326: how often does a small local NLI model flag pairs of lead sentences of one story from different publishers? Counts only; no sentence is printed or saved.
Data: data/probe-runs-v2/t287-pilot/stories.jsonl (frozen 300-story batch; fields story_key, source, body, teaser). Pairs: per story_key with >= 2 distinct sources, the first sentence (>= 40 characters) of each article's body (teaser if no body), one article per source, at most 4 sources per key, all source pairs ordered by source name. Control: the same number of pairs from DIFFERENT story keys (seed 326).
Model: cross-encoder/nli-deberta-v3-xsmall, CPU, same settings as T325. Nothing here is an accuracy: no labels exist.
Usage: CUDA_VISIBLE_DEVICES= THREADS=4 /workspace/models/embed-zs/.venv/bin/python -I count.py"""
import json, re, random, collections, glob, os, itertools, time
S = [json.loads(l) for l in open("/workspace/data/probe-runs-v2/t287-pilot/stories.jsonl", encoding="utf-8")]
def lead(r):
    t = (r.get("body") or r.get("teaser") or "").strip()
    for s in re.split(r"(?<=[.!?])\s+", t):
        s = s.strip()
        if len(s) >= 40: return s[:400]
    return None
bykey = collections.defaultdict(dict)
for r in S:
    l = lead(r)
    if l and r.get("story_key") and r.get("source"): bykey[r["story_key"]].setdefault(r["source"], l)
same = []
for k, d in bykey.items():
    if len(d) >= 2:
        src = sorted(d)[:4]
        for a, b in itertools.combinations(src, 2): same.append((d[a], d[b], k))
keys = [k for k, d in bykey.items() if d]; rnd = random.Random(326); ctrl = []
while len(ctrl) < len(same):
    k1, k2 = rnd.sample(keys, 2); a = rnd.choice(sorted(bykey[k1])); b = rnd.choice(sorted(bykey[k2])); ctrl.append((bykey[k1][a], bykey[k2][b], None))
print("stories %d; story keys with a lead sentence %d; keys with 2 or more publishers %d; same-story pairs %d; control pairs %d" % (len(S), len(bykey), sum(1 for d in bykey.values() if len(d) >= 2), len(same), len(ctrl)))
import torch; from transformers import AutoTokenizer, AutoModelForSequenceClassification
torch.set_num_threads(int(os.environ.get("THREADS", "4"))); snap = glob.glob("/workspace/data/hf/hub/models--cross-encoder--nli-deberta-v3-xsmall/snapshots/*")[0]
tok = AutoTokenizer.from_pretrained(snap); m = AutoModelForSequenceClassification.from_pretrained(snap).eval(); lab = m.config.id2label
def run(pairs):
    out = []
    with torch.no_grad():
        for i in range(0, len(pairs), 32):
            ch = pairs[i:i + 32]; enc = tok([a for a, _, _ in ch], [b for _, b, _ in ch], padding=True, truncation=True, max_length=160, return_tensors="pt")
            out += [lab[int(k)] for k in m(**enc).logits.argmax(-1)]
    return out
t0 = time.time(); ps = run(same); pc = run(ctrl)
for name, p in (("same-story pairs", ps), ("unrelated control pairs", pc)):
    c = collections.Counter(p); n = len(p)
    print("%-24s n=%d | contradiction %d (%.1f%%) | entailment %d (%.1f%%) | neutral %d (%.1f%%)" % (name, n, c["contradiction"], 100 * c["contradiction"] / n, c["entailment"], 100 * c["entailment"] / n, c["neutral"], 100 * c["neutral"] / n))
print("seconds %.0f" % (time.time() - t0))
