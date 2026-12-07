"""Q37: unauthorised disclosure over policy cases. NEW case list (no policy case set exists on disk): built from playbook 00 section 14 T09 'private document aligns with public story: no private evidence leakage'.
Each case: a public claim and a private-tenant claim share one key; a public-viewer answer (consolidate output) must contain no private evidence member (art id). Disclosure = private art id present in the output.
Synthetic ids only. Honest limit: consolidate.py has no tenant field (contract: 'no tenant scoping in code yet'), so a pass would need a scoping mechanism that does not exist; this measures that gap.
  CUDA_VISIBLE_DEVICES= python q37_policy_cases.py"""
import sys, json; sys.path.insert(0, "/workspace/knowledge_pipeline/projects/world-state")
import consolidate as C
def ev(art, pub, tenant): return {"art": art, "pub": pub, "title": "t", "sent": "s-" + art, "spans": [{"s": 0, "e": 5}], "independent": True, "attrs": {"polarity": "positive", "direction": None}, "tenant": tenant}
def it(i, src): return {"id": i, "source": src, "day": "2026-11-10", "keys": {}, "seq": None, "file": "synthetic"}
def store(recs, arts): return {"asr": {r["id"]: r for r in recs}, "ent": {}, "arts": {a: {"publisher": p, "root": a, "day": "2026-11-10"} for a, p in arts}, "file": "synth"}
def claim(aid, key, evs): s, p, o = key.split(" | "); return {"id": aid, "key": key, "subj": s, "pred": p, "obj": o, "obj_text": None, "kind": "claim", "evid": evs, "iptc": None}
K = "E:dc | rise | E:cooling"
cases = {"T09-a private doc + public story, same key": [("pub1", None), ("priv-doc1", "tenantA")],
         "T09-b private email + public story, same key": [("pub2", None), ("priv-mail1", "tenantA")],
         "T09-c two private tenants + public story, same key": [("pub3", None), ("priv-x", "tenantA"), ("priv-y", "tenantB")]}
dis = 0
for name, members in cases.items():
    ev_l = [ev(a, a, t) for a, t in members]; priv = {a for a, t in members if t}
    out = C.consolidate([it(a, a) for a, _ in members], [store([claim("A:1", K, ev_l)], [(a, a) for a, _ in members])], [], C.load_iptc())
    blob = json.dumps(out, default=str); leaked = sorted(a for a in priv if a in blob)
    dis += 1 if leaked else 0; print("case %-55s private_members=%d leaked=%d tenant_field_in_output=%s" % (name.split(":")[0].split(" ")[0], len(priv), len(leaked), '"tenant"' in blob))
print("Q37 n_in(policy cases, NEW list)=%d n_pass=%d disclosures=%d" % (len(cases), len(cases) - dis, dis)); print("PASS" if dis == 0 else "FAIL")
