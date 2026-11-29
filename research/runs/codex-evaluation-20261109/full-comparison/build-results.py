from pathlib import Path
import json,csv,re,hashlib
from collections import Counter,defaultdict
O=Path(__file__).resolve().parent;R=O.parents[3]
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
core=read(O/'formal-all-judgments.json');extra=read(O/'supplement-judgments.json');paper=read(O/'paper-rejudgments.json')
assert len(core)==249 and len(extra)==162 and len(paper)==249
assert len({r['document'] for r in core+extra})==34
bind=read(O/'formal-all-bindings.json')+read(O/'supplement-bindings.json')
assert len(bind)==136
for b in bind: assert hashlib.sha256((R/b['path']).read_bytes()).hexdigest()==b['sha256']
prior={r['task_id']:r['sha256'] for r in read(O.parent/'input-bindings.json')}
for b in bind:
 if b['version']!='old': assert prior[b['document']+'-'+b['version']]==b['sha256']
def counts(rs,v):
 c=Counter(r['scores'][v] for r in rs);return {'n':len(rs),'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(rs)}
stats={}
for tag,rs in [('rq2',core),('supplement',extra),('rq2_goals',[r for r in core if r['reference_kind']=='human_goal']),('rq2_actions',[r for r in core if r['reference_kind']=='human_action']),('rq2_supported_or_qualified',[r for r in core if r['reference_status'] in ['supported','qualified']]),('rq2_without_duplicate_historical',[r for r in core if r['reference_status'] not in ['duplicate','historical']])]:
 stats[tag]={v:counts(rs,v) for v in ['old','run01','run02','run03']}
 keys={(r['document'],r['reference_id']) for r in rs};ps=[r for r in paper if (r['document'],r['reference_id']) in keys]
 if ps:
  c=Counter(r['score'] for r in ps);stats[tag]['paper_rq2']={'n':len(ps),'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(ps)}
stats['rq2_stability']={'all3full':sum(all(r['scores'][v]==2 for v in ['run01','run02','run03']) for r in core),'any_full':sum(any(r['scores'][v]==2 for v in ['run01','run02','run03']) for r in core),'all3absent':sum(all(r['scores'][v]==0 for v in ['run01','run02','run03']) for r in core),'score_changes':sum(len({r['scores'][v] for v in ['run01','run02','run03']})>1 for r in core)}
flat=[];paperby={(r['document'],r['reference_id']):r for r in paper}
reviewdir=O/'reviews';reviewdir.mkdir(exist_ok=True)
for d in sorted({r['document'] for r in core+extra}):
 rows=[r for r in core+extra if r['document']==d];txt=[f'# {d} 正式内容对照','',f'参考来源：{"论文RQ2人工G/A条目" if d in {r["document"] for r in core} else "原始人工Goals段（尚未全量裁决来源资格）"}。2完整、1部分、0未表达。','']
 for r in rows:
  txt += [f'## {r["reference_id"]}：{r["reference_text"]}','']
  for v in ['old','run01','run02','run03']:
   flat.append({'document':d,'reference_id':r['reference_id'],'reference_text':r['reference_text'],'version':v,'score':r['scores'][v],'mapped_ids':r['goal_maps'][v],'reason':r.get('rationale',r.get('document_comment'))})
   txt.append(f'- {v}：{r["scores"][v]}；{r["goal_maps"][v] or "无对应"}')
  p=paperby.get((d,r['reference_id']))
  if p:
   txt.append(f'- paper-rq2：{p["score"]}；{"+".join(p["machine_ids"]) or "无对应"}')
   flat.append({'document':d,'reference_id':r['reference_id'],'reference_text':r['reference_text'],'version':'paper-rq2','score':p['score'],'mapped_ids':'+'.join(p['machine_ids']),'reason':p['rationale']})
  txt+=['','理由：'+r.get('rationale',r.get('document_comment')),'']
  if 'source_turns' in r:txt+=['原文：'+', '.join(r['source_turns'])+'；参考资格：'+r['reference_status'],'']
 (reviewdir/(d+'.md')).write_text('\n'.join(txt)+'\n',encoding='utf-8')
with (O/'all-comparisons.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(flat[0]));w.writeheader();w.writerows(flat)
items=read(O/'rq2-items.json');mapped={(r['document'],ref) for r in items if r['kind']=='paper_machine' for ref in re.findall(r'[GA]\d+',r['paper_mapping'])}
audit={'author_statistics_TP':173,'unique_literal_mapped_references':len(mapped),'difference_document':'DOC029','difference_detail':'M2 and M3 both map G6; M1 maps G12, unique=2, Statistics TP=3','author_accuracy_formula':'173/(173+30+76)','author_accuracy':173/279,'author_human_match_rate':173/249,'author_FP_meaning':'machine-only source-traceable content; not automatically hallucination','counts_parsed':{'human_goals':127,'human_actions':122,'machine_rows':157}}
# All 550 original label rows are retained and checked; no semantic transfer to the new graph is inferred.
data=R/'datasets/baselines/paper-study1/study1/data1'
pairs=list(csv.DictReader((data/'comps_final.csv').open(encoding='utf-8-sig')))
assert len(pairs)==550
audit['relation_labels']={'rows':550,'rater1':dict(Counter(p['rater1'] for p in pairs)),'rater2':dict(Counter(p['rater2'] for p in pairs)),'caveat':'Raw labels include REFINED BY/REFINED_BY, FLASE, and blank. Preserve original; no automatic scoring of current AND or multi-type edges.'}
for n,x in [('final-content-summary.json',stats),('paper-author-audit.json',audit)]: (O/n).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'documents':34,'reference_items':411,'local_comparisons':1644,'paper_comparisons':249,'total_comparisons':len(flat),'stability':stats['rq2_stability'],'sensitivity':stats['rq2_supported_or_qualified'],'verified_models':len(bind)},ensure_ascii=False,indent=2))
