"""T320: do the concept words found in stories map to WordNet noun classes? Counts and words only (single words are not article sentences); never prints article text.
Concept words = the 'word' (lemma) of each placed span in stages_full.structure_pack.placed_spans of the saved traces of the given windows.
WordNet: data/ontology_src/wordnet/wordnet/index.noun (lemma, pos, synset_cnt, p_cnt, ptr symbols, sense_cnt, tagsense_cnt, offsets...) and data.noun (offset, lex_filenum, ...). Class = lexicographer file number of the FIRST sense in index.noun order (WordNet orders senses by frequency).
Usage: python3 match.py 108 109"""
import sys, json, glob, collections, random
WN = "/workspace/data/ontology_src/wordnet/wordnet/"
LEX = {3: "noun.Tops", 4: "noun.act", 5: "noun.animal", 6: "noun.artifact", 7: "noun.attribute", 8: "noun.body", 9: "noun.cognition", 10: "noun.communication", 11: "noun.event", 12: "noun.feeling", 13: "noun.food", 14: "noun.group", 15: "noun.location", 16: "noun.motive", 17: "noun.object", 18: "noun.person", 19: "noun.phenomenon", 20: "noun.plant", 21: "noun.possession", 22: "noun.process", 23: "noun.quantity", 24: "noun.relation", 25: "noun.shape", 26: "noun.state", 27: "noun.substance", 28: "noun.time"}
first = {}
for l in open(WN + "index.noun", encoding="utf-8"):
    if l.startswith("  "): continue
    t = l.split(); first[t[0]] = t[-int(t[2])]   # the last synset_cnt fields of the line are the synset offsets; the first of them is the most frequent sense
lex = {}
for l in open(WN + "data.noun", encoding="utf-8"):
    if l.startswith("  "): continue
    t = l.split(); lex[t[0]] = int(t[1])
words = collections.Counter()
for w in sys.argv[1:]:
    for f in glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-%s/trace/a/*.json" % w):
        for x in json.load(open(f))["stages_full"]["structure_pack"]["placed_spans"]: words[x["word"]] += 1
single = [w for w in words if " " not in w]; multi = [w for w in words if " " in w]
def has(w): return w.replace(" ", "_") in first
s_in = [w for w in single if has(w)]; m_in = [w for w in multi if has(w)]
print("windows %s: distinct concept words %d (single-word %d, multi-word %d); placed spans %d" % (",".join(sys.argv[1:]), len(words), len(single), len(multi), sum(words.values())))
print("single-word with a WordNet noun entry: %d of %d = %.1f%% | multi-word with an entry: %d of %d = %.1f%%" % (len(s_in), len(single), 100 * len(s_in) / len(single), len(m_in), len(multi), 100 * len(m_in) / max(1, len(multi))))
cls = collections.Counter(LEX.get(lex.get(first[w.replace(' ', '_')]), "?") for w in s_in)
print("first-sense class of single-word words found (top 10):", cls.most_common(10))
miss = sorted(set(single) - set(s_in)); print("single-word words with NO entry: %d; first 15: %s" % (len(miss), miss[:15]))
random.Random(5).shuffle(s_in); print("sample of 20 (word: first-sense class):", ", ".join("%s: %s" % (w, LEX.get(lex.get(first[w]), "?")) for w in s_in[:20]))
