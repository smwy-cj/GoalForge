# self-review（DOC024 / run02 / attempt-01）

> 本文件是**生成方自检**，与目标编制由同一会话完成，**不是独立语义评审**，也不构成形式证明或人工接受。

## 1. 生成方自检

### 1.1 候选是否被压薄
- 34 条原始候选覆盖全部 17 个窗口（W0001–W0017），未先压成"主要需求"清单；无候选的窗口不存在（每个窗口至少 1 条，W0017 由 T033 承接）。
- 候选保留原句、说话者、语气（usually / sometimes / I don't really like / I think you should / not unlimited）、条件（无 office hours、项目中期、纯文本难表达、高阶问题、计算类问题）与频率（不常用图像生成）。
- 采访者轮不作为目标来源；T026 的转述因受访者 "Yeah." 确认才作为弱确认依据（C029），未单独造目标。T032 采访者对"三个缺点"的归纳未当作受访者新增意图（S16）。

### 1.2 复合是否拆分、是否过度拆分
- 拆分：C004（回答基础问题 + 生成创意）→ G001 / G003；C023/C025（查回答案）与 C026（复习所学）分列 G012 / G013；C020（组织语言）与 C021（附加图片文档）分列 G010 / G011；C012 / C013 / C014 三种核对做法按情境分列 G006 / G007 / G008。
- 合并：C010 的"生成图像 + 按要求细化"属同一对象的连续操作，合为 G016；C030 + C031（更多追问 / 额度等待）合为 G015；C005/C009/C019 合为 G003（同一创意与打磨结果）。
- 未造节点：C001/C002/C011/C022/C034 为使用习惯与现状描述，C006 为能力评估，C024 为界面功能描述，均记录去向与理由。

### 1.3 条件、否定、强度是否丢失
- 否定/更正：T029 "not unlimited" → G015 用 "more follow-up questions"，未写成无限；T033 "I don't usually use it for generating images" → G016 保留"不常用"限定。
- 强度：T015 "I don't really like to use" → G005 表述为 "Prefer not to"，未升级为禁止；T013 "I think you should" → G007 保留建议强度。
- 条件：无 office hours（G001/G002）、项目开始阶段（G003/G004）、项目中期（G005）、高阶问题（G008）、计算类问题（G007）、纯文本难表达（G011）、设计新产品需可视化（G016）均写入 context。
- 未编造阈值：T031 只说"很久"，未生成响应时限；T029 未把"更多追问"量化为次数。

### 1.4 精化组是否有未解决反例
- GR1（父 G009；子 G006/G007/G008）标 `proposed / partial`：正常场景（基础术语核对、计算核对）为 supports，但**异常场景"高阶问题错误难以察觉"为 counterexample**（源文自述），另有"未被核查维度系统性出错"为 unknown。因此未升级为成立组，反例写入 checks 与 questions，未用补造目标的方式修图。
- 不存在成立组（established_groups=0），属正常结果；未为产出层级硬造根目标。

### 1.5 关系建模是否真正执行（含"已检查但无依据"）
已建立 7 条 supported（R1–R7）+ 2 条 rejected（R8、R9，理由写"已检查但无依据"）。逐项说明未成立的联系：

1. **specialization：0 条**。原文没有可被具体化的一般目标——"用 AI 辅助学习/项目"只是场景背景（C002 已排除），若据此造一般目标即为凑根，故不建。
2. **precedes：0 条**。项目开始阶段的"创意/视角"（G003）与"大纲/重点"（G004）在原文以 "and also" 并列，非先后发生的结果；查回历史（G012）与复习（G013）是手段—目的，不是先后。
3. **G002 → G001：rejected（R8）**。原文把"解释清楚"与"随时可问"并列为同一使用理由（"So that's the reason why I use it for my study"），无手段—目的句。
4. **G003 → G004：rejected（R9）**。原文用 "and also" 并列两个产出，未说创意帮助得到大纲。
5. **G005（中期回避）与 G003/G004**：已检查，无依据。回避中期使用与开始阶段产出之间无因果或服务句，方向也不确定，按未成立处理，不建边。
6. **G017（避免等待/重生成）与 G009（答案正确）**：已检查，无依据。原文只说浪费时间与额度，未把速度与正确性关联；无关系原句可引，故不写 rejected（避免用无关引文冒充否定依据）。
7. **G016（产品可视化图像）与 G003（项目创意）**：已检查，无依据。T011 与 T007 是两个不同结果（图像 vs 文本创意），原文未互相服务。
8. **G015（更多追问）与 G014（会员高级模型）**：已检查，无依据。原文未说"访问高级模型"服务"更多追问"，两者是并列的会员好处；仅分别连到 G009。
9. **G001 与 G006/G007/G008**：已检查，不直接连边。核对做法的直接目的是"不采用错误答案"，已由 G009 承接；若再从 G006/G007/G008 连到 G001 会形成重复路径并弱化语义。

