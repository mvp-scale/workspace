"""T303: one news story through all seven stages, beside what the world news page shows today.
Reads ONE saved article trace (trace/a/<n>.json of a run window) and demo/mockups/knowledge-news/data.json. Writes ONE static page.
The page shows article words (quotes), so it is written under data/probe-runs-v2/t303/ (git-ignored), never into the repo. This script is committed; the page is not.
Every tag below cites its source (ledger line or gap-list id). Tags: ok = measured and met its bar; no = measured and missed, or not working; unk = never measured.
Usage: python3 story_trace_build.py [window=107] [article_index=auto] [out=/workspace/data/probe-runs-v2/t303/story-trace.html]
Page code uses textContent only (no innerHTML with data)."""
import json, glob, os, re, sys
WIN = sys.argv[1] if len(sys.argv) > 1 else "107"
TR = "/workspace/demo/mockups/structure-live/runs-e2e-%s/trace/a" % WIN
OUT = sys.argv[3] if len(sys.argv) > 3 else "/workspace/data/probe-runs-v2/t303/story-trace.html"
NEWS = "/workspace/demo/mockups/knowledge-news/data.json"
SEVEN = ["Read", "Understand", "Extract", "Connect", "Knowledge", "World state", "Decision"]
GROUP = {"windows": 0, "time": 0, "area_function": 1, "domain_rollup": 1, "topic_landing": 1, "condition": 1, "place_student": 1, "place_linker": 1, "function_sentence": 1, "novelty": 1, "factuality_story": 1, "structure_pack": 1,
         "scan_dates": 2, "facts": 2, "independent_counter": 2, "tags_bundles": 2, "span_rules": 2, "ner_fewnerd": 2, "claims_v1": 2, "capability_list": 2,
         "identity_g4": 3, "contradictions": 3, "journal_durable": 3, "decider": 6}

VP = "/workspace/data/probe-runs-v2/t312/votes-new.json"   # T312: replay of saved stories through the new code that keeps the voting sentences (a trace made after the change carries them itself)
try: VOTES = {k: v["landing_full"] for k, v in json.load(open(VP)).items() if v and v.get("landing_full", {}).get("vote_sentences")}
except Exception: VOTES = {}
def pick():
    best = None
    for f in sorted(glob.glob(TR + "/*.json"), key=lambda p: int(os.path.basename(p)[:-5])):
        a = json.load(open(f)); sf = a["stages_full"]
        score = len(sf["facts"]["items"]) + len(sf["place_linker"]["items"]) + len(sf["structure_pack"]["placed_spans"]) / 4 + (50 if (a["article_line"].get("journal") or {}).get("ids", {}).get("places") else 0)
        score += 100 if a["article_line"].get("id") in VOTES else 0
        if a["article_line"].get("state") == "traced" and len(a["text"]) < 6000 and (best is None or score > best[0]): best = (score, f, a)
    return best

def strict_ok(a):
    t = a["text"]; sf = a["stages_full"]; n = ok = 0
    for x in sf["facts"]["items"]: n += 1; ok += t[x["s"]:x["e"]] == x["text"]
    for x in sf["place_linker"]["items"]: n += 1; ok += t[x["span"][0]:x["span"][1]] == x["text"]
    return n, ok

