"""I5prep (read only): where does '100 fired non-finance claims' come from, and what does runs-v7 hold.
Counts direction_v1 fires (unchanged module, same loop as run_v7) split finance / non-finance. No precision, no head scored.
Run: CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 timeout 600 /workspace/models/embed-zs/.venv/bin/python i5prep_reconcile.py"""
import collections, json, pathlib, sys
WS = pathlib.Path("/workspace/knowledge_pipeline/projects/world-state"); sys.path.insert(0, str(WS))
import direction_v1 as dv
T = pathlib.Path("/workspace/demo/mockups/structure-live/runs-v7/trace"); FIN = "medtop:04000000"
chain = {}
for l in open(T / "chain.jsonl"):
    d = json.loads(json.loads(l)["line"]); chain[d["id"]] = d
stage_names = {s["name"] for d in chain.values() for s in d.get("stages", [])}
nlp = dv._nlp(); c = collections.Counter(); files = sorted((T / "a").glob("*.json"), key=lambda p: int(p.stem))
for f in files:
    a = json.load(open(f)); d = chain.get(a["article_line"]["id"]); c["files"] += 1; c["joined_to_chain"] += d is not None
    l1 = (((d or {}).get("journal") or {}).get("ids", {}).get("topic") or {}).get("l1")
    g = "finance" if l1 == FIN else "no_topic" if l1 is None else "non_finance"; c["stories_" + g] += 1
    rows = dv.read_text(a["text"], nlp); fired = [r for r in rows if r["direction"] != "unknown"]
    ext = dv.read_story(a["text"], rows)[0] != "unknown"
    c["fired_stories_all"] += bool(fired); c["fired_stories_ext_all"] += ext; c["fired_claim_rows_all"] += len(fired)
    c["fired_stories_" + g] += bool(fired); c["fired_stories_ext_" + g] += ext; c["fired_claim_rows_" + g] += len(fired)
    c["fired_with_amount_" + g] += any(r["amount"] for r in fired); c["fired_linked_to_condition_" + g] += any(r["conditions"] for r in fired)
stored = json.load(open(WS / "runs/pulse/t173-direction/t158_direction_runs_v7.json"))["runs_v7"]
eq = [k for k, v in c.items() if k.endswith("non_finance") and v == 100]
out = {"item": "I5prep", "ref": "T193", "chain_lines": len(chain), "chain_has_direction_or_claims_stage": any(("claim" in s or "direction" in s) for s in stage_names), "chain_stage_names": sorted(stage_names),
 "filter": "runs-v7/trace/a/*.json text -> direction_v1.read_text, claim rows with direction != unknown; joined to chain.jsonl by article id; finance = journal.ids.topic.l1 == medtop:04000000 (IPTC economy, business and finance; a tool topic, not truth); non_finance = any other l1",
 "unit_of_count": "fired claim rows", "count": c["fired_claim_rows_non_finance"], "equals_100": c["fired_claim_rows_non_finance"] == 100,
 "non_finance_counts_equal_to_100": eq, "counts": dict(c),
 "stored_L2895_check": {"fires_any_direction": stored["fires_any_direction"], "reproduced": stored["fires_any_direction"] == c["fired_stories_all"], "fires_ext": stored["fires_with_ext_T158_any_evidence"], "reproduced_ext": stored["fires_with_ext_T158_any_evidence"] == c["fired_stories_ext_all"]},
 "reading": "'100 fired claims' is a sample size written into the bar before any run (fable-executive-alignment.md:160, step 2; copied to fable-integration-validation-plan.md:80, ledger-task-list.yaml:396/404, T193 L3078). No filter or count produced it. I5 needs a stated rule drawing 100 from the non-finance fired pool.",
 "not_done": "no precision, no reading of claims against text, no condition head scored; no sample drawn",
 "sources": ["integration-2026-12-03/fable-executive-alignment.md:160", "integration-2026-12-03/fable-integration-validation-plan.md:80", "integration-2026-12-03/plan/ledger-task-list.yaml:396,404", "integration-2026-12-03/evidence/round-readiness.md:26", "integration-2026-12-03/plan/crosswalk/cards/card-tool-direction-v1.yaml", ".ledger/ledger.jsonl L2895 L2900 L3078 L3204", "demo/mockups/structure-live/runs-v7/trace/chain.jsonl", "demo/mockups/structure-live/runs-v7/trace/a/", "projects/world-state/direction_v1.py", "runs/pulse/t173-direction/t158_direction_runs_v7.json"]}
json.dump(out, open(WS / "runs/pulse/q-i5prep/reconcile.json", "w"), indent=1); print(json.dumps({k: out[k] for k in ("count", "equals_100", "non_finance_counts_equal_to_100", "counts", "stored_L2895_check", "chain_has_direction_or_claims_stage")}))
