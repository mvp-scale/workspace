import json,sqlite3,os,sys
tr,out=sys.argv[1],sys.argv[2]; sc=tr+'/slow_consolidate/'
k=json.load(open(sc+'knowledge.json')); c=json.load(open(sc+'consolidated.json')); e=json.load(open(sc+'evolved.json'))
d=sqlite3.connect('file:'+tr+'/queue_rows.sqlite?mode=ro',uri=True)
n,body,teaser=d.execute("select count(*),sum(length(body)),sum(length(teaser)) from items").fetchone()
sizes={f:os.path.getsize(sc+f) for f in ['knowledge.json','consolidated.json','evolved.json','educate_index.json','resource_state.json','truth.json']}
f=k['funnel']; j=k['join']
res={"articles_in":n,"body_chars_in":body,"teaser_chars_in":teaser,
 "out":{"raw_facts":f['facts_raw'],"fragments":f['fragments'],"assertions":f['assertions'],"merged_edges":c['counts']['edges'],"concepts":f['concepts'],"capabilities":f['capabilities'],"clusters":e['counts']['clusters']},
 "stored_bytes":sizes,"stored_bytes_total":sum(sizes.values()),"stored_bytes_main":sizes['knowledge.json']+sizes['consolidated.json'],
 "ratio_total_to_body_chars":round(sum(sizes.values())/body,1),"ratio_main_to_body_chars":round((sizes['knowledge.json']+sizes['consolidated.json'])/body,1),
 "dropped":[{"what":"fragments collapsed (same story root or near-identical sentence)","count":j['independence']['collapsed']},
  {"what":"raw facts not kept as fragments (for example subject equals object)","count":f['facts_raw']-f['fragments']},
  {"what":"slots merged into another slot by the fact join","count":j['merged_slots']},
  {"what":"contested items dropped","count":sum(j['contested_dropped'].values()) if j['contested_dropped'] else 0}],
 "dropped_share_of_raw_facts_pct":round(100*(f['facts_raw']-f['assertions'])/f['facts_raw'],1)}
json.dump(res,open(out,'w'),indent=1); print(json.dumps(res))