def build():
    score, f, a = pick(); al = a["article_line"]; sf = a["stages_full"]; t = a["text"]; news = json.load(open(NEWS)); st = {s["name"]: s for s in al["stages"]}
    ms = [0.0] * 7
    for s in al["stages"]: ms[GROUP.get(s["name"], 1)] += s.get("ms") or 0
    ms[6] += 0
    kinds = {}
    for x in sf["facts"]["items"]: kinds[x["kind"]] = kinds.get(x["kind"], 0) + 1
    nq, nok = strict_ok(a); d = al["decider"]; places = (al.get("journal") or {}).get("ids", {}).get("places")
    names = [x["text"] for x in sf["facts"]["items"] if x["kind"] == "name"][:6]
    quotes = [{"kind": x["kind"], "text": x["text"], "ok": t[x["s"]:x["e"]] == x["text"]} for x in sf["facts"]["items"] if x["kind"] in ("amount", "date")][:4]
    try: store = {e["id"]: e["sents"] for e in json.load(open("/workspace/data/probe-runs-v2/t301/store-E.json"))}
    except Exception: store = {}
    ks = store.get(al.get("id")); kn_quotes = []
    if ks is None: kn_out = "What the store keeps from this story: this story is not in the sentence store (the claims store is not built)."
    else:
        kc = sum(e - s_ for s_, e, _ in ks); kn_out = "What the store keeps from this story: %d sentences, %d of %d characters (%d percent); the rest is dropped. Kept sentences:" % (len(ks), kc, len(t), round(100 * kc / max(1, len(t))))
        kn_quotes = [{"kind": "kept sentence at %d to %d" % (s_, e), "text": (x[:110] + "...") if len(x) > 110 else x, "ok": t[s_:e] == x} for s_, e, x in ks[:4]]
    spec = json.load(open("/workspace/knowledge_pipeline/projects/world-state/specs/iptc_condition_v0.json")); by_cond = {r["condition"]: r for r in spec["rows"]}; res_name = {r["id"]: r["name"] for r in spec["resources"]}
    sents = [(m.start(), m.end()) for m in re.finditer(r"[^.!?]+(?:[.!?]+|$)\s*", t) if m.group().strip()]
    sid_of = lambda pos: next((i for i, (a_, b_) in enumerate(sents) if a_ <= pos < b_), None)
    # same rule as simulation/index.html lgAdd (iptc route): landing L1 code -> conditions -> resources; step = TALK * story-type weight * decision weight / resources reached
    ld = sf["topic_landing"]; code = ld.get("l1_code"); dec = ld.get("decision"); DW = {"ANSWER_L1": 1, "EVIDENCE_ONLY": 0.5, "ABSTAIN": 0.25}; FW = {"fact": 1, "forecast": 0.5, "opinion": 0.3, "unclear": 0.5}
    st_ = ((sf["area_function"].get("story_type") or [["unclear"]])[0][0]); w_ = DW.get(dec, 1); fw_ = FW.get(st_, 0.5)
    conds = [r["condition"] for r in spec["rows"] if any(x["code"] == code for x in r["iptc"])]; res_ids = sorted({by_cond[c]["resource"] for c in conds})
    sp = [x for x in sf["structure_pack"]["placed_spans"] if x.get("in_topic")]
    evid = {}
    for x in sp:
        i = sid_of(x["start"])
        if i is not None: evid.setdefault(i, []).append(t[x["start"]:x["end"]])
    ev = [{"sid": i, "text": t[sents[i][0]:sents[i][1]].strip()[:260], "words": sorted(set(w))[:5]} for i, w in sorted(evid.items())[:4]]
    vote_note = ""
    vsent = sf["topic_landing"].get("vote_sentences") or (VOTES.get(al.get("id")) or {}).get("vote_sentences"); vote_src = "this trace" if sf["topic_landing"].get("vote_sentences") else "a replay of this story with the new code (ledger T312)"
    vcode = sf["topic_landing"].get("landing_l1_code") or code
    if vsent:
        mine = [x for x in vsent if x[2] == vcode]
        ev = [{"sid": sid_of(a_) if sid_of(a_) is not None else -1, "text": t[a_:b_].strip()[:260], "words": []} for a_, b_, _ in mine[:4]]
        vote_note = "%d of %d sentences voted for the landing's own top-level topic (%s); %d shown" % (len(mine), len(vsent), spec["names"].get(str(vcode).split(":")[1], vcode), len(ev))
    tally = [{"topic": spec["names"].get(str(code).split(":")[1], code), "condition": ", ".join(c for c in conds if by_cond[c]["resource"] == rid), "resource": res_name.get(rid, rid), "step": round(0.2 * fw_ * w_ / max(1, len(res_ids)), 3)} for rid in res_ids]
    os.makedirs("/workspace/data/probe-runs-v2/t308", exist_ok=True)
    json.dump({"article": al.get("id"), "window": WIN, "sentences": sents, "placed_spans_with_sid": [{"start": x["start"], "end": x["end"], "sid": sid_of(x["start"])} for x in sf["structure_pack"]["placed_spans"]], "tally": tally}, open("/workspace/data/probe-runs-v2/t308/trace-copy.json", "w"))
    def left(i):
        g = news["stages"][i]["gates"]; n = len(g); p = sum(1 for x in g if "'pass': True" in str(x.get("last")))
        return {"gates": n, "pass": p, "q": news["stages"][i]["question"]}
    def dv(k): return "%s (%s)" % (d[k].get("answer_or_proposed"), d[k].get("outcome"))
    R = [
     {"out": "Source %s, published %s. Read %s of %s characters in %s windows (%s percent of the body read by the topic reader). Read time %.0f ms." % (al["source"], al["published"], al["input"].get("body_chars"), al["input"].get("chars"), st["windows"]["out"]["windows"], st["windows"]["out"]["pct_body_read"], ms[0]),
      "checks": [("Text reached the reader as full article text, %s words" % al["input"]["read"]["words"], "ok", "this trace"), ("Text extraction on 181 human-marked pages: F1 0.957 (full-page text 0.665, published trafilatura 0.958)", "ok", "ledger L4715, L4716"), ("No real language check exists; a crude word-list test suggests about 0 to 1 in 2,000 queued stories is not English, so the need looks low", "unk", "ledger L4608, L4613")]},
     {"out": "Story type: %s. Topic: %s. Place: %s. Understand time %.0f ms." % (dv("story_type"), dv("topic"), ", ".join(places or []) or "none", ms[1]),
      "checks": [("Topic on held-out stories: 0.790 right on answered stories (64 percent answered) against the 0.80 bar at 70 percent or more answered", "no", "ledger L4289 for 0.790, L4246 for the bar"), ("Change, size and traits do not answer on this story: %s" % d["change"].get("outcome"), "no", "gap G4, this trace"), ("Condition, area and domain roll-up never scored", "unk", "gap G5")]},
     {"out": "Pulled out of the text: %s. Examples, each with its exact quote:" % ", ".join("%d %s" % (v, k) for k, v in sorted(kinds.items())),
      "quotes": quotes, "names": names,
      "checks": [("Quote equals its source slice for facts and places on this story: %d of %d" % (nok, nq), "ok" if nok == nq else "no", "computed here"), ("Amounts 0.975 and dates 0.909 valid, names only 0.407", "no", "ledger L959"), ("Claims are not extracted in the live chain (deferred)", "unk", "gap G7, this trace"), ("Placed word-spans: lemma stored, not the quote; 382 of 4,893 looked misaligned, 7 remain after a lemma-aware check", "no", "ledger L4519, T306")]},
     {"out": "Which earlier stories this joins: not run on this story (%s). Publishers seen: %s." % (st["identity_g4"]["out"].get("deferred_to") or "deferred", (sf["journal_durable"].get("publishers") if isinstance(sf.get("journal_durable"), dict) else None)),
      "checks": [("Same-event join F1 0.513 on ECB+; the gap list notes the 0.49 bar was set after the score", "no", "ledger L2963; gap G13"), ("No grouping method wins both of our window shapes (two cards failed)", "no", "ledger tasks T290 and T294"), ("The same local model on 105 same-story pairs from our own batch flags 4.8 percent as contradiction, but on 105 unrelated pairs it flags 21 to 33 percent (two draws), so it needs a same-event gate; no labels, so no accuracy", "no", "ledger L4736, L4741"), ("Contradiction finding on 9,842 labelled SNLI pairs (image captions, not news): our three-part rule finds 5.4 percent at precision 0.571; a small local model finds 93.9 percent at precision 0.945 but was trained on SNLI", "no", "ledger L4722, L4726")]},
     {"out": kn_out, "quotes": kn_quotes,
      "checks": [("Sentence store answers 128 of 142 body-fact questions against a bar of 122", "ok", "ledger L4478, T301"), ("It keeps raw sentences, not claims; worse on headline questions (25 against 29)", "no", "ledger L4478"), ("Compaction across all stories never measured", "unk", "gap G28")]},
     {"out": "Change to the world tally from this story: %s. Resource reading: not traced to the sentence that caused it." % d["change"].get("outcome"),
      "checks": [("Tally rows tested only on a made-up stream; labelled provisional", "no", "gap G21, ledger T281"), ("No resource reading scores above chance (25 of 122 against 80 percent)", "no", "gap G19"), ("A tally change cannot yet be clicked back to its sentences (the trace keeps no sentence ids)", "no", "this trace")]},
     {"out": "Decision for this story: topic %s, story type %s. Whole read took %.0f ms against a 600 ms budget (%s)." % (dv("topic"), dv("story_type"), al["total_ms"], "over budget" if al.get("over_budget") else "within budget"),
      "checks": [("Window speed p50 262.9 ms and p90 882 ms against 300 and 600", "no", "knowledge news page, window 105"), ("Levels 7, 8 and 10 (meaning, projection, reader state) have no code", "unk", "gap G24")]}]
    pl = [x for x in sf["structure_pack"]["placed_spans"] if "text" in x]
    if pl:   # new traces keep each placed word's surface text (live_trace.py since commit 450b31a)
        okp = sum(t[x["start"]:x["end"]] == x["text"] for x in pl)
        R[2]["checks"] = [c for c in R[2]["checks"] if not c[0].startswith("Placed word-spans")] + [("Placed words keep their surface text and each equals its slice in this trace: %d of %d" % (okp, len(pl)), "ok" if okp == len(pl) else "no", "this trace; ledger T311")]
    R[5]["tally"] = tally; R[5]["evidence"] = ev
    if tally: R[5]["checks"] = [c for c in R[5]["checks"] if "clicked back" not in c[0]] + [("A tally change leads to its sentences: %s" % (vote_note if vsent else "%d sentences holding the words placed under the story's topic (the trace keeps no voting sentences)" % len(ev)), "ok" if ev else "no", (vote_src + ("" if "T312" in vote_src else ", ledger T312")) if vsent else "built on a copy of the trace, ledger T308")]
    KIND = [("Topic on held-out", "our own measurement (held-out split; MN-DS named for training only)"), ("Same-event join", "outside data (ECB+ public set)"), ("No grouping method", "our own measurement (on our windows; methods trained on ECB+ train)"), ("The same local model on 105", "our own measurement (counts only, no labels)"), ("Quote equals", "the text itself"), ("Placed words keep", "the text itself"), ("Text reached", "the text itself"),
            ("A tally change leads", "the text itself"), ("Change, size", "the text itself"), ("Claims are not", "never measured"), ("Text extraction on 181", "outside data (Scrapinghub article-extraction benchmark, MIT)"), ("No real language check", "our own measurement"), ("Condition, area", "never measured"), ("Contradiction finding on 9,842", "outside data (SNLI, CC BY-SA 4.0; image captions, not news)"),
            ("Compaction across", "never measured"), ("Levels 7", "never measured"), ("Amounts 0.975", "our own measurement"), ("Sentence store answers", "our own measurement"), ("It keeps raw", "our own measurement"),
            ("Tally rows tested", "our own measurement"), ("No resource reading", "our own measurement"), ("Window speed", "our own measurement")]
    for r in R:
        r["checks"] = [(c[0], c[1], c[2], next((k for pre, k in KIND if c[0].startswith(pre)), "UNLABELLED")) for c in r["checks"]]
    for i, r in enumerate(R):
        tg = [c[1] for c in r["checks"]]; r["tag"] = "no" if "no" in tg else ("unk" if "unk" in tg else "ok")
        r["left"] = left(i); r["stage"] = SEVEN[i]; r["ms"] = round(ms[i], 1)
    fix = [{"stage": SEVEN[i], "text": c[0], "src": c[2] + "; " + c[3]} for i, r in enumerate(R) for c in r["checks"] if c[1] != "ok"]
    return {"story": {"title": al["title"], "source": al["source"], "window": WIN, "file": os.path.basename(f), "story_gaps": al.get("gaps")}, "news_built": news["built"], "rows": R, "fix": fix}

