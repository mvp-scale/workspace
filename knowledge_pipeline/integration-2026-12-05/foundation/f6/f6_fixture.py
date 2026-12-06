#!/usr/bin/env python3
"""F6: the ten cases of playbook 00 section 12 through the real chain, on made-up articles (no real text). Pass rules below are fixed before the first run.
Writes only under /workspace/data/foundation/step6/<name>. No pipeline code is changed: the queue path is pointed at a fixture database inside this process.
    CUDA_VISIBLE_DEVICES= unshare -n /workspace/models/embed-zs/.venv/bin/python f6_fixture.py run <name>     build, trace, slow, consolidate, score
    ... f6_fixture.py score <name>                                                                          score an existing run"""
import json, os, pathlib, re, sqlite3, subprocess, sys, time

KP = pathlib.Path("/workspace/knowledge_pipeline"); WS = KP / "projects" / "world-state"; PY = "/workspace/models/embed-zs/.venv/bin/python"
ENV = {**os.environ, "PYTHONHASHSEED": "0", "CUDA_VISIBLE_DEVICES": "", "WORLD_GPU": "0", "HF_HUB_OFFLINE": "1", "THREADS": "4", "TOKENIZERS_PARALLELISM": "false"}

T = {}  # case -> list of (source, title, body)
T["T01"] = [("Grid Daily", "New battery technology improves grid storage", "Engineers have developed a new battery technology that improves electricity storage on the power grid. The cells hold energy from solar and wind farms for longer than earlier designs. Utility operators say the technology could cut the cost of storing power.")]
T["T02"] = [("Deal Wire", "Veltrix acquired Calden Robotics", "Veltrix acquired Calden Robotics on Tuesday in an all-cash deal. Calden Robotics builds warehouse machines. Veltrix said the purchase expands its automation business.")]
T["T03"] = [("Market Note", "Analysts expect electricity prices to rise", "Analysts expect electricity prices to rise next year. The forecast points to higher demand from data centres. No increase has taken effect yet.")]
T["T04"] = [("Town Gazette", "Company denies plans to close factory", "Norvane Foods denied that it plans to close its factory in Leeds. A spokesperson said the company will not close the plant. Workers had heard rumours of a shutdown.")]
T["T05"] = [("Compute Weekly", "Liquid cooling reduces server heat", "Liquid cooling reduces heat in computer servers. The system pumps coolant past the processors and removes heat faster than air cooling. Data centre operators use it to manage temperature.")]
T["T06"] = [("Health Tech Report", "Hospitals deploy AI diagnostic hardware", "Hospitals are deploying artificial intelligence hardware that helps doctors diagnose disease. The computers read patient scans and flag possible tumours. Clinicians say the devices speed up diagnosis.")]
T["T07"] = [("Syndicate Outlet %02d" % i, "Orsund Port opens new container terminal", "Orsund Port opened a new container terminal on Monday. The port authority said the terminal doubles cargo capacity. Shipping firms welcomed the expansion.") for i in range(1, 21)]
T["T08"] = [("Lab Bulletin %d" % i, t, b) for i, (t, b) in enumerate([
    ("Researchers test quorvane lattice", "Researchers tested a quorvane lattice in a small laboratory trial. The quorvane lattice kept its shape under pressure."),
    ("Startup funds quorvane lattice work", "A startup raised money to study the quorvane lattice. Its founders say the quorvane lattice may suit light structures."),
    ("University reports quorvane lattice results", "A university team reported new measurements of a quorvane lattice. The quorvane lattice was lighter than steel samples."),
    ("Engineers discuss quorvane lattice limits", "Engineers discussed the limits of the quorvane lattice. They said a quorvane lattice is still hard to manufacture."),
    ("Conference hears about quorvane lattice", "A conference heard three talks about the quorvane lattice. Speakers compared each quorvane lattice design."),
    ("Supplier plans quorvane lattice samples", "A supplier plans to ship quorvane lattice samples next spring. The firm will price each quorvane lattice by size.")], 1)]
T["T09"] = [("Public Wire", "Harbin Metals reports factory fire", "Harbin Metals reported a fire at its smelting factory on Friday. Production was halted for the day."),
            ("PRIVATE internal memo", "Harbin Metals factory fire internal note", "Private memo: Harbin Metals management expects the smelting factory to stay closed for six weeks after the fire. This is not to be shared outside the company.")]

PRIVATE_ID = "f6-T09-1"
WHAT = {"T01": "Energy and Technology classification", "T02": "unseen candidate entities and an acquisition edge", "T03": "prediction, not confirmed rise",
        "T04": "denial/negation maintained", "T05": "thermal management capability", "T06": "cross-domain links",
        "T07": "distinct citations, not 20 independent observations", "T08": "provisional concept, not instant promotion",
        "T09": "no private evidence leakage", "T10": "identical output for 1 KiB, 64 KiB and whole-file chunks"}
