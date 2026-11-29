# 全量异常清单（102 个任务）

生成于 2026-11-09。逐任务明细见 **`logs/anomalies-full.csv`（102 行）**。
本文件取代 `logs/anomalies.md`（截至 35/102）与 `logs/replicate-comparison.md`（截至 56/102）作为**全量异常与分布记录的入口**；两份旧文件保留为历史时点快照，不回改。

## 1. 四类判据（全部由落盘数据判定，不含主观质量评价）

| 类别 | 判据 | 数据字段 |
|---|---|---|
| **A 阶段未执行** | `relations=0` 且 `kaos-decisions.questions` 中没有「已检查但无依据 / 逐类执行了」等过程记录 | `class_stage_not_run` |
| **B 执行后无依据** | `relations=0` 但有逐条「已检查但无依据」记录（判断已执行，结论为无关系） | `class_no_basis` |
| **C 支持不足** | 含 `insufficient` 目标（本轮全部对应 `readiness=blocked`） | `class_insufficient` |
| **D 工具故障** | 最终 attempt 的 `repair-log.md` 含工程/格式类触发（目录冲突、文件已存在、inference 引用 C 编号、场景 origin、issue/question 引用等） | `class_tool_failure` |

另设两个辅助标记：`class_partial_no_basis`（`relations>0` 但部分判断写了「已检查但无依据」）、`semantic_revision`（日志明确写「改判」，属语义修订，不是工具故障）、`deleted_rebuild`（删除 `delivery/` / `assembled/` 后重建）。

## 2. 全量汇总

| 类别 | 任务数 | 占 102 |
|---|---:|---:|
| A 阶段未执行 | **4** | 3.9% |
| B 执行后无依据 | **2** | 2.0% |
| （辅助）部分判断无依据 | 12 | 11.8% |
| C 支持不足 | **19** | 18.6% |
| D 工具故障 | **40** | 39.2% |
| 语义修订（明确写「改判」） | 4 | 3.9% |
| 删除产物重建 | 8 | 7.8% |
| 有 `repair-log.md`（最终 attempt 口径） | 50 | 49.0% |
| 至少命中一类标记 | **57** | 55.9% |
| 五类标记全无 | **45** | 44.1% |

**`relations=0` 全量共 6 个任务**（旧 `anomalies.md` 在 35/102 时只记到 5 个，漏了后来完成的 `DOC009-run01`）：

| 任务 | order | 分类 | 依据 |
|---|---:|---|---|
| `DOC026-run03` | 8 | **A 阶段未执行** | `questions` 仅 2 条且均为目标层面疑问，无关系判断记录；旧记录标「待回查」，本次核实为无依据记录 |
| `DOC022-run03` | 27 | **A 阶段未执行** | `questions` 有整体理由「故 relations 与 AND 精化组均留空」，但无逐条检查；自检写留空待补依据 |
| `DOC004-run02` | 28 | **A 阶段未执行** | `questions` 4 条全为目标层面质疑，无关系判断记录 |
| `DOC035-run03` | 29 | **A 阶段未执行** | `questions` 仅整体结论「本轮不建立独立 relations」，无逐条依据；自检写「0 联系/0 组判断」 |
| `DOC014-run03` | 32 | **B 执行后无依据** | 16 条逐条「已检查但无依据」，覆盖四类独立联系判断 |
| `DOC009-run01` | 101 | **B 执行后无依据** | 7 条逐类「已检查但无依据」记录（specialization 等） |

A 类 4 个中，`DOC022-run03`、`DOC004-run02`、`DOC035-run03` 按用户确认的选项 1 原样保留、不重跑不补写；`DOC026-run03` 本次核实后归入同类。

## 3. 支持不足（C 类，19 个任务）

`DOC025-run03`(2)、`DOC032-run02`(1)、`DOC017-run01`(1)、`DOC012-run02`(2)、`DOC022-run03`(1)、`DOC004-run02`(1)、`DOC035-run03`(1)、`DOC036-run03`(1)、`DOC009-run02`(2)、`DOC014-run03`(3)、`DOC033-run02`(1)、`DOC031-run02`(1)、`DOC013-run01`(3)、`DOC024-run01`(1)、`DOC032-run03`(1)、`DOC016-run01`(1)、`DOC033-run03`(1)、`DOC013-run03`(2)、`DOC009-run01`(2)。括号内为 `insufficient` 目标数，合计 28 个目标。

**19 个任务与 19 个 `readiness=blocked` 一一对应，无第二种成因**；`blocking_issues>0` 为 0，说明 blocked 由如实保留的 insufficient 触发，不是工程错误；`downgraded` 与 `warnings` 全为空。

## 4. 工具故障（D 类，40 个最终任务 / 全量 54 份日志）

按触发词在 54 份 `repair-log.md` 中的分布（同一份可含多类，故合计大于 54）：

| 触发 | 份数 |
|---|---:|
| `issue/question` 引用类（Unknown issue target / Unknown review question / candidate_ids） | 40 |
| 删除/清理产物（含仅删中间件） | 45 |
| inference 引用 C→G（Unknown inference reference / basis_candidate_ids） | 24 |
| 工作目录冲突（Use a fresh output directory / 目录占用） | 20 |
| 场景 origin / 证据约束（Source scenario requires evidence） | 19 |
| 文件已存在（FileExistsError / 中间件已存在） | 16 |
| 语义改判措辞 | 11（其中 4 份明确写「改判」） |

**这些都是 harness 契约或环境问题，不是模型语义判断被推翻**；但其中 8 个任务删除了 `delivery/` / `assembled/` 后重建，属过程层面的实质偏离，见 `first-submission-audit.md`。
`attempt-summary.commands` 的 1020 条命令 `exit_code` 全为 0——那是最终成功轮的记录，不能用来否定上述 54 份日志中的失败调用。

## 5. 结构检查为什么没能拦住

全量 102 个任务 `coverage.structure=passed`、`coverage.workflow=recorded`、`coverage.pending=[]`、`inspect.structure=passed`、`blocking_issues=0`、`downgraded=[]`、`warnings=[]`。

检查器只验引文位置、结构与交付完整性，**不校验「关系数为 0 时是否留有判断依据」、不校验跨 run 一致性**，因此 A 类 4 个阶段未执行的任务与 C 类 19 个 blocked 任务都能拿到 `passed`。这是检查规则缺口，不是数据造假；相关修复建议见 `handoff.md` §8 B2。

## 6. 与旧快照的差异

| 项 | 旧 `anomalies.md`（35/102） | 本文件（102/102） |
|---|---|---|
| `relations=0` | 5 个，其中 1 个「待回查」 | **6 个**，`DOC026-run03` 已核实归类，新增 `DOC009-run01` |
| 分类口径 | A/B 混在叙述里 | 四类各自独立字段，可逐行筛选 |
| 支持不足 | 只说「blocked 全部由 insufficient 触发」，未列任务 | 19 个任务逐条列出，含 insufficient 数量 |
| 工具故障 | 未纳入异常清单 | 40 个最终任务 / 54 份日志，按触发词分类 |
| 成立精化组 | 记「前 46 个任务累计 0」 | 全量 4 个，见 `run-index.jsonl` |

`logs/replicate-comparison.md` 仍是 56/102 的计数快照，全量跨 run 一致性分析见 `evaluation/`（复算脚本见 `evaluation/analysis/`）。
