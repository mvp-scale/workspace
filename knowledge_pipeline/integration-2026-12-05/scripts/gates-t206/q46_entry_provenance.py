"""Q46: every statement entering Connect carries an item id and a character span. Statement = G4 store claim record (kind claim); an evidence member passes when art is non-empty and it has >=1 span with integer s<e (>=0).
A statement passes when it has >=1 evidence member and every member passes. Prints counts and ids only (no text).
  CUDA_VISIBLE_DEVICES= python q46_entry_provenance.py [--stores <store.jsonl> ...]  (default: runs/g4 store + archive, same inputs as simulation/check-consolidate.py)"""
import sys, os, glob
ROOT = "/workspace/knowledge_pipeline"; sys.path.insert(0, ROOT + "/projects/world-state")
import consolidate as C
a = sys.argv[1:]; paths = a[a.index("--stores") + 1:] if "--stores" in a else [ROOT + "/runs/g4/store.jsonl"] + sorted(glob.glob(ROOT + "/runs/g4/archive/store.jsonl-*"))
def ok_ev(ev):
    sp = ev.get("spans")
    return bool(ev.get("art")) and isinstance(sp, list) and len(sp) > 0 and all(isinstance(x, dict) and isinstance(x.get("s"), int) and isinstance(x.get("e"), int) and 0 <= x["s"] < x["e"] for x in sp)
n = p = 0; ev_n = ev_p = 0; bad = []
for f in paths:
    if not os.path.exists(f): continue
    for aid, r in C.load_g4(f)["asr"].items():
        if r.get("kind") != "claim": continue
        n += 1; evs = r.get("evid") or []; oks = [ok_ev(e) for e in evs]; ev_n += len(oks); ev_p += sum(oks)
        if evs and all(oks): p += 1
        else: bad.append(os.path.basename(f) + ":" + str(aid))
print("Q46 stores=%d n_in(statements)=%d n_pass=%d value=%.4f evidence_members=%d/%d" % (len(paths), n, p, p / n if n else 0, ev_p, ev_n))
print("missing ids (first 10):", bad[:10]); print("PASS" if n and p == n else "FAIL")
