"""PIN: rebuild exact bytes of changed evidence files into data/ledger-pins/; keep a copy only if its sha256 matches the old evidence row. Reads sources only."""
import json, hashlib, subprocess, pathlib
R = pathlib.Path("/workspace"); L = R / "data/ledger-pins"; sha = lambda b: hashlib.sha256(b).hexdigest()
ev = {}
for l in open(R / "ledger/ledger.jsonl"):
    d = json.loads(l)
    if d.get("ev") == "evidence" and d.get("eid"): ev[d["eid"]] = d
res = []
def keep(name, eids, cands):
    want = ev[eids[0]]["sha256"]
    for how, b in cands:
        if sha(b) == want:
            p = L / name
            if not p.exists(): p.write_bytes(b)
            assert sha(p.read_bytes()) == want
            res.append((eids, name, how, want[:12], True)); return
    res.append((eids, name, "no candidate matched", want[:12], False))
blob = lambda h: [("git blob " + h, subprocess.check_output(["git", "-C", str(R), "cat-file", "blob", h]))]
keep("world_service2.E-0015.py", ["E-0015", "E-0020", "E-0053"], blob("a378bc87ff"))
keep("classify.E-0016.py", ["E-0016", "E-0181"], blob("36bfd78c1f"))
keep("engine_reader.E-0434.py", ["E-0434"], blob("dba4848404"))
keep("ev4.E-0474.py", ["E-0474"], blob("61a1468d9b"))
def prefix(src, ns):
    lines = (R / src).read_bytes().splitlines(keepends=True)
    return [(f"first {n} lines of {src}", b"".join(lines[:n])) for n in ns]
keep("clef-q4km.880.E-0017.jsonl", ["E-0017"], prefix("data/newsreader/labels/clef-q4km.jsonl", [880]))
for e in ["E-0107", "E-0148"]: keep(f"label.{e}.log", [e], prefix("data/newsreader/labels/label.log", [48, 63]))
for e in ["E-0231", "E-0232", "E-0233", "E-0240", "E-0241"]: keep(f"tune.{e}.log", [e], prefix("data/clef-tune/tune.log", [75, 76, 82, 98, 105]))
keep("runs.E-0432.jsonl", ["E-0432"], prefix("data/kaggle/runs.jsonl", [8]))
def dumps(o):
    for a in (True, False):
        s = json.dumps(o, indent=1, ensure_ascii=a)
        yield (f"json indent=1 ascii={a}", s.encode()); yield (f"json indent=1 ascii={a} newline", (s + "\n").encode())
def load(p): return json.loads((R / p).read_text())
b = load("data/step1/budget.json")
def drop(top, sub=()):
    for k in top: b.pop(k, None)
    for v in b["per_key"].values():
        for k in sub: v.pop(k, None)
for name, eids, top, sub in [
    ("limit_c", ["E-0102", "E-0103"], ["limit_d"], ["d"]),
    ("morris", ["E-0095"], ["limit_c"], ["c"]),
    ("bootstrap", ["E-0090"], ["morris"], []),
    ("budget_stories", ["E-0076", "E-0077"], ["limit_b", "per_key_b", "bootstrap_rank", "bootstrap_rank_b", "bootstrap_b_summary"], []),
    ("grid", ["E-0065", "E-0068"], ["clef_self", "budget_stories"], ["tolerated_missed_stories", "tolerated_false_stories"])]:
    drop(top, sub); keep(f"budget.{name}.{eids[0]}.json", eids, list(dumps(b)))
f = load("data/suite_final/final.json"); f["topic"]["final"] = 0.8301; f["topic"]["diff [95% CI]"] = [0.0292, 0.0233, 0.0351]
keep("final.E-0418.json", ["E-0418"], list(dumps(f)))
s = (R / "newsreader/bitmob/final_candidates.py").read_text()
keep("final_candidates.E-0420.py", ["E-0420"], [("suite_kaggle7 -> suite_kaggle3", s.replace("suite_kaggle7", "suite_kaggle3").encode()),
    ("suite_kaggle7 -> suite_kaggle3, docstring kept", s.replace('"suite_kaggle7', '"suite_kaggle3').encode())])
c = load("data/topic-test/conditions-features.json")
def strip(o):
    if isinstance(o, dict): return {k: strip(v) for k, v in o.items() if "det*0.2" not in k}
    return o
keep("conditions-features.E-0269.json", ["E-0269"], list(dumps(strip(c))))
for r in res: print("ok " if r[4] else "NO ", ",".join(r[0]), r[1], r[2], r[3])
print(sum(len(r[0]) for r in res if r[4]), "of", sum(len(r[0]) for r in res), "evidence rows recovered")
