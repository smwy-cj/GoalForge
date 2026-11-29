# repair-log（attempt-01 内修正，未新建 attempt）

共 5 次运行 harness，前 4 次失败，第 5 次通过。所有修正都在本目录内完成，未复制到 attempt-02。

## 第 1 次：prepare_source failed（exit 2）

- 现象：`Use a fresh output directory; existing source artifacts will not be overwritten`。
- 原因：我在写 spec 前先用 prepare_source.py 生成了 `work/` 仅供查看窗口编号，harness 要求 `work/` 不存在。
- 处理：把该目录改名为临时目录，未改 spec 任何语义内容。

## 第 2 次：judgment_template failed（exit 1）

- 现象：`ValueError: Unknown inference reference`。
- 原因：G005 的 `inference.basis_candidate_ids` 写成了原始候选 `C014/C018/C023`；契约要求该字段指向目标集合（`G###`）。
- 处理：改为 `["G004","G014"]`，并把 reason 改写为"由 G004（通知刷屏）、G014（当日突发全覆盖）与 T015 的漏票损失推断出上位目标"，语义未变，只是引用对象改为已有目标 ID。

## 第 3 次：prepare_source failed（exit 2）

- 现象：同第 1 次。
- 原因：第 2 次运行已重新生成 `work/`。
- 处理：删除 `work/` 后重跑。

## 第 4 次：judgment_template failed（exit 1）

- 现象：`FileExistsError: judgments.json`。
- 原因：第 3 次运行已生成空的 `judgments.json` 等中间件，模板工具拒绝覆盖。
- 处理：删除 harness 生成的 `work/`、`extraction.json`、`judgments.json`、`raw-candidates.json`（全部可由 spec 重生成）后重跑。

## 第 5 次：通过

- `ok: true`，`readiness: reviewable`，`blocking_issues: 0`，`downgraded: []`，`warnings: []`。
- 未改动任何目标、判断、关系或组的内容；第 2 次的 inference 引用调整不改变目标表述与支撑范围。
