# repair-log（attempt-01 内修正）

## 修复 1

- 触发：harness 的 `prepare_source` 返回 2，stderr 为 `Use a fresh output directory; existing source artifacts will not be overwritten`。
- 原因：为取得窗口坐标，我先在任务目录手工运行了 `prepare_source.py` 生成 `work/`，harness 需要全新输出目录。
- 修改：删除我自建的临时 `work/`（无生成物被覆盖，`spec.json` 未改）。
- 语义影响：无。窗口仍为 size=4 / stride=2，共 42 个。

## 修复 2

- 触发：harness 的 `judgment_template` 返回 1，`ValueError: Unknown inference reference`（`render_review.py:88`）。
- 原因：5 个 inferred 目标的 `inference.basis_candidate_ids` 写成了原始候选 `C009/C010/C011/C012/C017`，而校验只接受最终目标 ID 集合。
- 修改（只改 inference 引用与理由，未改目标表述、证据、标签）：
  - G008：basis → `["G001"]`，理由改为“效率目的 + 返工抱怨 → 避免不可用商品入车”。
  - G009：basis → `["G008"]`，理由改为“为避免不可用商品入车 → 门店可用性标记需可辨”。
  - G010：basis → `["G001"]`，理由改为“读细字才能确认数量，拖慢下单 → 数量需直观”。
  - G011：basis → `[]`（直接依据原文：过敏、必查成分、成分表是否总有不确定）。
  - G016：basis → `[]`（直接依据原文：像整个 Amazon 但只需一小部分 → overwhelming）。
- 语义影响：目标仍为 inferred，`unsupported_parts` 保持为空；未升级任何目标。

## 修复 3（工程清理）

- 触发：第二次失败遗留空的 `judgments.json`、`extraction.json`、`raw-candidates.json` 与 `work/`，harness 因 `FileExistsError` 无法重建。
- 修改：仅删除上述 harness 自动生成且可重建的文件（`source/`、`spec.json`、`brief.md` 未动）。
- 结果：重跑成功，`ok=true`，8 类命令全部返回 0。
