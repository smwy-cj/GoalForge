import json
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028'); load=lambda s:json.loads((p/s).read_text(encoding='utf-8')); d=load('work/kaos-decisions-template.json'); e=load('work/extraction-v2.json'); gs={g['candidate_id']:g for g in e['candidates']}
def ev(n):
 return gs[f'G{n:03d}']['evidence_candidates']
rels=[(11,3,'specialization',11,'编程求助在LeetCode解题这一具体任务下的用途。'),(21,7,'specialization',21,'一般健康查询是预定问题查询的具体领域；具体健康问题排除。'),(5,7,'operationalization',5,'明确问题时通过Google附加Reddit定位帖子，是查询问题答案的当前途径，找到帖子不保证问题解决。'),(6,2,'operationalization',6,'浏览关注社区信息流是空闲消遣所采用的方式。'),(23,6,'operationalization',23,'被动浏览时明确偏好卡片方式滚动阅读。'),(24,7,'contribution',24,'主动查询时概览多个结果有助选择相关帖，不能保证答案解决问题。'),(28,10,'contribution',28,'搜索结果准确帮助减少寻找内容时间。'),(29,32,'contribution',32,'AI匹配具体社区有助获取懂该主题用户的回答，仍有坏回答。'),(14,33,'contribution',14,'直观易用性改善有助官方应用体验，但非全部质量维度。'),(15,33,'contribution',15,'减少缓慢笨重有助整体移动体验。'),(16,14,'contribution',16,'中断发帖可保存草稿可缓解受访者指出的移动端障碍。'),(17,14,'contribution',17,'评论线程更清晰可缓解移动使用不直观。'),(23,27,'specialization',23,'被动阅读的卡片显示偏好是按用途定制显示的特例。'),(24,27,'specialization',24,'主动查询的紧凑显示偏好是按用途定制显示的特例。')]
for i,(a,b,t,n,why) in enumerate(rels,1):
 d['relations'].append(dict(relation_id=f'R{i:03d}',source_id=f'G{a:03d}',target_id=f'G{b:03d}',type=t,status='supported',conditions=gs[f'G{a:03d}']['context'],assumptions=[],rationale=why,evidence_ids=[],evidence_quotes=ev(n)))
d['relation_review']=dict(status='checked_relations_found',checked_scope=['四类联系；同场景的查询、浏览、移动体验、社区匹配、显示偏好及孤立目标上下文','precedes 已排查：无须把搜索阅读点击操作细节造为独立过程目标。'],reason='共记录14项有据联系；不因同主题或操作顺序添加其他联系。')
d['groups']=[dict(group_id='A001',parent_id='G033',child_ids=['G014','G015','G016','G017'],kind='and',status='proposed',completeness='partial',rationale='四项针对明确移动障碍，但无法共同保证官方应用整体优秀；不能将父目标范围限为已提四项。',assumptions=[],evidence_ids=[],evidence_quotes=ev(14)+ev(33),relation_ids=['R009','R010'],checks=[dict(kind='normal',origin='analysis_assumption',scenario='四项障碍均改善，用户完成原有移动流程。',outcome='supports',rationale='可改善描述过的使用情境，但尚未达到整体充分性。'),dict(kind='exception',origin='analysis_assumption',scenario='四项均改善但仍有其他未覆盖移动体验问题。',outcome='counterexample',rationale='访谈没有穷尽整体优秀标准，所列子目标不能保证父目标。')])]
d['questions']=[dict(target_type='group',target_id='A001',message='整体移动体验优秀的验收标准和其余维度未知，当前组仅部分贡献，待人工确认范围。')]
with (p/'work/kaos-decisions.json').open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2)
