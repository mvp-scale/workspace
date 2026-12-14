"""next_gap.py: turn GAPS.md into the work queue. One open gap per stage, smallest first, so all seven stages move together.
Usage: python3 next_gap.py            -> wave list (one gap per stage) and the owner-batch list
       python3 next_gap.py --all      -> every open gap
A gap is open when its Covered cell starts with 'no' or 'partly'. 'partly' sorts after 'no'. Size order: low, low to med, med, high.
A gap goes to the owner batch (never blocks the loop) when its Close-with cell names the owner."""
import re, sys, pathlib
G = pathlib.Path(__file__).resolve().parents[2] / "plan-pack-2026-12-12" / "GAPS.md"
STAGES = ["Read", "Understand", "Extract", "Connect", "Knowledge", "World state", "Decision", "All"]
SIZE = {"low": 0, "low to med": 1, "med": 2, "high": 3}
def rows():
    out = []
    for line in G.read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if not c or not re.fullmatch(r"G\d+", c[0]): continue
        if len(c) >= 8: gid, stage, miss, close, learn, size, cov, rcpt = c[:8]
        elif len(c) == 6: gid, stage, miss, close, size, cov = c; learn = rcpt = ""
        else: continue
        out.append(dict(id=gid, stage=stage, miss=miss, close=close, size=size, cov=cov.lower(), rcpt=rcpt))
    return out
def statuses():
    st = {}
    for line in G.read_text(encoding="utf-8").split("## Status updates")[-1].splitlines() if "## Status updates" in G.read_text(encoding="utf-8") else []:
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 4 and re.fullmatch(r"G\d+", c[0]): st[c[0]] = (c[1].lower(), c[3])
    return st
def main():
    ST = statuses(); rs = [r for r in rows() if r["cov"].startswith(("no", "partly")) and ST.get(r["id"], ("",))[0] not in ("closed", "parked")]
    blocked = [r for r in rs if ST.get(r["id"], ("",))[0] == "blocked"]; rs = [r for r in rs if r not in blocked]
    owner = [r for r in rs if "owner" in r["close"].lower()] + blocked
    rs = [r for r in rs if r not in owner]
    key = lambda r: (r["id"] in ST, r["cov"].startswith("partly"), SIZE.get(r["size"], 2), int(r["id"][1:]))   # gaps with no status row (nobody has worked them) come first
    if "--all" in sys.argv:
        for r in sorted(rs, key=lambda r: (STAGES.index(r["stage"]) if r["stage"] in STAGES else 9, key(r))): print(r["id"], r["stage"], r["size"], r["cov"], "|", r["miss"][:90])
    else:
        print("WAVE (one open gap per stage, smallest first):")
        for s in STAGES:
            c = sorted([r for r in rs if r["stage"] == s], key=key)
            if c: print(" %-12s %s  [%s, %s]  %s  (+%d more open)" % (s, c[0]["id"], c[0]["size"], c[0]["cov"], c[0]["miss"][:80], len(c) - 1))
            else: print(" %-12s none open" % s)
    print("OWNER BATCH (loop skips these):", ", ".join(r["id"] for r in owner) or "none")
    print("open total %d of %d gaps: %d for the loop, %d in the owner batch; closed or parked by status table: %s" % (len(rs) + len(owner), len(rows()), len(rs), len(owner), sorted(k for k, v in ST.items() if v[0] in ("closed", "parked"))))
main()
