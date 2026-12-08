#!/usr/bin/env python3
"""Builds v4/training.html (the Training tab) from /training (same data as training/training.json) and /ops.
Every number is computed from data; prints a number-to-source table. Run from v4/ or anywhere."""
import json, html, re, os, urllib.request, collections
HERE = os.path.dirname(os.path.abspath(__file__))
B = 'http://localhost:18766'
def get(p): return json.load(urllib.request.urlopen(B + p))
TR, O = get('/training'), get('/ops')
TJ = json.load(open('/workspace/knowledge_pipeline/training/training.json'))
E = html.escape
src = []
def S(n, s): src.append((str(n), s)); return str(n)
css = re.search(r'<style>.*?</style>', open(HERE + '/engine.html').read(), re.S).group(0)
css = css.replace('</style>', '''.gt td,.gt th{font-size:12.5px;vertical-align:top;text-align:left}.sym{font-weight:700}.sym.ok{color:var(--good)}.sym.part{color:var(--warn)}.sym.no{color:var(--stop)}.sym.none,.sym.na{color:var(--t3)}
.cv{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:10px}.cvc{border:1px solid var(--line);border-radius:var(--r);padding:10px 12px;background:var(--panel)}.cvc svg{width:100%;height:auto}.cvc .m{font-size:12px;color:var(--t3)}
.tgrid td,.tgrid th{padding:3px 6px;text-align:center;font-size:12px}.tgrid th{color:var(--t2);font-weight:600}.tgrid td:first-child,.tgrid th:first-child{text-align:left}
ol.steps li{margin:6px 0}ul.old li{margin:5px 0}h3{font-size:14px;margin:14px 0 4px;color:var(--t1)}</style>''')

# ---------- numbers ----------
LC = TR['teacher_label_counts']; tot_lab = sum(LC.values())
S(tot_lab, 'training.json teacher_label_counts, sum of 5 teachers')
for k, v in LC.items(): S(v, f'teacher_label_counts.{k}')
sealed_n = re.search(r'sealed set \(([\d,]+) items\)', TR['note']).group(1); S(sealed_n, 'training.json note, sealed set size')
noise = TR['audit']['noise']
fams = [('Encoder: topic, story type, presence', TR['runs']), ('Condition per kind', TR['kinds_runs']), ('Area', TR['area_runs']), ('Answer when sure: coverage against training rows', TR['learning_curves'])]
ncurves = sum(len(l) for _, l in fams); S(ncurves, 'len(runs)+len(kinds_runs)+len(area_runs)+len(learning_curves)')
nactive = sum(1 for _, l in fams for r in l if r.get('active')); S(nactive, 'curves with active true')
upd = max(r['updated'] for _, l in fams for r in l); S(upd[:10], 'newest updated across all curves')
best_t = max(r['sealed']['topic'] for r in TR['runs']); best_s = max(r['sealed']['story_type'] for r in TR['runs']); best_p = max(r['sealed']['presence_f1'] for r in TR['runs'])
BS = TR['baseline_sparse_sealed']
for n, s in [(best_t, 'max runs[].sealed.topic'), (best_s, 'max runs[].sealed.story_type'), (best_p, 'max runs[].sealed.presence_f1'), (BS['topic'], 'baseline_sparse_sealed.topic'), (BS['story_type'], 'baseline_sparse_sealed.story_type'), (BS['presence_f1'], 'baseline_sparse_sealed.presence_f1')]: S(n, s)
V1 = TR['audit']['v1_count']
for k in ('ok', 'models', 'part', 'no', 'none'): S(V1[k], f'audit.v1_count.{k}')
nrec = len(TR['recent_results']); S(nrec, 'len(recent_results)')
nflow = len(TR['next_flow']); flow_done = sum(1 for x in TR['next_flow'] if x['state'].startswith('done')); S(nflow, 'len(next_flow)'); S(flow_done, 'next_flow states starting with done')
nsel = len(TR['selective']); nstu = len(TR['students']); nts = len(TR['teacher_scores']); nmod = len(TR['models'])
for n, s in [(nsel, 'len(selective)'), (nstu, 'len(students)'), (nts, 'len(teacher_scores)'), (nmod, 'len(models)')]: S(n, s)
A = TR['audit']; ncols = len(A['columns']); nrows = len(A['rows']); S(nrows, 'len(audit.rows)'); S(ncols, 'len(audit.columns)')
cellc = collections.Counter(c['s'] for r in A['rows'] for c in r['cells'])
for k, v in cellc.items(): S(v, f'audit cells with s={k}')
cant = [t for t in TR['teacher_scores'] if t['cpu_reader'].lower().startswith('no')]; S(len(cant), 'teacher_scores with cpu_reader starting no')
nlive = len(TR.get('live') or []); S(nlive, 'len(live)')
SV = TR['selective_vs_human']

