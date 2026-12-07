"""flags_config: the single place the live-trace flags are read (T197). One registry: name -> (type, default).
Order of precedence for a flag: environment variable of the same name > flags.json beside this file (optional, absent = no override) > the default below.
With no flags.json and no env the values equal what live_trace.py / live_trace_v4.py read before T197 (same names, same defaults, same types).
get(name) returns the typed value, or None when the registry default is None and nothing is set. Call sites keep their own fallbacks ("or", empty-string tests) exactly as before.
flags.json, when used: {"THREADS": 2, "LT_V4_CLAIMS": "1"}; it must not be left in place with non-default values (T197 acceptance)."""
import os, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
JSON_PATH = HERE / "flags.json"
# name: (type, default). LT_V4_<STAGE> default "1"/"0" mirrors live_trace_v4.DEFAULT_ON (a test keeps them equal); the stage turns on when the value == "1".
REGISTRY = {
    "PYTHONHASHSEED": (str, None),                                # live_trace.py re-executes itself unless it is "0"
    "THREADS": (int, 4),
    "QUEUE_DB": (str, "/workspace/data/newsreader/queue.sqlite"),  # call site: get() or default
    "ALLOW_NO_LANDING": (str, None),                              # "1" = allowed
    "ALLOW_NO_RERANK": (str, None),                               # "1" = allowed
    "JOURNAL_DIR": (str, None),                                   # call site: get() or fallback
    "START": (float, None),                                       # None = time.time() at the call
    "DURATION": (float, 3600),
    "POLL": (float, 15),
    "PAGE_DIR": (str, "/workspace/demo/mockups/structure-live"),
    "TIME_SINCE": (str, None),                                    # epoch string; empty/unset = now - 7200
    "TIME_IDS": (str, None),                                      # path of a JSON list of queue ids
    "TIME_SKIP": (int, 2),
    "LT_SLOW_CLOCK": (str, "1"),                                  # "0" turns the slow clock off
    "LT_V4_G4_DIR": (str, None),
    "LT_V4_JOURNAL": (str, "1"),
    "LT_V4_FEWNERD": (str, "1"),
    "LT_V4_CLAIMS": (str, "0"),
    "LT_V4_IDENTITY": (str, "0"),
    "LT_V4_CONTRADICTIONS": (str, "0"),
}
_file = None
def _overrides():
    global _file
    if _file is None:
        try: _file = json.load(open(JSON_PATH, encoding="utf-8"))
        except (OSError, ValueError): _file = {}
    return _file
def default(name): return REGISTRY[name][1]
def raw(name):
    """the string/value as set (env first, then flags.json), or None if neither sets it"""
    if name in os.environ: return os.environ[name]
    return _overrides().get(name)
def get(name):
    typ, dflt = REGISTRY[name]
    v = raw(name)
    if v is None: return dflt
    return v if typ is str else typ(v)
def present(name): return raw(name) is not None
