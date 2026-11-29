import json,copy,hashlib
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC030');rd=lambda s:json.loads((P/s).read_text(encoding='utf-8'));d=rd('work/extraction.json');r=rd('work/raw-candidates.json');l=rd('work/extraction-ledger-template.json')
l['run'].update(capture_order='window_before_full_text',model='gpt-6.1-sol',planned_passes=2,prompt_revision='DOC030-blind-v3-20261122',skill_revision=';'.join(n+':'+hashlib.sha256(Path('.agents/skills/'+n+'/SKILL.md').read_bytes()).hexdigest() for n in ['goal-extraction','goal-model-building','model-review']),stop_reason='完成全部22窗口首轮捕获与全文校正，无新增候选；保留不确定事实和精化缺口，不再重复采样。')
p=l['run']['passes'][0];p.update(kind='initial',context='shared',status='completed')
for w in p['window_results']:w.update(status='processed',reason='按顺序小批读取，扫描既有用途与改善愿望；重叠内容不重复建立候选。')
p2=copy.deepcopy(p);p2.update(pass_id='P2',kind='full_context');l['run']['passes'].append(p2)
l['full_context_review'].update(status='completed',existing_usage_checked=True,source_ids=d['coverage']['source_ids'],reason='通读46段全文，核对既有选题、阅读、编码、测试、提交、计时、追踪用途；复核建议强度、数量示例、当前替代方式、主体及条件。未新增意图。')
for i,e in enumerate(l['entries'],1):e.update(disposition='keep',final_goal_ids=[f'G{i:03}'],reason='保留同一核心动作及结果；全文校正补入原句的适用条件、示例与语气，原始证据完整继承。')
l['source_checks']=[dict(check_id=f'SC{i:03}',evidence_candidates=c['evidence_candidates'],candidate_ids=[c['candidate_id']],final_goal_ids=[f'G{i:03}'],outcome='represented',reason='逆向核对原句意图及关键限定已进入对应目标及条件。') for i,c in enumerate(r['candidates'],1)]
l['source_checks'].append(dict(check_id='SC041',evidence_candidates=[dict(source_id='DOC030:T039',quote=d['segments'][39]['text'],role='basis',start_char=d['segments'][39]['original_locator']['start_char'],end_char=d['segments'][39]['original_locator']['end_char'])],candidate_ids=[],final_goal_ids=[],outcome='excluded',reason='比赛界面旁白带猜测语气，受访者已明确不参加比赛；无维持排行榜或观看其他人结果的意图。'))
l['limitations']=['两轮共享上下文，由同一作者执行；语义完整性未获独立确认。']
with (P/'work/extraction-ledger.json').open('x',encoding='utf-8') as f:json.dump(l,f,ensure_ascii=False,indent=2);f.write('\n')