# ---------- tiles ----------
def tile(cls, big, t, d, m): return f'<div class="tile {cls}"><b>{E(big)}</b><div class="t">{E(t)}</div><div class="d">{E(d)}</div><div class="m">{E(m)}</div></div>'
tiles = ''.join([
 tile('t3', f'{tot_lab:,}', 'Teacher labels in the store', 'Labels written by teacher models for training rows: ' + ', '.join(f'{k} {v:,}' for k, v in LC.items()) + '.', 'Counts only. Measured against nothing: a label count says how much was labelled, not how right it is.'),
 tile('t3', f'{ncurves} runs, {nactive} running', 'Training runs on record', f'Curves in the record, newest updated {upd[:10]}.', 'Counts only. A finished run is a record, not a proof.'),
 tile('t3', f'topic {best_t}, story type {best_s}', 'Best sealed score, encoder runs', f'Old sparse heads on the same set: topic {BS["topic"]}, story type {BS["story_type"]}.', f'Measured against: Sonnet labels on the sealed set of {sealed_n} items. NOT outside truth. Noise across seeds about {noise["topic"]} topic, {noise["story_type"]} story type.'),
 tile('t2' if V1['ok'] == 0 else 't3', f'{V1["ok"]} of {V1["models"]}', 'Models at v1 (every proof step shown)', f'{V1["part"]} partly there, {V1["no"]} tried and failed, {V1["none"]} not started.', 'Measured against: the trust check grid (models x method steps). Counts the older model list, not the live chain.'),
 tile('t3', str(nrec), 'Result files, last 4 days', 'Files written by scored runs recently.', 'Counts only; each file states what it was scored against.'),
])

# ---------- helpers ----------
def tbl(head, rows, cls='gt'):
    h = ''.join(f'<th>{E(x)}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td data-l="{E(head[i])}">{E("" if v is None else str(v))}</td>' for i, v in enumerate(r)) + '</tr>' for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def curve(pts, xmax, best=None, ymin=0.0, ymax=1.0, base=None):
    W, H, L, Bm, T, R = 260, 100, 28, 16, 6, 8
    x = lambda e: L + (W - L - R) * e / (xmax or 1); y = lambda s: T + (H - T - Bm) * (1 - (min(ymax, max(ymin, s)) - ymin) / (ymax - ymin))
    g = ''.join(f'<line x1="{L}" x2="{W-R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="currentColor" stroke-opacity=".12"/><text x="2" y="{y(v)+3:.1f}" font-size="9" fill="currentColor" fill-opacity=".6">{v:.1f}</text>' for v in [ymin, (ymin + ymax) / 2, ymax])
    bl = f'<line x1="{L}" x2="{W-R}" y1="{y(base):.1f}" y2="{y(base):.1f}" stroke="currentColor" stroke-dasharray="4 3" stroke-opacity=".5"/>' if base is not None else ''
    bs = f'<line x1="{x(best):.1f}" x2="{x(best):.1f}" y1="{T}" y2="{H-Bm}" stroke="currentColor" stroke-dasharray="2 3" stroke-opacity=".5"/>' if best is not None else ''
    cols = ['#2b6cb0', '#2f855a', '#b7791f']; ls = ''.join(f'<polyline fill="none" stroke="{cols[i%3]}" stroke-width="2" points="{" ".join(f"{x(a):.1f},{y(b):.1f}" for a, b in p)}"/>' for i, p in enumerate(pts))
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="training curve">{g}{bl}{bs}{ls}<text x="{W-R}" y="{H-3}" font-size="9" text-anchor="end" fill="currentColor" fill-opacity=".6">x max {xmax}</text></svg>'
def cvc(title, sub, svg, foot): return f'<div class="cvc"><b>{E(title)}</b><div class="m">{E(sub)}</div>{svg}<div class="m">{E(foot)}</div></div>'

