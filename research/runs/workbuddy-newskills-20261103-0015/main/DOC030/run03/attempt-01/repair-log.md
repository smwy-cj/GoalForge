# 修复记录（attempt-01 内）

任务：DOC030-run03，均在 `attempt-01/` 内修正 `spec.json` 后重跑，未新建 attempt 目录。

## 修复 1：覆盖检查报 `C008 split requires at least two final goals`

- 触发：`coverage-check.json` structure=failed，workflow=partial。
- 原因：C008（LeetCode 随机题/发现新算法）原标 `split`，但最终只映射到 G006 一个目标；按覆盖契约 split 必须至少两个最终目标。
- 修改：C008 处置改为 `keep`，理由改为“该用途本身单一，直接承接 G006；与 C007 的 NeetCode 面试专项分属两个目标，故不合并”。
- 影响：无目标增删；未改动任何引文或判断。

## 修复 2：覆盖检查报 `S8 contradicts candidate dispositions`

- 触发：第二次重跑后 structure=failed（workflow 仍 partial）。
- 原因：source_check S8 引用 C021（处置为 exclude），却同时列 final_goal_ids=[G015]，与 entries 映射冲突（excluded 项不得带最终目标）。
- 修改：S8 改为 `outcome=excluded`、`final_goal_ids=[]`，理由说明该限定仅出现在 G015 的 context 中，候选本身不设为目标。
- 影响：未改动候选处置、目标、关系或判断；G015 的 context 仍保留“难度标签不绝对可靠、时长不固定”。

## 重跑次数

- 第 1 次：成功构建，coverage structure=failed（修复 1）。
- 第 2 次：需先清理上次生成的 work/、tracing/、assembled/、delivery/ 等产物（prepare_source 拒绝覆盖）；随后 structure=failed（修复 2）。
- 第 3 次：structure=passed，workflow=recorded，tracing completed，readiness=reviewable，无 blocking issue。

清理范围仅限本次 harness 生成的中间与交付产物，`spec.json`、`source/`、`brief.md` 未改。
