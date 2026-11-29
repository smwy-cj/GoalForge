# repair-log（attempt-01 内修复，未新建 attempt 目录）

任务：DOC024-run02。共 2 次失败，均在同一 attempt 目录内修正 `spec.json` / 清理工具生成物后重跑，语义内容未因通过检查而削弱。

## 修复 1：assemble 报 `ValueError: Source scenario requires evidence`

- 触发命令：`python .../logs/harness.py "."`
- 报错位置：`kaos_model.py:305 require(item.get('evidence_ids') ...)`，即 `origin=source` 的场景检查必须带已定位证据 ID。
- 原因：GR1 的 normal/exception 场景标为 `origin=source`，但 `checks[].evidence_ids` 留空；工具只把 `evidence_quotes` 转成 K 前缀证据（groups/relations 层），不会为 checks 自动生成。
- 改动对象：仅 GR1。
  - 在 `groups[0].evidence_quotes` 中补入 T013 的三条实际关系原句（核对基础术语、自行计算核对、高阶错误难察觉），使 GR1 自带 K0001–K0004 证据；
  - 将 normal 检查改为引用 K0002（参考资料核对）与 K0003（自行计算核对），exception 反例引用 K0004（高阶错误难看出），`analysis_assumption` 场景仍无证据（符合契约，非 source 场景）。
- 未改动：目标陈述、判断标签、联系方向与状态。

## 修复 2：重跑时 `prepare_source` 拒绝覆盖

- 报错：`Use a fresh output directory; existing source artifacts will not be overwritten`。
- 原因：首次运行已在 `work/` 与本目录生成 source/coverage/tracing 等中间文件，harness 要求全新输出目录。
- 处理：删除本次失败运行自动生成的可再生中间物（`work/source.txt`、`work/source-input.json`、`work/source-windows.json`、`raw-candidates.json`、`extraction.json`、`judgments.json`、`kaos-decisions.json`、`extraction-ledger.json`、`coverage-check.json`、`tracing/`、`assembled/`），保留 `spec.json` 与自写校验脚本 `work/check_spec.py`，随后在同一目录重跑成功。
- 说明：删除的是 harness 自己生成的临时产物，非人工判断成果；`spec.json` 未因清理而改写。

## 结果

第 3 次运行：`ok=true`，goals 17 / relations 9 / groups 1（成立组 0）/ blocking_issues 0 / downgraded 空 / coverage workflow=recorded。