### 1.6 是否为凑层级造根
无根目标、无 v1 式的 related 边；17 个目标为多根图（G001/G002/G003/G004/G005/G010/G016/G017 独立，G006–G009、G012/G013、G011/G010、G014/G015 成小簇）。

## 2. 工程检查实际结果（复制 attempt-summary.json）

```
counts: {"goals": 17, "relations": 9, "groups": 1, "established_groups": 0,
         "raw_candidates": 34,
         "support_labels": {"inferred": 0, "contradicted": 0, "direct": 17, "insufficient": 0},
         "issues": 13, "blocking_issues": 0}

coverage_check: {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
  "counts": {"source_segments": 36, "windows": 17, "raw_candidates": 34, "final_goals": 17,
             "source_checks": 17, "actual_passes": 2,
             "dispositions": {"exclude": 7, "keep": 15, "split": 1, "merge": 10, "uncertain": 1}}}

inspection: {"structure": "passed", "readiness": "reviewable",
             "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}

harness: ok=true, downgraded=[], warnings=[], tracing_status=completed
```

## 3. 未决问题清单

`review_questions`（4 条）：
1. G005：T015 的"中期不喜欢用"是偏好还是禁止？（当前保留偏好强度）
2. G016：T011 的新产品可视化是否为情境举例、是否应提升为固定业务目标？
3. G017：生成慢/被迫重新生成是否应作为明确改进要求（原文无阈值）？
4. G006/G007/G008：三类核对能否共同保证正确？高阶问题是否缺可执行手段？

`decisions.questions`（6 条）：
- G005：中期回避的强度（偏好 vs 禁止）。
- G017：是否需要响应时限/额度类明确要求。
- GR1：高阶问题存在反例，是否补"高阶答案额外验证"子目标，或降为部分贡献。
- model：T031"他人依赖 + 宕机恐慌"是否应建为受访者自身的避免依赖目标（现因主体不符记 uncertain，C033）。
- model：T019"多模型可按问题选择"是否应作为目标（现按界面功能描述排除，C024）。
- G009：逻辑要求的直接依据部分来自采访者转述 + "Yeah." 确认，是否足以支撑 direct。

blocking issue：0（无降级、无 no_verified_basis、无 version_mismatch）。

## 4. 实际执行情况

- 读原文：2 遍（第 1 遍逐窗捕获 17 个窗口；第 2 遍全篇校正指代、问答范围、条件继承、让步与例外、相反证据）。
- 补查：0 条新增候选（P2 未产生新候选，故 ledger 中 P2 无新增条目）；无跨窗合并遗漏需追加 pass。
- 修复：2 次，均在同一 attempt 目录内完成（详见 repair-log.md）：① GR1 的 source 场景缺 evidence_ids 导致 assemble 拒绝；② 重跑时 prepare_source 拒绝覆盖旧中间物，清理工具生成物后重跑。
- 耗时：自报约 40 分钟（未计时，非工具观测值）。
- 停止原因：完成基础提取 + 全篇校正，余下均为原文不足以裁决的判断，按预算停止，未做无新证据的重复循环。

## 5. 本会话**没有**做的事

- 独立语义审查：**not_run**（本文件为生成方自检）。
- 形式证明（共同充分性的形式化验证）：**not_run**。
- 人工接受：**pending**（review 状态恒为 pending）。
- 未读取 development_reference / baselines / benchmarks / 其他任务与其他 run 目录，未联网检索论文或参考答案；仅使用本任务 source/DOC024.json 与冻结技能目录。
- 未声称覆盖或语义穷尽：`semantic_completeness=not_assessed`，覆盖记录只证明去向与范围已记录。
