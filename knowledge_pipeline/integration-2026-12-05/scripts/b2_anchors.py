#!/usr/bin/env python3
"""B2: NEW measurement. Drop top 1% anchor ids by distinct-story frequency (ceil; one cut-off, fixed in L3198), recompute. Read only on sealed traces. python3 -I b2_anchors.py"""
import json, glob, math, collections
S='/workspace/demo/mockups/structure-live'; O='/workspace/knowledge_pipeline/projects/world-state/runs/pulse/q-b2-anchors/anchors_filtered.json'
def sh(a,b): return {'n':a,'of':b,'pct':round(100*a/b,2) if b else None}
res={}
for w in ('101','102'):
    td='%s/runs-e2e-%s/trace'%(S,w); k=json.load(open(td+'/slow_consolidate/knowledge.json'))
    ids={json.load(open(f))['article_line']['id'] for f in glob.glob(td+'/a/*.json')}
    anch=collections.defaultdict(set)
    for e in k['edges'].values(): anch[e['anchor']]|={f['art'] for f in e['fragments']}
    n=math.ceil(0.01*len(anch)); drop={a for a,_ in sorted(anch.items(),key=lambda kv:(-len(kv[1]),str(kv[0])))[:n]}
    def measure(keep):
        ine=set().union(*[anch[a] for a in keep]); sh2=set().union(*[anch[a] for a in keep if len(anch[a])>=2])
        edges=[e for e in k['edges'].values() if e['anchor'] in keep]
        return {'anchors':len(keep),'anchor_repeat':sh(sum(len(anch[a])>=2 for a in keep),len(keep)),
          'fact_slot_repeat':sh(sum(len({f['art'] for f in e['fragments']})>=2 for e in edges),len(edges)),
          'same_anchor_stories_of_all':sh(len(sh2&ids),len(ids)),'same_anchor_stories_of_stories_with_edges':sh(len(sh2&ine&ids),len(ine&ids))}
    res[w]={'stories':len(ids),'before':measure(set(anch)),'dropped':n,'dropped_min_story_count':min(len(anch[a]) for a in drop),'dropped_examples':[str(a) for a,_ in sorted(((a,len(anch[a])) for a in drop),key=lambda x:-x[1])[:12]],'after':measure(set(anch)-drop)}
json.dump(res,open(O,'w'),indent=1); print(json.dumps(res,indent=1))
