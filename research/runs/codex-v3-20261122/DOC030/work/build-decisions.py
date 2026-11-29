import json,copy
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC030/work');d=json.loads((P/'extraction.json').read_text(encoding='utf-8'));k=json.loads((P/'kaos-decisions-template.json').read_text(encoding='utf-8'))
rels=[(4,1,'operationalization','借同平台题号定位并练习已知面试题，直接服务面试准备。'),(5,1,'operationalization','使用面试常见题的精简分类清单实现针对面试的练习。'),(12,1,'operationalization','面试临近时每日练习是受访者明确采用的准备策略。'),(1,8,'contribution','面试准备有助于求职，但不能保证录用。'),(9,8,'contribution','技能练习服务求职及后续工作，技能提高不能单独保证岗位。'),(6,9,'contribution','探索未学算法有助于技能拓展，未证明仅靠发现即可掌握。'),(11,9,'contribution','复习避免生疏有助于保持总体编程技能。'),(13,1,'contribution','耐心、专注且充足的练习时间有助于面试准备效果。'),(14,15,'precedes','先理解题解，再自行尝试该题。'),(15,16,'precedes','尝试已学习的题后，日后再次回访以防遗忘。'),(16,9,'contribution','回访防遗忘有助于保持技能，不保证全面技能达标。'),(18,9,'contribution','超时后增加对应类别练习以提高下次表现。'),(21,19,'operationalization','通过相似题链接继续同类别练习，作为针对类别练习的方式。'),(22,23,'precedes','先选择未做过的题，再打开其描述、约束和示例。'),(23,24,'precedes','所述流程先看题目内容再输入解题代码。'),(24,26,'precedes','完成编码后提交以查看通过情况。'),(26,27,'precedes','提交后再查看相对其他解法的表现。'),(34,35,'operationalization','通过查看练习题与完成数量看到进展，从而增强面试信心。'),(36,9,'contribution','周赛题的不同表述训练阅读与问题转化能力，有助于总体编程技能。'),(38,36,'operationalization','不参加正式比赛而自行选周赛题，是个人采用的周赛题练习方式。')]
k['relations']=[]
for i,(a,b,t,why) in enumerate(rels,1):
 ev=[]
 for n in [a,b]:
  for e in d['candidates'][n-1]['evidence_candidates']:
   if e not in ev:ev.append(copy.deepcopy(e))
 k['relations'].append(dict(relation_id=f'R{i:03}',source_id=f'G{a:03}',target_id=f'G{b:03}',type=t,status='supported',conditions=['沿用两端已核验目标的适用条件与个人使用范围。'],assumptions=[],rationale=why,evidence_ids=[],evidence_quotes=ev))
k['relation_review']={'status':'checked_relations_found','checked_scope':['specialization：核对面试针对选题与综合技能目标，未把单独质量维度当特例','operationalization：同轮及明确前后文目的与策略','contribution：练习效果、技能与求职，保留非保证边界','precedes：选题、阅读、编码、提交、评价及题解回访流程'],'reason':'按共同目的、同一流程和上下文因果线索逐类排查；同义愿望不另造关系，未穷举无关目标对。'}
ev=[]
for n in [1,8,9]:ev+=copy.deepcopy(d['candidates'][n-1]['evidence_candidates'])
k['groups']=[dict(group_id='A001',parent_id='G008',child_ids=['G001','G009'],kind='and',status='proposed',completeness='partial',rationale='访谈将面试练习及技能练习与求职目的相联，但两者共同完成仍不足以保证录用；保留为待审候选，不能建立成立层级。',assumptions=[],evidence_ids=[],evidence_quotes=ev,relation_ids=['R004','R005'],checks=[dict(kind='normal',origin='analysis_assumption',scenario='存在匹配岗位且面试考察所练技能时，准备和技能练习改善求职准备程度。',outcome='unknown',rationale='只说明帮助，未证明达到获得工作结果。'),dict(kind='exception',origin='analysis_assumption',scenario='即使完成面试准备与技能练习，岗位取消或其他录用条件不满足。',outcome='counterexample',rationale='父目标仍可能不达成，因此共同充分性不足。')])]
k['questions']=[dict(target_type='group',target_id='A001',message='求职还取决于岗位机会及其他录用条件；原文未提供共同充分的完整方案，此组仅 proposed/partial。'),dict(target_type='goal',target_id='G029',message='性能评价不可靠是受访者报告，成因及可接受误差未知；未要求相同代码永远显示同一数值。')]
with (P/'kaos-decisions.json').open('x',encoding='utf-8') as f:json.dump(k,f,ensure_ascii=False,indent=2);f.write('\n')
