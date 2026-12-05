#!/usr/bin/env python3 -I
"""Content lint for a contract v2.0 draft folder (the contract-level test that replay cannot be: a superset of v1.0 always replays).
Copied from the scratch folder where Helper B wrote it (B-lint/lint.py) and adjusted so it runs from anywhere:

    python3 -I lint.py <draft-dir> [--ledger LEDGER.jsonl] [--v1 V1-CONTRACT-DIR] [--cards CARDS-DIR]

Defaults: --ledger /workspace/knowledge_pipeline/.ledger/ledger.jsonl (READ ONLY), --v1 .../.ledger/contract/v1.0, --cards <draft-dir>/../crosswalk/cards.
Checks: every gate has a truth_source of the allowed forms; Q01-Q29 and K01-K04 exist; every component has status / truth_source / lifecycle_step_reached;
every gate's component is a component or consumer id; north-star is marked DRAFT with >= 2 owner options; journey and capabilities equal v1.0;
every `who` value in the ledger parses under the who rule (legacy list); the five owner switches exist and say nothing moves if silent;
and (new, I1a) every component in components.yaml has a card file in the cards folder (a stub with status none counts).
Exit 0 = LINT PASS, 1 = LINT FAIL (each problem printed). Writes nothing."""
import sys,yaml,re,json,hashlib,glob,os,argparse
ap=argparse.ArgumentParser(); ap.add_argument('draft')
ap.add_argument('--ledger',default='/workspace/knowledge_pipeline/.ledger/ledger.jsonl')
ap.add_argument('--v1',default='/workspace/knowledge_pipeline/.ledger/contract/v1.0')
ap.add_argument('--cards',default=None)
A=ap.parse_args(); D=os.path.abspath(A.draft); LEDGER=A.ledger; V1=A.v1
CARDS=A.cards or os.path.join(os.path.dirname(D),'crosswalk','cards')
Y=lambda f:yaml.safe_load(open(os.path.join(D,f)))
errs=[]
TS=re.compile(r'^(validator|outside-gold:.+|agreement:.+|engine-tolerance-d|replay-equality|none-PROVISIONAL)$')
q=Y('quality.yaml'); ids=set()
for g in q['gates']:
    ids.add(g['id'])
    if not TS.match(str(g.get('truth_source',''))): errs.append(f"gate {g['id']}: bad/missing truth_source {g.get('truth_source')!r}")
for n in range(1,30):
    if f'Q{n:02d}' not in ids: errs.append(f'Q{n:02d} missing')
for k in ['K01','K02','K03','K04']:
    if k not in ids: errs.append(k+' missing')
c=Y('components.yaml'); comp=set(); STEPS={'none','frame','define','teach','train','prove','ship','learn'}
for st in c['stages']:
    for x in st['components']:
        comp.add(x['id'])
        for f in ['status','truth_source','lifecycle_step_reached']:
            if not x.get(f): errs.append(f"component {x['id']}: missing {f}")
        if not st.get('id'): errs.append(f"component {x['id']}: no stage")
        if x.get('status') not in ('proved','weak','PROVISIONAL','none'): errs.append(f"component {x['id']}: status {x.get('status')}")
        if x.get('lifecycle_step_reached') not in STEPS: errs.append(f"component {x['id']}: step")
        if not TS.match(str(x.get('truth_source'))): errs.append(f"component {x['id']}: truth_source {x.get('truth_source')!r}")
cons={x['id'] for x in c['consumers']}
for g in q['gates']:
    if g.get('component') and g['component'] not in comp|cons: errs.append(f"gate {g['id']}: unknown component {g['component']}")
ns=Y('north-star.yaml')
for m in ns['measures']:
    if not TS.match(str(m.get('truth_source'))): errs.append(f"measure {m['id']} bad truth_source")
if len(ns.get('owner_options',[]))<2: errs.append('owner_options <2')
if not open(os.path.join(D,'north-star.yaml')).readline().startswith("# DRAFT in the owner's frame from GO.md DIRECTION 2026-12-03; the owner writes the final words (decision 2)"): errs.append('north-star line 1')
# v1.0 ids kept
j1=yaml.safe_load(open(V1+'/journey.yaml')); j2=Y('journey.yaml')
for k in ('stages','domains'):
    a=[x['id'] for x in j1[k]]; b=[x['id'] for x in j2[k]]
    if a!=b: errs.append(f'journey {k} differ')
if j1!=j2: errs.append('journey content differs from v1.0')
for f in glob.glob(V1+'/capabilities/*.yaml'):
    if hashlib.sha256(open(f,'rb').read()).hexdigest()!=hashlib.sha256(open(os.path.join(D,'capabilities',os.path.basename(f)),'rb').read()).hexdigest(): errs.append('cap differs '+f)
# who regex over all who values in the ledger
r=Y('rules/ledger.yaml'); legacy=set(r['v2_changes'][0]['legacy_who_allowed_on_carried_lines'])
WHO=re.compile(r'^([HSOF][1-5?]|owner)$')
who=set(); bad=set()
for l in open(LEDGER):
    if l.strip():
        w=json.loads(l).get('who'); who.add(w)
        if not (WHO.match(w) or w in legacy): bad.add(w)
if bad: errs.append(f'who values not parsed: {sorted(bad)}')
neg={'S?':1,'S2':1,'S3':1,'O3':1,'agent':1,'claude':1,'cp':1,'ledger_sync':1}
for w in neg:
    if not (WHO.match(w) or w in legacy): errs.append('who '+w)
if WHO.match('Q9') or WHO.match('S6') or WHO.match('sonnet'): errs.append('regex too loose')
# new lines with a legacy value must be refused: regex alone must reject them
if WHO.match('agent'): errs.append('regex accepts legacy')
for f in ['north-star','journey-bridge','method','decision-switches','amendments-folded']:
    pass
sw=Y('decision-switches.yaml')['switches']
if not {1,2,3,4,5}<={s['id'] for s in sw} or any('nothing moves if silent' not in s['default'] for s in sw): errs.append('switches')   # extra switches (3b, 6) are allowed; every one must say nothing moves if silent
# cards: every component has a card file (or a stub with status none) whose `component:` names it
cardof={}
for f in sorted(glob.glob(os.path.join(CARDS,'card-*.yaml'))):
    cd=yaml.safe_load(open(f)); cardof.setdefault(cd.get('component'),[]).append(os.path.basename(f))
    if cd.get('status') not in ('none','filled'): errs.append(f"card {os.path.basename(f)}: status {cd.get('status')!r} is not none or filled")
for cid in sorted(comp):
    if cid not in cardof: errs.append(f'component {cid}: no card file in {CARDS}')
for cid in cardof:
    if cid not in comp: errs.append(f'card {cardof[cid]} names component {cid!r} which is not in components.yaml')
print('cards:',sum(len(v) for v in cardof.values()),'files for',len(cardof),'components')
print('who values in ledger:',len(who),sorted(who))
print('components:',len(comp),'gates:',len(ids))
print('LINT FAIL' if errs else 'LINT PASS'); [print(' -',e) for e in errs]; sys.exit(1 if errs else 0)
