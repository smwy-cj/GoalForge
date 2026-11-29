# self-review — DOC011 run01 attempt-01

> **生成方自检（不是独立语义评审）。** 本节由编制本产物的同一会话完成，不构成独立复核，也不代表用户采纳。

## 1. 生成方自检

**输入与范围**
- 完整通读 `source/DOC011.json` 全部 111 轮（T000–T110），按 4 轮窗口 / 步长 2 处理 55 个窗口，全部 `processed`，无 `skipped`。
- 未读取同文档其他 run、未读取仓库其他任务目录、未联网检索论文或参考答案；只读了任务目录与冻结技能目录。

**候选是否被压薄**
- 29 条原始候选，覆盖三类内容：期望结果（协作、评审门、合并、看板、回溯历史、云端存放、分支隔离、跨机恢复、公开检索、助教监督、文档改进、三项未来功能期望）、使用量与自我描述（C006/C007）、术语与界面说明（C003/C010）、反事实（C018）、评价（C027）。
- 保留为 `exclude` 的 8 条都给了具体理由，没有把“事实/背景”硬塞成目标，也没有把抱怨直接转成需求。

**复合目标是否拆分 / 是否过度拆分**
- C028（iOS 项目实例）按 `split` 分别映射 G001/G003/G005，未新造“iOS 项目”目标（避免把举例固化成固定业务目标）。
- C012（批准/拒绝）未拆成两个目标：它们是同一评审门 T031/T033 的两种结论。
- C010（标签页、绿按钮、base/compare）未拆成目标：属 G002 的实现步骤。
- C015+C016 合并为 G005：建 issue、会议定指派、backlog→to-do 是同一条看板跟踪流程。
- C013 单列为 G016（合并）：与评审是不同动作、不同结果，且原文用 “that's what allows that collaboration” 单独标明其作用。

**条件 / 否定 / 强度 / 例外**
- `prefer`（G004）、`nice to have / not essential`（G011）、`maybe / would be great / really nice`（G012/G013/G014）均保留在 statement 与 context 中。
- G004 写入单人例外：独立开发时不使用 PR，或改用更大的一次性 PR（T045）。
- G015 保留“不是自动同步、必须手动执行命令”这一否定性约束。
- G003 保留“团队标准或个人标准”的两种判定依据，以及“进入主分支之前”的时点。
- G009 保留 public 范围与语言过滤；G007 保留“机器损坏/丢失”的触发情境。

**精化组是否有反例未解决 / 是否有为凑层级造根**
- 只建 1 组（GR1），父目标 G001 是原文自称的 “main goal”，不是为了凑层级补的根。
- 成立依据是显式自述 + 流程缺一不可：T101 自述团队“always use our pull request to merge changes”并逐份互审；T037 明确“merging is blocked”直到评审完成；T033 明确评审可拒绝。
- 异常场景两类：拒绝合并（源文，T033）、要求改动后再评审（分析假设，标注 `analysis_assumption`）。两者 `outcome=supports`，无未解决反例。
- 检查过但**未**成立的精化组候选：G005 的三个子步骤（操作先后，无“共同即足以完成看板管理”依据）；G010/G011 只有单向帮助（R7），不构成完整替代方案；GR1 的替代方案（绕过 PR 直接推送）原文未出现，故不设第二组。

**关系建模（逐对检查记录）**
建立 7 条（全部 `supported`）：R1 G002→G003（precedes）、R2 G003→G016（precedes）、R3 G004→G003（contribution）、R4 G005→G001（contribution）、R5 G006→G005（contribution）、R6 G014→G013（specialization）、R7 G011→G010（contribution）。
已检查但**无依据建立联系**、故不建边：
- G008 与 G009：都涉及“看代码”，但一为助教监督学生作业、一为检索公开仓库，原文无帮助、先后或实现方式依据（仅同主题）。
- G017 与 G003：T077 只说分支副本“不影响主仓库”，未说该隔离是为避免未评审改动进入主分支，不能据此造贡献边。
- G007 / G012 / G015 与其余目标：属平台使用背景或彼此独立的期望，找不到支持或被支持的方向。
- G004 与 G002：增量偏好作用于提交粒度，原文只把“减少评审量”归于评审（R3），未说改变 PR 的撰写方式。
- 未建立“同义重复 + 贡献边”式补丁：C029 与 G003 同义，走 `merge` 而非加边。

