"""T306 step 2, on a COPY of the check, not live code. A placed span is right when the slice text[start:end] re-lemmatised (spaCy en_core_web_sm, tagger and lemmatiser only, as the pipeline loads it) equals the stored word, or the slice equals it ignoring case. Also checks position: an accepted slice must start and end on a word boundary (no letter or digit just before or after, letters only inside), so a slice cut mid-word or at a wrong place is counted. Counts only; never prints article text.
Usage: CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I lemma_test.py <trace_dir>
Prints: quoted statements in the whole window by the original strict check (facts, places, spans), the strict misses, and how many of those misses the lemma-aware check still counts as misaligned."""
import json, glob, os, sys, spacy
nlp = spacy.load("en_core_web_sm", disable=["ner", "parser"]); d = sys.argv[1]
q = strict_miss = left = 0; by = {}; accepted = bad_bound = 0
def bound(t, s, e): return (s == 0 or not t[s-1].isalnum()) and (e == len(t) or not t[e].isalnum()) and t[s:e].replace(' ', '').isalpha()
for f in sorted(glob.glob(os.path.join(d, 'a', '*.json')), key=lambda p: int(os.path.basename(p)[:-5])):
    a = json.load(open(f)); t = a['text']; sf = a['stages_full']
    for x in sf['facts']['items']:
        q += 1; strict_miss += t[x['s']:x['e']] != x['text']
    for x in sf['place_linker']['items']:
        q += 1; strict_miss += t[x['span'][0]:x['span'][1]] != x['text']
    for x in sf['structure_pack']['placed_spans']:
        q += 1; s, e, w = x['start'], x['end'], x['word']; sl = t[s:e]
        if sl == w: continue
        strict_miss += 1; lem = " ".join(tk.lemma_.lower() for tk in nlp(sl))
        if not (lem == w or sl.casefold() == w.casefold()): left += 1; by[x['hop']] = by.get(x['hop'], 0) + 1
        else:
            accepted += 1; bad_bound += not bound(t, s, e)
print("quoted %d | strict misses %d | still misaligned after the lemma-aware check %d | by hop %s | of the %d accepted, slices NOT on a word boundary: %d" % (q, strict_miss, left, by, accepted, bad_bound))
