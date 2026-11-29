# repair-log（attempt-01，同一 attempt 内修正）

## 第 1 轮（唯一一次修正）

- 触发原因：首次 harness 运行**成功**（无报错、无 downgraded），但生成方自检发现
  `spec.review_questions` 中“扩展安装偏好是否只是 VS Code 现状描述”一条把 `G016` 与
  `G018` 并列，导致模型 issues 中该问题被错误挂到 `G018`（全流程集成在单一编辑器）名下。
- 改动对象：仅 `review_questions[1].candidate_ids`，由 `["G016","G018"]` 改为 `["G016"]`。
  其余 41 条原始候选、23 个目标、6 条联系、0 个精化组、全部判断与断句均未改动。
- 理由：该问题只涉及扩展安装方式（T093/T097）推断出的 `G016`；`G018` 依据的是
  T081/T087/T091 的流程集成陈述，与安装方式无关，问题归属必须逐条准确。
- 处理方式：按用户指令在同一 attempt 内修正并重跑（清空上一轮可再生成的产物后重跑），
  未新建 attempt 目录。重跑结果：`ok=true`，issues 12→11，blocking 仍为 0，无 downgraded、无 warnings。

## 未发生的项目

- 未因结构/引用错误修复：两轮 harness 的 `prepare_source → coverage_check → trace →
  assemble → inspect → finalize` 全部 exit_code=0。
- 未为通过检查删除目标、删改证据或改状态。
