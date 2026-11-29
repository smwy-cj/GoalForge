import json,copy
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028'); load=lambda n:json.loads((p/n).read_text(encoding='utf-8')); l=load('work/extraction-ledger-template.json'); r=load('work/raw-candidates.json'); e=load('work/extraction-v2.json'); plan=load('work/disposition-plan.json')
l['run'].update(capture_order='window_before_full_text',model='gpt-6.1-sol',planned_passes=2,stop_reason='完成34窗基础捕获与全文校正；无新增有据意图，停止本轮。',prompt_revision='DOC028-task-instruction',skill_revision='current formal skills read 2026-11-23')
p1=l['run']['passes'][0]; p1.update(kind='initial',context='shared',status='completed'); [x.update(status='processed',reason='按序小批读取，双清单扫描核心用途及改进诉求。') for x in p1['window_results']]; p2=copy.deepcopy(p1); p2.update(pass_id='P2',kind='full_context'); [x.update(reason='全文校正及候选到目标回查。') for x in p2['window_results']]; l['run']['passes'].append(p2)
l['full_context_review']=dict(status='completed',existing_usage_checked=True,source_ids=[s['source_id'] for s in e['segments']],reason='通读全文，逐项核对常用查询、消遣、技术帮助、购物、健康边界、模式偏好、替代方式、主体、例外与合并继承。')
for x,c in zip(l['entries'],r['candidates']):
 n=int(c['candidate_id'][1:]); ids=plan['mapping'][c['candidate_id']]; x.update(final_goal_ids=ids,disposition='exclude' if not ids else ('merge' if n==36 else 'keep'),reason=plan['excludes'][str(n)] if not ids else ('同一AI社区匹配愿望重复；两处证据与主题/问题条件均落入目标。' if n==36 else '保留单项意图，按全文保存语气、条件和原句证据。'))
 l['source_checks'].append(dict(check_id=f'SC{n:03d}',evidence_candidates=c['evidence_candidates'],candidate_ids=[c['candidate_id']],final_goal_ids=ids,outcome='represented' if ids else 'excluded',reason=x['reason']))
l['limitations']=['同作者两阶段检查；非独立语义评审。','初版 extraction.json 遗漏 schema_version；采用 extraction-v2.json，内容未改。']
with (p/'work/extraction-ledger.json').open('x',encoding='utf-8') as f:json.dump(l,f,ensure_ascii=False,indent=2)
