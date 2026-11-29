# DOC019 / run03 / attempt-01 自检记录

> **这是生成方自检（author self-check），不是独立语义评审。** 同一会话内完成提取、核验与建模，未引入第二方复看，也未取得人工确认。

## 1. 生成方自检

**候选是否被压薄**：26 条原始候选覆盖 20 个有意图的窗口，另 12 个窗口（问候、录音确认、应用清单、频率追问、沉默应答应答）判定为无意图，仍逐窗记录 processed。未先把访谈压成「十几条主要需求」；T020、T024、T028、T044 等复合回答整段捕获后再拆。

**复合目标拆分**：6 条 split 均给出独立意图依据——C010（primary/secondary/tertiary 四类）、C011（绑定 / 交易 / 资讯）、C008（每日跟踪 / 定期调整 / 蓝筹限制）、C007（绑定 / 入金出金）、C012（每日 / 每两周）、C020（进阶算法 / 期货期权课程）。每项保留各自条件：长期非日内、印度使用期、监管限制、hedged 强度。

**条件、否定与强度**：
- 条件保留：G005/G006 标注「印度使用期」，G010 保留「监管限制下仍需顺畅成交」，G008 保留「银行绑定是决定用不用的因素」「onboarding 尽可能简单」。
- 否定保留：C022（交易并不复杂、无冗余步骤）作为相反证据排除，未造「简化下单」目标；C013（加密风险接受）、C026（低转换意愿）排除并写明理由。
- 强度保留：G012/G013/G014/G015 的 `I think / not sure / if possible` 写入 context，未升级为强制。
- 已实现能力未自动变成要求：组合页、自选列表只作为 G005 的实现证据；自选列表因「不常用」排除。

**精化组与反例**：GR1、GR2 均保留 proposed/partial，exception 场景写成 counterexample，未把「有帮助」升级为「共同充分」。**成立组 0 个，未为凑层级造根目标，也未造父目标。**

**已检查但无依据的联系/组（逐条）**：
- {G001 ← G002,G003,G014}：三者只覆盖认知与产品选项，缺储蓄执行与资产配置；异常场景（有知识有产品但不储蓄）不成立 → 不建组。
- {G002 ← G012,G013}：课程只是素养输入之一，且两项均为建议强度 → 不建组。
- {G003 ← G012}、{G005 ← G015}：单一手段，只构成 contribution，不足以构成 AND 充分性 → 不建组。
- G004（算法素养求职）：与其余目标无共同结果，原文无任何「有助于」原句 → 无联系。
- G007（只投蓝筹币）：原文只给个人风险理由，未指向其他目标的实现 → 无联系。
- G006 / G010 / G011 → G001：原文未把交易、复核或资讯说成服务长期规划的手段，属分析者联想 → 未建边（仅在 R1/R2/R8 保留原文自述的「secondary goal」依据）。
- G009 → G008、G005 ↔ G011 反向：方向会重复或倒置（绑定与入金、跟踪与资讯互为输入但原文只给单向陈述） → 未建边。

**是否有为凑层级造根**：无。模型为多根结构，G001 不是根，G004/G007 为孤立目标。

## 2. 工程检查实际结果

```json
coverage_check: {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
 "counts": {"source_segments": 65, "windows": 32, "raw_candidates": 26, "final_goals": 15,
            "source_checks": 16, "actual_passes": 1,
            "dispositions": {"exclude": 6, "merge": 12, "split": 6, "keep": 2}}}
tracing_status: "completed"
declared_vs_effective_downgraded: []
inspection: {"structure": "passed", "readiness": "reviewable",
             "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
counts: {"goals": 15, "relations": 9, "groups": 2, "established_groups": 0, "raw_candidates": 26,
         "support_labels": {"direct": 15, "inferred": 0, "insufficient": 0, "contradicted": 0},
         "issues": 11, "blocking_issues": 0}
warnings: []
```

- 引文全部逐字符匹配且同轮唯一（预检 0 个 ambiguous），direct 15/15 未被降级，`unsupported_parts` 全为空。
- 11 条 issue 均为非阻断：4 条来自 review_questions（G005/G006/G009/G007），3 条为已检查但不成立的组候选说明，2 条为未决目标问题，2 条为 proposed 组提示。

## 3. 未决问题

1. G005/G006 的每日/每两周节奏来自印度使用期，现居美国是否仍要求该节奏未明（影响 GR1 与 R3）。
2. G009 入金/出金是否只针对当时印度市场缺口，未说明是否对所有市场都要求。
3. G007 只投蓝筹币是个人偏好，还是要求产品在推荐/筛选上限制高风险币种。
4. G015 语音下单与语音摘要为二选一，原文无优先级。
5. GR1/GR2 的异常场景缺口（下单执行、仓位与止盈规则、监管拒单）原文未提供可补的目标，故保持 proposed/partial。

## 4. 实际执行情况

- 原文通读 1 次（65 轮全文，含 T020/T022 长转写的完整读取），随后 1 次全篇校正回查（指代、问答范围、条件继承、让步与例外、相反证据）。
- 补查：对 24 个 turn 的 32 条引文做逐条唯一性预检，1 轮；未新增 P2 候选（补查未发现首轮遗漏的有据意图）。
- 修复次数：0（harness 首次运行成功，无降级、无 warning）。
- 耗时：未记录精确时长（unknown）；按步骤计为 1 次通读 + 1 次校正 + 2 次脚本校验。
- 停止原因：32 个窗口全部处理完毕；余下歧义原文无更多证据可解，按规则记录问题后停止，未反复循环同一判断。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件是生成方自检，同一会话不构成独立评审）。
- 形式证明：not_run（结构无环与引用有效不等于充分性成立）。
- 人工接受：pending（模型 `review.status=pending`，未取得任何人工采纳）。
