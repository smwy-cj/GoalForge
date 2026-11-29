# 修复记录（attempt-01）

## 触发原因

首次运行 `harness.py` 时 `prepare_source` 退出码 2：
`Use a fresh output directory; existing source artifacts will not be overwritten`。

原因是运行前我自行用 `goal-extraction/scripts/prepare_source.py` 生成过 `work/`（仅为确认 4/步2 窗口划分），该目录已存在，harness 拒绝覆盖。

## 处理

- 删除本人刚生成的 `work/` 目录（内容仅为 source-input.json、source.txt、source-windows.json，非既有产物），未修改 `spec.json` 任何语义内容。
- 原样重跑 harness，一次通过（ok=true，downgraded 为空）。

## 结论

本次不属于语义或契约修复：`spec.json` 未做任何对象、证据、判断或状态改动，故无目标/关系/组被改动，也无需重评。
后续若出现 spec 导致的报错，按任务要求在本 attempt 内修正并在此文件续记。
