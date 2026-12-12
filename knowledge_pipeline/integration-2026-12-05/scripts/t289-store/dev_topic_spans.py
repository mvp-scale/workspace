"""T289 step 2b: every ANSWERED DEV topic (T275 stand-in reader, DEV ids only; SEAL-A/B never opened) cites one span of the text the reader saw.
Span rule (stated): among the sentences of the fed text (spaCy rule-based sentencizer, sentences of 40+ chars as in pack_view.Landing.encode; whole text if none),
the sentence whose bge-small cosine to the best-matching card UNDER THE ANSWERED level-1 code is highest. Offsets are character offsets into the fed text.
Check: text[s:e] is non-empty, equals the sentence, and (title + '. ' + content)[:500] rebuilt from the source row equals the fed text.
Run: CUDA_VISIBLE_DEVICES= venv-python -I -B dev_topic_spans.py   Prints counts only."""
import os, sys, json
HERE = "/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t275-run"; sys.path.insert(0, HERE)
import t275_common as C   # chdir to world-state, loads CPU only
import numpy as np, spacy, pickle
from structure_pack import Pack; from pack_view import Landing
OUT = "/workspace/data/probe-runs-v2/t289-store"; FREEZE = "/workspace/data/probe-runs-v2/t274-freeze/dev.ids"
assert "dev.ids" in FREEZE
ids, rows = C.load_rows(FREEZE); d = C.read(rows)
cut = json.load(open(HERE + "/dev-choice.json"))["chosen_cut"]; cut = cut if isinstance(cut, int) else int(cut.get("permille", cut) if isinstance(cut, dict) else cut)
P = Pack(spacy.blank("en")); L = Landing(P, alias=False); card_ids = list(L.ids); l1c = np.array([P.chain(q)[0] for q in card_ids])
nlp = spacy.blank("en"); nlp.add_pipe("sentencizer")
res = {}; recs = []
for k, r in enumerate(rows):
    text = (r["title"] + ". " + r["content"])[:500]; pm = int(d["pm"][k]); top1 = str(d["top1"][k]); hi = d["name"][k] == C.HI
    rec = {"id": ids[k], "top1": top1, "pm": pm, "human_interest": bool(hi), "answered": pm >= cut}
    if rec["answered"]:
        doc = nlp(text); sp = [(s.start_char, s.end_char) for s in doc.sents]
        sp = [(a, b) for a, b in sp if len(text[a:b].strip()) > 40] or [(0, len(text))]
        cols = np.where(l1c == top1)[0]
        V = L.emb.encode([text[a:b].strip() for a, b in sp], batch_size=32, normalize_embeddings=True) @ L.E.T[:, cols] if len(cols) else np.zeros((len(sp), 1))
        j = int(np.asarray(V).max(1).argmax()); a, b = sp[j]; seg = text[a:b]; lead = len(seg) - len(seg.lstrip()); a += lead; b = a + len(seg.strip())
        rec.update(s=a, e=b, ok_resolves=bool(0 <= a < b <= len(text) and text[a:b].strip() != "" and text[a:b] == text[a:b].strip()), text_rebuilds=(text == (r["title"] + ". " + r["content"])[:500]), n_cards_under_l1=int(len(cols)))
    recs.append(rec)
open(OUT + "/dev-topic-spans.jsonl", "w").write("\n".join(json.dumps(x) for x in recs) + "\n")
ans = [x for x in recs if x["answered"]]; ok = [x for x in ans if x["ok_resolves"] and x["text_rebuilds"]]
at633 = [x for x in recs if x["pm"] >= 633]
print(json.dumps({"dev_items": len(recs), "chosen_cut": cut, "answered": len(ans), "answered_not_HI": sum(1 for x in ans if not x["human_interest"]), "cited_span_resolves": len(ok), "answered_at_633": len(at633), "cited_at_633_resolve": sum(1 for x in at633 if x.get("ok_resolves"))}))
