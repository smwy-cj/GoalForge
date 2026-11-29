from pathlib import Path
import json,csv,runpy,re,hashlib
from collections import Counter
O=Path(__file__).resolve().parent;R=O.parents[3];W=R/'extra/runs/workbuddy-newskills-20261103-0015'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
items=read(O/'rq2-items.json');D=runpy.run_path(str(O/'formal-data.py'))['D']
out=read(O/'formal-batch1-judgments.json')
idx=[json.loads(s) for s in (W/'run-index.jsonl').read_text(encoding='utf-8').splitlines()]
hist=list(csv.DictReader((R/'extra/runs/codex-comparison-revised-2026-10-25/document-summary.csv').open(encoding='utf-8-sig')))
for doc,rs in D.items():
 refs={r['id']:r for r in items if r['document']==doc and r['kind']!='paper_machine'}
 assert set(refs)=={r[0] for r in rs}, (doc,set(refs)-{r[0] for r in rs})
 for iid,sc,mp,ts,status,reason in rs:
  assert len(sc)==4 and len(mp.split('|'))==4
  out.append({'document':doc,'reference_id':iid,'reference_text':refs[iid]['text'],'reference_kind':refs[iid]['kind'],'source_turns':[doc+':T'+t.zfill(3) for t in ts.split(',')],'reference_status':status,'scores':dict(zip(['old','run01','run02','run03'],map(int,sc))),'goal_maps':dict(zip(['old','run01','run02','run03'],mp.split('|'))),'rationale':reason,'reviewer':'Codex posterior nonblind','review_date':'2026-11-10'})
models={};bindings=[]
for d in sorted({r['document'] for r in out}):
 for v in ['old','run01','run02','run03']:
  p=R/'extra'/next(r['model_path'] for r in hist if r['document_id']==d) if v=='old' else W/next(r['delivery_path'] for r in idx if r['task_id']==d+'-'+v)/'goal-model.json'
  models[d,v]=read(p);bindings.append({'document':d,'version':v,'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
for row in out:
 d=row['document'];source=read(W/f'inputs/source/{d}.json');assert set(row['source_turns'])<={t['source_id'] for t in source['turns']}
 row['source_quotes']=[{'source_id':t['source_id'],'text':t['text']} for t in source['turns'] if t['source_id'] in row['source_turns']]
 for v,mp in row['goal_maps'].items():
  ids={g['goal_id'] for g in models[d,v]['goals']}; canonical=[]
  for token in filter(None,mp.split('+')):
   if token in ids:canonical.append(token);continue
   n=int(token[1:]);matches=[i for i in ids if int(re.search(r'G(\d+)$',i).group(1))==n]
   assert len(matches)==1,(d,v,token);canonical.append(matches[0])
  row['goal_maps'][v]='+'.join(canonical)
assert len(out)==249 and len({(r['document'],r['reference_id']) for r in out})==249
summary=[]
for d in sorted({r['document'] for r in out}):
 rr=[r for r in out if r['document']==d];s={'document':d,'references':len(rr)}
 for v in ['old','run01','run02','run03']:s[v+'_full']=sum(r['scores'][v]==2 for r in rr)
 summary.append(s)
def metric(rr,v):
 c=Counter(r['scores'][v] for r in rr);return {'n':len(rr),'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(rr)}
strict=[r for r in out if r['reference_status']=='supported']
stats={'documents':15,'references':249,'comparisons':996,'all_content':{v:metric(out,v) for v in ['old','run01','run02','run03']},'supported_only':{v:metric(strict,v) for v in ['old','run01','run02','run03']},'reference_statuses':dict(Counter(r['reference_status'] for r in out)),'remaining_rq2_references':0,'note':'Content correspondence, not precision/recall; supported-only is a reviewer-selected sensitivity, not new Gold. Repeats are not independent.'}
for name,x in [('formal-all-judgments.json',out),('formal-all-summary.json',stats),('formal-all-bindings.json',bindings)]: (O/name).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (O/'formal-all-documents.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
print(json.dumps(stats,ensure_ascii=False,indent=2))
