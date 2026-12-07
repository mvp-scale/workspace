"""t196_known_check (ledger T196 / I8): counts only, never prints article text.
  python3 t196_known_check.py --log LOG --windowA A --windowB B [--trace-b DIR_OF_B] [--cut SEQ]
Story level: stories of window B whose article is also a story row of window A (known before). Bar: 0 of them shown as new.
  log level: art_first_seen (t196_known) must name A for each. With --trace-b: developments_v0.build and ladder_v0.build run with the log on window B; no member that is known may have shown_new=True, and the ladder known_before.articles_after_cut_shown_new must equal the developments one.
Anchor level: every anchor (assertion row field `anchor`) in A or B: first_seen (order A, B) must be A if the anchor has a row in A, else B. Bar: 100%, denominator = anchors in the two windows.
Exit 0 only when shown_new == 0, anchors correct == anchors total, and both denominators are > 0 (an empty denominator is a FAIL, not a pass)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t196_known as KN

def check(rows, A, B):
    rA = [r for r in rows if r["window"] == A]; rB = [r for r in rows if r["window"] == B]
    storyA = {r["art"] for r in rA if r["kind"] == "story"}; storyB = {r["art"] for r in rB if r["kind"] == "story"}
    known = storyB & storyA; fs = KN.article_first_seen(rows, B, [A])
    shown_new = sum(1 for a in known if fs.get(a) != A)          # known story that the store read does not mark as known
    anc = {}; both = [r for r in rows if r["window"] in (A, B)]
    for r in both:
        if r["kind"] == "assertion" and r.get("anchor"): anc.setdefault(r["anchor"], set()).add(r["window"])
    got = KN.first_seen(both, "anchor", "assertion", order=[A, B])
    ok = sum(1 for k, w in anc.items() if got.get(k) == (A if A in w else B))
    return {"stories_B": len(storyB), "stories_B_known_in_A": len(known), "known_shown_as_new": shown_new, "anchors": len(anc), "anchors_first_seen_correct": ok}

def trace_check(td, log, cut, A, B):
    import developments_v0 as DV, ladder_v0 as LD, sighting_store as SS
    rows = KN.load(log); storyA = {r["art"] for r in rows if r["window"] == A and r["kind"] == "story"}
    r = DV.build(td, None, cut, sighting_log=log); lad = LD.build(td, cut, sighting_log=log)
    ms = [m for d in (r.get("developments") or []) + (r.get("thin") or []) for m in d.get("members") or []]
    bad = sum(1 for m in ms if m["id"] in storyA and m.get("shown_new"))
    return {"window_label_of_trace": SS.window_label(td), "members": len(ms), "members_known_in_A": sum(1 for m in ms if m["id"] in storyA), "known_members_shown_new": bad, "known_members_not_marked": sum(1 for m in ms if m["id"] in storyA and not m.get("known_before")),
            "dev_shown_new_after_cut": (r.get("known_before") or {}).get("articles_after_cut_shown_new"), "ladder_shown_new_after_cut": ((lad.get("known_before") or {}).get("articles_after_cut_shown_new"))}

def main(a):
    g = lambda f: a[a.index(f) + 1] if f in a else None
    log, A, B = g("--log"), g("--windowA"), g("--windowB")
    if not (log and A and B): print(__doc__); return 2
    c = check(KN.load(log), A, B); fail = []
    if c["known_shown_as_new"] != 0: fail.append("known story shown as new")
    if c["stories_B_known_in_A"] == 0: fail.append("story denominator 0")
    if c["anchors"] == 0: fail.append("anchor denominator 0")
    if c["anchors_first_seen_correct"] != c["anchors"]: fail.append("first_seen wrong")
    if g("--trace-b"):
        t = trace_check(g("--trace-b"), log, int(g("--cut")) if g("--cut") else None, A, B); c["trace"] = t
        if t["window_label_of_trace"] != B: fail.append("trace-b folder label %s is not windowB" % t["window_label_of_trace"])
        if t["known_members_shown_new"] != 0: fail.append("developments show a known member as new")
        if t["known_members_not_marked"] != 0: fail.append("developments do not mark a known member as known")
        if t["dev_shown_new_after_cut"] != t["ladder_shown_new_after_cut"]: fail.append("developments and ladder disagree")
    c["verdict"] = "PASS" if not fail else "FAIL: " + "; ".join(fail)
    print(json.dumps(c, sort_keys=True)); return 0 if not fail else 1

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