# ---------- fold: method ----------
step_rows = [
 ('1. Pool', f'Queue items are de-duplicated and sampled into a label store (build_label_store.py, last built 2026-11-04). Run by hand.', 'crosswalk doc section 2'),
 ('2. Tools first', 'Rule tools run on every item; an answer a tool has validated is never sent to a teacher (playbook 15). Designed; the routing is not shown in any record today.', 'crosswalk doc section 2'),
 ('3. Teachers label the rest', f'The store holds {tot_lab:,} labels: ' + ', '.join(f'{LC[k]:,} {k}' for k in LC) + '. A teacher must pass its gate on gold first.', 'training.json teacher_label_counts'),
 ('4. Consensus', 'Keep a label when at least two qualified teachers agree. Designed; the plan is a soft weight, no label dropped.', 'crosswalk doc (label-voting.yaml, tier later)'),
 ('5. Student learns', 'A small CPU model learns from the kept labels. Encoder runs below show topic, story type and presence per epoch; condition and area are small heads on frozen vectors. Run by hand.', 'training.json runs, kinds_runs, area_runs'),
 ('6. Test', f'First the sealed set of {sealed_n} items (agreement with Sonnet, noise about {noise["topic"]} topic), then outside truth where one exists, with leakage checks. A prediction and pass line come first.', 'training.json note, audit.noise'),
 ('7. Adopt', 'Adopt only if it beats the live model; the rule is fixed first; the owner approves.', 'crosswalk doc section 2'),
 ('8. A miss becomes data', 'Nothing schedules a retrain; the Learn stage is a record, not an automated step. The stated retrain-every-10,000-articles rule could not be found in playbook 00 (unsure).', 'crosswalk doc sections 2 and 4 (blind check: unsure)'),
]
method = '<ol class="steps">' + ''.join(f'<li><b>{E(a)}</b>: {E(b)} <span class="muted">[{E(c)}]</span></li>' for a, b, c in step_rows) + '</ol>'
tc = tbl(['Teacher', 'Labels in the store', 'Share'], [(k, f'{v:,}', f'{100*v/tot_lab:.1f}%') for k, v in LC.items()])
for k, v in LC.items(): S(f'{100*v/tot_lab:.1f}%', f'share of {k} in teacher_label_counts')
bvm = '<p class="muted">The fields per BitMob model (data, input, output, trainer, curve, v1, status) are on Engine, one row each. Not repeated here.</p>'
gaps = '<p class="muted">What no record shows yet: lineage from rows to a model, the rate at which teachers agree, a holds-on-newer-data result for most heads, and what each round\'s misses became (crosswalk doc section 3).</p>'

# ---------- fold: curves ----------
cards = {}
c1 = []
for r in sorted(TR['runs'], key=lambda r: r['updated'], reverse=True):
    pts = [[(p['epoch'], p[k]) for p in r['points']] for k in ('topic', 'story_type', 'presence_f1')]
    xm = max(r['planned_epochs'], max(p['epoch'] for p in r['points'])); bi = r['points'][r['best_index']]['epoch']
    c1.append(cvc(r['label'], f'{r["labels"]} labels, planned {r["planned_epochs"]} epochs, updated {r["updated"][:16]}', curve(pts, xm, bi), f'blue topic, green story type, amber presence F1. Stop: {r["stop_reason"]}. Chosen epoch {bi}. Sealed: topic {r["sealed"]["topic"]}, story type {r["sealed"]["story_type"]}, presence F1 {r["sealed"]["presence_f1"]} (old sparse heads {BS["topic"]}, {BS["story_type"]}, {BS["presence_f1"]}).'))
