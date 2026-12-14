"""T325: contradiction finding on SNLI dev (labelled pairs only, gold_label != '-'). Counts only; no sentence is printed.
(a) three-part rule adapter (negation on exactly one side; rising word on one side and falling on the other, with the UP and DOWN lexicon read from direction_gate.py's source text; different numbers or number words), (b) the local cross-encoder/nli-deberta-v3-xsmall on CPU.
Usage: CUDA_VISIBLE_DEVICES= THREADS=4 /workspace/models/embed-zs/.venv/bin/python -I score.py [rule|model|both]"""
import sys, json, zipfile, re, collections, time, os
mode = sys.argv[1] if len(sys.argv) > 1 else "both"
Z = zipfile.ZipFile("/workspace/data/external/snli-nyu-2451-41728/snli_1.0.zip")
pairs = []
for l in Z.read("snli_1.0/snli_1.0_dev.jsonl").decode("utf-8").splitlines():
    d = json.loads(l)
    if d["gold_label"] != "-": pairs.append((d["sentence1"], d["sentence2"], d["gold_label"]))
src = open("/workspace/knowledge_pipeline/projects/world-state/direction_gate.py", encoding="utf-8").read()
UP = re.compile(re.search(r'^UP = r"(.*)"\s*$', src, re.M).group(1), re.I); DOWN = re.compile(re.search(r'^DOWN = r"(.*)"\s*$', src, re.M).group(1), re.I)
NEG = re.compile(r"\b(?:not|no|never|nobody|nothing|none|nowhere|neither|nor|cannot)\b|n't\b", re.I)
NUMW = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "dozen", "hundred", "thousand"}
def nums(t): return {w.lower() for w in re.findall(r"\b\d+(?:\.\d+)?\b|\b[a-z]+\b", t) if w.isdigit() or re.fullmatch(r"\d+(?:\.\d+)?", w) or w.lower() in NUMW}
def rule(a, b):
    p1 = bool(NEG.search(a)) != bool(NEG.search(b))
    p2 = (bool(UP.search(a)) and bool(DOWN.search(b))) or (bool(DOWN.search(a)) and bool(UP.search(b)))
    na, nb = nums(a), nums(b); p3 = bool(na) and bool(nb) and na != nb
    return p1, p2, p3
gold = [g for _, _, g in pairs]; n = len(pairs); nc = sum(1 for g in gold if g == "contradiction")
print("pairs %d; contradiction %d = %.4f" % (n, nc, nc / n))
if mode in ("rule", "both"):
    parts = collections.Counter(); called = []; tp_by = collections.Counter(); n_by = collections.Counter()
    for a, b, g in pairs:
        r = rule(a, b); called.append(any(r))
        for i, x in enumerate(r):
            if x: n_by[i] += 1; tp_by[i] += (g == "contradiction")
    tp = sum(1 for c, g in zip(called, gold) if c and g == "contradiction"); fp = sum(1 for c, g in zip(called, gold) if c and g != "contradiction"); fn = nc - tp
    P = tp / max(1, tp + fp); R = tp / nc; F = 0 if P + R == 0 else 2 * P * R / (P + R)
    print("RULE: called %d pairs; precision %.3f, recall %.3f, F1 %.3f (chance precision %.3f)" % (tp + fp, P, R, F, nc / n))
    for i, nm in enumerate(("negation on one side", "rising vs falling word", "different numbers")): print("   part %-24s fires on %5d pairs, precision %.3f" % (nm, n_by[i], tp_by[i] / max(1, n_by[i])))
if mode in ("model", "both"):
    import torch; from transformers import AutoTokenizer, AutoModelForSequenceClassification
    torch.set_num_threads(int(os.environ.get("THREADS", "4"))); P0 = "/workspace/data/hf/hub/models--cross-encoder--nli-deberta-v3-xsmall"; snap = __import__("glob").glob(P0 + "/snapshots/*")[0]
    tok = AutoTokenizer.from_pretrained(snap); m = AutoModelForSequenceClassification.from_pretrained(snap).eval(); lab = m.config.id2label; pred = []; t0 = time.time()
    with torch.no_grad():
        for i in range(0, n, 64):
            ch = pairs[i:i + 64]; enc = tok([a for a, _, _ in ch], [b for _, b, _ in ch], padding=True, truncation=True, max_length=128, return_tensors="pt")
            pred += [lab[int(k)] for k in m(**enc).logits.argmax(-1)]
    acc = sum(1 for p, g in zip(pred, gold) if p == g) / n
    tpm = sum(1 for p, g in zip(pred, gold) if p == "contradiction" and g == "contradiction"); fpm = sum(1 for p, g in zip(pred, gold) if p == "contradiction" and g != "contradiction")
    Pm = tpm / max(1, tpm + fpm); Rm = tpm / nc; Fm = 2 * Pm * Rm / (Pm + Rm)
    print("MODEL cross-encoder/nli-deberta-v3-xsmall (CPU, %.0f s): three-label accuracy %.3f; contradiction precision %.3f, recall %.3f, F1 %.3f" % (time.time() - t0, acc, Pm, Rm, Fm))
    print("   label counts predicted:", dict(collections.Counter(pred)))
