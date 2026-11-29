# 03 · DOC003 WorkBuddy 全过程核查与论文对照

核查日期：2026-11-17。对象：`DOC003-workbuddy-20261116T203047+0900-run01`。

## 核查结论

**本次已完成 A–I 阶段的产物交付，可以用于全过程诊断；尚不能作为严格执行“局部窗口捕获→全文校正”的验证实验，也不能认定语义已通过。** 文件和绑定基本可靠，主要问题在判断内容、条件继承与过程事件连接。

本轮复核原文 163 轮、92 条候选去向、41 个目标、37 条联系、3 个精化组；完成文件校验、覆盖检查和模型 inspect 重跑，并与论文冻结产物做 8 组诊断对照。所有评审另存，原运行目录的 253 个文件哈希前后一致。

本轮是 Codex 看过生成产物后的后验语义复核，非盲审、非人工金标准。论文产物仅作为比较对象，在来源语义判断后用于案例对照；未重跑论文生成，未计算准确率、召回率或优劣排名。未进行浏览器交互/视觉验收。

| 维度 | 结论 | 可以支持的说法 |
|---|---|---|
| 文件完整性与版本 | 通过本轮校验 | 249 项产物清单、49 项版本清单、10 项交付清单的字节/哈希均一致 |
| 原文定位 | 通过 | 最终 evidence_index 的 128 条引文均精确匹配声明偏移；其中目标提交证据 87 条 |
| 覆盖记录 | structure=passed / workflow=recorded | 窗口、候选去向与绑定可核对；semantic_completeness 仍为 not_assessed |
| 模型程序检查 | structure=passed / readiness=blocked | 结构与附件可核对；blocked 的当前程序触发点是 C078 |
| 方法执行 | 部分符合任务书 | 全文先读、候选后分批；不能据此评价局部首见与全文校正的效果差 |
| 语义判断 | 需要修订或重评 | 10 组问题主题，含确认缺口、分类争议及遗漏线索；不是“10 个错误目标” |
| 精化成立性 | 0 组成立 | 三组均 proposed/partial；37 条普通联系不等于 37 条成立精化 |
| 人工采纳/形式证明 | 未完成/未运行 | human=pending；formal_proof=not_run。原模型的独立语义审查字段保持 not_run |

核查数据：[audit-checks.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/audit-checks.json>)；本轮最终重跑：[coverage-rerun-repeat-1.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/coverage-rerun-repeat-1.json>)、[inspection-rerun-repeat-1.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/inspection-rerun-repeat-1.json>)。

## 一、过程证据的可用范围

### P01 · 全文先读，窗口捕获顺序未按任务书执行

[deviations D06](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/logs/deviations.md>)明确写明：先读完 T000–T162 的四个大段，再编制四批候选。81 个窗口索引确实存在，但不能证明 81 次局部独立提取。账本 run.strategy=windowed 需连同此限制一起解释。

因此，91→92 可以表述为文件版本新增 1 条 C092；不能表述为“全文校正独立发现了局部方法漏掉的一条”，也不能据此估计全篇校正增益。后补日志无法恢复未发生的局部首见过程。

### P02 · 逐对象文件链可核对，事件链不能直接连接

lineage 有 173 个唯一记录，恰好覆盖 92 候选、41 目标、37 联系、3 组；关联文件路径及 SHA-256 均有效。其 event_ids 中有 313 个字符串无法与 events.jsonl 的单个 event_id 精确匹配，涉及全部 173 个记录。例如将多个 ID 拼成 `C01…/C02…/C03…`，或使用 `B01-B04（分批捕获）` 区间文字。313 是引用字符串次数，不是失败事件数。

代码位置：[build_trace.py 的 EV 汇总字符串](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_trace.py:47>)；问题明细：[lineage-event-reference-errors.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/lineage-event-reference-errors.json>)。需在后续修订副本中保存真实 ID 数组；无法确定的逐项动作标 unknown，不反推生成历史。

53 条事件、54 条命令、5 条模型活动记录可用来核查部分阶段与失败。C–I 事件与模型活动包含事后整理；read-only/外层读操作未全部进入日志。实际模型 ID、API 调用数、token、费用与答案隔离程度无法独立证明；clean 属 WorkBuddy 自报，当前材料未发现足以证明污染的证据。

