#!/usr/bin/env python3
"""Pick the next item from queue.yaml (read only; writes nothing).
    python3 next_item.py              -> the next item to start, or why there is none
    python3 next_item.py --all        -> every startable item in queue order
    python3 next_item.py --summary    -> counts by state and by needs type; main-phase items still open
    python3 next_item.py --ledger-state T184   -> last state line of a research-ledger task (task/start/step/block/done/drop)
    python3 next_item.py --check B3   -> run that item's check with KP, WS, NEW, NI, LED set; prints PASS/FAIL, exit code = check's
Startable = state 'ready', or state 'provisional' with a settled_by DECISION-LAYER note id; every depends_on item is
in a finished state (done, failed-stands, packet-ready). For ask and housekeeping items a 'parked' dependency also
counts as finished, so one parked analysis cannot block the batched asks and the main-phase report (review 2026-12-05).
gate:* items are never startable."""
import datetime, json, os, pathlib, subprocess, sys
import yaml

HERE = pathlib.Path(__file__).resolve().parent
KP = HERE.parent
LEDGER = KP / ".ledger" / "ledger.jsonl"
FINISHED = {"done", "failed-stands", "packet-ready"}
TERMINAL_FOR_WRAPUP = FINISHED | {"parked"}
WRAPUP_KINDS = {"ask", "housekeeping"}


def load():
    q = yaml.safe_load((HERE / "queue.yaml").read_text())
    return q["items"]


def startable(items):
    by = {i["id"]: i for i in items}
    out = []
    for i in items:
        st, needs = i.get("state"), str(i.get("needs", "none"))
        if needs.startswith("gate:"):
            continue
        nb = i.get("not_before")
        if nb and str(nb) > datetime.date.today().isoformat():
            continue
        if st == "ready" or (st == "provisional" and i.get("settled_by")):
            deps = i.get("depends_on") or []
            missing = [d for d in deps if d not in by]
            if missing:
                print(f"!! {i['id']} depends on unknown ids {missing}", file=sys.stderr); continue
            ok = TERMINAL_FOR_WRAPUP if i.get("kind") in WRAPUP_KINDS else FINISHED
            if all(by[d].get("state") in ok for d in deps):
                out.append(i)
    return out


def ledger_state(task):
    last = "absent"
    for line in LEDGER.open():
        r = json.loads(line)
        if r.get("task") == task and r.get("kind") in ("task", "start", "step", "block", "done", "drop"):
            last = r["kind"]
    return last


def run_check(items, iid):
    by = {i["id"]: i for i in items}
    if iid not in by:
        print(f"unknown id {iid}"); return 2
    env = dict(os.environ, KP=str(KP), WS=str(KP / "projects" / "world-state"), NEW=str(HERE),
               NI=f"python3 {HERE / 'next_item.py'}", LED="node /workspace/tools/ledger.mjs")
    r = subprocess.run(["bash", "-c", by[iid]["check"]], env=env, capture_output=True, text=True, timeout=120)
    print(("PASS" if r.returncode == 0 else "FAIL") + f" {iid} (exit {r.returncode})")
    return r.returncode


def main():
    a = sys.argv[1:]
    if a[:1] == ["--ledger-state"]:
        print(ledger_state(a[1])); return
    items = load()
    if a[:1] == ["--check"]:
        sys.exit(run_check(items, a[1]))
    if a[:1] == ["--summary"]:
        from collections import Counter
        st = Counter(i.get("state") for i in items)
        nd = Counter(str(i.get("needs", "none")).split(":")[0] for i in items if i.get("state") not in FINISHED)
        print("states:", dict(st)); print("open items by needs:", dict(nd))
        mp = [i["id"] for i in items if i.get("main_phase") and i.get("state") not in FINISHED | {"parked"}]
        print(f"main-phase items not finished: {len(mp)}: {', '.join(mp)}"); return
    s = startable(items)
    if not s:
        prov = [i["id"] for i in items if i.get("state") == "provisional" and not i.get("settled_by")]
        print("NOTHING STARTABLE. Provisional questions to settle first: " + (", ".join(prov) or "none")
              + ". If none: list the open owner questions once and keep the loop armed (see /workspace/GO.md)."); return
    for i in (s if a[:1] == ["--all"] else s[:1]):
        print(f"{i['id']} [{i['kind']}] {i['title']} | cap {i.get('cap_min')} min | out {i.get('out', '-')}\n  check: {i.get('check')}")


if __name__ == "__main__":
    main()
