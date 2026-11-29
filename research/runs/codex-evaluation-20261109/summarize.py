"""Recompute descriptive results from frozen models and explicit human-readable judgments."""
from pathlib import Path
import csv, json, hashlib
from collections import Counter
from statistics import mean

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
WB = ROOT / 'research/runs/workbuddy-newskills-20261103-0015'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name, value): (OUT/name).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def csvout(name, rows):
    with (OUT/name).open('w', newline='', encoding='utf-8-sig') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
rows=[json.loads(s) for s in (WB/'run-index.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
assert len(rows)==102 and len({r['task_id'] for r in rows})==102
models={r['task_id']:read(WB/r['delivery_path']/'goal-model.json') for r in rows}
bindings={r['task_id']:sha(WB/r['delivery_path']/'goal-model.json') for r in rows}
prior=read(OUT/'input-bindings.json')
assert all(bindings[r['task_id']]==r['sha256'] for r in prior), 'Models changed since engineering audit'
new=read(OUT/'intent-assessments.json')['documents']
old=read(OUT/'old-intent-assessments.json')['documents']
hist=list(csv.DictReader((ROOT/'research/runs/codex-comparison-revised-2026-10-25/document-summary.csv').open(encoding='utf-8-sig')))
judgments=[]; source_bindings=[]; summaries=[]
for doc in sorted(new):
    invpath=ROOT/f'datasets/benchmarks/skill-comparison-2026-10-26/source-review/{doc}/inventory.json'
    inv=read(invpath)['intents']; byid={i['intent_id'].split(':')[-1]:i for i in inv}
    sourcepath=WB/f'inputs/source/{doc}.txt'
    sourcetext=sourcepath.read_text(encoding='utf-8')
    for it in inv:
        for e in it['evidence']:
            assert sourcetext[e['quote_start_char']:e['quote_end_char']]==e['quote'], (doc,it['intent_id'],'source quote mismatch')
    oldpath=ROOT/'research'/next(r['model_path'] for r in hist if r['document_id']==doc)
    assert sha(oldpath)==next(r['model_sha256'] for r in hist if r['document_id']==doc)
    om=read(oldpath); oids={g['goal_id'] for g in om['goals']}
    assert len(new[doc])==len(inv)==len(old[doc]['scores'])==len(old[doc]['goal_maps'])
    source_bindings.append({'document':doc,'inventory':str(invpath.relative_to(ROOT)), 'inventory_sha256':sha(invpath),'old_model':str(oldpath.relative_to(ROOT)), 'old_model_sha256':sha(oldpath),'source':str(sourcepath.relative_to(ROOT)),'source_sha256':sha(sourcepath),'inventory_quotes_match_source':True})
    for k,(iid,scores,maps,note) in enumerate(new[doc]):
        assert iid==f'I{k+1:02d}' and iid in byid and len(scores)==len(maps)==3
        for rep in range(3):
            ids={g['goal_id'] for g in models[f'{doc}-run{rep+1:02d}']['goals']}
            assert all(g in ids for g in maps[rep].split('+') if g),(doc,iid,maps[rep])
            assert scores[rep] in [0,1,2]
            judgments.append({'document':doc,'intent_id':iid,'intent':byid[iid]['intent'],'version':f'new-run{rep+1:02d}', 'score':scores[rep],'goal_map':maps[rep],'reason':note})
        assert all(g in oids for g in old[doc]['goal_maps'][k].split('+') if g)
        judgments.append({'document':doc,'intent_id':iid,'intent':byid[iid]['intent'],'version':'old-revised', 'score':old[doc]['scores'][k],'goal_map':old[doc]['goal_maps'][k], 'reason':old[doc]['notes']})
    n=len(inv); rr={'document':doc,'intents':n,'old_full':sum(s==2 for s in old[doc]['scores'])}
    for rep in range(3): rr[f'run{rep+1:02d}_full']=sum(x[1][rep]==2 for x in new[doc])
    rr['old_full_rate']=rr['old_full']/n
    rr['new_mean_full_rate']=mean(rr[f'run{x:02d}_full']/n for x in [1,2,3])
    rr['delta_pp']=100*(rr['new_mean_full_rate']-rr['old_full_rate'])
    summaries.append(rr)
csvout('intent-judgments.csv',judgments); csvout('sample-document-summary.csv',summaries)
write('comparison-bindings.json',source_bindings)
def aggregate(jj):
    out={}
    for v in sorted({j['version'] for j in jj}):
        vv=[j for j in jj if j['version']==v]; c=Counter(j['score'] for j in vv)
        out[v]={'n':len(vv),'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(vv),'any_rate':(c[2]+c[1])/len(vv)}
    return out
full=aggregate(judgments)
stable=Counter(); transitions=Counter()
for doc,ints in new.items():
    for k,(_,scores,_,_) in enumerate(ints):
        stable['all_three_full']+=all(s==2 for s in scores)
        stable['any_full']+=any(s==2 for s in scores)
        stable['all_three_absent']+=all(s==0 for s in scores)
        stable['score_varies']+=len(set(scores))>1
        for s in scores:
            transitions['improved' if s>old[doc]['scores'][k] else 'regressed' if s<old[doc]['scores'][k] else 'same']+=1
newall=[j for j in judgments if j['version'].startswith('new')]
complete=[j for j in newall if models[f"{j['document']}-{j['version'][4:]}"] and next(r for r in rows if r['task_id']==f"{j['document']}-{j['version'][4:]}")['inspection']['readiness']=='reviewable']
agg={'full':full,'new_pooled_counts':dict(Counter(j['score'] for j in newall)), 'new_micro_full_rate':sum(j['score']==2 for j in newall)/len(newall), 'new_macro_full_rate':mean(r['new_mean_full_rate'] for r in summaries), 'old_macro_full_rate':mean(r['old_full_rate'] for r in summaries), 'stability':dict(stable),'ordinal_changes_vs_old':dict(transitions), 'sensitivity_exclude_ambiguous':aggregate([j for j in judgments if (j['document'],j['intent_id']) not in [('DOC028','I20'),('DOC036','I17')]]),'reviewable_subset':{'judgments':len(complete),'full':sum(j['score']==2 for j in complete),'full_rate':sum(j['score']==2 for j in complete)/len(complete)}}
write('semantic-summary.json',agg)
desc=[]
for doc in sorted({r['document_id'] for r in rows}):
    h=next(r for r in hist if r['document_id']==doc)
    rec={'document':doc,'initial_goals':int(h['old_goals']),'old_revised_goals':int(h['revised_goals']),'paper_public_goals':int(h['paper_goals'])}
    for rep in range(1,4):
        m=models[f'{doc}-run{rep:02d}']
        for key,field in [('goals','goals'),('relations','relations'),('groups','refinement_groups')]: rec[f'run{rep:02d}_{key}']=len(m[field])
    desc.append(rec)
csvout('all-document-summary.csv',desc)
types=Counter(); statuses=Counter(); labels=Counter(); runs={}
for m in models.values():
    for r in m['relations']: types[r.get('type',r.get('relation_type','unknown'))]+=1
    for g in m['refinement_groups']: statuses[str((g.get('status'),g.get('completeness')))]+=1
    for g in m['goals']: labels[g['support']['label']]+=1
for rep in [1,2,3]: runs[f'run{rep:02d}']={key:sum(r[f'run{rep:02d}_{key}'] for r in desc) for key in ['goals','relations','groups']}
write('descriptive-summary.json',{'runs':runs,'relation_types':dict(types),'group_statuses':dict(statuses),'support_labels':dict(labels), 'old_totals':{k:sum(r[k] for r in desc) for k in ['initial_goals','old_revised_goals','paper_public_goals']}, 'readiness':dict(Counter(r['inspection']['readiness'] for r in rows))})
print(json.dumps(agg,ensure_ascii=False,indent=2))
print(json.dumps(read(OUT/'descriptive-summary.json'),ensure_ascii=False,indent=2))
