import json,hashlib,collections
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC030');rd=lambda s:json.loads((P/s).read_text(encoding='utf-8'))
m=rd('delivery/goal-model.json');manifest=rd('delivery/manifest.json');t=rd('work/tracing/tracing.json');checks=[]
for item in manifest['files']:
 q=P/'delivery'/item['path']; actual=hashlib.sha256(q.read_bytes()).hexdigest(); checks.append({'path':item['path'],'expected':item['sha256'],'actual':actual,'matched':actual==item['sha256']})
assert all(x['matched'] for x in checks)
assert m['schema_version']=='goalforge-kaos-2';assert len(m['goals'])==40
assert rd('work/coverage-recheck.json')['warnings']==[];assert t.get('warnings',[])==[];assert rd('work/inspection.json')['warnings']==[]
report={'schema_version':'doc030-freeze-verification-1','manifest_files':checks,'all_matched':True,'goals':len(m['goals']),'relations_by_type':dict(collections.Counter(r['type'] for r in m['relations'])),'relations_by_status':dict(collections.Counter(r['status'] for r in m['relations'])),'refinement_groups':len(m['refinement_groups']),'established_groups':sum(g['status']=='supported' and g['completeness']=='complete' for g in m['refinement_groups']),'support_labels':dict(collections.Counter(x['support']['label'] for x in t['traces'])),'independent_semantic':'not_run','formal_proof':'not_run','human':'pending'}
with (P/'work/freeze-verification.json').open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
text='''# DOC030 同作者语义自检

执行者为本次生成助手 gpt-6.1-sol，与提取、支持判断和建模共享上下文。只使用本资料、正式 Skill 与本任务新产物；未使用参考答案或联网。初版冻结40候选，全文校正未发现需追加的独立目标，2轮均为共享上下文。覆盖检查重跑结果 passed/recorded，errors、pending、warnings 均为空。该结果不证明语义穷尽。

## 实际范围

核对46源段、22窗口、40目标及其证据、40项处置、41项原句回查、全部20联系与唯一精化候选 A001。支持判断38 direct、2 inferred。核对一目标一核心动作、actor与受益者、条件与示例数量、愿望与现有做法、目的与手段。全文回查实际发生在初版候选冻结以后。

## 逐项边界记录

- SR01（既有用途，G002–G007、G010–G027、G030、G034、G036–G038）：保留同题讨论、精简题单、分类选题、题解、复习、计时、阅读、编码、测试、提交、比较及进展追踪。没有因已实现而排除。状态：已解决。
- SR02（语义强度，G011、G017、G030、G033）：10题或更多未改为上限；2题、200题和类别规模保留为示例。个人中等题20至30分钟、困难题20至40分钟与先前粗略20至40分钟说法分别保留，平台建议仍是愿望。状态：已解决。
- SR03（来源与推断，G028–G029）：由明确痛点推断改善诉求，label=inferred；未从性能变化推出技术原因、绝对一致性能或唯一实现方案。性能评价可接受误差未知，已进入模型问题。状态：未解决的原文缺口。
- SR04（一核心动作，G014–G016、G023–G027、G031–G033）：解题流程与独立改善结果分开；一项中的限定、方式及直接结果不再机械拆分。测试通过只代表测试反馈，没有推出代码质量充分达标。状态：已解决。
- SR05（主体与强度，G032、G039–G040）：允许其他用户贡献用例的受益者与操作者不混淆；新手建议以新手为行为主体，受访者是提议者。建议未升级为所有用户强制行为。状态：已解决。
- SR06（愿望与替代方式，G031–G033、G038）：新增测试与推荐时长保留愿望；自行挑选周赛题保留个人策略，不要求正式参赛。赛事持续时长不确定、排行榜猜测不造维持目标。状态：已解决。
- SR07（全部联系）：实现方式方向为策略到目的，贡献不等同充分性，先后按选题、阅读、编码、提交、评价和题解回访流程记录；没有用单一质量维度充当综合父目标的具体化。未穷举所有无关目标对。状态：已解决。
- SR08（A001）：面试准备与技能提升共同完成仍可能无法获得工作，岗位取消等异常构成反例。正常情景也仅能证明有帮助，不能证明录用。组保持 proposed/partial，0成立精化。状态：未解决，已进入模型问题。

## 冻结与限制

交付 JSON、HTML、MD、SVG 及附件为同一冻结版本；manifest全部文件的实际字节SHA-256复核见 freeze-verification.json。未改冻结交付，采用初版 delivery/。来源中的文本转写与编码异常未静默纠正；没有音视频或外部业务证据核对。独立语义审查 not_run、形式证明 not_run、人工 pending。readiness=reviewable 只表示可交审核。
'''
with (P/'work/semantic-self-review.md').open('x',encoding='utf-8') as f:f.write(text)
print(json.dumps({k:v for k,v in report.items() if k!='manifest_files'},ensure_ascii=False))
