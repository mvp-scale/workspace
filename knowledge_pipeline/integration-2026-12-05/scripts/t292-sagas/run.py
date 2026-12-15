"""T292 sagas by actors. Run once; nothing tuned after results. CPU only, no model, no article text printed.
Plainer-rule choices fixed BEFORE running:
 1. Story = rule A2 key (category, lowercased heading: depth-1 text, or parent heading of depth>=2 bullets) seen on >=2 dates
    in data/anchors/current_events/20*.json. Truth = same key. (Plan names rule A2; F6 gives 39.)
 2. Unit = (story key, date). Actors of a unit = wikilink targets of its depth>=3 detail bullets, minus any link that is also
    a link of a depth-1/2 heading line (so the heading cannot leak the answer). Lower-cased.
 3. Linking: for each unit that is NOT the story's first date, pick the earlier-dated unit (any of the candidate stories) with
    the highest Jaccard of actors; no overlap or a tie for best = no link = counted wrong. Score = share of such units linked
    to a unit of the same story.
 4. Control: shuffle the story labels across all units (200 times, seed 20261215), same linking, same scoring.
 5. Power check: 'enough' = 2 x SE of a proportion at baseline 5/6 with n = real story count is at most the plan margin 0.12.
 6. Same vs cross sub-concept split is NOT done here (no sub-concept field in the data); noted as not run.
"""
import json, glob, random, math, statistics, os
from collections import defaultdict
D='/workspace/data/anchors/current_events/'
units=defaultdict(lambda: {'act':set(),'head':set()})
dates=defaultdict(set)
for f in sorted(glob.glob(D+'20*.json')):
    d=json.load(open(f)); day=d['date']
    for b in d['bullets']:
        dep=int(b['depth']); key=(b['category'],(b['text'] if dep==1 else (b['parent'] or b['text'])).lower()) if dep<=2 or b.get('parent') else None
        if dep==1: key=(b['category'],b['text'].lower())
        else: 
            # walk up: for depth>=2 the story heading is the depth-1 ancestor; F6 A2 uses parent heading text as given
            key=(b['category'],(b['parent'] or '').lower())
        # A2: key from heading text or the parent heading of deeper bullets
        u=units[(key,day)]
        links=[l.lower() for l in (b.get('wikilinks') or [])]
        if dep<=2: u['head'].update(links)
        else: u['act'].update(links)
        dates[key].add(day)
stories=[k for k,v in dates.items() if len(v)>=2]
n=len(stories)
SE=math.sqrt((5/6)*(1/6)/n); margin_need=0.12
print(f"POWER CHECK: n={n} candidate stories; SE of a share near 5/6 = {SE:.3f}; 2xSE = {2*SE:.3f}; plan margin 0.12; enough to show a difference: {'YES' if 2*SE<=margin_need else 'NO'}")
U=[]
for (k,day),v in units.items():
    if k in set(stories):
        U.append((day,k,frozenset(v['act']-v['head'])))
U.sort(key=lambda x:(x[0],x[1]))
first={k:min(dates[k]) for k in stories}
def score(labels):
    ok=tot=0
    for i,(day,_,a) in enumerate(U):
        lab=labels[i]
        if day==first_by_label[lab] if False else False: pass
    return None
def run(labels):
    fd={}
    for i,(day,_,_) in enumerate(U):
        fd[labels[i]]=min(fd.get(labels[i],day),day)
    ok=tot=0
    for i,(day,_,a) in enumerate(U):
        if day==fd[labels[i]]: continue
        best=0;bl=[]
        for j,(d2,_,a2) in enumerate(U):
            if d2>=day: continue
            un=len(a|a2); s=len(a&a2)/un if un else 0
            if s>best: best=s;bl=[j]
            elif s==best and s>0: bl.append(j)
        tot+=1
        if best>0 and len(bl)==1 and labels[bl[0]]==labels[i]: ok+=1
    return ok/tot if tot else 0.0,tot
true_lab=[k for _,k,_ in U]
sc,tot=run(true_lab)
rng=random.Random(20261215); ctr=[]
for _ in range(200):
    l=true_lab[:]; rng.shuffle(l); ctr.append(run(l)[0])
cm=statistics.mean(ctr); se=statistics.stdev(ctr); gap=(sc-cm)/se if se else float('inf')
print(f"units={len(U)} scored_units={tot}; link score={sc:.3f}; control mean={cm:.3f}; margin of error (SE of control scores)={se:.3f}; gap={gap:.1f} margins; bar 2 margins: {'PASS' if gap>=2 else 'FAIL'}")
res={'card':'T292','rule':'A2','n_stories':n,'se_baseline':SE,'two_se':2*SE,'power_enough':2*SE<=margin_need,'units':len(U),'scored_units':tot,'score':sc,'control_mean':cm,'control_se':se,'gap_in_margins':gap,'controls':200,'seed':20261215,'pass_line2':gap>=2,'sub_concept_split':'not run'}
json.dump(res,open('/workspace/data/probe-runs-v2/t292/result.json','w'),indent=1)
