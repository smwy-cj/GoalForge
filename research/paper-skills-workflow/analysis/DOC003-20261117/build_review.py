"""Package the reviewer-authored annotations and read-only paper comparisons."""
import collections
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[1]
ROOT = BASE.parents[1]
RUN = BASE/'runs/DOC003-workbuddy-20261116T203047+0900-run01'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def save(n,d): (OUT/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def link(p,label=None): return f'[{label or p.name}](<{p.as_posix()}>)'
def cell(s): return str(s).replace('|','／').replace('\n',' ')
m=read(RUN/'stageI_delivery/goal-model.json')
ext=read(RUN/'stageC_extraction/extraction-v02.json')
raw=read(RUN/'stageC_extraction/raw-candidates-v02.json')['candidates']
disps=read(RUN/'stageC_extraction/dispositions-v02.json')['entries']
evidence={e['evidence_id']:e for e in m['evidence_index']}
segments={s['source_id']:s for s in ext['segments']}

# These are review judgments, not generated validation labels.
findings=[
 ('S01','需重判支持','C078 C079 R37','T125 T127','整合愿望与当前替代做法被当作同一条件下的冲突',
  'T125 明确希望网站持续更新本人卡片及准入权益，并整合进 Skyscanner；现有应用更新不佳，解释了当前回源查询的选择。可行性未实现、愿望较弱，都不能单独否定目标意图。C078 省略卡片匹配和信息更新要求，其 insufficient 理由把两种条件混在一起。',
  '保留愿望强度，补入本人卡片组合、准入权益、持续更新条件，重新判断完整支持；C079 限定为当前第三方信息不可靠时的策略；R37 另查是否包含开放时刻，不能随端点自动升级。'),
 ('S02','需修订表述','C075 C003 R04 G1','T123 T015','数量下限被改写为区间',
  'C075 的“通常取 1.5 至 2 倍”及判断理由“区间上下界”引入原文未确立的上限；T123 两次使用 at least，并按延误和航段长度留余量。C003 的“提前约 1 至 1.5 个月”也弱化了 at least；条件仍保留理想两个月，风险较轻。',
  'C075 改为通常至少留出约 1.5 倍 MCT，并可按延误风险留更大余量（原文提及 2 倍）；不推导硬性上限。C003 保留“至少”的意向强度。同步重评 R04、G1。'),
 ('S03','已确认条件承接缺口','C007 C043 C046 C065 C069 C070 C072 C037 C076','T019 T081 T083 T107',
  '处置理由声称已继承的偏好和例外未进入最终目标条件',
  'C007 排除理由称已在 C037/C076 保留反向条件，但两者条件中没有“享受长时间飞行/多停”的偏好；C043 称紧急无替代方案已作为 C069 例外，C046 称价差负担已入 C072，实际均缺失。C065 的灵活性未在所指 C069/C070 中明确承接。此处确认的是信息交接缺口，不能直接换算为漏提目标数。',
  '按原文补入适用目标的情境、可让步性及价格约束；C007 回查是否保留为有条件旅行体验目标或偏好。避免只在处置理由里声称保留。'),
 ('S04','需复核合并粒度','C001 C002 C006 C062 C069 R10 R22','T007 T009 T017 T103',
  '目的与手段、两项受益和不同质量维度被合并',
  'C001 的规划多方案与 C069 的找到好行程并非同义；虽有 C057/C014 承接部分搜索行为，映射理由仍需改正。C002 的价格在理由中归给 C070，final_goal_ids 却仅列 C069，座位/权益没有清楚承接。C006 包含用掉本人券与朋友省钱两个明示受益，C062 包含保护和优惠券两种可独立满足的结果。',
  'C001/C002 改为准确的一对多承接或补条件；C006/C062 返回提取判断是否拆分，分别继承证据、受益者和适用条件，再重评 R10/R22。C023 的填资料→支付可按完成预订的一个结果保留，勿按动词数机械拆分。'),
 ('S05','需复核联系类型','R01 R02 R03 R04 R05 R06 R07 R08 G1','T031 T073 T119 T123',
  '好行程的判断因素统一标成 specialization，类型依据不足',
  '这些起点多为好行程的质量维度、约束或检查动作。联系虽写有转机、会面等适用情境，当前理由主要说明“属于某个维度”，尚未充分区分情境具体化与对行程质量的贡献。尤其“确认候机室开放”是检查动作，其结果与“找到好行程”的情境实例存在区别。本项为类型重评建议，不把八条边直接判错。',
  '逐条按具体情境→一般目标、方式→目的、有帮助→受帮助重新分类；不能批量翻转或一律改成 contribution。G1 的依赖类型与整组语义一起重评，当前 proposed/partial 保留。'),
 ('S06','需修订精化论证','G1 G2 G3','T083 T109 T119 T129 T137 T151',
  '精化组的场景依据和作用范围不够一致',
  'G1 正常场景称八项在同一复述中出现，但所引 E0004/T129 只给出时刻/自身处境概括；价格反例是否反驳 C069 需先界定父目标与另列 C070 的边界。G2 假设熟悉市场仍用中位价、匿名同时设置提醒等情境，未交代条件；其“确实能收敛到可接受价格”超出原文。G3 假设排除人工复核耗时，却又用复核成本作为异常场景，范围需统一。',
  '保留三组未成立状态；正常场景与证据逐项对齐，分析拼接标 analysis_assumption；先定父目标边界再判反例。缺明确充分性声明不能单独替代共同充分性分析。'),
 ('S07','已确认遗漏线索','C077 C078 C079','T123 T125 T127',
  '“维持 Priority Pass 全球准入”未被候选或最终目标明确承接',
  'T123 明说 I like to maintain global access through priority pass。C077 仅检查中转时候机室开放，条件写持有 Priority Pass；C078/C079 分别整合/回源查信息。持有、查询与维持准入不是同一结果。T125 的本人卡片权益持续更新也在 C078 中缺失。',
  '将“维持全球候机室准入”登记为需返回提取的候选，并确认模型范围；当前范围已有其它本人旅行目标，不能只以“个人偏好”排除。此判断是本轮后验遗漏发现，未经人工金标准确认，不计算召回率。'),
 ('S08','需补齐证据与标签理由','C054 C028 C048','T053 T093 T095 T149 T151 T155 T085 T087 T089',
  '判断和条件引用的轮次未全进入对应证据包',
  'C054 当前 evidence_ids 只有 T095，但修订条件及理由依赖 T149/T151，长期省时 T155 也未承接；C028 条件依赖 T093 而目标证据只有 T053；C048 条件称平台同功能，原句在 T089，证据只有 T085/T087。全篇仍可核查，但逐目标包不能完整支持当前正文和条件。C054 在 T149 已明确表达省时意愿，“没有标准目标句式”不足以维持 inferred。',
  '补相应原文引用，重核支持范围；C054 判断应区分 T095 的障碍推断与 T149 的明确意愿，保留迁移成本及长期使用条件。'),
 ('S09','需重评/纠正说明','R34 R35','T053 T085 T089',
  '否定联系的理由存在范围和方向问题',
  'R34 因同一隐私取向而否定匿名→减少额外数据交付，但“同一取向”本身不能否定帮助，需区分账号资料与匿名行为仍产生的数据；宜保留待确认。R35 实际端点是人工回查 C009→提醒 C048，理由讨论的却是提醒→人工回查，且原文没有明确说提醒替代人工回查。',
  'R34 以具体数据范围重评；R35 对齐实际端点方向，可保留“不支持该方向”的结论，删除无依据的替代断言。'),
 ('S10','需统一主体说明','C005 C006 R10','T017',
  '处置说明把预订受益者当作行为主体',
  'C005 actor 是 Stakeholder，原文也是受访者替亲友订票；条件和处置却称“主体为他人”。这影响 C005/C006 拆合及 R10 具体化理由的解释。',
  '区分订票执行者与受益者；原 actor 可保留，修订条件和拆合理由。')
]
findings=[dict(finding_id=i,category=c,objects=o.split(),source_ids=['DOC003:'+t for t in ts.split()],title=title,reason=reason,recommendation=rec,status='open',reviewer='Codex posthoc, non-blind') for i,c,o,ts,title,reason,rec in findings]
save('semantic-findings.json',findings)

notes={
'C069':'总体目的有明确依据；检查被合入方案、座位权益和紧急例外是否承接。',
'C072':'地面交通衔接有直接依据，酒店信息已在条件；可负担价差的让步尚未继承。',
'C073':'T119 明确列出会面对象日程，结果独立于地面交通衔接。',
'C074':'正确保留可接受红眼、偏好夜间休息的软强度。',
'C016':'两处空等场景可作为同一避免目标，不须按时长另造目标。',
'C037':'避开极长行程有据，但应保留 T019 享受较长飞行的情境差异。',
'C075':'至少倍数被写为区间；自检修订仍需再次修正。',
'C076':'由签证例外推得避免意图合理；C007 声称转入的体验偏好未保留。',
'C077':'开放时间检查有据；维持全球准入是另一个尚未承接的线索。',
'C070':'好价格明确，价格优先需与旅行体验和情境权衡一并呈现。',
'C003':'提前预订降价有据，至少提前量建议保留。',
'C009':'回查频率与跨网站来源维度不同，可分开保留。',
'C010':'多来源核查有据；数量为受访者实践，不能推广为产品硬指标。',
'C068':'陌生市场中位价比较、熟悉后不需要及 nice-to-have 均有保留。',
'C029':'保留规避顾虑；平台抬价机制仍是受访者信念，未验证为事实。',
'C006':'本人消耗权益和朋友省钱有两个明示受益，拆合理由需重评。',
'C048':'多航线提醒有据；已有同功能的条件须补 T089 引文。',
'C071':'比较预订提供商与选定组合的目的明确，现金/积分路径已分开。',
'C040':'同一行程费用比较有据，评分已在条件；需留意提供商名单输入与比较动作的区别。',
'C062':'保护与优惠券是不同结果，条件式选择理由支持推断，需重评粒度。',
'C019':'直连核价、券和升级选项围绕同一次核价；绕开聚合器的条件已承接。',
'C020':'预订前核查航站楼及物流有明确实践意图。',
'C027':'准确保留跳到预填行程页；没有误写成已完成个人信息和支付。',
'C023':'填资料、申报和支付可按完成预订的单一结果保留，操作出现不要求逐步造节点。',
'C005':'代订意图明确；actor 正确但条件称主体为他人需纠正。',
'C031':'奖励票直达航司及登录例外有据；当前不连有效边不等于没有关系。',
'C025':'汇总多来源是现有能力，T103 的实际使用理由支持意图；不升级成新建需求。',
'C054':'省时有据；T149 明确意愿应纳入，T151/T155 的条件和证据待补。',
'C057':'一般组合检索目标合理，数字以例子保留；矩阵搜索与最优结果不按动词数拆开。',
'C014':'宽搜后细化是独立动作；不能把未来批量搜索能力直接写成它的现行前序。',
'C024':'应用论坛技巧有据，按受访者策略记录，不设为平台官方功能。',
'C085':'缺少一键最优平台与所受障碍支持推断；不保证技术上全局最优可实现。',
'C086':'集中信息有据，具体中转细节已继承；与已有聚合结果目标范围不同。',
'C087':'熟悉界面降低操作和心智负担有据，与省时的联系尚可回查。',
'C064':'默认平台结果不理想触发换站的条件有保留。',
'C092':'准确性在 T149 明确，无遗漏来自 T081；复合完整表述保留 inferred 有合理性。',
'C028':'匿名意图与积分票例外保留；“很可能永不登录”需补 T093 证据。',
'C049':'不再交给额外平台有据，不能改成所有第三方绝不接触数据。',
'C052':'核查源码作为信任条件可保留；不能自动生成要求平台开放源码。',
'C079':'回源查询理由有据，须限定现有整合信息更新不佳的情境。',
'C078':'愿望有明确表达；应补更新和本人卡片条件，重判冲突理由。'}
assert set(notes)=={g['goal_id'] for g in m['goals']}
relations={
'R09':'费用折扣比较是选站的一种具体评价活动，是否具体化或方式联系需结合端点结果区分，建议重评类型。',
'R10':'帮朋友省钱可落在代订情境，但须先拆清 C006 受益结果与 C005 主体。',
'R11':'保留 proposed；C057 具体批量范围与 C085 一键体验可能部分重叠，先查重复和范围。',
'R12':'保留 proposed；现有聚合范围不等于全部信息集中，情境需说明。',
'R13':'提前订为受访者选定降价策略，operationalization 可保留，非充分保证。',
'R14':'多来源核价服务好价格，方式方向有据。',
'R15':'匿名服务避免所担心的抬价，方向有据；只对受访者信念成立。',
'R16':'直连可拿折扣是好价策略，原文 Sometimes 强度应保留。',
'R17':'使用技巧服务较好价格有据，勿保证压价成功。',
'R18':'跨提供商比较有助好价格，不等同充分实现，类型可保留。',
'R19':'定期回查帮助确认好价，方向可保留；也可能按选定策略归方式，属分类边界。',
'R20':'基准比较帮助判断价格，不保证成交价，当前贡献表述合理。',
'R21':'价格提醒帮助择时下单，情境与不保证降价已说明。',
'R22':'优惠券可帮助价格，交易保护不自动降价；需分清 C062 端点的不同结果。',
'R23':'切换聚合器帮助寻价；T105 的最好结果也含物流和灵活性，当前仅记录价格帮助可接受。',
'R24':'规避所担心抬价帮助好价，仍限受访者信念。',
'R25':'一键查询帮助缩短研究时间有正面依据，C054 修订后复核条件。',
'R26':'集中信息帮助减少跨站研究耗时有据，C054 条件需继承。',
'R27':'并发组合检索帮助省时有据，不承诺精确节约量。',
'R28':'批量比较帮助选较低价格有据，未声称全局最优保证。',
'R29':'预填行程页帮助后续填写/付款有据，未预填个人信息。',
'R30':'保留 proposed；跨站集中与熟悉界面减负非原文同一机制，不能自动升级。',
'R31':'T031 支持核查后付款的顺序；未把顺序视为因果或精化。',
'R32':'保留 proposed；现有宽搜→细化与未来批量能力不同，需重新选端点。',
'R33':'C048 已包含跌价即下单结果，再连付款有端点重叠风险；宜缩窄为提醒→预订顺序后再评。',
'R34':'rejected 理由不足，需以具体数据范围重评，见 S09。',
'R35':'否定理由与实际端点方向相反；该边无支持的结论可保留，见 S09。',
'R36':'奖励票需要登录，不能作为匿名方式；rejected 有据。',
'R37':'暂留 proposed；C078 重评后仍需查准入信息是否覆盖开放时段，不能自动升级。'}
for i in range(1,9): relations[f'R{i:02d}']='维度/约束/检查动作与情境具体化需区分，重评类型；见 S05。'
assert set(relations)=={r['relation_id'] for r in m['relations']}
groupnotes={g['group_id']:'保留 proposed/partial；场景依据、父目标范围及反例有效性需按 S06 重评。' for g in m['refinement_groups']}
review=[]
for kind,key,idkey,ns in [('goal','goals','goal_id',notes),('relation','relations','relation_id',relations),('group','refinement_groups','group_id',groupnotes)]:
 for x in m[key]:
  oid=x[idkey]
  review.append({'kind':kind,'object_id':oid,'original':x,'note':ns[oid],
   'finding_ids':[f['finding_id'] for f in findings if oid in f['objects']],
   'submitted_evidence':[evidence[e] for e in x.get('evidence_ids',[])],
   'status':'reviewed_posthoc_not_human_accepted'})
save('object-review.json',review)

disposition_notes={
'C001':'目的与规划多方案的方式混合，需检查 C057/C014 的承接，不能只称同义。',
'C002':'映射遗漏理由中提到的 C070，座位/权益也未清楚保留。',
'C007':'偏好有明确选择实例；声称进入 C037/C076 条件却未实际承接。',
'C008':'可不另立目标；价格优先应保留情境和可让步性。',
'C017':'可作优先规则保留；最终仅“价格第一”未完整承接原有排序，记表达不足。',
'C032':'界面预填事实未见本句独立维持意图，本轮未反对排除。',
'C034':'排序功能事实可不单立；使用 best/cheapest 的意图另有保留。',
'C036':'时长上限承接；起降时段/时区限定需回查是否完整，记条件遗漏风险。',
'C039':'集中信息目标的具体信息内容已有承接；查看与汇总不同但不必重复造节点。',
'C043':'紧急无替代时让步未进入所称 C069 条件，确认承接缺口。',
'C046':'无法负担价差的让步未进入所称 C072 条件，确认承接缺口。',
'C050':'单次明确选择理由也可能表达省去注册的意图；“只一次”不是排除依据，保留遗漏风险。',
'C055':'所有路线与购票技巧分别承接，一对多映射合理。',
'C058':'数量例子已保留在 C057，排除单独计数目标合理。',
'C060':'灵活性在 C025 条件中保留，未见新增问题。',
'C065':'声明并入 C069/C070，但灵活性没有明确进入这两个目标，需明确承接路径。',
'C078':'条件愿望与当前 workaround 不宜按直接冲突处理，见 S01。',
'C081':'价格与组合一对多合理；原句的时刻和筛选条件在 C057 中是否完整保留需回查。',
'C083':'流程复述已由 C014/C040/C027/C023 等承接，不要求再造流程目标。',
'C089':'速度、组合和准确性有三个承接目标，排除重复候选合理。',
'C090':'迁移成本可作条件；C054 已部分补入。',
'C091':'长期微小节约值得迁移未在最终条件显式承接，需补回。'}
candidate_review=[]
rawmap={x['candidate_id']:x for x in raw}
for d in disps:
 cid=d['candidate_id']; targets=d['final_goal_ids']
 note=disposition_notes.get(cid)
 if note is None:
  note=notes.get(cid) if cid in notes else '本轮核对原文、候选与所指目标后未新增处置异议；仍以目标条目的条件和支持问题为准。'
 candidate_review.append({'candidate_id':cid,'candidate':rawmap[cid], 'disposition':d,'review_note':note,'finding_ids':[f['finding_id'] for f in findings if cid in f['objects']]})
save('candidate-disposition-review.json',candidate_review)

L=['# DOC003 逐项复核记录','',
 '本轮由 Codex 对原文 163 轮、92 条候选处置、41 个目标、37 条联系、3 组进行后验交叉复核。已看生成产物，非盲审、非人工金标准；没有将本表写回原模型。表中“未新增异议”只说明本轮判断，不能据此计算准确率。',
 '',f'原件：{link(RUN/"stageI_delivery/goal-model.json")}；完整引用和原对象见 {link(OUT/"object-review.json")}、{link(OUT/"candidate-disposition-review.json")}。','',
 '## 问题清单','']
for f in findings:
 L.extend([f'### {f["finding_id"]}：{f["title"]}','',f'对象：{", ".join(f["objects"])}。原文：{", ".join(f["source_ids"])}。分类：{f["category"]}。', '',f['reason'],'',f'建议：{f["recommendation"]}',''])
L+=['## 41 个目标','','| ID | 当前目标 | 后验结论 | 问题 |','|---|---|---|---|']
for g in m['goals']:
 ids=[f['finding_id'] for f in findings if g['goal_id'] in f['objects']]
 L.append('| '+' | '.join(map(cell,[g['goal_id'],g['statement'],notes[g['goal_id']],','.join(ids) or '—']))+' |')
L+=['','## 37 条联系','','| ID | 起点→终点；类型；当前状态 | 后验结论 |','|---|---|---|']
for r in m['relations']: L.append('| '+' | '.join(map(cell,[r['relation_id'],f'{r["source_id"]}→{r["target_id"]}；{r["type"]}；{r["status"]}',relations[r['relation_id']]]))+' |')
L+=['','## 3 个精化组','','| ID | 父目标 | 当前状态 | 后验结论 |','|---|---|---|---|']
for g in m['refinement_groups']: L.append(f'| {g["group_id"]} | {g["parent_id"]} | {g["status"]}/{g["completeness"]} | {groupnotes[g["group_id"]]} |')
L+=['','## 92 条候选去向','','| 候选 | 原候选 | 当前处置→目标 | 后验结论 |','|---|---|---|---|']
for d in candidate_review:
 L.append('| '+' | '.join(map(cell,[d['candidate_id'],d['candidate']['statement'],d['disposition']['disposition']+'→'+','.join(d['disposition']['final_goal_ids']),d['review_note']]))+' |')
L+=['','## 重点原文（按轮次保留完整上下文）','']
turns=sorted({s for f in findings for s in f['source_ids']})
for s in turns: L.extend([f'### {s}','',segments[s]['text'],''])
(OUT/'逐项语义核查.md').write_text('\n'.join(L)+'\n',encoding='utf-8')

# Paper data are evaluation evidence only, not generation inputs or ground truth.
paper=ROOT/'datasets/baselines/paper-study1/study1/data1'
ps={f:read(paper/(f+'.json'))['3'] for f in ['extracted-goals','sampled-goals','summarized','models','graphs']}
cases=[
 ('飞行体验偏好',['C007','C037'],[26,29],[8,9],'论文保留了最大化飞行时间和多停体验；Skills 排除 C007 且未在所称条件中承接。论文保留这些句子不自动证明其整体模型正确。'),
 ('MCT 倍数',['C075'],[28],[60,61],'论文摘要 g28 保留至少 1.5 倍；另一窗口本身混写至少 1.5 至 2 倍。Skills 自检后写成区间，上限问题仍存在；必须回 T123 判断。'),
 ('候机室信息整合',['C078','C079','C077'],[40,41,42,88,89],[61,62],'论文保留更新、卡片权益等部分内容，摘要也有泛化为权限管理的风险；Skills 错将愿望与当前回源策略作同条件冲突，并丢掉更新/卡片限制。'),
 ('红眼与休息',['C074'],[33,54,55],[58],'论文 g33 的 avoid red-eye 与原文可接受红眼有强度偏差；Skills 显式保留可让步条件。这是本例中 Skills 边界表达更忠实的案例。'),
 ('源码与信任',['C052'],[86,87],[45],'论文 g87 将信任前提转为提供源码功能；Skills 保留受访者信任条件，避免直接生成开放源码需求。'),
 ('组合检索',['C057','C085'],[37,39,75,76,77,94,95,96,97,98,99,100,101,102],[47,48,49,50],'论文将输入方式/结果展开成多个节点，其中 up to 500 把约数变成上限；Skills 将数字列为示例、保留一键目标，但 C057/C085 的重叠仍待厘清。'),
 ('用券与助人省钱',['C006','C005'],[22],[8],'双方受益在原文明确；论文侧强调省钱，Skills C006 两项一起保留，需进一步检验是否应拆分为两个独立结果。'),
 ('省时与认知负担',['C054','C087','C092'],[72,73,74,107,108,110,111,112,113],[72,73,74,75,77],'论文形成多个相近目标，Skills 收敛为省时/负担/准确性；不能仅因数量减少判断更好，需检查长期迁移条件和相互关系。')]
paper_cases=[]
g0=ps['graphs'][0]; program=ps['models'][0]['pass'][2]
for title,sk,idx,win,note in cases:
 ids={'g'+str(i) for i in idx}
 paper_cases.append(dict(title=title,skills_ids=sk,review_note=note,
  summarized=[{'index':i,'id':'g'+str(i),'text':ps['summarized'][i]} for i in idx],
  extracted_windows=[{'index':i,'source_turn_range_inferred_from_code':[i*2,min(i*2+3,162)],'goals':ps['extracted-goals'][i]} for i in win],
  graph0_incident_edges=[e for e in g0[1] if any(x in ids for x in e)],
  graph0_code_lines=[{'line':i+1,'text':s} for i,s in enumerate(program) if any(__import__('re').search(r'\b'+__import__('re').escape(g)+r'\b',s) for g in ids)]))
stats=[]
for i,g in enumerate(ps['graphs']):
 stats.append({'sample_index':i,'nodes':len(g[0]),'edges':len(g[1]),'implied':g[2],
  'saved_failures':len(ps['models'][i]['fail']),
  'input_goal_texts_absent_in_graph': [s for s in ps['summarized'] if s not in g[0].values()]})
save('paper-case-evidence.json',{'role':'posthoc comparison; not gold; no paper LLM rerun',
 'document_key':'3','upstream_commit':'16c4ce8bed513bbfdada7ac900ba6b718617a6eb',
 'file_sha256':{f:hashlib.sha256((paper/(f+'.json')).read_bytes()).hexdigest() for f in ps},
 'counts':{'extracted_window_entries':len(ps['extracted-goals']),'extracted_goal_occurrences':sum(map(len,ps['extracted-goals'])),'sampled_goals':len(ps['sampled-goals']),'summarized_goals':len(ps['summarized']),'model_samples':len(ps['models'])},
 'graph_samples':stats,'cases':paper_cases})
P=['# DOC003：论文冻结产物与本次 Skills 运行的诊断案例','',
 '比较对象为论文固定产物 document key="3" 与本次 WorkBuddy 运行。未重新调用论文模型。8 组案例按本轮发现的问题和边界案例选择，用于定位差异，不是随机样本或性能评分。summarized 的 g 编号为数组顺序加 g；图中仍须核对文字，不能只凭 ID 认同一目标。',
 '',f'全部定位数据与文件哈希：{link(OUT/"paper-case-evidence.json")}。','',
 '## 口径','',
 '- extracted-goals["3"] 有 82 个窗口条目、233 次目标出现，重复出现未去重。',
 '- sampled-goals["3"] 有 30 项；建模活动代码读取 summarized.json，其 DOC003 有 114 项。两条分支不能混用。',
 '- models/graphs 各有 10 个样本，保存了 1 次失败（样本索引 7）；这不是本次新运行的失败。图节点 114–117，边 8–103。',
 '- 论文图边为父→子；Skills 联系为 source→target，常为子/方式→父/目的。比较前须统一方向和关系含义。论文普通二元边不能直接当作 Skills 的 AND/OR 整组充分性。',
 '- 原始簇成员到摘要句的逐项因果映射、完整原始调用日志未在本轮重建；下列跨阶段为后验语义对应，窗口范围由代码 stride=2/window=4 推算，非新增发现记录。','']
for c in paper_cases:
 P.extend(['## '+c['title'],'','Skills：'+', '.join(c['skills_ids'])+'。','',c['review_note'],'','论文 summarized 项：',''])
 for x in c['summarized']: P.append(f'- {x["id"]}（/3/{x["index"]}）：{x["text"]}')
 P+=['','冻结 extracted 窗口索引：'+', '.join(str(x['index']) for x in c['extracted_windows'])+'（从 0 开始）。',
      '', '图样本 0 中相关边（父→子）：'+str(c['graph0_incident_edges'])+'。只作为固定例示，不将此样本视为十次中的最佳结果。','']
 P+=['```python']+[f'# saved program line {x["line"]}\n{x["text"]}' for x in c['graph0_code_lines']]+['```','']
P+=['## 十个图样本的结构统计','','| 样本索引 | 节点 | 边 | 保存的失败 | 缺失输入文字数 |','|---|---|---|---|---|']
for x in stats:P.append(f'| {x["sample_index"]} | {x["nodes"]} | {x["edges"]} | {x["saved_failures"]} | {len(x["input_goal_texts_absent_in_graph"])} |')
P+=['','“缺失输入文字”仅为字符串保留检查；变量重定义、改写或图提取按文本去重均可能影响结果，本轮未逐个裁决其语义。无环、可执行和节点数量均不代表精化正确。']
(OUT/'论文侧诊断对照.md').write_text('\n'.join(P)+'\n',encoding='utf-8')
save('review-scope.json',{'reviewer':'Codex','scope':'posthoc semantic review, non-blind', 'source_turns_read':163,
 'candidate_dispositions_reviewed':len(candidate_review),'goals_reviewed':41,'relations_reviewed':37,'groups_reviewed':3,
 'paper_summarized_items_read':114,'paper_diagnostic_cases':8,'human_acceptance':'pending','blind_independent_review':'not_run',
 'formal_proof':'not_run','paper_generation_rerun':'not_run','changes_to_original_model':False,
 'notes':'Issue entries overlap across objects; not an error count or benchmark score. No UI interaction or browser visual inspection in this audit.'})
print('Wrote semantic findings, 81 model-object reviews, 92 disposition reviews, and 8 paper cases.')
