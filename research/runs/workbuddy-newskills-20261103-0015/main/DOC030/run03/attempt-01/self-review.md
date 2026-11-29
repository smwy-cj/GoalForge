# 自检记录（DOC030-run03 / attempt-01）

> 本文件是**生成方自检**，不是独立语义评审，也不是形式证明或人工采纳。

## 1. 生成方自检

### 1.1 候选是否被压薄

- 逐窗（4 轮/步长 2，共 22 窗）捕获，未先做“主要需求”摘要；原始候选 41 条，覆盖 46 轮中的每个有意图位置。
- 保留的细节举例：10 题/日以上的心情与时间条件、2 道易-中题防生疏、题号共享而非描述题目、相似题跳转、无勾选筛选、周赛只取题不参赛、平台三条具体期望（更多用例/用户共建用例/推荐用时）。
- 原文中重复强调（如“面试准备”）未重复造点，而是核对是否确有不同动作/结果再合并。

### 1.2 复合目标是否拆分

- 拆分：C003（平台选择）、C004（讨论）、C005（GfG）、C007/C008（NeetCode 与 LeetCode 的两种用途）分别成目标；T009 的“找工作”与“练技能”拆为 G001/G002；T031 的三条平台期望拆为 G023/G024/G025。
- 未机械拆分：T025 的三面板操作流程只保留“按未完成标记选题”（G028），不把点击/运行/提交拆成目标；T011 的里程碑保留示例（arrays）作为情境而非新建固定业务目标。
- 合并：C012+C015（练习时机/频率）→ G011；C019+C022（时长分配 + 粗估用途）→ G015；C023+C025（按类别练习 + 相似题跳转）→ G027，理由均为同一核心动作、条件一致。

### 1.3 条件/否定/强度是否丢失

- 条件：G011（面试季/面试将至）、G013（心情与时间）、G015（难度标签不可靠）、G021（周日固定时间、压力）、G029（约一小时解不出）均保留。
- 否定：G021 保留“don't really join”，未改写成“参加比赛”；G014 为 Avoid 型（不生疏）。
- 强度：G003 保留 “mainly”；G023/G024/G025 保留 “really want / also wanted / helpful” 的愿望强度；G004 保留“primary reason”而未升级为必须。
- 未把抱怨当需求：T027 的提交冷却与性能反馈不稳定记为障碍线索并排除，未取反造目标（见问题清单）。

### 1.4 精化组是否有反例未解决 / 是否为凑层级造根

- 未建任何精化组（groups=0，成立组 0）。逐条检查了 3 个候选组，均因“共同充分性无依据 + 异常场景无覆盖”而未建：
  1. G003（面试准备）← G005 + G011 + G019：原文无“合起来足以准备面试”的自述，且缺简历/投递/模拟面试，异常场景（题型变化、岗位不匹配）无覆盖。
  2. G002（编码技能）← G016 + G029 + G030：T017 自述对不熟悉算法“cannot solve it”，三者不能保证覆盖。
  3. G020 ← G021：只有一个子目标且属执行条件，不满足 AND 组语义，改记贡献联系 R11。
- 未造根目标：G001（找工作）来自原句“main purpose is just to get a job”，不是为画树补的泛化摘要；其余目标均为多根/共享结构。
- “已检查但无依据”的具体理由已写入 `kaos-decisions.json` 的 `decisions.questions`（model 级目标 ID：DOC030-goal-model），共 4 条模型级追问，逐条说明检查了哪几组、为何不成立。

### 1.5 支持判断自检

- 30 个目标全部 direct；`unsupported_parts` 全为空；工具未出现 downgraded。
- 逐项核对了主体（均为受访者本人）、范围（例如“某类别”未扩大为全部）、条件与数值（20-40 / 10 / 20-30 / 2 题 / 10 题）。
- 已知薄弱处：T033 的“200 题→更自信”因果较弱，仅建贡献 R10，未建精化，并在问题中标注。

## 2. 工程检查实际结果（复制 attempt-summary.json）

```
coverage_check: {exit_code: 0, structure: "passed", workflow: "recorded", pending: []}
coverage counts: {source_segments: 46, windows: 22, raw_candidates: 41, final_goals: 30,
                  source_checks: 13, actual_passes: 2,
                  dispositions: {keep: 30, merge: 3, exclude: 8}}
tracing_status: "completed"
declared_vs_effective_downgraded: []
inspection: {structure: "passed", readiness: "reviewable",
             independent_semantic: "not_run", formal_proof: "not_run", human: "pending"}
counts: {goals: 30, relations: 16, groups: 0, established_groups: 0,
         raw_candidates: 41, support_labels: {direct: 30, inferred: 0, insufficient: 0, contradicted: 0},
         issues: 10, blocking_issues: 0}
```

模型问题 10 条（全部 blocking=false）：4 条来自 review_questions（G004 方式/目标之辨、G015/G017 时长口径、G021 独立 Avoid 与否），4 条模型级精化组核查说明，1 条 G019 因果强弱，1 条 T027 障碍是否转为需求。

## 3. 未决问题清单

1. G004 是“平台选择目标”还是仅 G003 的条件（原文只说 primary reason，未说必须）。
2. 中档题目标时长：T019 为 20-40 分钟（与难题同档），T029 为 20-30 分钟；未裁决，按原话分别保存在 G015/G017。
3. G021“不参加周赛”是否应独立成 Avoid 目标，或仅为 G020 的执行条件。
4. G019 自信目标与刷题数量的因果强度（仅建贡献 R10）。
5. T027 的提交冷却、性能反馈不稳定是否应转为平台改进需求（当前仅作障碍线索记录，影响 G028/G029 的练习流程）。
6. 三个精化组候选均未成立，若后续需要层级，需要新的原文依据（尤其“共同充分”的自述），不能由现有材料推出。

## 4. 实际执行情况

- 原文通读：2 遍（第 1 遍整篇通读并逐窗捕获；第 2 遍全篇校正：指代、问答范围、条件继承、让步、例外、相反证据）。
- 逐窗：22 个窗口全部 processed；P1（initial）与 P2（full_context）各记录 22 窗。
- 补查：针对 T019/T029 数值口径、T037 否定、T027 抱怨与 T031 期望的区别做了定向回查；未发现新的有据意图，故未新增 pass。
- 修复次数：2 次（coverage structure failed → 修正 C008 处置、S8 记录），见 `repair-log.md`；第 3 次运行通过。
- 实际耗时（自报）：约 40 分钟（含读技能、读原文、编制 spec、两次修复）。
- 停止原因：覆盖记录 recorded、无 blocking issue、补查无新意图，按预算停止。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件为生成方自检，同一助手不构成独立评审）。
- 形式证明（精化充分性/完整性）：not_run；组为 0，未做任何充分性证明。
- 人工接受：pending；所有目标与联系仍待人工审核，未从“未反对”推断采纳。
- 未读取仓库其他目录、其他 run、参考答案或论文比较材料；未联网检索。