c2 = []
for k in sorted(TR['kinds_runs'], key=lambda r: r['updated'], reverse=True):
    xm = max(p['epoch'] for p in k['points']); S(k['sealed']['n'], f'kinds_runs seed {k["seed"]} sealed.n')
    c2.append(cvc(f'Condition per kind, seed {k["seed"]}', f'{k["task"]}, updated {k["updated"][:16]}', curve([[(p['epoch'], p['dev']) for p in k['points']]], xm, k['points'][k['best_index']]['epoch'], base=k['dev_baseline_most_common_kind']), f'dev micro-F1 every 5 epochs, dashed = most-common-kind baseline {k["dev_baseline_most_common_kind"]}. Stop: {k["stop"]}. Best dev {k["best_dev"]}. Sealed micro-F1 {k["sealed"]["micro_f1"]} on {k["sealed"]["n"]} items, agreement with Sonnet, not outside truth.'))
c3 = []
for k in sorted(TR['area_runs'], key=lambda r: r['updated'], reverse=True):
    xm = max(16, max(p['epoch'] for p in k['points']))
    c3.append(cvc(f'Area head, seed {k["seed"]}', f'{k["task"]}, updated {k["updated"][:16]}', curve([[(p['epoch'], p['dev']) for p in k['points']]], xm, k['best_epoch']), f'dev agreement with its own pseudo-labels (not outside truth). Stop: {k["stop"]}. Held-out MN-DS level 2 exact: fresh {k["fresh"]["head"]} (mapping {k["fresh"]["embedding"]}), fresh2 {k["fresh2"]["head"]} (mapping {k["fresh2"]["embedding"]}).'))
c4 = []
for L in TR['learning_curves']:
    P = L['points']; last = P[-1]
    c4.append(cvc(f'{L["head"]}: share of reads the CPU answers', f'test: {L["test"]}', curve([[(p['rows'] / 1000, p['v6b']['coverage']) for p in P], [(p['rows'] / 1000, p['joined']['coverage']) for p in P]], round(last['rows'] / 1000), None), f'blue v6b embedding, green three encoders joined, x = thousand training rows. At {last["rows"]:,} rows: v6b {100*last["v6b"]["coverage"]:.1f}%, joined {100*last["joined"]["coverage"]:.1f}%. File {L["file"]}.'))
def fam_block(name, cs): return f'<h3>{E(name)} ({len(cs)})</h3><div class="cv">{"".join(cs)}</div>'
live_txt = tbl(['Job', 'State', 'What', 'Updated'], [(j.get('job'), j.get('state'), j.get('progress'), (j.get('updated') or '')[11:16]) for j in TR['live']]) if nlive else f'<p class="muted">Nothing is running ({nlive} jobs in the training record). Jobs are also on the Live tab.</p>'
curves_fold = f'<p class="muted">Every curve in the record, grouped by family. Scores are agreement with Sonnet labels, not outside truth.</p>' + fam_block('Encoder: topic, story type, presence', c1) + fam_block('Condition per kind', c2) + fam_block('Area', c3) + fam_block('Answer when sure: coverage against training rows', c4) + f'<h3 id="live-now">Live now</h3>{live_txt}'

