# repair-log（attempt-01 内修复）

本任务按用户指令在**同一 attempt 目录**内修正并重跑，未新建 attempt-02/03。共 7 次 harness 调用，其中 4 次失败、3 次成功，最终以最后一次成功结果交付。

## 修复 1（语义/契约）

- 触发：`trace_candidates.py --judgment-template` 报 `ValueError: Unknown inference reference`。
- 原因：G006、G008、G009 的 `origin=inferred`，`inference.basis_candidate_ids` 填了原始候选 C 编号；技能脚本要求 basis 必须属于最终目标（candidate）集合。
- 修改：三个目标改按“原文明确的负面状态评价 → 目标即该状态的改善/排除”直接判断为 `direct`，`inference=null`。同时把 G008 中原文只是“其他应用有分离做法”的对比从 statement 移到 context，避免把未选定的方式写成要求。目标对象、条件、强度未变。
- 影响：语义判断改判，未删除有依据目标；边界性已写入 self-review 未决项。

## 修复 2（工程，无语义变更）

- 触发：`prepare_source` 报 `Use a fresh output directory`。
- 原因：首次失败已生成 `work/`。
- 修改：删除本任务自生成的 `work/` 后重跑。未改 spec 语义。

## 修复 3（工程，无语义变更）

- 触发：`judgment_template` 报 `FileExistsError: judgments.json`。
- 修改：删除自生成的 `extraction.json`、`judgments.json`、`raw-candidates.json` 后重跑。

## 修复 4（工程，无语义变更）

- 触发：`kaos_template` 报 `FileExistsError: kaos-decisions.json`。
- 修改：一并清理 `extraction-ledger.json`、`coverage-check.json`、`inspection.json`、`kaos-decisions.json`、`tracing/`、`assembled/`、`delivery/` 后重跑，成功（9 goals / 2 relations / 0 groups，13 issues）。

## 修复 5（表达去重）

- 触发：模型“需要确认”中同一问题重复出现。
- 原因：`review_questions` 与 `decisions.questions` 对 G002（通话中断）、G006（通知积压）各写了一次；G004/G005 共用一个 review question 时按目标渲染两次。
- 修改：删除 `decisions.questions` 中与 `review_questions` 重复的两条；`review_questions` 中该条只挂 G005，G004 在问题正文中说明。issues 13→11。

## 修复 6（表达去重）

- 触发：同一条 G004/G005 问题仍因两个目标渲染两次（上一轮只改了一半）。
- 修改：`review_questions` 该条 `candidate_ids` 改为仅 `["G005"]`。
- 结果：issues 11→10，`blocking_issues=0`，最终成功。
