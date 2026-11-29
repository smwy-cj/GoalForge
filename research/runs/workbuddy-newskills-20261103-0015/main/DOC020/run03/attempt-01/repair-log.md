# repair-log（同一 attempt 内修正）

## 修复 1：harness 在 judgment_template 失败

- 触发：`ValueError: Unknown inference reference`。
- 原因：G007 的 `inference.basis_candidate_ids` 填了原始候选 `C009`，而契约要求指向最终目标集合（G*）。
- 改动：核对原文 T015 后，该句直接陈述“给待办邮件加标记、有空回来完成”，属明确表达而非推断，故 G007 改为 `origin=explicit`、`inference=null`、`label=direct`，理由改为直接承接原句；未新增/删除目标。
- 工程处理：清空上次运行残留的 `work/`、`extraction.json`、`raw-candidates.json`、`judgments.json` 后重跑（同一 attempt，未新建目录）。

## 修复 2：coverage check 结构失败

- 触发：`coverage_check` 返回 structure=failed，error：`C009 split requires at least two final goals`。
- 原因：C009（标记待办并回访）只映射 G007 一个目标，处置却写成 split。
- 改动：C009 处置改为 `keep`，理由改为“构成一个独立目标，由 G007 承接”；语义映射不变。
- 结果：重跑后 coverage structure=passed、workflow=recorded、pending=[]，inspection readiness=reviewable，无降级、无 blocking issue、无 ambiguous 警告。

累计重跑 2 次，均在同一 attempt-01 内修正，未改动其他语义内容。
