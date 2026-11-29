# 修复记录（attempt-01，同目录内修正）

## 修复 1：候选证据角色不合法

- 触发：第 1 次运行 harness，在 `ledger_template` 阶段失败，stderr 为
  `check_coverage.py: error: C016 requires basis evidence`。
- 原因：C016–C023 是排除类候选（事实自述、流程解释、反事实替代、能力描述等），我最初只给了 `role: context` 的证据，违反“每个原始候选至少一条 basis”的契约。
- 修改对象：`spec.json` 中 C016、C017、C018、C019、C020、C021、C022、C023 各自的第一条证据，`role` 由 `context` 改为 `basis`。未改任何 statement、处置、判断或引文内容。
- 结果：第 2 次运行通过，`ok: true`，`downgraded: []`，`warnings: []`，无 blocking issue。

## 未做的修改

- 未因失败删除有依据的候选或目标，未改支持标签，未改组状态。
- 未新建 attempt 目录（按本次任务指令在同一 attempt 内修正）。修复次数：1 次重跑。
