exec(open('research/runs/codex-v3-20261122/DOC025/work/extract.py',encoding='utf-8').read().split('for i,c in enumerate')[0])
l=read(P/'work/extraction-ledger-template.json');l['run'].update(capture_order='window_before_full_text',model='gpt-6.1-sol',planned_passes=2,stop_reason='完成全窗基础捕获与全文回查，无新增有据意图；停止本轮。')
for j,kind in enumerate(['initial','full_context'],1):
 p={'pass_id':f'P{j}','kind':kind,'context':'shared','status':'completed','window_results':[{'window_id':a['window_id'],'status':'processed','reason':'已回查既有用途与改进意图。'} for a in w['windows']]}
 if j==1:l['run']['passes']=[p]
 else:l['run']['passes'].append(p)
l['full_context_review']={'status':'completed','existing_usage_checked':True,'source_ids':d['coverage']['source_ids'],'reason':'冻结候选后通读全部27段，校正问答、指代、日常核心用途、方式与条件；确认未凭小时数异常设指标、未将隐私限制推成绕过授权要求。'}
for i,e in enumerate(l['entries'],1):e.update(disposition='merge' if i==4 else 'keep',final_goal_ids=['G007' if i==4 else f'G{i:03}'],reason='查看人脉动态为同一信息流浏览用途，主体及日常条件一致，来源证据与限定保留在G007。' if i==4 else '保留单一核心动作及其原文条件；现有用途按维持意图保留，推断项显式标明。')
for i,c in enumerate(raw['candidates'],1):l['source_checks'].append({'check_id':f'SC{i:03}','evidence_candidates':c['evidence_candidates'],'candidate_ids':[c['candidate_id']],'final_goal_ids':['G007' if i==4 else f'G{i:03}'],'outcome':'represented','reason':'原句用途或期望及条件已回查；同义人脉浏览合并，其他逐项承接。'})
l['limitations']=['同作者顺序两阶段自检；独立审查及形式证明未执行；语义覆盖不保证穷尽。','分享仅介绍界面可选操作，无个人使用或愿望依据，未另造目标；求职状态及其偏好保留为同一设置的限定。']
write(P/'work/extraction-ledger.json',l)
