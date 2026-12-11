"""Q03 (T249): per output of the written teacher codebooks: positive, negative, boundary examples and an unsure rule.
usage: q03_guideline_examples.py   (read only; prints counts only)
PASS LINE (fixed before the first run): PASS only if every output field (output_schema.properties) of every codebook has
>=5 positive, >=5 negative, >=3 boundary examples AND an unsure rule. No codebook found = UNMEASURED. Otherwise FAIL.
Counting: positive = a codebook example whose value for the field is non-empty and not 'other'/'unclear'; negative = an example whose
list field is empty, or one labelled negative for that field; boundary = one labelled boundary. Unlabelled negative/boundary count 0.
Unsure rule = a guideline line naming the field that says what to do when unsure (UNSURE pattern below)."""
import sys, json, re, glob
SPECS = "/workspace/knowledge_pipeline/projects/world-state/specs/world_state_v3_codebook_*.json"
UNSURE = re.compile(r"only if you (cannot|can't)|only if nothing|when in doubt|if (you are )?unsure|cannot tell|leave conditions empty", re.I)
def main():
    files = sorted(glob.glob(SPECS)); n = ok = 0
    if not files: print("Q03 UNMEASURED (no codebook at %s)" % SPECS); return 2
    for f in files:
        d = json.load(open(f)); ex = d.get("examples") or []; lines = d.get("guideline") or []
        for field in d["output_schema"]["properties"]:
            pos = neg = bnd = 0
            for e in ex:
                tags = {k: e.get(k) for k in ("negative", "boundary")}
                v = (e.get("output") or {}).get(field)
                neg += bool(tags["negative"] in (True, field)) or (isinstance(v, list) and not v)
                bnd += tags["boundary"] in (True, field)
                pos += v not in (None, "", [], "other", "unclear") and not tags["negative"]
            word = "conditions? |conditions" if field == "conditions" else re.escape(field)
            uns = sum(1 for l in lines if re.search(word, l, re.I) and UNSURE.search(l))
            good = pos >= 5 and neg >= 5 and bnd >= 3 and uns > 0; n += 1; ok += good
            print("%s %s positive=%d negative=%d boundary=%d unsure_rule_lines=%d %s" % (f.rsplit("/", 1)[1], field, pos, neg, bnd, uns, "ok" if good else "short"))
    print("Q03 %s (%d/%d codebook outputs meet 5/5/3 + unsure; %d codebooks)" % ("PASS" if ok == n else "FAIL", ok, n, len(files))); return 0 if ok == n else 1
if __name__ == "__main__": sys.exit(main())
