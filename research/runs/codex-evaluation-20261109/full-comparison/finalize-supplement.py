from pathlib import Path
import json,re,csv,runpy,hashlib
from collections import Counter
O=Path(__file__).resolve().parent;R=O.parents[3];W=R/'extra/runs/workbuddy-newskills-20261103-0015'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
module=runpy.run_path(str(O/'supplement-data.py'));D=module['D'];notes=module['NOTES']
a=[json.loads(s) for s in (R/'datasets/processed/goalforge-v1/upstream_reference/original_annotations.jsonl').read_text(encoding='utf-8').splitlines()]
idx=[json.loads(s) for s in (W/'run-index.jsonl').read_text(encoding='utf-8').splitlines()];hist=list(csv.DictReader((R/'extra/runs/codex-comparison-revised-2026-10-25/document-summary.csv').open(encoding='utf-8-sig')))
out=[];summary=[];bindings=[]
for d,rs in D.items():
 text=next(r['actions'] for r in a if r['document_id']==d);text=re.split(r'^\s*Actions?\b.*$',text,flags=re.M|re.I)[0]
 refs=[re.sub(r'^\s*\*\s*','',s).strip() for s in text.splitlines() if s.strip() and not re.match(r'^[\ufeff\s]*Goals\b',s,re.I)]
 assert len(refs)==len(rs),(d,len(refs),len(rs))
 models={}
 for v in ['old','run01','run02','run03']:
  path=R/'extra'/next(r['model_path'] for r in hist if r['document_id']==d) if v=='old' else W/next(r['delivery_path'] for r in idx if r['task_id']==d+'-'+v)/'goal-model.json'
  models[v]=read(path);bindings.append({'document':d,'version':v,'path':str(path.relative_to(R)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 for n,(ref,(sc,maps)) in enumerate(zip(refs,rs),1):
  assert len(sc)==len(maps.split('|'))==4
  mm={}
  for v,mp in zip(['old','run01','run02','run03'],maps.split('|')):
   ids={g['goal_id'] for g in models[v]['goals']};tokens=[]
   for t in filter(None,mp.split('+')):
    if t in ids:tokens.append(t);continue
    possible=[i for i in ids if int(re.search(r'G(\d+)$',i).group(1))==int(t[1:])]
    assert len(possible)==1,(d,v,t);tokens.append(possible[0])
   mm[v]='+'.join(tokens)
  out.append({'document':d,'reference_id':f'H{n:02d}','reference_text':ref,'reference_kind':'raw_human_Goals_section','source_validation':'not_fully_adjudicated','scores':dict(zip(['old','run01','run02','run03'],map(int,sc))),'goal_maps':mm,'document_comment':notes[d],'reviewer':'Codex posterior nonblind','review_date':'2026-11-10'})
 rr=[r for r in out if r['document']==d];s={'document':d,'references':len(rr)}
 for v in ['old','run01','run02','run03']:s[v+'_full']=sum(r['scores'][v]==2 for r in rr)
 summary.append(s)
for name,x in [('supplement-judgments.json',out),('supplement-bindings.json',bindings)]: (O/name).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (O/'supplement-documents.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
stats={'documents':len(D),'references':len(out),'comparisons':len(out)*4,'note':'Content correspondence of raw Goals sections. Not the same reference population as RQ2; not source-validated Gold; not full Actions/model-node review. Do not pool rates.'}
for v in ['old','run01','run02','run03']:
 c=Counter(r['scores'][v] for r in out);stats[v]={'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(out)}
(O/'supplement-summary.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(stats,ensure_ascii=False,indent=2))
