"""T336 diagnostic (read-only): why noun terms stay unplaced on the IPTC tree. CPU, no hosted calls, no article text printed or stored (single words only).
Pack.place (structure_pack.py) tries: exact = term equals an IPTC label (lemmatised); side = a synonym of the term's FIRST 3 WordNet senses equals an IPTC label;
up = a word of ONE direct hypernym synset (of those first 3 senses) equals an IPTC label. Retired IPTC topics are excluded from the index.
Cause list, fixed before counting (one per word, checked in this order):
 a  single word, not in WordNet nouns (and not an IPTC label)
 b  multiword phrase whose head (last word) also has no placement
 b2 multiword phrase whose head word does place (the phrase itself is never tried against its head)
 d2 single word in WordNet; a route exists in its first 3 senses but only >1 hypernym step up (hop limit is 1 step)
 d1 single word in WordNet; a route (synonym or 1 step up) exists only in a sense beyond the first 3 (sense cap is 3)
 d3 route exists only in a later sense AND more than 1 step up (both limits)
 c  single word in WordNet; no tree entry reachable by synonym or any ancestor in any sense
 e  other (place() actually returns something now, or anything unexplained)"""
import sys, os, json, glob, collections
os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, "/workspace/knowledge_pipeline/projects/world-state")
import spacy
from structure_pack import Pack
D = "/workspace/demo/mockups/structure-live/runs-e2e-109/trace/a/*.json"
def find(o, k):
    if isinstance(o, dict):
        if k in o and isinstance(o[k], dict): return o[k]
        for v in o.values():
            r = find(v, k)
            if r is not None: return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, k)
            if r is not None: return r
tot = {"stories": 0, "n_terms": 0, "n_placed": 0}; words = []
for f in sorted(glob.glob(D)):
    r = find(json.load(open(f)), "structure_pack")
    if not r: continue
    r = r.get("out", r) if "unplaced" not in r else r
    tot["stories"] += 1; tot["n_terms"] += r["n_terms"]; tot["n_placed"] += r["n_placed"]; words += r.get("unplaced", [])
tot["stored_unplaced"] = len(words); tot["unplaced_total"] = tot["n_terms"] - tot["n_placed"]; tot["truncated_by_80_cap"] = tot["unplaced_total"] - len(words)
nlp = spacy.load("en_core_web_sm"); P = Pack(nlp); S = 3
def routes(term, nsen, depth):
    """any IPTC entry reachable by synonym (depth 0) or hypernyms up to `depth` steps, in the first nsen senses"""
    for o in P.lem.get(term, [])[:nsen]:
        for w in P.syn[o][0]:
            if P.idx.get(P.norm(w)): return True
        fr = [o]
        for _ in range(depth):
            fr = [h for x in fr for h in P.syn[x][1]]
            for h in fr:
                for w in P.syn[h][0]:
                    if P.idx.get(P.norm(w)): return True
    return False
def cause(w):
    if P.place(w): return "e"
    if " " in w:
        return "b2" if P.place(w.split()[-1]) else "b"
    if w not in P.lem: return "a"
    if routes(w, S, 1) or routes(w, 99, 1) and False: return "e"
    d_first = routes(w, S, 12); d_all = routes(w, 99, 1); d_both = routes(w, 99, 12)
    if d_first: return "d2"
    if d_all: return "d1"
    if d_both: return "d3"
    return "c"
cs = collections.defaultdict(list)
for w in words: cs[cause(w)].append(w)
names = {"a": "single word not in WordNet nouns", "b": "multiword phrase, head word also unplaced", "b2": "multiword phrase, head word places (phrase never tried on head)", "d2": "WordNet route exists only more than 1 hypernym step up (hop limit 1)", "d1": "WordNet route exists only in a sense beyond the first 3 (sense cap 3)", "d3": "route only in a later sense and more than 1 step up", "c": "in WordNet, no tree entry reachable at any depth or sense", "e": "other"}
n = len(words); table = []
for k in ["a", "b", "b2", "d2", "d1", "d3", "c", "e"]:
    L = cs.get(k, []); table.append({"cause": k, "meaning": names[k], "count": len(L), "share": round(len(L) / n, 4) if n else None, "examples": sorted(set(L))[:5]})
named = sum(t["count"] for t in table if t["cause"] != "e")
sheet = {"totals": tot, "cause_list_fixed_before_counting": names, "causes": table, "share_named": round(named / n, 4) if n else None,
         "ranked_fixes": [{"cause": t["cause"], "max_placeable_share_of_unplaced": t["share"]} for t in sorted(table, key=lambda t: -t["count"])],
         "note": "cap: place() takes first 3 senses, exact/side/one-hop-up only; share is the most a fix for that cause could place (upper bound; placed words may still be outside the article topic)"}
json.dump(sheet, open("/workspace/data/probe-runs-v2/t336/sheet.json", "w"), indent=1)
print(tot)
for t in table: print(t["cause"], t["count"], t["share"], t["examples"])
print("share named", sheet["share_named"])