### P03 · 修订存在，模型父绑定与改动清单不完整

首次组装与修订版均为 version=v1、parent=null。任务要求不虚构用户反馈，WorkBuddy 正确保留了这一边界；现有反馈入口未被强行用于自检。后续应为作者修订单独保存父文件哈希和受影响对象，不冒充用户采纳。

本轮实际对象差异为 C054、C075、R04、R30、R32，共 5 个对象；[run-summary.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/run-summary.json>) changed_objects 只列其中 4 个，漏了 R04 的理由变化。[REV_IDS](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_trace.py:57>)同样漏标 R04。4 项自检问题修复与 5 个对象改变是不同口径。完整差异见 [model-revision-diff.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/model-revision-diff.json>)。三组内容未改；自检说明有复看 G1，不能据内容未变断言未复核，但其语义问题仍见 S06。

### P04 · 清单与交接文字的轻微不一致

- artifact-manifest 列出 249 项均匹配；目录实际 253 个文件，另有清单自身及 3 个 __pycache__ 文件。缓存未列入产物清单，本轮不从缓存存在推断运行顺序。
- versions 清单 49 项 = 2 个输入 + 47 个技能目录文件；后者含 3 个缓存，实际非缓存技能文件 44 个。不能写成“49 个技能源文件”。
- handoff 把输入 DOC003.json 哈希写为 c46dd484…；该值实际属于 stageA_source/source-input.json。原始输入 JSON 正确 SHA-256 为 10ca00051303fd04d7245455d9862693f31a386114941a3e894a1fa17eb11dd3。底层输入/附件未因此发生版本错配。
- stage 总表首轮 D 阶段写 100 条证据；实际首次 tracing 与 tracing-v02 都是 87 条 submitted_evidence、0 条 located_evidence，这是汇总文字错误。run-metadata 的 in_progress/repair_rounds_used=0 属初始状态，最终状态应引用 run-summary 与实际差异。

## 二、最重要的语义问题

| 编号 | 对象 | 发现与处置 |
|---|---|---|
| S01 | C078/C079/R37 | 持续更新本人卡片权益并整合查询是明确愿望；当前回源查询回应的是现有应用更新不佳。补条件后重判，不能仅用“可行性未知/愿望较弱”否定意图。 |
| S02 | C075，次要涉及 C003 | at least 被压成约数区间。恢复下限/通常强度，不添加 2 倍上限；重评 R04/G1。 |
| S03 | C007/C043/C046/C065 的去向 | 处置声称已保留体验偏好、紧急让步、可负担价差等，最终条件没有完整承接。确认的是交接信息缺口，未直接计为漏提目标。 |
| S04 | C001/C002/C006/C062 | 合并目的与手段、漏映射价格去向，或将两项受益/质量结果合成一个目标。需按实际结果重评拆合。 |
| S05 | R01–R08/G1 | 质量维度、检查动作与具体化的区别未充分论证。逐项重评类型，本轮未把八条边一律判错。 |
| S06 | G1–G3 | 场景引用不足、父目标范围与反例范围不一致。保留 proposed/partial，重做共同充分性论证。 |
| S07 | T123→候机室目标 | “维持 Priority Pass 全球准入”未被查询开放时刻/回源/整合目标明确承接，登记后验遗漏线索。 |
| S08 | C054/C028/C048 | 当前条件或理由依赖 T149/T151、T093、T089 等，但对应证据包缺少这些轮次；补证据并重判完整支持。 |
| S09 | R34/R35 | 否定理由分别存在范围不足和端点方向不一致；不能用“同一取向”代替帮助关系判断。 |
| S10 | C005/C006/R10 | 将代订受益者称为主体；actor 实际为受访者。修正主体/受益者解释。 |

每项原句、判断依据、建议和所有对象逐项记录见 [逐项语义核查.md](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/逐项语义核查.md>)；结构化条目见 [semantic-findings.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/semantic-findings.json>)。

需保留的边界案例：C074 正确保留“可接受红眼但偏好睡眠”；C068 保留陌生市场与 nice-to-have 条件；C029 将追踪抬价按受访者信念处理；C052 保留信任前提；C027 正确保留跳到预填行程页；R36 正确拒绝“必须登录的积分票路径实现匿名”。C023 可围绕完成预订保留一个结果，不按动作词数量强制拆分。

