from pathlib import Path
import json, hashlib, subprocess, sys, collections
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
SRC=ROOT/'research/runs/workbuddy-newskills-20261103-0015'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[json.loads(s) for s in (SRC/'run-index.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
results=[]; binding=[]
for i,row in enumerate(rows):
 d=SRC/row['delivery_path']; a=d.parent; m=read(d/'goal-model.json'); manifest=read(d/'manifest.json')
 errors=[]
 for item in manifest['files']:
  p=d/item['path']
  if not p.is_file() or sha(p)!=item['sha256']: errors.append(item['path'])
 check=OUT/'checks'/row['task_id']; check.mkdir(parents=True,exist_ok=True)
 commands=[['skills/goal-model-building/scripts/kaos_model.py','inspect',str(d/'goal-model.json'),str(check/'inspection.json')],
 ['skills/goal-extraction/scripts/check_coverage.py','check','--source-input',str(a/'work/source-input.json'),'--source',str(a/'work/source.txt'),'--windows',str(a/'work/source-windows.json'),'--candidates',str(a/'raw-candidates.json'),'--extraction',str(a/'extraction.json'),'--ledger',str(a/'extraction-ledger.json'),'--output',str(check/'coverage.json')]]
 exits=[]
 for k,cmd in enumerate(commands):
  p=subprocess.run([sys.executable,'-B','-X','utf8',*cmd],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace')
  save(check/f'command-{k}.json',{'argv':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr});exits.append(p.returncode)
 results.append({'task_id':row['task_id'],'document_id':row['document_id'],'manifest_matches_index':sha(d/'manifest.json')==row['delivery_manifest_sha256'],'file_hash_errors':errors,'inspect_exit':exits[0],'coverage_exit':exits[1],'goals':len(m['goals']),'relations':len(m['relations']),'groups':len(m['refinement_groups']),'established':sum(g.get('status')=='supported' and g.get('completeness')=='complete' for g in m['refinement_groups']),'model_sha256':sha(d/'goal-model.json')})
 binding.append({'task_id':row['task_id'],'path':str(d.relative_to(ROOT)),'sha256':sha(d/'goal-model.json')})
 save(OUT/'audit-results.json',results)
 if (i+1)%20==0: print('Checked',i+1,flush=True)
save(OUT/'input-bindings.json',binding)
save(OUT/'audit-summary.json',{'tasks':len(results),'documents':len({x['document_id'] for x in results}),'totals':{k:sum(x[k] for x in results) for k in ['goals','relations','groups','established']},'manifest_mismatches':[x['task_id'] for x in results if not x['manifest_matches_index'] or x['file_hash_errors']],'inspect_exit_counts':dict(collections.Counter(x['inspect_exit'] for x in results)),'coverage_exit_counts':dict(collections.Counter(x['coverage_exit'] for x in results)),'zero_relations':[x['task_id'] for x in results if not x['relations']],'semantic_review':'not_completed'})
print((OUT/'audit-summary.json').read_text(encoding='utf-8'))
