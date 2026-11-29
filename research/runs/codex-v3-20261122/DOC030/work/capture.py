import json
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC030'); W=json.loads((P/'prepared/source-windows.json').read_text(encoding='utf-8')); raw=json.loads((P/'work/raw-candidates-template.json').read_text(encoding='utf-8'))
specs=[
(1,'通过编程题练习准备求职面试'),
(3,'与朋友讨论同一道编程题'),(3,'通过逐步算法解释和更多示例理解题解'),
(5,'通过朋友发送的同平台题号直接定位面试相关题目进行练习'),
(7,'使用 NeetCode 精简分类的热门面试题清单进行针对性练习'),(7,'在 LeetCode 探索多样新题以接触未学过的算法'),(7,'通过随机题目测试自己的能力'),
(9,'通过编程练习获得工作'),(9,'提升编程技能以支持学生日常学习及未来公司工作'),
(11,'以完成 NeetCode 某一分类内全部所列题目作为练习里程碑'),
(13,'通过少量简单至中等题复习以避免编程生疏'),
(15,'面试临近时每天练习以更好准备面试'),(15,'为练习安排充足且不受干扰的连续时间以耐心专注解题'),
(17,'遇到长时间无法独立解决的题目时阅读题解以理解解法'),(17,'理解题解后自行尝试解题'),(17,'日后再次练习已学题目以防遗忘'),
(19,'参考平台难度为解题安排大致时间'),(19,'超出预期用时后增加对应类别练习以改进后续表现'),
(23,'按不熟悉的题目类别选择练习'),(23,'按当时心情与精力选择适合难度的题目'),(23,'通过题目下的相似题链接继续练习同类问题'),
(25,'利用完成标记选择尚未做过的题目进行练习'),(25,'阅读题目描述、约束和示例测试以理解题意'),(25,'在题目编辑器中编写解题代码'),(25,'自定义测试用例以运行检验解题代码'),(25,'提交代码以获知是否通过测试'),(25,'查看自己的解法相对于其他人的表现'),
(27,'小幅修正刚提交的代码后能够及时再次提交'),(27,'获得能够可靠反映代码质量的性能评价'),
(29,'使用题页计时器记录从开始到提交通过测试的解题时长以衡量技能'),
(31,'在开始解题时获得更多测试用例以发现应考虑的情况'),(31,'允许用户向现有测试集贡献自定义用例供解题参考'),(31,'查看平台按题目给出的建议解题时长'),
(33,'查看已完成题目及数量以追踪练习进展'),(33,'通过看到练习进展增强面试自信并减少紧张'),
(35,'练习表述不同的周赛题以提升阅读和转化为熟悉问题的能力'),(35,'通过能否完成周赛题评价编程技能'),
(37,'在不参加固定时间且有压力的正式比赛情况下自行选取周赛题练习'),
(43,'建议新手从简单和中等题开始练习'),(43,'建议新手先独立尝试、长时间仍无思路时再阅读题解以学习解法')]
raw['candidates']=[]
for i,(t,statement) in enumerate(specs,1):
 sid=f'DOC030:T{t:03}'; ws=[w for w in W['windows'] if sid in w['source_ids']]; s=next(s for s in ws[0]['segments'] if s['source_id']==sid)
 raw['candidates'].append(dict(candidate_id=f'C{i:03}',statement=statement,actor='受访者' if t!=43 else '新手练习者',modality='日常用途、策略或明确愿望；建议项保持建议强度',context=[],origin='explicit',pass_id='P1',window_ids=[ws[0]['window_id']],evidence_candidates=[dict(source_id=sid,quote=s['text'],role='basis',start_char=s['start_char'],end_char=s['end_char'])]))
with (P/'work/raw-candidates.json').open('x',encoding='utf-8',newline='\n') as f: json.dump(raw,f,ensure_ascii=False,indent=2); f.write('\n')
print('frozen',len(raw['candidates']))
