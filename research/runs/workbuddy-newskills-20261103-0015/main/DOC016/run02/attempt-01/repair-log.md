# 修复记录（repair-log）

## 第 1 次运行失败

- 触发：`harness.py "."` 在 `judgment_template` 步骤退出码 1，报
  `ValueError: Inference reason required`（`trace_candidates.py` → `render_review.validate`）。
- 原因：G011、G016、G019 的 `origin=inferred`，但 `inference` 为 `null`，缺少推断理由与依据目标。
- 处置（仍在本 attempt-01 目录内完成，未新建 attempt 目录）：在 `spec.json` 的生成脚本中为这三个目标补写
  `inference = {basis_candidate_ids, reason, assumptions}`：
  - G011 ← 依据 G007（换批服务于“尽量多读、弄清全局”），理由引用 T019/T031 的流程描述；
  - G016 ← 依据 G010（其已用的隐藏/标记已读做法），理由引用 T045 的抱怨；
  - G019 ← 依据 G006、G007，理由引用 T101/T023/T027 的优点与依托关系。
- 未改动：目标正文、条件、证据、覆盖记录、关系与精化组判断一律不变（语义内容无变化，仅补齐推断字段）。
- 清理：删除首次运行失败时生成的 `work/`、`raw-candidates.json`、`judgments.json`、`extraction.json`（`prepare_source.py`
  拒绝复用已存在的源文件产物），重新生成 `spec.json` 后重跑。

## 第 2 次运行

- 成功：`ok=true`，`downgraded=[]`，`warnings=[]`，coverage `structure=passed / workflow=recorded`，inspection
  `structure=passed / readiness=reviewable`，10 条命令全部退出码 0。
- 修复次数合计：1 次（未触发第 2 次修复）。
