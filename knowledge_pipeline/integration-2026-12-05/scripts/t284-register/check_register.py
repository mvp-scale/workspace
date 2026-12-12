#!/usr/bin/env python3
"""T284 gate. Usage: python3 -I -B check_register.py <package id> [--spends <set name>]
Exit 1 with the reason if the package row is incomplete, has an unmeasured blocking number,
or the named set is spent or held and the package is one-shot. Exit 0 otherwise."""
import json, os, sys

REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "register.json")
REQ = ["judge", "metric", "n", "baseline", "bar", "spends", "one_shot"]

def fail(msg):
    print("REFUSE: " + msg)
    sys.exit(1)

def main(argv):
    if len(argv) < 2 or argv[1].startswith("--"):
        fail("usage: check_register.py <package id> [--spends <set name>]")
    pid, spends = argv[1], None
    if "--spends" in argv:
        i = argv.index("--spends")
        if i + 1 >= len(argv):
            fail("--spends needs a set name")
        spends = argv[i + 1]
    reg = json.load(open(REG))
    sets = {s["set"]: s for s in reg["spent_sets"]}
    rows = {p["id"]: p for p in reg["packages"]}
    if pid not in rows:
        fail(pid + " has no register row")
    p = rows[pid]
    for k in REQ:
        if k not in p or p[k] in (None, "", []) and k not in ("spends", "one_shot"):
            fail(pid + " row lacks " + k)
    if not isinstance(p["one_shot"], bool):
        fail(pid + " one_shot must be true or false")
    b = p["baseline"]
    if not isinstance(b.get("value"), (int, float)) or isinstance(b.get("value"), bool):
        fail(pid + " baseline is not a number")
    if not b.get("source") or not b.get("command"):
        fail(pid + " baseline lacks source or command")
    for m in p.get("pending", []):
        if m["value"] is None and m["blocking"]:
            fail("%s: %s is NOT YET MEASURED (measured by %s); fill it in register.json first" % (pid, m["name"], m["measured_by"]))
    for s in p["spends"]:
        if s not in sets:
            fail(pid + " names a set that is not in the register: " + s)
    if spends is not None:
        if spends not in sets:
            fail("set not in the register: " + spends)
        if spends not in p["spends"]:
            fail("%s does not declare spending %s" % (pid, spends))
        st = sets[spends]["status"]
        exc = [e for e in p.get("exceptions", []) if e.get("set") == spends and e.get("decision")]
        if st == "spent" and p["one_shot"] and exc:
            print("NOTE: '%s' is spent; this one labelled run is allowed by %s (%s)" % (spends, exc[0]["decision"], exc[0].get("line", "")))
        elif st in ("spent", "held") and p["one_shot"]:
            fail("%s is one-shot and set '%s' is %s (%s)" % (pid, spends, st, ", ".join(sets[spends]["ledger_lines"])))
        if st == "sealed" and sets[spends].get("allowed_package") != pid:
            fail("set '%s' is sealed for %s only" % (spends, sets[spends].get("allowed_package")))
        if st == "spent":
            print("NOTE: '%s' is spent; this run is a labelled repeat" % spends)
    else:
        for s in p["spends"]:
            print("NOTE: declared spend '%s' is %s (pass --spends to check it)" % (s, sets[s]["status"]))
    for m in p.get("pending", []):
        if m["value"] is None:
            print("NOTE: %s not yet measured (card %s)" % (m["name"], m["measured_by"]))
    print("OK: %s row complete" % pid)
    sys.exit(0)

main(sys.argv)
