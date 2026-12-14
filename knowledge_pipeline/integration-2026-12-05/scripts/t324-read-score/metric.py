"""T324 metric, re-implemented from the benchmark's own definition (evaluate.py in the downloaded repo; read, not executed): per page, 4-word shingles over tokens \\w+ (case-insensitive); tp, fp, fn counts over the multiset of shingles, normalised by their sum; precision = mean of tp/(tp+fp), recall = mean of tp/(tp+fn) over pages, F1 = 2PR/(P+R); accuracy = exact token-list equality. Counts only."""
import re, statistics
from collections import Counter
TOK = re.compile(r"\w+", re.UNICODE | re.MULTILINE | re.IGNORECASE | re.DOTALL)
def tokens(t): return TOK.findall(t or "")
def shingles(t, n=4):
    tk = tokens(t); return Counter(tuple(tk[i:i + n]) for i in range(0, max(1, len(tk) - n + 1)) if tuple(tk[i:i + n]))
def tpfpfn(true, pred):
    a, b = shingles(true), shingles(pred); tp = fp = fn = 0.0
    for k in set(a) | set(b):
        x, y = a.get(k, 0), b.get(k, 0); tp += min(x, y); fp += max(0, y - x); fn += max(0, x - y)
    s = tp + fp + fn
    return (tp / s, fp / s, fn / s) if s > 0 else (tp, fp, fn)
def prec(tp, fp, fn): return 1.0 if fp == fn == 0 else (0.0 if tp == fp == 0 else tp / (tp + fp))
def rec(tp, fp, fn): return 1.0 if fp == fn == 0 else (0.0 if tp == fn == 0 else tp / (tp + fn))
def score(gt, pred):
    rows = [tpfpfn(gt[k].get("articleBody", ""), pred[k].get("articleBody", "")) for k in gt]
    P = statistics.mean(prec(*r) for r in rows if r[0] + r[1] > 0); R = statistics.mean(rec(*r) for r in rows if r[0] + r[2] > 0)
    acc = statistics.mean(float(tokens(gt[k].get("articleBody", "")) == tokens(pred[k].get("articleBody", ""))) for k in gt)
    return {"f1": 2 * P * R / (P + R), "precision": P, "recall": R, "accuracy": acc}
