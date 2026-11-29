# self-review（生成方自检）

> 本文件是**生成方自检**，不是独立语义评审。同一会话内的提取、核验、建模与自检不构成独立性证明。对象：DOC034 / run01 / attempt-01，首次 harness 运行即通过（重跑 0 次，无修复轮）。

## 1. 生成方自检

1. **候选是否被压薄**：25 条原始候选覆盖 13 个窗口；T003 的五项用途（联网、营销、招聘、个人求职、活动）分别成条，未先压成"主要需求"。W0012/W0013 仅含收尾寒暄（"Hmm."、"Glad I could help."、"Yeah, so."），记 processed 且无候选，未伪造意图。
2. **复合目标是否拆分**：C012（发帖 + 身份切换）与 C013（择时）拆分，因为择时有独立结果（更多 impressions）与独立理由，且为可选做法；C015（检索→看背景→找共同点→加人）**未**拆分，因为同一目的下的连续步骤，拆开会丢掉"为加人做准备"的结果。C024 与 C025 分列，因为结果不同（自动化产出 vs 免去六轮评审），且未为二者造共同上层目标。
3. **条件/否定/强度是否丢失**：G005 保留"有可用时间/带宽"条件；G009 保留"可选、9 点为举例"；G010 保留 hopefully 的期望强度；G012 保留"not ... too much"的弱化否定（非绝对禁止）；G006 保留"lends a little bit of credibility"的弱强度；G014 保留原文"六次"数量；G002/G003 的"优于其他渠道/成本较低"标注为受访者判断而非平台事实。
4. **反向跨越检查**：C007（职业发展受益）因受访者明确否认而排除，未把提问当目标；C017（每周 4/5 天）作为现状统计排除，未升级为"每日必用"；C018（LaraJobs 候选人更好）作为比较性看法排除并保留为 G003 的限定证据；C020/C021（广告与界面杂乱）作为障碍线索排除，未把抱怨改写成补救目标；C022/C023（演进与 AI 工具）作为背景排除；C012（采访者"that would be a really good feature"）排除，未把采访者评价当受访者意图。
5. **精化组是否有反例未解决**：GR1 有一条 exception 反例（受众规模/内容相关性不足时择时无效），因此只写 proposed + partial，未进入成立层级；成立组数 0。
6. **是否有为凑层级造根**：没有新增任何泛化根目标；G010（赢得业务）来自原文原句而非摘要抽象，且未以它挂接成立组。14 个目标中无纯主题概述节点。

## 2. 工程检查实际结果（复制 attempt-summary.json）

- coverage_check：`exit_code=0`，`structure=passed`，`workflow=recorded`，`pending=[]`
  - counts：source_segments 27，windows 13，raw_candidates 25，final_goals 14，source_checks 12，actual_passes 2
  - dispositions：keep 14，exclude 9，merge 1，uncertain 1
