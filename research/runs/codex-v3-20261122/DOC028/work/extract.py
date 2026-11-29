import json,copy
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC028'); raw=json.loads((p/'work/raw-candidates.json').read_text(encoding='utf-8')); d=json.loads((p/'prepared/source-input.json').read_text(encoding='utf-8')); print(d.keys())
exclude={13:'标签用途为兽医例示说明，未表达受访者自身持续用途或新增要求。',15:'概述帖子分类，未报告自身分享用途或提出分享愿望。',25:'仅回答对离线能力的认识，无实际依赖或维持期望；保留能力边界而不造要求。',26:'仅列排序选项，未说明自身常用、依赖或维持意图。'}
contexts={1:['万圣节是当地活动检索的情境例，无固定节日要求。'],2:['无预定问题且有空闲时；不要求每天使用或固定时长。'],3:['作为 Stack Overflow 的替代补充。'],4:['“真实/可信”为受访者评价，不保证事实总是正确；健身只是情境例。'],5:['有明确问题时的当前方式；不意味着站内搜索必须移除。'],6:['通过 reddit.com 进入且无预定问题时。'],8:['阅读产生进一步问题时。'],9:['受访者重视匿名性；不声称平台事实上无法识别身份。'],11:['近期常用核心用途；原文 lead code 按上下文理解为 LeetCode。'],12:['主要发帖为求建议；原文开头未发帖的口误与后续明确自述冲突，以具体自述限定。'],14:['受访者评论互动较少；保留其说明的参与方式，不宣称高频。'],16:['Android 手机；不扩展为所有设备的实测结论。'],17:['Android 手机；无性能阈值。'],18:['移动端创建帖子中断时；桌面可保存草稿是对照。'],19:['希望如桌面线程一样清晰直观。'],20:['依据受访者对审核的信任推断；审核团队规模与能力因社区而异，任何网络内容均非百分之百可靠。'],21:['偶尔浏览；主要新闻来源为其他应用；关注领域和大型全球事件较易遇见。'],22:['购买前结合用途匹配的不同背景用户意见；笔记本及剪辑为示例。'],23:['一般健康问题；不用于具体健康问题判断。'],24:['受访者个人建议及信任边界，不推广为系统禁止健康讨论。'],27:['个人偏好；被动消遣时。'],28:['个人偏好；主动搜索时，7至8帖是视图描述而非固定阈值。'],29:['受访者目前使用广告屏蔽；其此前印象是广告少且位置固定，不将此印象当实测。'],30:['当前已有广告屏蔽时无需高级版；无屏蔽可用时愿意购买。'],31:['明暗模式等可按个人偏好选择；旧版速度快而当前版体验更好的评价保留为取舍。'],32:['搜索内容准确性得到明确赞赏；社区发现仍有困难。'],33:['期望通过生成式 AI 输入主题/问题，匹配具体社区；食物类只是示例。'],34:['受访者浏览器使用经验；不视为所有浏览器通知的技术定律。'],35:['依据受访者目前无问题且认为处理妥当的信任推断；后端合规和 Google 数据同步为其未经核实的信念。'],37:['特定问题匹配专业社区时；仍可能出现差回答，不能完全消除。'],38:['官方应用应有更好的体验；第三方市场份额说法为受访者意见，无实测支持。']}
inferred={9,14,16,17,18,19,20,29,31,34,35}
d['status']='completed'; d['coverage']={'scope':'full_document','source_ids':[s['source_id'] for s in d['segments']],'omissions':[]}; d['candidates']=[]; mapping={}
for n,c in enumerate(raw['candidates'],1):
 if n in exclude: mapping[c['candidate_id']]=[]; continue
 if n==36: mapping[c['candidate_id']]=mapping['C033']; continue
 gid=f'G{len(d["candidates"])+1:03d}'; mapping[c['candidate_id']]=[gid]; g=dict(candidate_id=gid,statement=c['statement'],origin='inferred' if n in inferred else 'explicit',actor='Stakeholder',context=contexts.get(n,[]),evidence_candidates=c['evidence_candidates'],inference=None,review_status='pending')
 if n in inferred:g['inference']={'basis_candidate_ids':[],'reason':'从明确赞赏、依赖的使用价值或具体痛点推断维持/改善意图；不添加实现承诺。','assumptions':['受访者希望维持所赞赏的价值，或减轻所述具体使用障碍。']}
 d['candidates'].append(g)
g=next(g for g in d['candidates'] if g['candidate_id']==mapping['C033'][0]); g['evidence_candidates']+=raw['candidates'][35]['evidence_candidates']; g['context']+=contexts[33]; g['statement']='通过生成式 AI 按输入主题或问题找到适合提问的具体社区'
d['limitations']=['仅依据所提供访谈转写，未核验平台现状、音频或后端事实。','同一作者提取与核验，不构成独立审查；需求完整性未经独立评定。']; d['review_questions']=[]
for name,obj in [('extraction.json',d),('disposition-plan.json',{'mapping':mapping,'excludes':exclude})]:
 with (p/'work'/name).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
