"""T287 step 2: run the existing chain (live_trace.py, replay mode on the frozen rows) then the slow pass (slow_clock.py) over the 300 frozen stories, one story at a time.
python3 -I -B run.py   (CPU only; no ledger write; hard stop 40 min from start; processes stopped by verified PID only)"""
import os, sys, json, time, subprocess, signal, hashlib
P = "/workspace/data/probe-runs-v2/t287-pilot"; WIN = P + "/window"; WS = "/workspace/knowledge_pipeline/projects/world-state"; HB = "/workspace/knowledge_pipeline/kit/live/hb_cli.py"
PY = "/workspace/models/embed-zs/.venv/bin/python"; JOB = "t287-pilot"; CAP = 40 * 60
man = json.load(open(P + "/manifest.json"))
for f, s in man["files"].items():   # the frozen files must still match the sha256 recorded before reading
    assert hashlib.sha256(open(P + "/" + f, "rb").read()).hexdigest() == s, "frozen file changed: " + f
os.makedirs(WIN + "/journal"); t0 = time.time(); deadline = t0 + CAP; log = {"start_epoch": t0, "deadline_epoch": deadline}
def cmdline(pid):
    try: return open("/proc/%d/cmdline" % pid, "rb").read().decode(errors="replace").replace("\0", " ")
    except Exception: return None
def stop(p, marker):
    c = cmdline(p.pid)
    if p.poll() is None and c and marker in c and WIN in (c + open("/proc/%d/environ" % p.pid, "rb").read().decode(errors="replace")):
        os.kill(p.pid, signal.SIGTERM)
        for _ in range(120):
            if p.poll() is not None: return "SIGTERM ok rc=%s" % p.returncode
            time.sleep(1)
        os.kill(p.pid, signal.SIGKILL); return "SIGKILL"
    return "not running or not verified"
def hb(*a): subprocess.run([PY, "-I", "-B", HB, *a], capture_output=True)
def lines(): 
    try: return sum(1 for l in open(WIN + "/trace/chain.jsonl") if l.strip())
    except OSError: return 0
env = dict(os.environ, QUEUE_DB=P + "/queue_rows.sqlite", START="0", DURATION=str(CAP), POLL="2", PAGE_DIR=WIN, JOURNAL_DIR=WIN + "/journal", PYTHONHASHSEED="0", CUDA_VISIBLE_DEVICES="")
env.pop("LT_V4_CLAIMS", None)
live = subprocess.Popen([PY, "-B", "live_trace.py"], cwd=WS, env=env, stdout=open(P + "/live.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
hb("start", JOB, "--pid", str(live.pid), "--where", "[CPU]", "--why", "T287 pilot: read 300 frozen queue stories, time each", "--success", "300 of 300 read within 40 min", "--next", "report", "--task", "T287")
status = "chain"
while time.time() < deadline and live.poll() is None and lines() < 300: time.sleep(2)
log["chain_lines"] = lines(); log["chain_seconds"] = round(time.time() - t0, 1); time.sleep(4)   # let run.json settle
log["live_stop"] = stop(live, "live_trace.py")
if log["chain_lines"] >= 300 and time.time() < deadline:
    cap_min = max(0.5, (deadline - time.time() - 100) / 60)
    ts = time.time(); slow = subprocess.Popen([PY, "-B", "slow_clock.py", WIN, "--cap-min", "%.2f" % cap_min], cwd=WS, env=dict(os.environ, CUDA_VISIBLE_DEVICES=""), stdout=open(P + "/slow.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
    while slow.poll() is None and time.time() < deadline + 60: time.sleep(2)
    if slow.poll() is None: log["slow_stop"] = stop(slow, "slow_clock.py")
    log["slow_seconds"] = round(time.time() - ts, 1); log["slow_rc"] = slow.returncode
log["total_seconds"] = round(time.time() - t0, 1)
json.dump(log, open(P + "/run-log.json", "w"), indent=1)
hb("finish", JOB, "done", "--last", "T287 pilot: chain lines %s, total %.0f s" % (log["chain_lines"], log["total_seconds"]))
print(json.dumps(log))
