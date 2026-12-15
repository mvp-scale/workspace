"""T341 diagnostic (read-only): why EVERY unfiled noun term stays unfiled, over the 65 saved stories (no 80-word cap). CPU, no hosted calls, no article text printed or stored (single words only).
Terms are re-extracted and placed exactly as PackView.view does: nlp(text[:12000]), pack.terms(doc), pack.place(w); unfiled = place() returns nothing.
Cause list, fixed before counting (same definitions as T336; one per word, checked in this order):
 a  single word, not in WordNet nouns (and not an IPTC label)
 b  multiword phrase whose head (last word) also has no placement
 b2 multiword phrase whose head word does place (the phrase itself is never tried against its head)
 d2 single word in WordNet; a route exists in its first 3 senses but only >1 hypernym step up (hop limit is 1 step)
 d1 single word in WordNet; a route (synonym or 1 step up) exists only in a sense beyond the first 3 (sense cap is 3)
 d3 route exists only in a later sense AND more than 1 step up (both limits)
 c  single word in WordNet; no tree entry reachable by synonym or any ancestor in any sense
 e  other (place() actually returns something now, or anything unexplained; does not count as named)"""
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
nlp = spacy.load("en_core_web_sm"); P = Pack(nlp); S = 3
tot = {"stories": 0, "terms": 0, "placed": 0, "unfiled": 0}; stored = {"n_terms": 0, "n_placed": 0, "unfiled": 0, "stored_list_words": 0}
words = []; diff_stored_now_placed = 0; diff_new_unfiled_not_in_stored_uncapped = 0; diff_new_unfiled_in_capped = 0; story_term_mismatch = 0
for f in sorted(glob.glob(D)):
    d = json.load(open(f)); sp = find(d, "structure_pack"); text = d["text"]
    if not sp: continue
    sp = sp.get("out", sp) if "unplaced" not in sp else sp
    doc = nlp(text[:12000]); terms = list(P.terms(doc)); unf = [w for w in terms if not P.place(w)]
    tot["stories"] += 1; tot["terms"] += len(terms); tot["placed"] += len(terms) - len(unf); tot["unfiled"] += len(unf); words += unf
    stored["n_terms"] += sp["n_terms"]; stored["n_placed"] += sp["n_placed"]; stored["unfiled"] += sp["n_terms"] - sp["n_placed"]
    old = sp.get("unplaced", []); stored["stored_list_words"] += len(old)
    if len(terms) != sp["n_terms"] or len(terms) - len(unf) != sp["n_placed"]: story_term_mismatch += 1
    so, sn = set(old), set(unf)
    diff_stored_now_placed += len(so - sn)
    for w in sn - so:
        if len(old) < 80: diff_new_unfiled_not_in_stored_uncapped += 1   # list not truncated, so absence means the status differs
        else: diff_new_unfiled_in_capped += 1                              # list was cut at the cap, absence is not a difference
print("TOTALS rerun   terms/placed/unfiled:", tot["terms"], tot["placed"], tot["unfiled"], "stories", tot["stories"])
print("TOTALS stored  terms/placed/unfiled:", stored["n_terms"], stored["n_placed"], stored["unfiled"], "(stored word list holds", stored["stored_list_words"], ")")
print("stories whose term or placed count differs from stored:", story_term_mismatch)
print("status differences vs stored lists: stored-unfiled now placed =", diff_stored_now_placed, "; now unfiled but missing from an uncut stored list =", diff_new_unfiled_not_in_stored_uncapped, "; (now unfiled, absent from a list cut at 80, unjudgeable =", diff_new_unfiled_in_capped, ")")
def routes(term, nsen, depth):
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
sheet = {"totals_rerun": tot, "totals_stored": stored, "stories_count_mismatch": story_term_mismatch,
         "status_diff_vs_stored_lists": {"stored_unfiled_now_placed": diff_stored_now_placed, "now_unfiled_missing_from_uncut_stored_list": diff_new_unfiled_not_in_stored_uncapped, "unjudgeable_cut_at_80": diff_new_unfiled_in_capped},
         "cause_list_fixed_before_counting": names, "causes": table, "share_named": round(named / n, 4) if n else None,
         "ranked_fixes": [{"cause": t["cause"], "max_placeable_share_of_unfiled": t["share"]} for t in sorted(table, key=lambda t: -t["count"])],
         "note": "all unfiled words, no cap; share is the most a fix for that cause could place (upper bound; placed words may still be outside the article topic)"}
json.dump(sheet, open("/workspace/data/probe-runs-v2/t341/sheet.json", "w"), indent=1)
for t in table: print(t["cause"], t["count"], t["share"], t["examples"])
print("share named", sheet["share_named"])
print("ranked fixes:", [(x["cause"], x["max_placeable_share_of_unfiled"]) for x in sheet["ranked_fixes"]])
