#!/usr/bin/env python3
"""T210: unseen-name split of Few-NERD test + coarse entity F1 of the v2 model via frozen score_spans.py.
Rule: a test sentence is kept only if none of its gold entity surface strings (tokens joined by one space, case-sensitive,
any fine-type) equals an entity string in the Few-NERD train split (entity = maximal run of equal fine_ner_tag).
Prints counts and scores only. Run: CUDA_VISIBLE_DEVICES= unshare -n python t210_run.py"""
import sys, json, pathlib, collections
import pandas as pd, spacy
from spacy.tokens import DocBin, Doc
sys.path.insert(0, "/workspace/knowledge_pipeline/kit/eval"); import score_spans as SS
W = "/workspace"; OUT = pathlib.Path(W + "/data/foundation/step5/unseen"); OUT.mkdir(exist_ok=True)
v2 = W + "/knowledge_pipeline/projects/world-state/runs/pulse/names_fewnerd_v2/model"
test = W + "/data/foundation/step5/inputs/fewnerd-test.spacy"
def runs(tags):
    out = []; i = 0
    while i < len(tags):
        if tags[i] == 0: i += 1; continue
        j = i
        while j + 1 < len(tags) and tags[j + 1] == tags[i]: j += 1
        out.append((i, j + 1)); i = j + 1
    return out
tr = pd.read_parquet(W + "/data/external/few-nerd/train-00000-of-00001.parquet")
train = set()
for toks, ft in zip(tr.tokens, tr.fine_ner_tags):
    for a, b in runs(list(ft)): train.add(" ".join(toks[a:b]))
print("train entity strings", len(train))
nlp = spacy.load(v2); gold = list(DocBin().from_disk(test).get_docs(nlp.vocab)); print("test docs", len(gold))
keep = []; allspans = 0
for k, d in enumerate(gold):
    es = [" ".join(t.text for t in e) for e in d.ents]; allspans += len(es)
    if es and not any(s in train for s in es): keep.append(k)   # sentences with no gold entity are not kept (no denominator)
print("test gold spans", allspans, "sentences kept", len(keep))
kd = [gold[k] for k in keep]
raw = [Doc(nlp.vocab, words=[t.text for t in d], spaces=[bool(t.whitespace_) for t in d]) for d in kd]
pred = list(nlp.pipe(raw, batch_size=256))
co = lambda l: l.split("-")[0]
def item(i, d): return {"id": "fewnerd-test-%d" % i, "spans": [{"start": e.start_char, "end": e.end_char, "label": co(e.label_)} for e in d.ents]}
ref = {"items": [item(k, d) for k, d in zip(keep, kd)]}; cand = {"items": [item(k, d) for k, d in zip(keep, pred)]}
json.dump(ref, open(OUT / "unseen_ref.json", "w")); json.dump(cand, open(OUT / "unseen_cand.json", "w"))
den = sum(len(i["spans"]) for i in ref["items"]); print("denominator gold spans", den, "pred spans", sum(len(i["spans"]) for i in cand["items"]))
json.dump({"sentences_kept": len(keep), "denominator": den, "train_entity_strings": len(train), "scorer_sha": SS.sha()}, open(OUT / "split_counts.json", "w"))