**支持标签**
17 个目标全部 `direct`，`unsupported_parts` 全为空；工具未降级（`declared_vs_effective_downgraded=[]`）。无 `insufficient` 目标需要保留，也没有把任何“期望/建议”提升为已承诺需求（G012/G013/G014 强度留在 statement 与 context，并列为未决问题）。

## 2. 工程检查实际结果（摘自 attempt-summary.json）

```
coverage_check: exit_code=0, structure=passed, workflow=recorded, pending=[]
  counts: source_segments=111, windows=55, raw_candidates=29, final_goals=17,
          source_checks=12, actual_passes=1,
          dispositions={keep:17, merge:3, split:1, exclude:8}
tracing_status: completed, declared_vs_effective_downgraded=[]
inspection: structure=passed, readiness=reviewable,
            independent_semantic=not_run, formal_proof=not_run, human=pending
counts: goals=17, relations=7, groups=1, established_groups=1,
        support_labels={direct:17, inferred:0, insufficient:0, contradicted:0},
        issues=6, blocking_issues=0, warnings=[]
```

## 3. 未决问题清单

| 来源 | 对象 | 问题 |
|---|---|---|
| review_questions | G004 | 增量提交是否只是个人偏好？若作为团队规范，需谁确认？（原文两次说明是个人选择，且单人场景改用更大 PR） |
| review_questions / decisions.questions | G013（含 G012、G014） | 三项未来功能期望（would be great / really nice / maybe）是否作为产品需求进入待办，还是仅记录为改进意向？ |
| decisions.questions | DOC011-goal-model | 已检查但无依据建立联系的目标对清单（G008–G009、G017–G003、G007/G012/G015、G004–G002）及理由 |
| decisions.questions | DOC011-goal-model | 已检查但未成立的精化组候选（G005 子步骤、G010/G011、GR1 的替代方案缺失）及理由 |

阻塞问题：0。

## 4. 实际执行情况

- 读原文：1 遍完整通读（111 轮全部展开），1 遍全篇校正回查（指代、条件继承、让步、例外、相反证据），另对每条引文做逐字符程序化核验（子串存在且唯一）。
- 补查：同一 pass 内完成，未新增候选，故未另记 `P2`（不伪称多轮独立采样）。
- 修复次数：2 次报错修复 + 1 次合规补充（详见 `repair-log.md`），全部在本 attempt 目录内完成；未新建 attempt 目录。
- 实际耗时：约 15–20 分钟（自报估计）。
- 停止原因：55 个窗口全部处理、全篇校正与核验完成，无剩余“有据但未处理”的新候选；检查项全通过，修复预算未用完。
- 工作记录：`work/`（窗口与 source.txt）、`raw-candidates.json`、`extraction.json`、`judgments.json`、`tracing/`、`extraction-ledger.json`、`coverage-check.json`、`kaos-decisions.json`、`assembled/`、`delivery/`；`spec.json` 由 `build_spec.py` 生成（含引文自校验）。

## 5. 本次**没有**做的事

- 独立语义审查：**not_run**（本次自检是生成方自检，不能替代独立评审）。
- 形式化证明（精化充分性、完整性、可实现性）：**not_run**；`structure=passed` 只验证引用、循环与绑定。
- 人工接受：**pending**（`review.status=pending`，未替用户采纳，未把“未反对”当作认可）。
- 未验证团队其他成员的说法（单一受访者视角），未验证 G012/G013/G014 的采纳与优先级。
