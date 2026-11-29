# repair-log（同一 attempt 内修正）

## R-01：prepare_source 拒绝覆盖旧产物

- 触发：首次运行 harness 时 `prepare_source failed (2): Use a fresh output directory`。原因是我先用技能脚本在 `work/` 生成了 source.txt / source-input.json / source-windows.json，harness 需要自行创建该目录。
- 处置：把自建脚本移到 `build/`，删除旧的 `work/`，让 harness 重新生成。语义内容未改。
- 影响：仅工程路径，spec.json 内容不变。

## R-02：review_questions 引用了不存在的目标 ID

- 触发：`judgment_template failed (1): ValueError: Unknown review question reference`。
- 原因：`review_questions` 中第二条的 `candidate_ids` 写了原始候选 `C010`，而模板校验只接受最终目标 ID（Gxxx）。
- 处置：把该条的 `candidate_ids` 改为空数组（按覆盖契约表示“整体问题”），问题正文与理由保留；`C010` 仍在 ledger 中记为 uncertain。
- 影响：只修正引用，未改动目标、证据、判断、关系与组。

## R-03：二次重跑时旧产物拒绝覆盖

- 触发：补充 `decisions.questions`（逐条记录“已检查但无依据”的关系/组候选）后重跑，`ledger_template failed (2): Use a new output path`。
- 原因：上一轮的 `extraction-ledger.json`、`coverage-check.json`、`assembled/`、`inspection.json`、`delivery/` 仍在目录内，工具拒绝覆盖。
- 处置：删除这些由 harness 生成的中间产物后重跑，`spec.json` 语义内容未改（仅新增问题条目）。
- 影响：仅工程清理。

## 运行结果

- 第 4 次运行 harness 通过：`ok=true`、`readiness=reviewable`、`blocking_issues=0`、`downgraded=[]`。
- 未新建 attempt 目录，所有修正都在 attempt-01 内完成。
