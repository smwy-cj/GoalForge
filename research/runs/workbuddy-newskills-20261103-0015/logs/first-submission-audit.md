# 首次提交保留情况逐任务审计（102 个任务）

生成于 2026-11-09。逐任务明细见 **`logs/first-submission-audit.csv`（102 行）**。
起因：`repair-log.md` 多处记载「删除产物后在同一目录重建」，因此**不能接受「首次提交全部保留」的概括**；本审计逐任务核对。

## 1. 结论先行

**「102 个任务的首次提交全部保留」不成立。** 实际是：

| 判定 | 任务数 | 含义 |
|---|---:|---|
| 首次版本明确**未保留**（删除后重建） | **8** | 日志明写删除 `delivery/` / `assembled/` 后重跑；现存同名目录是重建产物，不是首次版本 |
| **无法确认**保留（首次与最终逐字段相同） | **93** | `first_submission` 文件存在，但与最终交付逐字段一致，**不构成独立版本**；100/102 连 mtime 都在同一分钟 |
| 可能保留（内容不同） | **1** | `DOC029-run03`：`assembled/model-input.json` 与 `delivery/goal-model.json` 不同，但是否为「首次版本」需人工确认 |

即：**102 个任务的 `first_submission` 路径全部存在且文件可读，但其中至少 8 个的首次版本已被删除，93 个与最终交付是同一份内容的两个副本，只有 1 个存在内容差异。**

## 2. 判据（可复算）

- **首次版本路径** = `delivery-index.csv` 的 `first_submission` 列，均指向 `<attempt>/assembled/model-input.json`。
- **最终版本路径** = `delivery-index.csv` 的 `delivery` 列下 `goal-model.json`。
- **内容比较** = 两份 JSON 按 `sort_keys=True, separators=(',',':'), ensure_ascii=False` 规范化后逐字段比较；`model-input.json` 允许外层包 `model` / `model_input` 键，取任一等价即算相同。
- **删除重建判据** = `repair-log.md` 中同一行同时出现「删除/移除/清理」与 `delivery/` 或 `assembled/`。
- **时间与修订** = `mtime_same_minute`、`repair_sections_selfreported`、`harness_calls_selfreported`、`repair_summary` 均写入 CSV。

**重要限制**：删除后重跑会**重新生成同名目录**，所以「`assembled/` 或 `delivery/` 目录存在」不能证明首次版本仍在。本审计因此以日志删除记录 + 内容比对为准，目录存在只作辅助字段。

## 3. 逐任务字段说明（CSV 列）

| 列 | 含义 |
|---|---|
| `task_id`, `order`, `final_attempt` | 任务标识、预排顺序、最终有效 attempt |
| `first_submission_path`, `first_exists` | 首次提交路径与是否存在 |
| `final_delivery_path`, `final_exists` | 最终交付路径与是否存在 |
| `assembled_dir_exists` | 同名目录是否存在（辅助，不等于版本保留） |
| `first_vs_final` | `same` / `diff` |
| `mtime_same_minute` | 两文件 mtime 是否同一分钟（同分钟提示来自同一次 harness 运行） |
| `repair_log`, `repair_sections_selfreported`, `harness_calls_selfreported`, `harness_failures_selfreported` | 修复记录与自述次数；格式不统一时填「未知」 |
| `deleted_delivery`, `deleted_assembled` | 是否明确删除过对应目录 |
| `repair_summary` | 修复触发类型摘要（目录冲突、文件已存在、inference 引用、场景 origin、语义改判等） |
| `original_version_preserved` | **否 / 无法确认 / 是（待人工确认）** |
| `first_version_status` | 对上述判定的一句解释 |

## 4. 明确删除重建的 8 个任务

`DOC008-run01`、`DOC008-run03`、`DOC012-run01`、`DOC017-run01`、`DOC021-run02`、`DOC024-run02`（仅 `assembled/`）、`DOC030-run03`、`DOC033-run02`。

其中 7 个删除了 `delivery/`、8 个删除了 `assembled/`。典型原文（`DOC008-run03/attempt-01/repair-log.md`）：

> 重跑方式：删除本次运行生成的 `work/`、`tracing/`、`assembled/`、`delivery/` 及中间 json（保留 `spec.json`、`source/`、`brief.md`），在同一 attempt 目录重跑。

## 5. 口径修正

`handoff.md` 第 3 节原写「106 个 `assembled/`，`first_submission` 未被后续修复覆盖」，属于把「路径存在」误当「版本保留」。本审计给出更准确表述：

- 首次提交**路径** 102/102 有效；
- 首次提交**独立版本**仅 1 个可疑似保留、8 个明确不保留、93 个无法与最终版本区分；
- 因此**不能用「首次提交保留」来证明修复过程可追溯**；可追溯的是 `repair-log.md`（54 份）与 `attempt-summary.json`（102 份）。

## 6. 仍未还原的部分

- 8 个删除重建任务的**首次版本内容**已不可恢复（无独立快照、无版本化备份）。
- 39 份 `repair-log.md` 没有可解析的修复编号，逐任务「修订了几次」在 CSV 中标「未知」。
- 54 份日志中仅 50 份位于最终有效 attempt，另 4 份在中间 attempt，未被本审计的逐任务匹配计入。
- `DOC029-run03` 的两份内容差异是否确为「首次 vs 修订后」，没有独立证据，需人工核对原文与 `spec.json`。