## 三、沿具体代码比较 A–I 全过程

下表将论文公开实现、WorkBuddy 实际产物和技能工具分开。work/spec_*.py 与 judgments 中的语义条目由助手编制，build_*.py 主要进行转换、定位与保存；不能将编制出的判断说成程序独立推导。论文 notebook 的 cell 编号从 1 开始，包含 Markdown cell。

| 阶段 | 论文侧代码与作用 | 本次 Skills 侧代码、产物与本轮结论 |
|---|---|---|
| A 输入/切窗 | [P1W c4](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/1. Extract Goals from Transcripts - Moving Window.md:69>)：4 轮窗口、stride 2；循环会留下尾部冗余窗口。 | [build_windows](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/versions/skills/goal-extraction/scripts/prepare_source.py:38>)：163 轮→81 窗；论文冻结数组82项。绑定与覆盖重跑通过。 |
| B 候选捕获 | [extract_goals](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/1. Extract Goals from Transcripts - Moving Window.md:69>)：两步提示；冻结 extracted 为82条窗口记录、233次目标出现，非去重目标数。 | [build / resolve](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_candidates.py:36>)读取助手 spec_b1…b4、逐字定位→91候选。全文已先读，窗口实验顺序偏离。 |
| C 整理/全篇校正 | [P3 cluster](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/3. Cluster Goals from Repeated Sampling.md:49>)：向量聚类 threshold=1.5；随机代表分支30项，摘要分支114项。 | [build_goals / dispositions](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_extraction.py:42>)与 spec_goals：92候选→41目标；[coverage audit](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/versions/skills/goal-extraction/scripts/check_coverage.py:128>)只核结构/处置声明，不能证明合并忠实；S03/S04出现在此。 |
| D 支持核验 | [P2](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/2. Analyze Extracted Goals.md>)的review/匹配筛选，以及 RQ1 的后验追溯，不等同当前完整语义支持包。 | [助手预编判断](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_judgments.py>)→[trace](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/versions/skills/goal-extraction/scripts/trace_candidates.py:121>)：位置与包绑定可查；label来源于助手，S01/S02/S08仍可漏过。 |
| E 联系发现 | [P4 c5–7](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/4. Build Goal Refinement Graph.md:79>)：摘要目标→模型解释/补隐含目标/生成 .is_refinement_of 代码。 | [决策包构建](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_decisions.py:55>)从 spec_relations 填37条四类联系；supported29/proposed5/rejected3。类型语义仍需 S05/S09 复核。 |
| F 整组判断 | 论文上述活动代码记录二元 refinement 调用；当前路径未编码 Skills 的 AND/OR 整组场景证明。 | [三组助手判断](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/spec_groups.py>)：G1/G2/G3均proposed/partial；场景有结构但依据与范围存在S06问题。 |
| G 组装/检查 | [collect_responses](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/4. Build Goal Refinement Graph.md:143>)用 exec 检查可执行，失败上限3；[get_graph](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/5. Extract Goal Graph from Python Code.md:30>)导出父→子边。 | [assemble/inspect](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/versions/skills/goal-model-building/scripts/kaos_model.py:90>)重执行追溯、绑定与结构检查；对错误类型/未知问题对象实际拒绝，最终passed但blocked。 |
| H 自检/修复 | 论文该路径保存生成失败并再试；不同图样本不是本次 Skills 语义自检修订。 | [自检修复记录](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/stageH_review/self-review-v02.md>)有1轮语义修复；54命令中12次失败另计。[关系修订](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/spec_relations_rev1.py>)影响R04/R30/R32；C075修订仍有语义问题。 |
| I 交付/追踪 | [P5 c4–5](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/evidence/notebooks/5. Extract Goal Graph from Python Code.md:63>)保存10个图样本，本轮只读冻结数据。 | [交付清单](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/stageI_delivery/manifest.json>)10项全匹配；HTML/JSON/SVG已生成，本轮未做UI验收。[追踪汇总](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01/work/build_trace.py:47>)的事件引用字符串导致P02。 |
| 评审/人工闭环 | 论文 RQ1/RQ3 的标注和指标属于后续研究评价，不直接用作本例Gold。 | [本轮核查范围](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/review-scope.json>)记录后验复核；真实用户逐项决定和正式反馈重建尚未执行。 |