PAGE = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>One story through seven stages</title>
<style>body{font:15px/1.4 system-ui,sans-serif;margin:0;background:#f6f7f9;color:#1b1f24}main{max-width:1200px;margin:0 auto;padding:16px}h1{font-size:20px;margin:0 0 4px}.sub{color:#555;margin:0 0 14px}
.row{display:grid;grid-template-columns:150px 1fr 1fr;gap:10px;margin:0 0 10px}@media(max-width:800px){.row{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid #dde1e6;border-radius:8px;padding:10px}.st{font-weight:600}.hd{font-size:12px;color:#555;text-transform:uppercase;letter-spacing:.04em;margin:0 0 4px}
.chip{display:inline-block;font-size:12px;font-weight:600;border-radius:10px;padding:1px 8px;margin-right:6px;color:#fff}.ok{background:#1a7f37}.no{background:#b42318}.unk{background:#6b7280}
.chk{margin:5px 0}.src{color:#6b7280;font-size:12px}.q{font-family:ui-monospace,monospace;background:#f1f3f5;border-radius:4px;padding:0 4px}ol{margin:6px 0 0;padding-left:20px}</style>
<main><h1>One story through seven stages</h1><p class=sub id=sub></p><div id=rows></div><h2 style="font-size:17px">Fix list</h2><ol id=fix></ol><p class=sub id=foot></p></main>
<script type="application/json" id=d>__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('d').textContent);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const lab={ok:'working',no:'not working',unk:'never measured'};
document.getElementById('sub').textContent='Story: '+D.story.title+' ('+D.story.source+', window '+D.story.window+', article file '+D.story.file+'). Left: what the world news page shows today (built '+D.news_built+'). Right: what this stage did with this one story.';
const rows=document.getElementById('rows');
D.rows.forEach(r=>{const w=el('div','row');const a=el('div','card');a.append(el('div','st',r.stage),el('span','chip '+r.tag,lab[r.tag]),el('div','src',r.ms+' ms on this story'));
 const l=el('div','card');l.append(el('div','hd','World news today'),el('div',null,r.left.q),el('div','src',r.left.pass+' of '+r.left.gates+' gate checks passed on the news page; no view of this stage on one story'));
 const t=el('div','card');t.append(el('div','hd','The tool working'),el('div',null,r.out));
 (r.quotes||[]).forEach(q=>{const p=el('div','chk');p.append(el('span','q',q.text),el('span','src',' '+q.kind+', quote '+(q.ok?'matches':'does not match')+' the text'));t.append(p)});
 if(r.names&&r.names.length){const p=el('div','chk');p.append(el('span','src','names found: '),el('span','q',r.names.join(' | ')));t.append(p)}
 if(r.tally&&r.tally.length){const h=el('div','chk',null);h.append(el('b',null,'Tally change from this story, by the rule the simulation page uses (step = 0.2 x story-type weight x decision weight / resources reached). All rows below come from one topic vote, so every row opens to the same sentences:'));t.append(h);
  r.tally.forEach(x=>{const p=el('div','chk');const b=el('button',null,'why');const e=el('div','src');e.style.display='none';
   (r.evidence||[]).forEach(v=>{const q=el('div',null);q.append(el('span','q','sentence '+v.sid+': '+v.text),el('span','src',v.words&&v.words.length?' (words: '+v.words.join(', ')+')':' (this sentence voted for the topic)'));e.append(q)});
   b.onclick=()=>{e.style.display=e.style.display==='none'?'block':'none'};
   p.append(el('span',null,x.resource+': +'+x.step+' (condition '+x.condition+'; the top-level topic is '+x.topic+') '),b,e);t.append(p)})}
 r.checks.forEach(c=>{const p=el('div','chk');p.append(el('span','chip '+c[1],lab[c[1]]),el('span',null,c[0]+' '),el('span','src','['+c[2]+'; rests on: '+c[3]+']'));t.append(p)});
 w.append(a,l,t);rows.append(w)});
const fx=document.getElementById('fix');D.fix.forEach(f=>{const li=el('li');li.append(el('b',null,f.stage+': '),el('span',null,f.text+' '),el('span','src','['+f.src+']'));fx.append(li)});
document.getElementById('foot').textContent='Tags: working = measured and met its bar. not working = measured and missed, or missing. never measured = no outside score yet. Every tag names its source. Story gap codes from the trace: '+(D.story.story_gaps||[]).join(', ')+'.';
</script>"""

if __name__ == "__main__":
    data = build(); os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(PAGE.replace("__DATA__", json.dumps(data).replace("</", "<\\/")))
    NEWS_COPY = "/workspace/demo/mockups/knowledge-news/story-trace.html"   # git-ignored: shows article text; the world news page links to it
    if os.path.isdir(os.path.dirname(NEWS_COPY)): open(NEWS_COPY, "w", encoding="utf-8").write(PAGE.replace("__DATA__", json.dumps(data).replace("</", "<\\/")))
    tags = [c[1] for r in data["rows"] for c in r["checks"]]
    print("wrote", OUT, "| panels", len(data["rows"]), "| tags: working %d, not working %d, never measured %d | fix items %d" % (tags.count("ok"), tags.count("no"), tags.count("unk"), len(data["fix"])))
