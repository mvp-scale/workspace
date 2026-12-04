#!/usr/bin/env python3 -I
"""K01 gate (migration plan M1): the crosswalk has 329 rows (328 engine keys + country), rules=rules_v2, and every row has a value in every column
(a column with nothing to say holds the word none / n/a, never an empty cell). Prints the none shares. Exit 0 ok, 1 structure wrong, 2 a row lacks a value.
Reads only; run after gen_crosswalk_v1.py:  python3 -I K01_check.py"""
import csv, json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
j = json.load(open(D + "/field_crosswalk_v1.json", encoding="utf-8")); c = list(csv.DictReader(open(D + "/field_crosswalk_v1.csv", encoding="utf-8", newline="")))
cols = j["meta"]["columns"]; rows = j["rows"]; n = len(rows)
fail = []
if n != 329 or len(c) != 329: fail.append("rows: json %d csv %d, expected 329" % (n, len(c)))
if j["meta"]["rules"] != "rules_v2": fail.append("rules is %r, expected rules_v2" % j["meta"]["rules"])
if len({r["key"] for r in rows}) != n: fail.append("duplicate keys")
if sum(1 for r in rows if r["key"] != "country") != 328: fail.append("engine key rows != 328")
if [r["key"] for r in rows] != [r["key"] for r in c]: fail.append("csv and json differ")
missing = [(r["key"], k) for r in rows for k in cols if str(r.get(k, "")).strip() == ""]
share = lambda f: "%d/%d = %.1f%%" % (sum(1 for r in rows if f(r)), n, 100.0 * sum(1 for r in rows if f(r)) / n)
print("rows %d, rules %s" % (n, j["meta"]["rules"]))
print("tool=none: " + share(lambda r: r["tool"] == "none")); print("head=none: " + share(lambda r: r["head"] == "none"))
print("truth_source=none-PROVISIONAL: " + share(lambda r: r["truth_source"] == "none-PROVISIONAL")); print("teacher=none: " + share(lambda r: r["teacher"] == "none"))
print("tool=none and head=none: " + share(lambda r: r["tool"] == "none" and r["head"] == "none"))
print("sensitivity_rank=n/a: " + share(lambda r: r["sensitivity_rank"] == "n/a"))
for f in fail: print("FAIL " + f)
if missing: print("MISSING VALUE in %d cells, first: %s" % (len(missing), missing[:5]))
# Floor on the all-none share. Set AFTER two generator rounds had run (post hoc, G section 1.2/3.5): it is the bar the task list I1b
# names (<= 50%, provisional, owner picks). Today 171/329 = 52.0% rows have neither tool nor head, so this check FAILS its own bar and says so.
FLOOR = 0.50
both_none = sum(1 for r in rows if r["tool"] == "none" and r["head"] == "none") / len(rows)
floor_fail = both_none > FLOOR
print("K01 floor (post hoc, provisional): all-none share %.3f %s %.2f -> %s" % (both_none, ">" if floor_fail else "<=", FLOOR, "FAIL" if floor_fail else "pass"))
sys.exit(1 if fail else 2 if missing else 3 if floor_fail else 0)
