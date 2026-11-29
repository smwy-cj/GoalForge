# 自检记录（DOC030 / run02 / attempt-01）

> 本文件是**生成方自检**，不是独立语义评审。同一会话内的自检不能替代独立复核、形式证明或人工接受。

## 1. 生成方自检

- **候选是否被压薄**：未压薄。22 个窗口逐窗捕获，共 42 条原始候选（`raw-candidates.json`），保留复合表达（如 C027 提交+比较、C038 取赛题不参赛），未先归并成“主要需求”。逐窗覆盖：W0001–W0022 全部有候选或明确无意图片段（W0022 仅致谢）。
- **复合目标是否拆分**：C027 拆出“提交并检查通过”（G023），界面上的“与他人比较”作为描述性内容未造目标（其质量诉求由 G025 承接）；C038 并入 G032 作为方式/条件，而非另立“不参赛”目标；C002/C007/C021 分别并入 G007/G002/G017，避免同义节点。C017–C019 拆成看题解（G014）、理解并重试（G015）、日后回看（G016）三项，各有独立结果依据。
- **条件/否定/强度是否丢失**：G010 保留“面试季 + 心情 + 脑力 + 时间”四项条件；G011 保留避免型结果（不生疏）；G012 保留“知道面试临近”触发条件；G013 保留 need to / cannot 的必要条件强度；G014 保留“不熟题型 + 约一小时”触发；G017 保留“标签只是粗略参考、时间不与难度完全绑定”；G020 保留心情/脑力情境；G032 保留“不参加正式比赛”的方式及两点原因（周日固定时间、环境紧张）；G024/G025 明确标为推断并写出假设。无把偏好升级为强制、把现状升级为要求的情况（G030 明确按“现状能力被正面使用”处理）。
- **精化组是否有反例未解决**：有，且已如实保留。唯一候选组 GR1（父 G005，子 G009/G022）在异常场景（只练少数分类、清单新增分类）下 `outcome=unknown`，故判 `proposed/partial`，不进成立 DAG；组问题写入 `decisions.questions[0]`。成立组数 = 0。
- **是否为凑层级造根**：未造。G007（拿到工作）是原文自称的“主要目的”，作为显式根保留，并在问题中提示它不覆盖求职全过程；未新增任何泛化摘要节点。
- **关系判断是否真正执行**：是，10 条联系均为 supported 且各有原句；方向按 specialization/operationalization/contribution/precedes 定义（R4 为“方式→目的”，R5/R6/R8/R9/R10 为有帮助→受帮助，均未反转）。
- **“已检查但无依据”的组判断**（完整逐条见 `kaos-decisions.json` → `decisions.questions` 中 `target_type=model`）：(1) G007 为父的练习目标组——求职还取决于简历/面试表现等外部条件，原文未称共同充分；(2) G005 为父的 G019/G020/G021——属练习方式与难度择配，非清单覆盖的必要组成；(3) G008 为父的 G011/G016——仅为可能有帮助，无缺一不可依据；(4) G032 与 G033——同一练习动作与其评价指标，属指标用途；(5) G024/G025 与 G023——平台改进诉求，非 G023 组成。以上均判不成立，未为了产出层级硬造。

## 2. 工程检查实际结果（复制自 attempt-summary.json）

- `coverage_check`：`exit_code=0`，`structure=passed`，`workflow=recorded`，`pending=[]`；counts：source_segments 46 / windows 22 / raw_candidates 42 / final_goals 33 / source_checks 21 / actual_passes 1；dispositions：keep 33、merge 4、exclude 5。
- `tracing_status`：`completed`；`declared_vs_effective_downgraded`：`[]`（无降级）。
- `inspection`：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`。
- `counts`：goals 33 / relations 10 / groups 1 / **established_groups 0** / issues 14 / blocking_issues 0；support：direct 31、inferred 2、insufficient 0、contradicted 0。

## 3. 未决问题

1. GR1 只覆盖“选中的分类”，异常场景下不足以覆盖 G005 全部面试高频清单（组仍未成立）。
2. 时间目标两处数字不一致：T019 medium/hard 20–40 分钟 vs T029 medium 20–30、hard 20–40；现分置于 G017 与 G026。
3. G024（小修后立即重交）由抱怨推断，平台是否应取消冷却、或只缩短等待未知。
4. G025（performance 应反映代码质量）的具体指标口径与验收方式原文未定义。
5. G007 作为根目标是否合适（原文只称其为练题的主要目的）。
6. G032 中“不参加正式比赛”若实为独立偏好，应拆为单独目标。
7. G002 与 G004 是否应合并（机制相同、目的不同，本轮判为两个目标）。

## 4. 实际执行情况

- 完整读原文 2 遍：第 1 遍通读 46 轮并逐窗捕获；第 2 遍全篇校正（指代、问答范围、条件继承、让步/例外、相反证据），未发现需新增候选，故仅 1 个 pass（P1，isolated）。
- 窗口：22 个（4 轮 / 步长 2），全部 `processed`，无 skipped。
- 补查：无新增候选；`source_checks` 登记 21 处重要片段（含 2 处排除项、1 处机制描述）。
- 修复次数：0（harness 首次运行即通过，无降级、无 blocking issue，未产生 repair-log）。
- 自报耗时：约 12 分钟。
- 停止原因：完成一次基础提取 + 全篇校正，22 窗全覆盖，补查无新有据意图，按预算停止。

## 5. 没有做的事

- 独立语义审查：not_run（本次自检与生成同一会话，不算独立）。
- 形式证明：not_run（精化充分性仅为编制者判断 + 场景检查，程序不证明）。
- 人工接受：pending（`review=pending`，未替用户采纳）。

## 6. 交付

`delivery/`：`goal-model.html`、`goal-model.json`、`goal-model.md`、`goal-model.svg`、`goal-relations.svg`、`manifest.json`、`attachments/{extraction.json, judgments.json, kaos-decisions.json, source.txt, inspection.json}`。`spec.json` 为权威语义输入；`build_part1.py`、`build_part2.py`、`spec.partial.json` 为编制过程中间产物，保留以便核对引用校验过程。
