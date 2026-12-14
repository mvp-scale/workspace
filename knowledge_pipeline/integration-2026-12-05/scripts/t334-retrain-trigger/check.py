"""T334: counts stored labels added since the last retrain (file-time proxy) and prints retrain now / not yet. Reads line counts only. Starts nothing."""
import glob, os, json, sys
W = "/workspace/knowledge_pipeline/projects/world-state/"; LINE = 10000
last = W + "runs/pulse/lap_retrain.json"; t = os.path.getmtime(last); n = 0; files = {}
for f in sorted(glob.glob(W + "runs/label_store/*.jsonl")):
    if os.path.getmtime(f) > t:
        c = sum(1 for _ in open(f, "rb")); files[os.path.basename(f)] = c; n += c
res = {"last_retrain_output": "runs/pulse/lap_retrain.json", "last_retrain_file_time": t, "labels_added_since": n, "files": files, "line": LINE, "answer": "retrain now" if n >= LINE else "not yet", "proxy": "file time, not row time", "started_anything": False}
json.dump(res, open(sys.argv[1], "w"), indent=1); print(json.dumps(res))
