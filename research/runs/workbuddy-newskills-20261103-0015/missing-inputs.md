# 辅助实验：实际完成范围与缺失输入

生成于 2026-11-09 收尾核查。本文件只列事实与缺失，不评价模型或技能质量。
主实验（102 任务）的收尾状态见 `handoff.md`，哈希验收见 `logs/final-verification.json`。

## 1. 协议第 4 节列明的三项辅助实验

| 目录 | 实际内容 | 状态 | 对应实验 |
|---|---|---|---|
| `fixed-goals/` | 0 个文件 | `awaiting_inputs` | 固定目标集对照 / 消融：未执行 |
| `challenges/` | 0 个文件 | `awaiting_inputs` | 挑战题测试：未执行 |
| `external/` | 0 个文件 | `awaiting_inputs` | 外部语料泛化：未执行 |

三个目录由 `logs/setup_freeze.py` 建为空壳，自 2026-11-03 起未收到任何输入。
协议明确禁止「自行生成挑战题及答案，不执行消融」，因此本轮未补造输入、未代为执行；未执行不等于失败。

## 2. 合成预检（协议第 5 节）

- 位置：`logs/smoke/`；输入为自造 9 轮合成访谈 `synthetic-source.json` / `.txt`，**不属于数据集语料**。
- 实际完成：`attempt-01`、`attempt-02` 两个目录，含 `raw-candidates.json`、`coverage-check.json`、`extraction-ledger.json`、`assembled/`、`delivery/`（HTML/JSON/MD/2 SVG/manifest/attachments），`attempt-summary.json` 记录了完整工具链命令。
- 口径：全链路预检已跑通，不计入 102 次主实验，不作为语义证据。

## 3. 协议外追加的辅助分析（非主实验判定口径）

| 文件 / 目录 | 实际覆盖范围 | 未完成部分 |
|---|---|---|
| `logs/anomalies.md` | 截至 35/102 完成时的异常记录 | 未更新到 102，属阶段性快照 |
| `logs/replicate-comparison.md` | 截至 56/102 完成时的跨 run 计数对比 | 未更新到 102，属阶段性快照 |
| `evaluation/eval-input.json` | 34 篇、786 条参考目标、1901 条生成目标 | 参考池非人工验证 gold |
| `evaluation/semantic-B.json` | 8 篇（DOC014–DOC021）逐条语义判定 | 3 个判定会话被中断，A / C 组未落盘，其余 26 篇无语义判定 |
| `evaluation/eval-per-document.csv` | 34 行指标（含自动覆盖率下界） | 26 篇仅有自动词面下界，不是语义结论 |
| `evaluation/eval-summary.json` | 汇总与口径说明，`status=PARTIAL` | 同上 |

## 4. 缺失输入清单（按影响排序）

1. **固定目标集**（`fixed-goals/`）：无任何输入 → 固定目标对照、消融实验未执行。
2. **挑战题及参考答案**（`challenges/`）：无任何输入 → 挑战测试未执行；按协议不自行生成。
3. **外部语料**（`external/`）：无任何输入 → 外部泛化测试未执行。
4. **完整人工 Gold / 未见测试集**：仅 `datasets/processed/goalforge-v1/development_reference/` 覆盖 3 篇（27 条目标、111 对关系），且该子集曾用于技能开发，不能当盲测集。其余 31 篇没有人工确认目标。
5. **全量独立语义判定**：34 篇中 26 篇缺失；`evaluation/` 的 `status` 已标 `PARTIAL`。
6. **独立语义评审、形式证明、人工接受**：交付清单 `human=pending`，`independent_semantic=not_run`，`model-review` 的通过仅为结构检查。
7. **生成引擎元数据**：底层模型标识、温度、逐任务 token / 费用均为 `unknown`（平台未暴露），无法做等预算或精确成本对照。
8. **偏差记录文件**：协议要求偏离写入 `logs/deviations.md`，该文件不存在。索引中 `contaminated` 字段全为空、无任务被标污染，但「是否有未记录的偏离」无独立文件可据，此处如实记为记录缺口，不推断为「无偏离」。

## 5. 结论

辅助实验的**实际完成范围** = 合成预检（已跑通）+ 阶段性观察记录（35/102、56/102 两份快照）+ 部分语义评估（8/34 篇判定、34 篇自动下界）。
**未完成范围** = 三项协议内辅助实验全部 `awaiting_inputs`，以及上表第 4–8 项输入缺口。
主实验 102 任务的完成状态不受上述缺失影响；上述缺失也不得由「工程检查通过」或「文档数量」掩盖。
