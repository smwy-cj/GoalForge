# repair-log（attempt-01 内修复，未新建 attempt 目录）

## 修复 1：prepare_source 拒绝覆盖已有 work/

- 触发：首次运行 harness 时，我在任务目录预先跑过 `prepare_source.py` 生成 `work/`，harness 再次准备源文时报
  `Use a fresh output directory; existing source artifacts will not be overwritten`。
- 修改对象：仅运行环境，不改 `spec.json` 语义内容。
- 处理：把自编的 `build_spec.py` 移到任务根目录，删除手工生成的 `work/` 及 harness 失败的中间产物，重新运行。
- 理由：`work/` 是工具生成的派生目录，删除后由 harness 重建，不影响已编制的候选、目标、引文与判断。

## 修复 2：推断目标缺少 inference.reason

- 触发：第二次运行在 `judgment_template` 阶段报 `ValueError: Inference reason required`。
- 原因：G011、G017、G018 的 `origin` 为 `inferred`，但 `inference` 仍为 `null`；契约要求推断目标给出 `basis_candidate_ids`、`reason` 与非空假设。
- 修改对象：仅 G011、G017、G018 的 `inference` 字段。
  - G011 以 G012（回避已知收费媒体）为推断依据，说明绕行动机指向“避免刷新丢失进度”。
  - G017 以 G001（保持三类资讯更新）为推断依据，说明抱怨指向“按主题过滤同一媒体内容”。
  - G018 以 G005（理解新闻）为推断依据，说明开发者状态码对普通读者不可读。
- 未修改：目标表述、证据引文、判定标签、关系、覆盖记录、问题清单。
- 结果：第三次运行 harness 成功，`downgraded` 为空，`blocking_issues=0`。

## 最终状态

- harness 成功：18 goals / 11 relations / 0 groups（成立组 0）/ 77 raw candidates。
- coverage：structure=passed，workflow=recorded，pending 为空。
- inspection：structure=passed，readiness=reviewable，independent_semantic=not_run，formal_proof=not_run，human=pending。
