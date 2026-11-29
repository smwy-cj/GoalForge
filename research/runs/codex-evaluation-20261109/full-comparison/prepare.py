from pathlib import Path
import json, csv, ast, hashlib
O=Path(__file__).resolve().parent; R=O.parents[3]
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
A=[json.loads(x) for x in (R/'datasets/processed/goalforge-v1/upstream_reference/original_annotations.jsonl').read_text(encoding='utf-8').splitlines()]
P=read(R/'datasets/baselines/paper-study1/study1/data1/summarized.json')
W=R/'extra/runs/workbuddy-newskills-20261103-0015'
idx=[json.loads(x) for x in (W/'run-index.jsonl').read_text(encoding='utf-8').splitlines()]
old=list(csv.DictReader((R/'extra/runs/codex-comparison-revised-2026-10-25/document-summary.csv').open(encoding='utf-8-sig')))
inventory=[]; nodes=[]; bindings=[]
for a in sorted(A,key=lambda x:x['document_id']):
 d=a['document_id']; lines=[f'# {d} 全量对照材料','', '这是材料包。正式参考内容对照见reviews/'+d+'.md；未宣称所有人工模型节点或动作已逐项定真。人工文字、模型节点与论文生成目标分开保留，不自动视为Gold。','', '## 人工目标与动作原文','',a['actions'] or '（空）','', '## 人工模型节点（静态解析，未执行代码）','']
 code=a['goalmodel_code_not_executed']; ns=[];error=None
 try:
  tree=ast.parse(code)
  for n in ast.walk(tree):
   if isinstance(n,ast.Call):
    f=n.func.id if isinstance(n.func,ast.Name) else ''
    if f.endswith('Goal'):
     kw={k.arg:k.value for k in n.keywords}
     name=ast.literal_eval(kw['name']) if 'name' in kw and isinstance(kw['name'],ast.Constant) else None
     ns.append({'document':d,'class':f,'name':name,'line':n.lineno,'raw':ast.get_source_segment(code,n)})
 except (SyntaxError,ValueError) as e:error=str(e)
 nodes.extend(ns)
 lines.extend(f'- {n["class"]}: {n["name"]}（源码行 {n["line"]}）' for n in ns)
 if error:lines.append('解析失败，须查原始代码：'+error)
 h=next(x for x in old if x['document_id']==d);op=R/'extra'/h['model_path'];om=read(op)
 for title,model,path in [('第一次修改后旧版',om,op)]+[(x['run_id'],read(W/x['delivery_path']/'goal-model.json'),W/x['delivery_path']/'goal-model.json') for x in sorted(idx,key=lambda x:x['run_id']) if x['document_id']==d]:
  lines+=['',f'## {title}','']
  for g in model['goals']:lines.append(f'- **{g["goal_id"]}** {g["statement"]}；条件：'+json.dumps(g.get('conditions',[]),ensure_ascii=False))
  bindings.append({'document':d,'version':title,'path':str(path.relative_to(R)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 pg=P[str(int(d[3:]))];lines+=['','## 论文公开建模输入目标','']
 lines.extend(f'- P{i:03d}: {g}' for i,g in enumerate(pg,1))
 (O/f'{d}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 inventory.append({'document':d,'human_text_present':bool(a['actions'].strip()),'human_model_present':bool(code.strip()),'parsed_goal_nodes':len(ns),'parse_error':error,'paper_goals':len(pg),'old_goals':len(om['goals']),'new_goals':sum(x['counts']['goals'] for x in idx if x['document_id']==d),'semantic_status':'pending'})
for name,value in [('inventory.json',inventory),('human-model-nodes.json',nodes),('bindings.json',bindings)]: (O/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'documents':len(inventory),'paper_goals':sum(x['paper_goals'] for x in inventory),'human_goal_nodes':len(nodes),'parse_failures':[x['document'] for x in inventory if x['parse_error']],'missing_text':[x['document'] for x in inventory if not x['human_text_present']],'missing_models':[x['document'] for x in inventory if not x['human_model_present']]},ensure_ascii=False))