# ---------- fold: teacher / answer when sure ----------
pc = lambda x: f'{100*x:.1f}%'
sel = tbl(['Head', 'Student input', 'Trained on', 'Coverage', 'True-positive rate', 'False positives', 'Worst split', 'File'], [(r['head'], r['input'], r['trained_on'], pc(r['coverage']), r['tpr'], r['fpr'], r['fpr_worst'], r['file']) for r in TR['selective']])
svh = f'<p>Against human labels (CheckThat, {SV["n"]:,} sentences): the CPU answers {pc(SV["coverage"])} of them; on those its balanced accuracy is {SV["student_on_answered"]} and the teacher\'s on the same sentences {SV["teacher_on_same_rows"]}. Teacher alone {SV["teacher_alone_all"]}, hybrid (CPU where sure, teacher elsewhere) {SV["hybrid_all"]}. File {E(SV["file"])}.</p>'
for n, s in [(SV['n'], 'selective_vs_human.n'), (pc(SV['coverage']), 'selective_vs_human.coverage'), (SV['student_on_answered'], 'selective_vs_human.student_on_answered'), (SV['teacher_on_same_rows'], 'selective_vs_human.teacher_on_same_rows'), (SV['teacher_alone_all'], 'selective_vs_human.teacher_alone_all'), (SV['hybrid_all'], 'selective_vs_human.hybrid_all')]: S(n, s)
ts = tbl(['Head', 'Latest result against public truth (2026-11-12)', 'Can the CPU reader replace the teacher?'], [(r['head'], r['score'], r['cpu_reader']) for r in TR['teacher_scores']])
sel_fold = f'<p>The CPU student answers only when confident and sends the rest to the teacher. Coverage is the share of reads the CPU answers. The rule was fixed in advance: at most 0.25% false positives and 5% misses against the teacher label, thresholds fitted on one half of the stories and tested on the other. Target (Step 1 tolerance): true-positive rate 0.90 to 0.95 at false-positive rate 0.001 to 0.0025. Measured against the teacher label, not human truth, except the CheckThat line.</p><h3 id="sel-table">Answer when sure ({nsel} heads)</h3>{sel}<h3 id="sel-human">Against human labels</h3>{svh}<p class="muted">Teacher scores against public truth ({nts} heads) are in the Invite below.</p>'

# ---------- fold: students and entity extractors ----------
stu = tbl(['Task', 'What', 'Text view', 'Trained on', 'Presence AUROC', 'Direction accuracy', 'File'], [(s['task'], s['label'], s['view'], s['labels'], s.get('presence_auroc'), s.get('direction_accuracy'), s['file']) for s in TR['students']])
EB = TR['entity_bakeoff']; ebs = EB['systems']; S(EB['sentences'], 'entity_bakeoff.sentences'); S(EB['gold_spans'], 'entity_bakeoff.gold_spans')
eb = tbl(['System', 'Exact F1', 'Overlap F1'], [(k, s.get('exact_f1', 'install error'), s.get('iou50_f1', '')) for k, s in ebs.items()])
stu_fold = f'<h3 id="students">CPU students and heads on the engine stories ({nstu})</h3><p class="muted">Agreement with the older engine\'s stored reading on its stories, never trained on a scored story. Bars: presence AUROC 0.87, direction accuracy 0.76; majority guess for direction 0.671. Older consumer, so reference.</p>{stu}<h3 id="entity">Entity extractors</h3><p class="muted">Few-NERD sample, {EB["sentences"]:,} sentences, {EB["gold_spans"]:,} gold spans, type ignored, Wikipedia text. This is the training record of the live step ner_fewnerd, measured on outside public text, not on live items.</p>{eb}'

