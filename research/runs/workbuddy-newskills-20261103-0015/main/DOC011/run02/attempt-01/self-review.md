# 自检记录（生成方自检，非独立语义评审）

对象：DOC011 / run02 / attempt-01（隔离生成会话，仅读本目录、source/DOC011.json 与冻结技能目录）

## 1. 生成方自检

**性质声明：以下为生成方自检，不是独立语义评审，也不构成人工采纳或形式证明。**

- 候选是否被压薄：初轮按 4 轮窗 / 步长 2 逐窗捕获，共 24 个原始候选，未先压成“主要需求”；含无障碍的窗口（如术语解释 T011/T013/T015、容量自评 T019-T021、竞品判断 T099）按实际处理记录，未硬造候选。
- 复合是否拆分：T097 一句含“AI 评审建议”与“逐步引导 PR/action 文件”两个不同结果，拆为 G017 / G016；T055-T061 的“建 issue”与“会议定人并移动状态”拆为 G008 / G009；T083 的“保护主仓库”并入审查闸门 G004，“追踪历史”独立为 G013。
- 条件/否定/强度是否丢失：G005 保留“个人偏好”而非强制；G006 保留 `if I were to use pull requests` 的假设语气与“无协作者”条件；G014 保留 `it'd be great`，G015 保留 `not an essential feature / nice to have`；G016/G017 保留假设性愿望；G004 保留“团队标准或个人标准”的并列（未擅自定优先级）。
- 是否硬凑层级：未建根目标；所有目标均可追到原始候选；2 个精化组均为 proposed/partial，成立组 0 个。
- 反对/差异证据：T045“独作时甚至不用 PR”与 T107“互审”并存，按情境分开（G006 与 G004），未互相改写；T099“GitHub 已具备一切”作为信念未升级为事实目标。

## 2. 关系与精化组判断（实际执行结果）

- 独立联系 9 条，全部 supported：R1 G003→G004(operationalization)、R2 G005→G004(contribution)、R3 G003→G002(contribution)、R4 G008→G007、R5 G009→G007、R6 G010→G007、R7 G017→G004、R8 G015→G013、R9 G016→G003（均为 contribution）。每条均有实际关系原句作 evidence_quotes。
- 精化组 2 个，均为 proposed + partial，成立组 0：
  - GR1 父 G002，子 G003/G004/G007：正常场景 supports，异常场景（评审人缺位、项目板未关联仓库）counterexample，故不升 supported。
  - GR2 父 G007，子 G008/G009：正常场景 supports，异常场景（issue 无人认领或状态不更新）unknown，故不升 supported。

### 已检查但无依据（逐条）

1. G001（助教监看学生代码）↔ G012（检索他人公开代码）：均涉及“看代码”，但分属助教职责与自学检索，原文未表述任一方服务另一方 → 不建联系。
2. G011（云端存放以防机器丢失）↔ G002（异步协作完成课业）：同在 T075-T077 云端语境，但原文未说备份帮助协作，仅同段共现 → 不建联系。
3. G005（协作时增量推送）↔ G006（独作时较大 PR）：不同条件下的相反粒度偏好，原文未互为手段 → 不建联系。
4. G014（Actions 文档/论坛愿望）↔ G016（AI 助手引导 action 文件）：都指向 Actions，但原文未说明助手替代或补充文档 → 不建联系。
5. G017（AI 评审建议）↔ G016（AI 助手咨询）：同为 AI 能力，但一为评审反馈、一为流程引导，原文未表述相互作用 → 仅分别对 G004/G003 建贡献边，二者之间不建联系。

以上 1–4 同时写入 `kaos-decisions.json` 的 model 级 questions（target_id=`DOC011-goal-model`）。

## 3. 工程检查实际结果（复制 attempt-summary.json）

```json
"coverage_check": {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
  "counts": {"source_segments": 111, "windows": 55, "raw_candidates": 24, "final_goals": 17,
             "source_checks": 9, "actual_passes": 1,
             "dispositions": {"keep": 16, "exclude": 3, "merge": 5}}}
"tracing_status": "completed"
"declared_vs_effective_downgraded": []
"inspection": {"structure": "passed", "readiness": "reviewable",
               "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
"counts": {"goals": 17, "relations": 9, "groups": 2, "established_groups": 0, "raw_candidates": 24,
           "support_labels": {"direct": 17, "inferred": 0, "insufficient": 0, "contradicted": 0},
           "issues": 14, "blocking_issues": 0}
"warnings": []
```

## 4. 未决问题清单

- G004：审查标准是团队标准还是个人标准，冲突时以哪个为准（原文并列、无优先级）。
- G006：独作时偏好较大 PR 是否仍是当前做法（原文为假设语气）。
- G016：AI 助手是替代人工评审还是仅作补充（T097 与 T107 并存，采纳未知）。
- GR1：缺评审人缺位、仓库权限、站外沟通等条件，是否还有必要子目标。
- GR2：项目板跟踪是否还需覆盖进度更新与评审中状态。
- G004 适用范围（是否含个人项目）、G014 愿望形态（forum 还是 blog）、G012 检索用途（学习或复用）——见 review_questions。
- 4 条 model 级“已检查但无依据”记录（见上节）。

## 5. 实际执行情况

- 原文读取：完整读 111 轮一遍（全部窗口 55 个，每个窗口实测）；随后对指代/条件/例外做全篇回查（T015/T023/T037/T045/T047/T053/T059/T067/T069/T073/T083/T097/T099/T101/T107）。
- 补查：无新增 pass；T047 补查后确认属 G005 的补充条件，未新增目标（记入 source_checks S9）。
- harness 运行：2 次。第 1 次即通过（0 降级、0 warning）；第 2 次为按任务要求把“已检查但无依据”写入 `kaos-decisions.json` 的 model 级 questions，清空本轮生成物后在同一 attempt 内重跑，结果一致。**未发生因报错或降级的修复，无 repair-log。**
- 耗时（自报）：约 25 分钟。
- 停止原因：完成全部窗口与全篇校正，补查无新有据意图，按预算停止；未决问题保留于 questions。

## 6. 没有做的事

- 独立语义审查：not_run。
- 形式证明（精化充分性）：not_run；组充分性仅为编制者判断 + 分析假设场景。
- 人工接受：pending（review 状态始终 pending，未冒充采纳）。
- 未读取仓库其他目录、其他 run 目录、参考文献或任何参考答案；未联网检索。