## 四、论文侧诊断案例

论文侧 document key="3"：冻结 extracted 233 次目标出现，summarized 114 项，模型 10 个样本。Skills：92 候选、41 最终目标。目标单位、去重规则、支持要求、模型与执行预算都不同，不能直接用 114 对 41 判断完整性或质量。

8 组对照覆盖飞行体验、MCT、候机室整合、红眼偏好、源码信任、组合检索、用券省钱、省时与心智负担。论文侧有保留体验偏好的优势，也有把软偏好改为避免红眼、把信任前提改为开放源码功能等问题。Skills 的证据定位和条件表达更可核查，但 C078 的判断显示有字段和有引文仍不保证语义正确。

具体论文目标、窗口索引、图样本0的相关边及保存的 Python 行见 [论文侧诊断对照.md](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/论文侧诊断对照.md>)。样本0仅作固定例示，同时列出全部10样本结构统计；未挑选最佳图。[paper-case-evidence.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/paper-case-evidence.json>)保留精确 JSON 索引与文件哈希。

论文提取→聚类摘要→图的历史簇成员映射和完整调用上下文，本轮未恢复；该部分称后验语义对齐。Skills 的文件绑定较完整，但首见过程与事件连接有上述缺口。两侧都不能把静态文件视为完全可复演的调用记录。

## 五、下一步的最小修订与验收

1. **保留 run01 为原始实验。** 在新修订目录引用本报告的问题 ID，优先处理 S01/S02/S03/S07/S08；然后重评 S04/S05/S06/S09/S10。实质改目标交回提取，再更新支持包、联系、组、检查与交付。
2. **修复产物追踪。** 新副本使用真实 event_id 数组；记录每个改变对象及依赖（含 R04），给作者修订保存父哈希，不伪造用户反馈。可修的静态链接与无法恢复的历史顺序分开标记。
3. **如要验证局部窗口→全文校正机制，需另起新实验。** 第一批原始候选须在读后续上下文前保存；每步即时记录可见输入、提示/模型输出可获取部分及哈希。不得用修复本次日志代替新实验。无需为完成当前核查立即重跑整套生成。
4. **比较结论先停在机制与案例层。** 使用相同来源意图、条件/方式保留、支持判断、关系类型、整组充分性、检查能否发现问题等维度。要量化时，另建有明确分母的人工对齐/裁决集，并控制模型和预算。

修订验收：C078 不再以当前 workaround 自动否定愿望；C075 无新增上限；所有“已并入/已继承”的信息能定位到最终字段；当前完整语义都有对应引用；每条 lineage 事件可精确连接或明确 unknown；父版本及实际变更列表可核对。新的模型仍需真实人工审核，不能为追求 readiness=ready 删除有依据的疑点。

## 六、交付与核查边界

- 主报告：[03-DOC003-WorkBuddy全过程核查.md](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/03-DOC003-WorkBuddy全过程核查.md>)。
- 逐项语义记录：[逐项语义核查.md](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/逐项语义核查.md>)，含10组问题、41目标、37联系、3组、92候选及重点原文。
- 论文案例：[论文侧诊断对照.md](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/论文侧诊断对照.md>)。
- 工程核查、完整指纹、事件引用错误、两版差异及结构化语义记录：[audit-checks.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/audit-checks.json>)、[original-fingerprints.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/original-fingerprints.json>)、[object-review.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/object-review.json>)、[candidate-disposition-review.json](<D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/analysis/DOC003-20261117/candidate-disposition-review.json>)。

本轮复跑记录说明：第一次覆盖和 inspect 均成功；补充追踪检查后再次调用时，两个工具按保护规则拒绝覆盖已有报告（退出码分别 2、1），错误输出保留在初次报告旁的 stderr 文件。随后改用新输出文件，两个 repeat-1 报告均退出 0。本轮核查自身的这两次调用失败不混入 WorkBuddy 的 12 次失败。原运行目录全程未改动；未执行其自编 work 脚本或论文生成代码。
