# repair-log

任务：DOC023 / run02 / attempt-01（同一 attempt 内修复，未新建 attempt 目录）

## 修复轮次 1

- 触发原因：harness 在 `judgment_template` 步骤退出码 1，`ValueError: Unknown inference reference`。
- 原因判断：`G007.inference.basis_candidate_ids` 填写的是原始候选 `C014`，而提取契约要求该字段指向已提取的目标集合（extraction.candidates 的 candidate_id）。
- 修改对象：仅 `spec.json` 中 `G007.inference.basis_candidate_ids`，改为 `["G005"]`，并同步重写 inference.reason（改述为“G005 要求发送附言，原文给出字符上限与压缩措辞的行为，故推断其追求在限制内写完附言”）。
- 是否改动语义：未改目标表述、证据、判断标签；仅修正引用指向。

## 修复轮次 2

- 触发原因：同一轮次重跑后报 `ValueError: Unknown review question reference`，位置在 `judgment_template` 校验。
- 原因判断：`review_questions[].candidate_ids` 填的是 `C011`/`C014`，校验要求指向最终目标 ID。
- 修改对象：`review_questions[0].candidate_ids` 改为 `["G003","G004"]`（障碍影响的两端），`review_questions[1].candidate_ids` 改为 `["G007"]`。
- 是否改动语义：未改问题文字与理由，仅修正引用。

## 修复轮次 3（补充记录，非报错修复）

- 触发原因：为满足“关系判断必须逐条留痕”的要求，在 `decisions.questions` 中新增一条 model 级问题，逐对列明“已检查但原文无依据、故未建边”的组合及理由。
- 修改对象：新增 1 条 `target_type=model`、`target_id=DOC023-goal-model` 的 question。
- 重跑情况：因 `kaos-decisions.json` 与 `work/` 等中间产物已存在，先清理本次生成的中间/交付产物再整体重跑；spec.json 仍是唯一语义来源，产物为同一输入的确定性重建，未改动既有语义判断。

## 结果

- 最终重跑：`ok=true`，`readiness=reviewable`，`coverage_workflow=recorded`，`downgraded=[]`，`blocking_issues=0`。
- 累计 harness 运行 4 次（1 次成功前的 2 次报错 + 1 次新增问题后的重建），均在 attempt-01 内完成。
