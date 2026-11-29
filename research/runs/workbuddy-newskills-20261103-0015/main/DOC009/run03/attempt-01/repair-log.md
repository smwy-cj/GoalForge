# 修复记录（attempt-01）

## 第 1 次失败

- 触发命令：`python .../logs/harness.py "."`
- 失败环节：`judgment_template`（trace_candidates.py）
- 报错：`ValueError: Unknown inference reference`

## 原因

`inference.basis_candidate_ids` 只能引用本任务已存在的目标候选 ID（G 前缀）。原 spec 中：
- G013 引用了 `C020`（原始候选 ID，不是目标 ID）；
- G015 引用了 `C023`，且其唯一依据就是该候选本身，没有可作为基础的目标。

## 修改

1. G013：`basis_candidate_ids` 改为 `["G012"]`（准确性目标是被自动化诉求的直接前提），inference 理由与假设不变。
2. G015：改写为直接表达的偏好目标（statement: `Prefer an interface with little on-screen clutter that does not distract, over busy screens such as Perplexity's.`），`origin` 改为 `explicit`、`inference` 置空、`judgment.label` 改为 `direct`，理由说明只保留偏好强度，不升级为强制设计规范。
3. 覆盖记录 C023 的处置理由同步改为"构成界面简洁偏好目标的直接依据"。

## 未改动

其余候选、目标、联系、GR1 候选组、问题与覆盖记录均未变化；未删除任何有依据的目标或证据，未修改原文引文。

## 重新运行

清空 harness 首次生成的中间产物（work/、raw-candidates.json、extraction.json、judgments.json，均为可再生成文件）后在同一 attempt 目录重跑。