# ---------- fold: trust check ----------
SYM = {'ok': '✓', 'part': '◐', 'no': '✗', 'none': '–', 'na': '·'}; WORD = {'ok': 'shown', 'part': 'partly shown', 'no': 'tried, failed', 'none': 'not started', 'na': 'not applicable'}
grid = '<table class="tgrid"><thead><tr><th>Model</th>' + ''.join(f'<th>{E(c)}</th>' for c in A['columns']) + '</tr></thead><tbody>' + ''.join('<tr><td>' + E(r['model']) + '</td>' + ''.join(f'<td><span class="sym {c["s"]}" title="{E(WORD[c["s"]])}: {E(c["t"])}">{SYM[c["s"]]}</span></td>' for c in r['cells']) + '</tr>' for r in A['rows']) + '</tbody></table>'
gapsl = sorted(((r['model'], sum(c['s'] == 'none' for c in r['cells']), sum(c['s'] != 'na' for c in r['cells'])) for r in A['rows']), key=lambda t: -t[1])[:5]
noshown = [c for i, c in enumerate(A['columns']) if all(r['cells'][i]['s'] != 'ok' for r in A['rows'])]; S(len(noshown), 'audit columns with no ok cell')
steps_ok = cellc.get('ok', 0); S(steps_ok, 'audit ok cells'); total_cells = nrows * ncols; S(total_cells, 'audit rows x columns'); full = sum(all(c['s'] == 'ok' for c in r['cells']) for r in A['rows']); S(full, 'audit rows with every cell ok'); S(nmod, 'len(models)')
kpis = f'<p id="kpis">{full} of {nmod} models with every step shown ({nrows} audit rows; the older tab divided by the {nmod} model list). {steps_ok} of {total_cells} steps shown. {sum(1 for j in TR["live"] if j.get("state")=="running")} jobs running now.</p>'
evid = ''.join(f'<details><summary>{E(r["model"])}</summary><div><ul>' + ''.join(f'<li>{SYM[c["s"]]} {E(A["columns"][i])}: {E(c["t"])}' + (f' [{E(c["src"])}]' if c.get('src') else '') + '</li>' for i, c in enumerate(r['cells'])) + '</ul></div></details>' for r in A['rows'])
trust_fold = (f'{kpis}<h3 id="trust">Trust check: every model against every stage of the method</h3><p class="muted">{SYM["ok"]} shown by a result file, {SYM["part"]} shown but weak or not independent, {SYM["no"]} tried and failed, {SYM["none"]} not started (a gap), {SYM["na"]} not applicable. Hover a cell for its evidence. Models at v1: {V1["ok"]} of {V1["models"]} ({V1["part"]} partly, {V1["no"]} failed, {V1["none"]} not started).</p>'
  f'<p class="muted">Gaps, most first: ' + E(' · '.join(f'{m} {n} of {k} not started' for m, n, k in gapsl)) + f'. Steps with no ✓ in any model: {E(", ".join(noshown) or "none")}.</p>{grid}'
  f'<h3 id="works">What works</h3><ul>' + ''.join(f'<li>✓ {E(x)}</li>' for x in A['works']) + f'</ul><h3 id="doesnt">What doesn\'t work, or isn\'t proven</h3><ul>' + ''.join(f'<li>✗ {E(x)}</li>' for x in A['doesnt']) + f'</ul><h3 id="evidence">Evidence behind each cell</h3>{evid}')
for n, s in [(len(A['works']), 'len(audit.works)'), (len(A['doesnt']), 'len(audit.doesnt)')]: S(n, s)

# ---------- fold: next steps and result files ----------
nf = tbl(['#', 'Step', 'State', 'Why', 'Needs'], [(x['n'], x['step'], x['state'], x['why'], x['gate']) for x in TR['next_flow']])
rf = tbl(['Result file (newest first)', 'Updated (UTC)', 'First values'], [(r['file'], r['updated'], r['summary']) for r in TR['recent_results']])
next_fold = f'<h3 id="next">What\'s next, in order ({nflow} steps, {flow_done} done)</h3>{nf}<h3 id="results">Result files, last 4 days ({nrec})</h3>{rf}'

# ---------- old record fold ----------
OLD = [
 ('Models for the seven stages are not grouped here yet.', 'Banner above the old fold (it also said everything below is the first engine record, newest curve 2026-11-12). Replaced by this page head.', None),
 ('Older consumer training record (reference only)', 'The closed fold that held every block below. Now this fold.', None),
 ('models with every step shown', 'Old KPI card, with its two siblings "steps shown" and "jobs running now". Kept as one line.', 'f-trust'),
 ('Trust check: every model against every stage of the method', f'{nrows} models by {ncols} method steps, symbols, hover evidence, v1 count, gaps line.', 'f-trust'),
 ('Live now', 'Jobs table, refreshed every 3 minutes; empty today. Duplicate of Live tab, kept.', 'f-curves'),
 ("What's next, in order", f'{nflow} steps with state, why, needs.', 'f-next'),
 ('Training curves · newest first', 'Every curve by family; the old tab also split them into changed in the last 24 hours and earlier. Here grouped by family with update dates.', 'f-curves'),
 ('Answer when sure: how much reading the CPU can take off the teacher', f'{nsel} heads, Step 1 tolerance, the human-labels line.', 'f-sel'),
 ('Result file (newest first, last 4 days)', f'{nrec} result files. Table inside the Answer-when-sure block in the old tab.', 'f-next'),
 ('Latest result against public truth (2026-11-12)', f'Teacher scores, {nts} heads, with whether the CPU reader can replace the teacher. Shown in the Invite.', 'invite'),
 ('CPU students and heads on the engine stories', f'{nstu} students on the older engine\'s stories.', 'f-stu'),
 ('Reference · open a panel to read it', 'Heading over six panels, listed next.', None),
 ('What works', f'{len(A["works"])} findings.', 'f-trust'),
 ("What doesn't work, or isn't proven", f'{len(A["doesnt"])} findings.', 'f-trust'),
 ('Evidence behind each cell', 'One section per model.', 'f-trust'),
 ('Every model: data, input, output, state', f'{nmod} models. Shown on Engine, one row each, not repeated here.', 'ENGINE'),
 ('Entity extractors', 'Few-NERD bake-off per system.', 'f-stu'),
 ('How to read this tab', 'The training.json note (scores are agreement with Sonnet on the sealed set, not outside truth). Shown in the page head and every score label.', None),
]
S(len(OLD), 'old blocks listed in the old-record fold')
def old_li(h, d, a):
    if a == 'ENGINE': lk = ' <a href="engine.html">open Engine</a>'
    elif a: lk = f' <a href="#{a}" onclick="var e=document.getElementById(\'{a}\');if(e){{e.open=true}}">open the fold</a>'
    else: lk = ''
    return f'<li><b>{E(h)}</b>: {E(d)}{lk}</li>'