- tracing：`status=completed`；declared_vs_effective_downgraded=`[]`（无降级）
- inspection：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`
- counts：goals 14，relations 7，groups 1，established_groups 0，issues 10，blocking_issues 0，warnings `[]`
- 支持分布：direct 14，inferred 0，insufficient 0，contradicted 0

## 3. 关系建模与精化组判断记录（逐条）

### 3.1 已建立的有向联系（3 条，均 supported）

| ID | 方向 | 类型 | 依据原句要点 |
|---|---|---|---|
| R1 | G008 营销发帖 → G002 平台营销触达 | operationalization | 受访者把"发营销帖求 awareness"当作在平台上做营销时的典型任务 |
| R2 | G009 择时排期 → G008 发帖 | contribution | "晚间发拿不到同样 impressions"，择时使该帖获得更多曝光 |
| R3 | G008 发帖 → G010 赢得业务 | contribution | 发帖→进入 feed→产生互动→hopefully 赢得生意，属期望链而非充分关系 |

### 3.2 已检查但无依据（写入 kaos-decisions.json，status=rejected，保留原句）

| ID | 方向 | 类型 | 无依据的理由 |
|---|---|---|---|
| R4 | G011 检索后加人 → G001 与同事/旧同学联网 | specialization | G011 的对象是"想卖进去的公司 C-level"等陌生人；G001 适用范围是熟人，非其上位集，原文也未称前者是后者的一种情形 |
| R5 | G007 LinkedIn Learning → G002 营销 | contribution | 原文只说学习"如何在营销上做得更好一点"，无一句称该学习提升 LinkedIn 营销效果 |
| R6 | G006 可信资料 → G010 赢得业务 | contribution | 可信度信号面向已有客户的身份核验（"I am who I say I am"），未称带来新业务或影响成单 |
| R7 | G013 内容自动化 → G014 免六轮评审 | contribution | 两项同属降低内容生产投入，但原文分别叙述，未称自动化能减少设计评审轮次；同主题不构成帮助 |

### 3.3 已检查但未建记录的目标对（无关系原句，按"未评估不补写 rejected"的边界只在自检说明）

- G002 营销 与 G003 招聘：同属平台用途但结果不同，原文无相互帮助或具体化的表述。
- G004 个人求职 与 G001/G010：同主题（职业机会），无帮助/先后依据。
- G005 活动发现 与 G002：组织发布的活动不是受访者的营销内容，无服务关系原句。
- G013 内容开发自动化 与 G002 营销：可能有用，但原文只落到"营销团队不必那么大"，未称提升营销产出/曝光，故不建边。
- G012 避免陌生加人 与 G011：不属于四种联系；作为条件约束保留在 G011 的 context（"仅针对有意了解的人"），不翻成边。
- G007 与 G004/G011：同属"了解外部信息"，无方向依据。

### 3.4 精化组判断（未留空，含反例）

- **GR1（保留为 proposed/partial）**：parent G002，children G008、G009，依赖 R1、R2。
  - normal（分析假设）：活跃时段发布相关营销帖 → 进入 feed 并获得互动与曝光，两项共同满足即可产出触达。
  - exception（分析假设，反例）：受众规模过小或内容不相关时，择时无效 → 收窄为 partial。
  - exception（分析假设，unknown）：若触达需靠付费推荐/定向与指标跟踪（原文 T007 提到这些手段），本组两项不足以覆盖 → 缺口未决。
- **已检查但未建组（无充分性依据）**：
  1. G010（赢得业务）← {G002, G008, G009, G006}：原文用 hopefully 表述，且未涉及报价、方案、销售流程，无法声称这组子目标共同满足足以成单 → 不建组。
  2. "降低内容生产投入"作为 G013/G014 的父目标：原文没有这一层目标，造父即造根 → 不建组。
  3. G006（可信资料）← {资质/学位、照片一致、可核验身份}：这是同一资料目标的多个限定，不是可独立满足的子目标 → 不建组。
  4. G002 ← {G008} 单项：单项不构成 AND 组，只用 R1 表达方式关系。
- 结论：**成立组（supported+complete）= 0**，与 counts 一致。不是遗漏，而是原文没有任何一组能同时通过"共同充分 + 正常/异常场景无缺口 + 依赖联系 supported"。

## 4. 未决问题清单（blocking = 0）

1. G003：T015 称细分社区招聘板能带来更好候选人——招聘目标按低成本保留，还是补充质量维度/收窄范围？（review_questions + decisions.questions 各一条，模型 issues 中出现两次）
2. G010：hopefully 的"赢得业务"是否够格作为目标，还是仅作营销的期望结果说明？
3. G002/G005：T017 的广告与无关内容、界面杂乱是否应作为障碍单独建模（受访者未给补救方式）？
4. GR1：是否补齐付费定向与指标跟踪子目标，或把该组限定为"有机触达"场景？
5. R5：LinkedIn Learning 是否应经"营销能力提升"这一中间目标与 G002 相连（当前无依据，不造节点）？
6. C009（impressions/指标跟踪）处置为 uncertain：是工具能力描述还是独立监测意图，未决。

## 5. 实际执行情况

- 读原文：完整读 1 遍（27 个片段全部），随后按 13 个窗口（4 轮/步长 2）逐窗捕获，再做 1 遍全篇校正（P2）。共 2 个 pass，均记入 ledger，13 个窗口均 processed。
- 补查：针对 T005 与 T015 的"职业发展"表述是否矛盾、T011 的"不 cold add"与"检索后加人"是否同一动作、T021 与 T023 是否同一诉求、T024 采访者评价归属，做了 4 处定向回查；无新增候选，故未另起 pass 编号。
- 修复次数：0（首次 harness 通过，未产生 repair-log.md，未新建 attempt 目录）。
- 自报耗时：约 40 分钟（读技能契约与原文 20 分钟，候选与建模编写 15 分钟，校验与自检 5 分钟）。token/费用未知。
- 停止原因：13 窗口处理完毕且全篇校正未再出现有依据的新意图，按预算停止并保留未决问题。

## 6. 本会话没有做的事

- 独立语义审查：not_run（本次自检由生成方完成，不算独立评审）。
- 形式证明（精化充分性/完整性）：not_run，仅做正常/异常场景的编制者判断。
- 人工接受：pending（模型 review.status = pending，未伪造采纳）。
- 覆盖审计：仅运行 check_coverage.py 结构检查（passed/recorded），semantic_completeness = not_assessed。
