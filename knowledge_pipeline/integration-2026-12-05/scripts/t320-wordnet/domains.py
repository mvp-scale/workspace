"""T323: how many concept words carry a WordNet topic-domain link? Counts and single words only; never prints article text.
Concept words as in match.py (placed-span lemmas of the given windows). index.noun gives each lemma's synset offsets; data.noun gives each synset's pointers; the symbol ';c' is 'domain of synset - TOPIC' (this synset belongs to a topic domain). A word counts for 'any sense' if any of its synsets has a ';c' pointer, for 'first sense' if its first synset has one. The domain name is the first lemma of the target synset.
Usage: python3 domains.py 108 109"""
import sys, json, glob, collections, random
WN = "/workspace/data/ontology_src/wordnet/wordnet/"
offs = {}
for l in open(WN + "index.noun", encoding="utf-8"):
    if l.startswith("  "): continue
    t = l.split(); n = int(t[2]); offs[t[0]] = t[-n:]
ptrs = {}; lem = {}
for l in open(WN + "data.noun", encoding="utf-8"):
    if l.startswith("  "): continue
    a = l.split("|")[0].split(); off = a[0]; wcnt = int(a[3], 16); lem[off] = a[4]   # first word of the synset
    i = 4 + 2 * wcnt; pc = int(a[i]); dom = []
    for k in range(pc):
        sym, tgt = a[i + 1 + 4 * k], a[i + 2 + 4 * k]
        if sym == ";c": dom.append(tgt)
    ptrs[off] = dom
words = collections.Counter()
for w in sys.argv[1:]:
    for f in glob.glob("/workspace/demo/mockups/structure-live/runs-e2e-%s/trace/a/*.json" % w):
        for x in json.load(open(f))["stages_full"]["structure_pack"]["placed_spans"]: words[x["word"]] += 1
single = [w for w in words if " " not in w and w in offs]; allw = [w for w in words if " " not in w]
anyk = [w for w in single if any(ptrs.get(o) for o in offs[w])]; fst = [w for w in single if ptrs.get(offs[w][0])]
dom = collections.Counter(lem[d] for w in anyk for o in offs[w] for d in ptrs.get(o, []))
print("windows %s: single-word concept words %d (with a noun entry %d)" % (",".join(sys.argv[1:]), len(allw), len(single)))
print("topic-domain link in ANY sense: %d of %d = %.1f%% of entries (%.1f%% of all single words) | in the FIRST sense: %d = %.1f%%" % (len(anyk), len(single), 100 * len(anyk) / len(single), 100 * len(anyk) / len(allw), len(fst), 100 * len(fst) / len(single)))
print("top topic domains over the words found:", dom.most_common(10))
random.Random(3).shuffle(anyk); print("sample of 20 (word: domains of its senses):", "; ".join("%s: %s" % (w, ",".join(sorted({lem[d] for o in offs[w] for d in ptrs.get(o, [])}))) for w in anyk[:20]))
