# 自检记录（生成方自检，非独立语义评审）

本文件由**生成该 spec 的同一会话**编写，属生成方自检；不构成独立语义评审、形式证明或人工接受。原文 50 轮，窗口 4/步 2 共 24 窗。

## 1. 生成方自检

### 1.1 候选是否被压薄
- 28 条原始候选对应 24 个窗口的实际处理，未先压成"十几条主要需求"；每窗均有 processed 记录（W0001–W0024）。
- 无意图窗口（W0001 开场、W0011 访谈流程、W0018 过渡、W0022–W0024 收尾）确实没有新增候选，不是漏读。
- 4 条候选被排除（C001 角色定义、C004 谁管理平台、C016/C017 演示界面叙述）、1 条留 uncertain（C014 发布流程问句）、2 条记 inferred（C013/C026）、2 条 low-strength（C027/C028）。排除/待确认均写了可核对理由，见 `extraction-ledger.json` entries 与 source_checks。

### 1.2 复合目标是否拆分、是否过度拆分
- C007（"上传视频或开始直播"）拆为 G012/G013：T026、T028 分别叙述两条流程与不同约束（发布、24 小时等待），有独立意图依据；"or" 的选择含义保留（未写成必须两者都做）。
- C018（创建流程步骤）按去向拆到 G012（上传→发布）与 G015（描述/语言元数据）。
- 未机械拆分：C008 描述+转录/字幕（同一动作的多个对象）合为 G015；C024 播放器控件（同一对象的控制能力）合为 G008；C010 的"找不到"与"模糊检索仍要有结果"是同一结果的正反表述，合为 G005。
- C016 的首页元素（悬停预览、轮播箭头、语音搜索入口、观看统计）未逐项造目标：它们是演示既有服务的界面叙述，浏览类要求已由 G004 承接（理由见 entries 与 S4）。

### 1.3 条件、否定、强度、例外
- 否定/禁止：G001（"can't see"）、G002（"should not be allowed to share with anybody"）保留禁止语义，未改写成"审核内容"。
- 强度：G001 的 "we'll have to"（必须）与 "I think there could be"（推测）分层记录；G016 的 "very useful" 记为软要求；G017 的 "there might be" 记为 inferred 而非要求；G014 的 "only begin" 保留强制含义与 24 小时阈值。
- 不确定：G010/G011 的 "not sure" 未被升级为要求，判 insufficient 并列入 review_questions。
- 既有能力：G008、G018、G019、G020、G021 按"可…"能力表述，未自动升级为强制（limitations 已声明）。
- 数值与方式保留：家庭 5 人、学生 1 个月试用、月付/年付、单选按钮+支付、24 小时、全部内容无广告。

### 1.4 精化组是否有未解决反例
- 仅登记 1 组 GR001（parent G006；children G003、G004）：正常/异常两类场景各有 supports，但第三项异常场景（内容不存在或命中后无法播放）为 unknown，因此**主动收回** supported+complete，保持 proposed/partial；成立组数 = 0。
- 未新建根目标来补层级；G006 来自受访者自述目的（"I want to gain information"），不是为凑树造的上层。

### 1.5 关系与组判断是否真正执行（含"已检查但无依据"）
- 已检查并保留 4 条联系：R001（G003→G006 贡献，supported）、R002（G004→G006 贡献，proposed，跨轮推断）、R003（G014→G013 先后，supported）、R004（G017→G012 贡献，supported）。方向均按 relation-discovery 定义，未反转。
- **已检查但不建组的候选父级（逐条给出理由，见 decisions.questions 的 model 级问题）**：
  1. G001+G002（合规双端）：原文是同一顾虑的两侧要求，但无共同父目标的明示表述，共同充分性也无场景依据 → 不建组。
  2. G012+G015+G016（上传-元数据-编辑）：元数据与编辑是可选帮助（编辑只是 "very useful"），不能声称"共同满足即足够发布" → 不建组，仅保留 R004 这类帮助关系。
  3. G018+G019（待看清单/订阅）：并列能力，无共同结果目标 → 不建组。
  4. G020+G021（付费层/方案与支付）：是同一付费层的两种描述，属近义而非精化 → 不建组（也未用贡献边掩盖重复）。
  5. G007/G008/G009（播放交付/控件/可发现性）：是同一播放体验的并列维度，缺共同父目标表述 → 不建组。
- 因此"关系建模与组判断"未留空：有 4 条联系、1 个候选组、以及上述逐条"已检查、无充分依据"的记录。

## 2. 工程检查实际结果（复制 attempt-summary.json）

- coverage_check：`exit_code=0`，`structure=passed`，`workflow=recorded`，`pending=[]`
  - counts：source_segments=50，windows=24，raw_candidates=28，final_goals=21，source_checks=8，actual_passes=1
  - dispositions：keep=19，split=2，exclude=6，uncertain=1（28 条候选恰好一条处置）
- tracing：`status=completed`；`declared_vs_effective_downgraded=[]`（声明的 direct/inferred 全部未被降级，unsupported_parts 均为空）
- inspection：`structure=passed`，`readiness=blocked`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`
- counts：goals=21，relations=4，groups=1，established_groups=0，support_labels：direct=17 / inferred=2 / insufficient=2 / contradicted=0，issues=12，blocking_issues=2
- **blocking 的局部范围**：两条 blocking 是工具对 G010、G011 判为 insufficient 自动生成的"原文尚不足以支持"问题，按要求如实保留、未升级；其余 19 个目标、4 条联系与 GR001 不受这两条影响。readiness=blocked 是全局汇总值，不代表整篇不可用。

## 3. 未决问题清单

来自 review_questions（提取级）：
1. G010/G011（字幕准确度、色盲配色）是否应作为平台要求，还是仅作待确认关注点。
2. G017（格式兼容/无时长限制）是否应从"可能的技术麻烦"升级为明确要求。
3. G012（上传与发布合为一个目标）粒度是否符合期望。

来自 decisions.questions（模型级）：
4. GR001：搜索+视觉浏览是否足以支撑"快速获得信息"；是否需纳入播放类目标或降 G006 为背景目的。
5. R002：视觉浏览与信息获取的帮助关系仅有跨轮依据，能否 supported。
6. G015：标题与语言信息是否应与描述/字幕并列。
7. model 级：其他候选父级（合规双端、上传流程、内容管理、订阅方案）均无共同充分性依据，是否需要补上层目标后再建组。

Blocking：G010、G011 支持不足（已如实保留）。

## 4. 实际执行情况（自报）

- 读原文：3 遍（全文通读 1 遍；逐窗 24 窗捕获 1 遍；全篇校正回查 1 遍，重点回查 T006/T016/T018/T028/T040 的指代、条件与强度）。
- 补查：0 次新增候选（校正未发现须另记 P2 的有据意图，故 planned/actual passes 均为 1）。
- harness 运行：1 次即成功，无报错、无降级、无 ambiguous 警告；修复重跑 0 次，故本目录无 repair-log.md（未触发修复流程）。
- 耗时：约 35 分钟（自报，非工具计量）。
- 停止原因：完成一次基础捕获与全篇校正；剩余缺口受原文所限（不确定/未作答），按 insufficient/uncertain 保留后停止。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件为生成方自检，另一会话的复核才可能独立）。
- 形式化证明：not_run（精化充分性仅为编制判断）。
- 人工接受：pending（未收集任何真实用户意见，未把未反对当认可）。
- 未读取仓库其他任务目录、其他 run 目录、参考模型或联网答案；仅使用本目录 `source/DOC013.json`、`brief.md` 与冻结技能只读目录。
