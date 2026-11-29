# 自检记录（生成方自检，不是独立语义评审）

任务：DOC031 / run03 / attempt-01。材料：`source/DOC031.json`（33 轮），窗口 4 轮/步长 2，共 16 窗（W0001–W0016）。

## 1. 生成方自检

**性质声明：以下为生成方（同一隔离会话）自检，不构成独立语义评审，也不替代人工接受。**

- 候选是否被压薄：未按“主要需求”压缩。逐窗捕获 21 条原始候选，覆盖全部 16 个窗口；复合表达（如 T009 一段内的广播、历史、动态三件事，T027 的邮件与通话两项诉求）先整条捕获，再在整理阶段按“一目标一核心动作”拆分。
- 拆分是否成立：21 条 → 12 个最终目标。拆分点：T009 拆为 G003（广播触达）、G004（历史可查）、G005（了解动态）；T027 拆为 G011（跳转邮件应用）、G008（通话更易达）；T007 拆为 G001（即时沟通）、G002（凭姓名直达未存联系人）。合并点：C001/C002/C003→G001，C004/C005→G002，C009–C012→G006；理由均记录在 `entries`，未用“主题相近”代替。
- 条件/否定/强度是否丢失：G002 保留“无需预存号码或邮箱”；G006 保留“任意文件类型、私信附件路径”；G009 保留“仅认识且有其电话”；G010 保留“尽管通话不便仍不放弃”的让步；G011 保留“正式沟通情境 + Outlook/Gmail 等标准邮件应用”的选定方式；G012 保留“could be considered”的弱建议强度，未升级为承诺。未编造任何阈值或数量。
- 精化组是否有反例未解决：**成立组 0 个**。原因不是省略，而是逐组判定不成立（见第 3 节逐条“已检查但无依据”）。未把贡献/先后关系伪装成精化，也未为凑层级造根。
- 是否为凑层级造根：没有。G001 是受访者自述的“first goal”，非分析者泛化摘要；未新增“提升整体用户体验”类根目标。
- 现状 vs 要求：T005 的 WhatsApp 对比、T031“手机/14 英寸笔记本表现良好”、T001 的“主要沟通方式”均作为现状，未自动变成维持要求（C021 排除，C001/C002 仅作 G001 的来路）；T029 对新用户的两条建议判为对 G002/G006 的再次强调，未另立建议类目标。
- 障碍处理：T019 检索噪声、T021 通话导航困难均作障碍/限制保留（C014、C015 排除，理由写明其影响去向），未把“结果过滤”“一键通话”等未被提出的方案写成目标。

## 2. 工程检查实际结果（复制自 attempt-summary.json）

```
coverage_check: exit_code=0, structure=passed, workflow=recorded, pending=[]
  counts: source_segments=33, windows=16, raw_candidates=21, final_goals=12,
          source_checks=10, actual_passes=1,
          dispositions={merge:6, keep:12, exclude:3}
inspection: structure=passed, readiness=reviewable,
            independent_semantic=not_run, formal_proof=not_run, human=pending
counts: goals=12, relations=5, groups=0, established_groups=0,
        support_labels={direct:12, inferred:0, insufficient:0, contradicted:0},
        issues=7, blocking_issues=0
tracing_status=completed, declared_vs_effective_downgraded=[], warnings=[]
```

## 3. 关系与精化组判断（逐条，含“已检查但无依据”）

联系（5 条，均 supported，两端目标支持均为 direct）：

| ID | 方向 | 类型 | 依据原句 |
|---|---|---|---|
| R1 | G006 → G001 | contribution | T013“circling back to the first goal ... share a document instantly” |
| R2 | G002 → G001 | contribution | T007“I can look them up, and I can reach out to them almost immediately” |
| R3 | G004 → G005 | contribution | T009 历史入手 + “good to know what people are talking about” |
| R4 | G008 → G010 | contribution | T025“provides the option to ... make a call, I wouldn't abandon the app” |
| R5 | G009 → G001 | operationalization | T023“I would just call them. I find that more ... quicker” |

已检查但**判定无依据 / 不成立**的组合（同步写入 `kaos-decisions.json` 的 model 级 questions）：

1. G001 为父、G002+G006 为子：二者是帮助即时沟通的具体方式，原文未表述“二者共同即足以与校内任何人即时沟通”，且均非必要条件 → 无共同充分性依据，只保留 R1/R2。
2. G005 为父、G003+G004 为子：广播（发布）与历史（回溯）方向不同，原文用“besides”把广播与即时沟通并列，未提出“发布+回溯即可掌握动态” → 无充分性依据。
3. G001 的 OR 方案组（G008 / G009）：分属通话情境与个别联系人情境，G009 仅适用于认识且有号码的人，原文未把它们表述为对 G001 的完整方案 → 不建组。
4. 另检查但未建联系的方向：G007 搜索 vs G004 历史（同一信息对象的不同入口，原文只把检索噪声与入群前信息量相连，未表达“帮助”方向）；G011 邮件跳转 vs G001（正式邮件是刻意区别于即时沟通的另一渠道，非帮助）；G003 → G001（原文“besides”表明并列而非具体化，故未按 specialization 连边）。以上均为“已检查、无直接关系原句”，故不写入 relations。

结论：**成立精化组 0 个**，符合“没有成立组是完全正常的结果”；未因目标数或边数调整结构。

## 4. 未决问题清单

- G007：是否把“将检索结果收窄到目标消息”单列为目标？（原文只述困难，未提手段）——保留为障碍，未升级。
- G012：窄窗口导航改善仅为“could be considered”，采纳与否未知。
- model 级：上述 3 组精化组合的未成立理由，等待人工确认是否需要另行提取上层目标。
- 全部 7 条 issue 均 blocking=false（readiness=reviewable）；治理上仍需人工审核目标与联系。

## 5. 实际执行情况

- 原文阅读：完整通读 1 遍（33 轮全文），随后按 16 个窗口逐窗捕获（P1，initial，isolated，全部 processed），再做 1 遍全篇校正（指代、问答范围、让步、弱语气、相反证据），无额外补查轮次。
- 修复次数：0（首次 harness 即通过，无降级、无 ambiguous 警告），故无 repair-log.md、无 attempt-02。
- 停止原因：窗口全部处理完毕，新增证据无法改变判断，预算内停止。
- 停止时未决：见第 4 节。
- 实际耗时：自报约 25 分钟（含技能文档阅读），非工具观测值。

## 6. 未做的事

- 独立语义审查：not_run（本文件为生成方自检）。
- 形式化证明（精化充分性）：not_run；成立组为 0，未主张任何形式充分性。
- 人工接受：pending（模型 review 恒为 pending）。
- 覆盖检查的 semantic_completeness：工具恒为 not_assessed，未据 structure=passed 推断意图已穷尽。
