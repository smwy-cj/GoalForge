import json,copy
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC030'); raw=json.loads((P/'work/raw-candidates.json').read_text(encoding='utf-8')); d=json.loads((P/'prepared/source-input.json').read_text(encoding='utf-8'))
d.update(schema_version='goalforge-extraction-3',status='completed',candidates=[],review_questions=[],limitations=['仅依据提供的文字访谈；转写中的编码异常保留；自检不构成独立审查。'])
contexts={3:['当前 LeetCode 题解不够直观时，借助 GreeksForGreeks 的算法步骤、更多说明和示例。'],10:['题目数量依所选分类清单；10道和数组是访谈示例，未固定为上限。'],11:['通常在面试季练习；仅复习时约做2道简单至中等题；状态好且时间充足时可每天10道或更多，无固定上限。'],14:['不熟悉算法的题通常先独立尝试约一小时；时间随难度和经验变化。'],15:['阅读并理解题解后自行尝试；理解题解可能也需约一小时。'],17:['难度仅提供粗略用时参照；简单题约10分钟，中等和困难题曾合称目标20至40分钟，非固定标准；边界情况可能使中等题更费时。'],18:['实际用时超过个人大致目标时；难度和用时不严格对应。'],28:['刚提交后发现遗漏语句并快速修正时；现有限流等待导致练习变慢。'],29:['受访者报告相同代码跨时间提交性能下降；只推断评价可靠性诉求，不认定其原因或要求绝对相同性能数值。'],30:['个人目标：中等题20至30分钟、困难题20至40分钟；计时到提交并通过测试，不推广为统一标准。'],31:['现有初始用例通常只有1至3个，某些遗漏只有提交后才暴露；更多不等于穷尽全部情况。'],32:['其他用户可补入自定义用例作为编码方向参考；未要求必然采纳每个用例或保证代码正确。'],33:['希望由平台针对每题提供近似建议；与个人目标区分，同为中等题的耗时可不同。'],34:['已完成约200道是经验示例，不作为强制数量。'],38:['个人因固定比赛时间不便及压力而选择离线自行选题；赛事持续时长不确定，不记为事实。'],39:['受访者向新手提出建议，未作为所有用户的强制流程。'],40:['受访者向新手提出建议；首次看到题目先不看题解，尝试数小时仍无思路时再看。']}
for i,c in enumerate(raw['candidates'],1):
 g={k:copy.deepcopy(c[k]) for k in ['statement','origin','actor','context','evidence_candidates']};g['candidate_id']=f'G{i:03}';g['context']=contexts.get(i,[]);g['inference']=None;g['review_status']='pending'
 if i in (28,29):g['origin']='inferred';g['inference']={'basis_candidate_ids':[],'reason':'受访者明确抱怨该问题妨碍练习或不能反映代码表现，据此推断改善诉求。','assumptions':['抱怨表达了改善现有体验的意图，未指定具体技术方案。']}
 d['candidates'].append(g)
with (P/'work/extraction.json').open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