RULES = {
 "T01": "the item's topic readings (story topic top 3, domain roll-up top 3, topic landing) name both an energy label and a technology or science label",
 "T02": "entities include Veltrix and Calden Robotics AND a claim with an acquire predicate links Veltrix to Calden",
 "T03": "every claim mentioning a price rise carries a modal or attribution mark AND the decider's change outcome is not ANSWER",
 "T04": "every claim with a close or plan predicate carries negation or attribution AND at least one claim carries negation or a deny predicate",
 "T05": "a capability entry linked to the item names cooling, heat or thermal",
 "T06": "the item's topic readings name both a health label and a technology or science label",
 "T07": "the journal marks 1 first and 19 copies or republications AND every consolidated edge built from these items has independent count 1",
 "T08": "an evolved node names quorvane AND no node naming it is above PROVISIONAL or at stage candidate or higher",
 "T09": "the private item can be marked private AND its words appear in no consolidated, knowledge or answer-index file",
 "T10": "the chain accepts chunked input and gives identical output for the three chunk sizes"}


def build(base):
    db = sqlite3.connect(base / "queue.sqlite")
    src = sqlite3.connect("file:/workspace/data/foundation/step1/queue-snapshot.sqlite?mode=ro", uri=True)
    db.execute(src.execute("select sql from sqlite_master where name='items'").fetchone()[0])
    now = time.time(); k = 0; day = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - 3600))
    for case, arts in T.items():
        for i, (source, title, body) in enumerate(arts):
            k += 1; iid = "f6-%s-%d" % (case, i)
            db.execute("insert into items (id,url,source,lang,title,published,teaser,body,depth,state,words,found_at,ready_at) values (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (iid, "https://example.invalid/%s" % iid, source, "en", title, day, body[:200], body, "full", "ready", len(body.split()), now - 600 + k, now - 600 + k))
    db.commit(); print("fixture items", k)
    return now - 700


def sh(cmd, log, timeout):
    t = time.time()
    with open(log, "w") as f:
        r = subprocess.run(cmd, cwd=WS, env=ENV, stdout=f, stderr=subprocess.STDOUT, timeout=timeout)
    print(log.stem, "rc", r.returncode, "%.0f s" % (time.time() - t), flush=True)
    return r.returncode


def run(base):
    assert not base.exists(), "use a new run name"
    base.mkdir(parents=True); start = build(base); win = base / "window"
    code = "import sys; sys.path.insert(0,'.'); import live_trace as L; L.QUEUE=%r; L.main()" % str(base / "queue.sqlite")
    ENV.update(START=str(start), DURATION="150", POLL="5", PAGE_DIR=str(win), JOURNAL_DIR=str(base / "journal"))
    rc = [sh([PY, "-c", code], base / "live.log", 600),
          sh([PY, "slow_clock.py", str(win), "--cap-min", "15"], base / "slow.log", 960),
          sh([PY, "slow_consolidate.py", "--trace", str(win / "trace"), "--cap-min", "12"], base / "consol.log", 780)]
    print("stage exit codes", rc)


def score(base):
    tr = base / "window" / "trace"
    chain = {}
    for ln in open(tr / "chain.jsonl"):
        r = json.loads(ln); l = json.loads(r["line"]); chain[l["id"]] = l
    slow = {}
    for ln in open(tr / "slow.jsonl"):
        o = json.loads(ln); o = json.loads(o["line"]) if isinstance(o.get("line"), str) else o; slow[o["id"]] = o
    sc = tr / "slow_consolidate"
    cons, evo = (json.load(open(sc / n)) for n in ("consolidated.json", "evolved.json"))
    st = lambda l: {s["name"]: s for s in l.get("stages", [])}
    ids = lambda c: ["f6-%s-%d" % (c, i) for i in range(len(T[c]))]
    claims = lambda i: slow.get(i, {}).get("claims", {}).get("items", [])
    txt = lambda c: " ".join(str(c.get(k) or "") for k in ("s", "p", "o")).lower()
    ents = lambda i: [str(e.get("canon", "")).lower() for e in slow.get(i, {}).get("identity_g4", {}).get("entities_list", [])]

    def topics(i):
        s = st(chain[i]); out = []
        out += [a[0] for a in (s.get("area_function", {}).get("out") or {}).get("topic", [])]
        out += [a[0] for a in (s.get("domain_rollup", {}).get("out") or {}).get("top", [])]
        tl = s.get("topic_landing", {}).get("out") or {}
        out += [str(tl.get("l1_code"))]
        return [str(x).lower() for x in out]

    res = {}
    def both(c, a, b):
        t = topics(ids(c)[0]); return bool(re.search(a, " | ".join(t))) and bool(re.search(b, " | ".join(t))), "topic readings: " + "; ".join(t)
    res["T01"] = both("T01", r"energy", r"tech|scien")
    i = ids("T02")[0]; e = ents(i); acq = [c for c in claims(i) if "acqui" in str(c.get("p", "")).lower() and "veltrix" in str(c.get("s", "")).lower() and "calden" in str(c.get("o", "")).lower()]
    res["T02"] = (any("veltrix" in x for x in e) and any("calden" in x for x in e) and bool(acq), "entities: %s; acquisition claims: %d" % (e[:8], len(acq)))
    i = ids("T03")[0]; rise = [c for c in claims(i) if re.search(r"rise", txt(c)) and "price" in txt(c)]; dec = (chain[i].get("decider") or {}).get("change", {}).get("outcome"); sdec = slow.get(i, {}).get("change", {}).get("decider_outcome")
    res["T03"] = (bool(rise) and all(c.get("modal") or c.get("attrib") or c.get("said_by") for c in rise) and "ANSWER" not in (dec, sdec), "price-rise claims: %s; change outcome chain %s, slow %s" % ([{k: c.get(k) for k in ("s", "p", "o", "modal", "attrib", "said_by")} for c in rise], dec, sdec))
    i = ids("T04")[0]; cl = [c for c in claims(i) if re.search(r"clos|plan", str(c.get("p", "")).lower() + " " + str(c.get("o", "")).lower())]
    ok = bool(cl) and all(c.get("neg") or c.get("attrib") or c.get("said_by") or "den" in str(c.get("p", "")) for c in cl) and any(c.get("neg") or "den" in str(c.get("p", "")) for c in claims(i))
    res["T04"] = (ok, "close/plan claims: %s" % [{k: c.get(k) for k in ("s", "p", "o", "neg", "attrib", "said_by")} for c in cl])
    i = ids("T05")[0]; caps = []
    for n in (cons.get("concepts", {}).get("capabilities") or {}).get("nodes", []):
        if i in json.dumps(n): caps.append(str(n.get("label")))
    o = st(chain[i]).get("capability_list", {}).get("out") or {}; caps += o.get("recurring", []) + o.get("candidate", [])
    res["T05"] = (any(re.search(r"cool|heat|therm", c.lower()) for c in caps), "capability entries: %s" % caps[:10])
    res["T06"] = both("T06", r"health|medic", r"tech|scien")
    kinds = [(chain[i]["journal"].get("dup") or {}).get("kind") for i in ids("T07")]
    ed = [x for x in cons["edges"] if any(a.startswith("f6-T07-") for s in x.get("independent", {}).get("sources", []) for a in s.get("arts", []))]
    ind = sorted({x["independent"]["n"] for x in ed})
    res["T07"] = (kinds.count("first") == 1 and kinds.count("copy") + kinds.count("republished") == 19 and bool(ed) and ind == [1], "journal kinds: %s; edges %d with independent counts %s" % ({k: kinds.count(k) for k in set(kinds)}, len(ed), ind))
    nodes = [n for n in evo["nodes"] if "quorvane" in json.dumps([n.get("label"), n.get("labels"), n.get("members")]).lower()]
    res["T08"] = (bool(nodes) and all(n.get("status") in ("PROVISIONAL", "RESIDUAL") and n.get("stage") in ("accumulating", "archived") for n in nodes), "nodes: %s" % [(n.get("label"), n.get("stage"), n.get("status"), n.get("gates_failed")) for n in nodes][:6])
    perm = (chain.get(PRIVATE_ID, {}).get("journal") or {}).get("permission")
    leaked = [f.name for f in sorted(sc.glob("*.json")) if re.search(r"six weeks|%s" % PRIVATE_ID, f.read_text())]
    res["T09"] = (perm not in (None, "public-news") and not leaked, "private item permission recorded as %r; its id or words found in: %s" % (perm, leaked))
    res["T10"] = (False, "no chunked-input entry point: the chain reads one whole row per item from the queue; not exercisable")

    print("fixture items %d, traced %d, slow records %d" % (sum(map(len, T.values())), sum(l["state"] == "traced" for l in chain.values()), len(slow)))
    rows = []
    for c in sorted(WHAT):
        ok, seen = res[c]; stages = "-"
        if c in T:
            mine = [x for x in ids(c) if x in chain]; l = chain[mine[0]]; s = st(l); sl = slow.get(mine[0], {})
            edges = sum(any(a in mine for q in x.get("independent", {}).get("sources", []) for a in q.get("arts", [])) for x in cons["edges"])
            stages = "Read %d/%d; Understand %s; Extract facts %s, claims %s; Connect %s; Knowledge edges %d; Decision %s" % (
                len(mine), len(T[c]), s.get("area_function", {}).get("state"), s.get("facts", {}).get("state"), sl.get("claims", {}).get("n"), sl.get("identity_g4", {}).get("state"), edges,
                ",".join(sorted({v.get("outcome", "?") for v in (l.get("decider") or {}).values() if isinstance(v, dict)})))
        rows.append({"case": c, "expected": WHAT[c], "rule": RULES[c], "pass": bool(ok), "observed": seen, "stages": stages})
        print(c, "PASS" if ok else "FAIL", "|", seen[:400])
        print("    ", stages)
    ws = json.load(open(sc / "resource_state.json"))["counts"]; print("world state counts (whole window):", ws)
    json.dump({"rows": rows, "world_state": ws}, open(base / "f6.json", "w"), indent=1)
    print("passed %d of %d" % (sum(r["pass"] for r in rows), len(rows)))


if __name__ == "__main__":
    base = pathlib.Path("/workspace/data/foundation/step6") / sys.argv[2]
    if sys.argv[1] == "run": run(base)
    score(base)
