# repair-log（attempt-01，同一目录内修正，未新建 attempt）

## 第 1 次运行（失败）

- 触发：`harness.py` 返回 `ok=true`，但 `coverage-check.json` 的 `structure=failed`、`workflow=partial`，错误为 `S7 contradicts candidate dispositions`。
- 原因：`ledger.source_checks` 的 S7 同时登记了 candidate `C015` 与 final goal `G010`，而 `ledger.entries` 中 C015 的处置是 `split → G005/G006`。覆盖契约要求“若同时列候选与最终目标，其映射须与 entries 一致”，故判定矛盾。
- 修正对象：仅 S7 一条。将其改为 `candidate_ids: ["C015"], final_goal_ids: [], outcome: "excluded"`，理由说明“较小频道也会烦人”这一片段未形成独立目标，只作为 GR1 异常场景的反例依据保留。
- 未改动：目标集合、判断标签、关系、组、引文与其他 entries。所有引文重新逐字校验通过。
- 失败证据保留：`_failed-run01/coverage-check.json`、`_failed-run01/attempt-summary.json`。
- 重跑方式：删除本次运行生成的 `work/`、`tracing/`、`assembled/`、`delivery/` 及中间 json（保留 `spec.json`、`source/`、`brief.md`），在同一 attempt 目录重跑。

## 第 2 次运行（成功）

- `coverage_check`：exit 0，structure=passed，workflow=recorded，pending=[]。
- `inspection`：structure=passed，readiness=reviewable，blocking_issues=0。
- `declared_vs_effective_downgraded`: []，warnings: []。

修复次数：1 次（1 轮局部修复，未触及语义内容）。
