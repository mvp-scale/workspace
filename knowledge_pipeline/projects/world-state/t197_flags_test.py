"""t197_flags_test: every env flag that live_trace.py / live_trace_v4.py read is listed in flags_config.REGISTRY (T197 acceptance c). No data needed.
    CUDA_VISIBLE_DEVICES= python3 t197_flags_test.py
Greps both files at test time for (1) raw env reads (os.environ.get / os.getenv / os.environ[...] reads: must be none, only writes remain), (2) CFG.get / CFG.present names, (3) the LT_V4_<FLAG> names built from FLAGS, and, when git can, the same raw reads in the committed HEAD versions (the original list). Fails if any name is missing from the config, or the config lists a name no file uses."""
import re, sys, subprocess, pathlib, os
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import flags_config as C
FILES = ("live_trace.py", "live_trace_v4.py")
RAW = re.compile(r'(?:os\.environ\.get|os\.getenv|environ\.get)\(\s*"([A-Za-z0-9_]+)"')
RAWSUB = re.compile(r'os\.environ\[\s*"([A-Za-z0-9_]+)"\s*\](?!\s*=[^=])')   # a subscript that is not an assignment
CFGUSE = re.compile(r'CFG\.(?:get|present|default|raw)\(\s*"([A-Za-z0-9_]+)"')
def names(text, rx): return set(rx.findall(text))
fail = []; used = set(); orig = set()
for f in FILES:
    t = (HERE / f).read_text(encoding="utf-8")
    raw = names(t, RAW) | names(t, RAWSUB)
    if raw: fail.append("%s still reads os.environ directly: %s" % (f, sorted(raw)))
    used |= names(t, CFGUSE)
    r = subprocess.run(["git", "show", "HEAD:knowledge_pipeline/projects/world-state/" + f], capture_output=True, text=True, cwd=HERE)
    if r.returncode == 0: orig |= names(r.stdout, RAW) | names(r.stdout, RAWSUB)
v4 = (HERE / "live_trace_v4.py").read_text(encoding="utf-8")
fl = re.search(r'^FLAGS = \(([^)]*)\)', v4, re.M).group(1); stages = re.findall(r'"(\w+)"', fl)
v4names = {"LT_V4_" + s.upper() for s in stages}; used |= v4names; orig |= v4names   # env_name(f) in read_flags
for n in sorted(used | orig):
    if n not in C.REGISTRY: fail.append("missing from config: " + n)
for n in sorted(C.REGISTRY):
    if n not in used | orig: fail.append("config lists a name no file reads: " + n)
dflt = re.search(r'^DEFAULT_ON = (\{[^}]*\})', v4, re.M); on = eval(dflt.group(1))
for s in stages:
    if (C.REGISTRY["LT_V4_" + s.upper()][1] == "1") != on[s]: fail.append("config default differs from DEFAULT_ON for " + s)
if (HERE / "flags.json").exists(): fail.append("flags.json exists; it must not be left with non-default values")
print("names read by the files (now): %d, in original HEAD version: %d, in config: %d" % (len(used), len(orig), len(C.REGISTRY)))
print("PASS" if not fail else "FAIL: " + "; ".join(fail)); sys.exit(1 if fail else 0)
