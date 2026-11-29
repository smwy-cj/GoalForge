# 修订记录（repair-log）

attempt-01，未新建 attempt 目录。harness 三次运行均 `ok: true`，**没有出现命令报错或语义降级**；以下两次重跑是交付质量调整，按任务要求在同一 attempt 内修正 spec 后重跑。

## 第 2 次运行（重跑 1）

- 触发原因：第 1 次交付的 `goal-model.md`「需要确认」中，移动端问题重复出现 3 次。原因是 `review_questions` 的 `candidate_ids` 写了 3 个目标，组装器按 ID 逐条展开成 issue；同时 `decisions.questions` 里 G006/G010/G016/G017 与 `review_questions` 内容重复。
- 修改对象：`decisions.questions` 仅保留两条 model 级精化组判断（target_id=DOC028-goal-model），删除与 review_questions 重复的 4 条 goal 级问题；其余目标、关系、判断、覆盖记录未改。
- 结果：issues 11 → 7，blocking 仍为 0。

## 第 3 次运行（重跑 2）

- 触发原因：第 2 次交付中同一条移动端问题仍重复 3 次（`review_questions.candidate_ids` 仍是 [G015, G016, G017]）。
- 修改对象：把该 `review_questions` 条目的 `candidate_ids` 收敛为 ["G015"]（问题文本仍点名 G016/G017 的推断性质）；不新增/删除目标，不改判断与证据。
- 结果：issues 7 → 5，coverage `structure=passed / workflow=recorded`，inspection `structure=passed / readiness=reviewable`，`downgraded=[]`。

## 未改动的内容

目标陈述、支持标签、证据引文、raw candidates、entries、source_checks、relations、groups 均未因重跑改动；三次运行使用同一 spec 语义内容（仅问题清单收敛）。
