"""t196_cache_equal (ledger T196 / I8): the same output twice, uncached and cached, compared byte for byte; counts and hashes only, no article text.
  python3 t196_cache_equal.py --pile TRACE_DIR [--pile TRACE_DIR2] [--log LOG] [--cut SEQ]
'pile' = one of the two ladder piles (historical runs-e2e-101, live runs-e2e-102: GO-history-2026-12-05.md:60), a window trace dir.
Uncached = a fresh python process (cold in-process caches) running ladder_v0.py / developments_v0.py --json exactly as the page code does. Cached = in this process, build() called twice (the second call reuses developments_v0._CACHE and concepts_v0 load cache), dumped with the same json.dumps.
Per pile 4 byte comparisons: ladder cold==warm2, developments cold==warm2, ladder warm1==warm2, developments warm1==warm2. --log turns the sighting read ON in all of them. Exit 0 only when every pile is equal on all four."""
import os, sys, json, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)

def _cold(script, td, log, cut):
    cmd = [sys.executable, os.path.join(HERE, script), td, "--json"] + (["--cut", str(cut)] if cut is not None else []) + (["--sighting-log", log] if log else [])
    p = subprocess.run(cmd, capture_output=True, env={**os.environ, "CUDA_VISIBLE_DEVICES": ""}); return p.stdout if p.returncode == 0 else b"ERR:%d" % p.returncode

def pile(td, log, cut):
    import developments_v0 as DV, ladder_v0 as LD
    out = {}
    for name, fn, script, dump in (("ladder", lambda: LD.build(td, cut, log), "ladder_v0.py", lambda o: json.dumps(o, ensure_ascii=False) + "\n"),
                                   ("developments", lambda: DV.build(td, None, cut, sighting_log=log), "developments_v0.py", lambda o: json.dumps(o, ensure_ascii=False, indent=1) + "\n")):
        cold = _cold(script, td, log, cut); w1 = dump(fn()).encode(); w2 = dump(fn()).encode()
        out[name] = {"cold_eq_warm2": cold == w2, "warm1_eq_warm2": w1 == w2, "bytes": len(w2), "sha12": hashlib.sha256(w2).hexdigest()[:12]}
    return out

def main(a):
    piles = [a[i + 1] for i, x in enumerate(a) if x == "--pile"]
    if not piles: print(__doc__); return 2
    log = a[a.index("--log") + 1] if "--log" in a else None; cut = int(a[a.index("--cut") + 1]) if "--cut" in a else None
    res = {}; ok = 0
    for td in piles:
        r = pile(td, log, cut); res[os.path.basename(os.path.dirname(os.path.abspath(td))) + "/" + os.path.basename(os.path.abspath(td))] = r
        ok += all(v["cold_eq_warm2"] and v["warm1_eq_warm2"] and v["bytes"] > 8 for v in r.values())
    print(json.dumps({"piles_equal": "%d of %d" % (ok, len(piles)), "sighting_log": bool(log), "detail": res}, sort_keys=True)); return 0 if ok == len(piles) else 1

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