old_fold = f'<p class="muted">Every block of the old Training tab, with its old heading verbatim. Nothing was dropped; two duplicates of other tabs are kept as one line each.</p><ul class="old">' + ''.join(old_li(*o) for o in OLD) + '</ul>'

# ---------- hook ----------
hook = f'{len(cant)} of {nts} teacher heads scored against public truth say the CPU reader cannot replace the teacher yet. See the scores and the teacher setup.'

def fold(i, summ, body, quiet=False): return f'<details name="more" id="{i}"{" class=quiet" if quiet else ""}><summary>{E(summ)}</summary><div>{body}</div></details>'
folds = ''.join([
 fold('f-method', f'How the training set is built, step by step ({len(step_rows)} steps, {len(LC)} teachers)', f'{method}<h3>Teachers and label counts</h3>{tc}{bvm}{gaps}'),
 fold('f-curves', f'Training runs and curves ({ncurves}, {nactive} running)', curves_fold),
 fold('f-sel', f'Teacher and answer-when-sure record ({nsel} heads, {nts} teacher scores)', sel_fold),
 fold('f-stu', f'Students and entity extractors ({nstu} students, {len(ebs)} extractors)', stu_fold),
 fold('f-trust', f'Trust check: {nrows} models by {ncols} method steps', trust_fold),
 fold('f-next', f'What is next, and recent result files ({nflow} steps, {nrec} files)', next_fold),
])
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Training (mock-up v4)</title><link rel="stylesheet" href="common.css">{css}</head><body><div class="wrap">
<div class="shell"><span class="dot"></span><span>{E(O["health"]["verdict"])}: {E(O["health"]["last"])}</span></div>
<h1>Training</h1>
<p class="job">This page answers: how the training data and the BitMob models were made, what each training run scored, and what has not been proven.</p>
<p class="muted">Every score here is agreement with Sonnet labels on a sealed set of {E(sealed_n)} items, not outside truth, unless a line says it uses public data. Data built {E(TR["built"][:16].replace("T"," "))} UTC.</p>
<div class="lbl">Focus: how much was trained, and how much is proven?</div>
<div class="tiles">{tiles}</div>
<div class="lbl">Groups (open one)</div>
{folds}
<div class="lbl">Invite</div>
<details name="more" id="invite"><summary class="hook">{E(hook)}</summary><div><h3 id="teacher-scores">Teacher scores against public truth ({nts} heads)</h3>{ts}<p class="muted">The CPU reader answers only when sure; the rest stays with the teacher (see the answer-when-sure group). Agreement between our own models is not accuracy; public truth sets are.</p></div></details>
{fold("f-old", f"Older training record ({len(OLD)} blocks, reference only)", old_fold, True)}
<footer>Mock-up v4, built by build_training.py from /training (same as training.json) and /ops, nothing wired.</footer></div></body></html>'''
open(HERE + '/training.html', 'w').write(page)
print('wrote training.html', len(page))
for n, s in src: print(f'{n:>12}  {s}')
