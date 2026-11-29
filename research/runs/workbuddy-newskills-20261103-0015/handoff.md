# 交接记录（workbuddy-newskills-20261103-0015）

生成于 2026-11-09 收尾。本文件记录**使用了什么版本、运行了哪些任务、失败及修订、结果入口、已知限制**，并明确交代尚未进行的评估。
只陈述有落盘证据的事实；本轮不比较新旧效果、不判断论文局限是否缓解、不评优劣（协议第 6 节）。

## 1. 使用了什么版本

| 项 | 值 | 证据 |
|---|---|---|
| 技能来源 | `skills/goal-extraction`、`skills/goal-model-building`、`skills/model-review` | `versions/manifest.json` |
| 冻结时间 | 2026-11-03T00:16:17+08:00 | 同上 `frozen_at` |
| 冻结副本 | `versions/skills/`，44 个文件 | 同上 `files` |
| 技能树哈希 | `a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f` | 同上 `tree_sha256`，已按 `setup_freeze.py` 算法重算一致 |
| 提取契约 | `goalforge-extraction-3` | `task-manifest.json` |
| 模型版本 | `goalforge-kaos-2` | 同上 |
| 任务提示版本 | `task-prompt-v1` | 同上 |
| 交付 schema | `goalforge-kaos-delivery-2` | 各 `delivery/manifest.json` |
| 已退役 | `goal-tracing` 不使用；旧版 skills 不重跑 | `protocol.md` 第 1 节 |
| 运行参数 | 窗口 4 轮 / 步 2；seed 20261103；34 篇 × 3 次交错排序 | `task-manifest.json` |
| 生成输入 | `inputs/source/DOC003..DOC036.json` 白名单副本，68 个文件哈希全匹配 | `inputs/input-inventory.json` |
| 执行平台 | WorkBuddy 隔离子代理会话（每任务一个独立新会话） | `protocol.md` 第 2 节 |
| 底层模型 / 温度 / token 成本 | `unknown`（平台未暴露） | `protocol.md` 第 3 节 |

生成输入与参考答案严格隔离：任务会话禁止读取 `development_reference/`、`datasets/baselines/`、`datasets/benchmarks/`、历史运行与重复运行结果；索引中 `contaminated` 字段全为空。

## 2. 运行了哪些任务

- **102 / 102 完成**：34 篇文档 × 3 次隔离重复（`DOCxxx-runNN`），`status=completed` 102、`failed/interrupted/pending` 全 0，`counts` 齐全，`stop_reason` 全为 `structural checks passed and delivery produced`。
- 每次重复从原文重新开始，不复用上一轮中间产物；`context_isolation=isolated_session`，三次重复不声明统计独立。
- 每任务流程：窗口候选捕获 → 全篇校正 → 覆盖记录 → 一目标一核心动作 → 证据核验 → 四类独立联系 + AND 精化组判断 → assemble / inspect / finalize → 生成方自检。
- 全量计数：目标 1901、关系 679、候选精化组 72、成立精化组 4（各出现在不同文档的一次运行中）。
- 支持标注：direct 1738 / inferred 135 / insufficient 28。
- 质量门：`coverage.structure=passed` 102/102，`blocking_issues>0` 0，downgraded 0，warnings 0；`readiness` reviewable 83 / blocked 19。19 个 blocked 全部由如实保留的 insufficient 目标触发，无第二种成因。
- 每份交付含 `goal-model.html/.json/.md`、两份 SVG、`manifest.json`、`attachments/`（5 个 JSON/TXT），共 102 套，路径与哈希全部有效（见第 4 节）。

## 3. 失败及修订情况

| 项 | 结果 |
|---|---|
| 失败 / 中断任务 | 0。无任务被删除或移出总数 |
| 最终 attempt 分布 | attempt-01 78、attempt-02 19、attempt-03 5；重试均属同一任务，不冒充新的独立重复 |
| 修复日志 | 54 份 `repair-log.md`，均在原 attempt 目录内修正重跑；按日志措辞粗分，至少 9 份涉及语义/契约类修复（其中 4 份明确写「改判」），其余为引用编号、目录占用、旧产物冲突等工程/格式修复 |
| 工具命令 | 102 份 `attempt-summary.json` 共记录 1020 条脚本命令，`exit_code` 全为 0。注意口径：这是最终成功轮的命令记录，harness 上层调用的失败信息写在 `repair-log.md`，不体现在 `commands.exit_code` |
| 首次提交保留 | **不成立**：102 个 `first_submission` 路径全部存在，但 101 份与最终交付逐字段相同（不构成独立版本）、8 个任务明确删除 `delivery/` / `assembled/` 后重建、仅 1 份内容不同。逐任务见 `logs/first-submission-audit.csv` 与 `.md` |
| 自检 | 102 份 `self-review.md`（生成方自检，非独立评审） |

**全量异常**（102 任务，逐行见 `logs/anomalies-full.csv`，分类汇总见 `logs/anomalies-full.md`）：

- `relations=0` 共 **6 个**任务：`DOC026-run03`、`DOC022-run03`、`DOC004-run02`、`DOC035-run03` 属**阶段未执行**（无逐条判断依据）；`DOC014-run03`（16 条）、`DOC009-run01`（7 条）属**执行后无依据**。旧 `logs/anomalies.md` 只覆盖 35/102、记到 5 个，已由全量清单取代。
- 前 3 个按用户确认的选项 1 原样保留，不重跑、不补写语义内容；`DOC026-run03` 本次核实后归入同类。
- 成因：结构检查不校验关系数为 0。自 2026-11-03 19:37 起，调度在派发提示中加入「关系与组判断必须执行完毕、无依据需逐条写明」的要求；**该要求未写入 `brief.md`**（102 份归一化后模板完全一致），原文与全量生效范围不可还原，见 `logs/deviations.md`。
- `DOC011-run01` 会话在返回结论时遇平台 429，但产物、harness 结果、交付齐全，核实后判为有效样本。

`logs/deviations.md` 已于 2026-11-09 补写：含 4 类中途追加要求、54 份 repair-log 的修复次数口径、8 类可核实偏离与 6 项明确标「未知」的不可还原项。**不推断「无偏离」**。

## 4. 结果入口

| 用途 | 路径 |
|---|---|
| 任务状态与计数（权威索引） | `run-index.jsonl` |
| 逐任务交付路径与 manifest 哈希 | `delivery-index.csv` |
| 单任务产物 | `main/<DOCxxx>/runNN/attempt-XX/delivery/` |
| 阶段留存 | 同目录 `raw-candidates.json`、`assembled/`、`repair-log.md`、`self-review.md`、`attempt-summary.json` |
| 冻结版本 / 输入白名单 | `versions/manifest.json`、`versions/skills/`、`inputs/input-inventory.json` |
| 协议与任务清单 | `protocol.md`、`task-manifest.json` |
| 路径 / 附件 / 哈希验收 | `logs/final-verification.json`（verdict `PASS`） |
| 辅助实验范围与缺失输入 | `missing-inputs.md` |
| 历史快照（非全量） | `logs/anomalies.md`（35/102）、`logs/replicate-comparison.md`（56/102） |
| **全量异常 / 首次提交审计 / 偏离 / 计时口径** | `logs/anomalies-full.md` + `.csv`（102 行）、`logs/first-submission-audit.md` + `.csv`（102 行）、`logs/deviations.md`、`logs/timing-and-calls.md` |
| 跨 run 一致性与参考答案语义评估 | `evaluation/`（`eval-summary.json` 标 `status=PARTIAL`） |
| **分析复算脚本、映射规则、输入清单与分母** | `evaluation/analysis/README.md`、`input-manifest.json`、4 个 `.py` 与 4 份 `*-results.json` |

**哈希验收摘要**（2026-11-09 重算）：102 个交付目录路径 0 错、102 个 `delivery_manifest_sha256` 0 错、1020 条 `manifest.files` 文件哈希 0 错、102 个 `model.sha256` 规范化哈希 0 错、44 个冻结技能文件 0 错、68 个输入文件 0 错、树哈希重算一致。
口径提醒：`manifest.model.sha256` 是规范化 JSON 的哈希，**不是** `goal-model.json` 的字节哈希；字节哈希记录在 `manifest.files` 中，两者均已校验。

## 5. 已知限制

1. **19 个 blocked 全部来自 insufficient 目标**，属如实记录，不是工程错误；模型未为通过检查而升级标注。
2. **跨 run 一致性低**（后续独立分析，非主实验判定口径）：目标集合配对 Jaccard 约 0.412，关系（含类型）约 0.102，9/34 文档关系一致率为 0，成立组 0/34 文档三次复现，29.4% 目标只出现于单次运行。原文出处重合度却达 0.885——不稳定集中在抽象层，不是证据定位层。**全部数字现可由 `evaluation/analysis/consistency.py` 复算**，口径与分母见同目录 `README.md`。
3. **规则边界未写死**：受访者称赞现有能力是否算目标、目标粒度切分标准、`contribution` 与 `operationalization` 边界、精化组充分性判据，均存在跨 run 分歧且都能通过结构检查。
4. **语义评估部分完成**：参考池 786 条来自上游作者标注与论文抽样，**不是人工验证 gold**；独立语义判定仅覆盖 8/34 篇（3 个判定会话被中断），其余 26 篇只有自动词面下界。内容对应数量不得称为 precision / recall。
5. **人工确认子集仅 3 篇**，且曾用于技能开发，不是未见测试集；`independent_semantic=not_run`、`human=pending`，独立语义评审、形式证明、人工接受均未进行。
6. **三项辅助实验全部 `awaiting_inputs`**，见 `missing-inputs.md`；两份 35/102、56/102 的观察记录已保留为历史快照，全量异常以 `logs/anomalies-full.md` 为准。
7. **元数据缺口**：底层模型标识、温度、逐任务 token / 费用均为 `unknown`；`attempt-summary` 的 786.5 秒只是 harness 读 `spec.json` 后的 10 条脚本命令耗时，不含模型生成耗时，完整口径见 `logs/timing-and-calls.md`。
8. **过程追溯缺口**：8 个任务的首次提交版本已删除重建、41 个任务的时间戳与产物 mtime 不一致、追加要求未写入冻结文档，见 `logs/deviations.md` 与 `logs/first-submission-audit.md`。
9. 目标数、关系数、成立组数、工程通过率一律**不视为语义质量指标**（协议第 6 节）。

## 6. 明确说明：尚未进行 Codex 比较评估

**本轮 102 个任务的产出，尚未与 Codex 基线做任何比较评估。** 具体边界：

- 本轮做的是「与参考答案的内容对应 / 语义评估」（`evaluation/`），对象是上游作者 Goals、论文 sampled-goals 与 3 篇人工确认子集；**不是**把本轮结果与 Codex 生成结果对照，也未计算任何新旧版本、跨模型的优劣或效果差异。
- 仓库中 `extra/runs/codex-comparison-2026-10-22/` 与 `extra/runs/codex-comparison-revised-2026-10-25/` 是 **10 月的历史实验**（旧版 398 / 559 目标与论文 1600 目标的对应分析），与本轮冻结技能产生的 102 份交付**没有做过对照**，不得把那两轮的结论当作本轮的比较结果。
- `datasets/benchmarks/skill-comparison-2026-10-26/` 的基准数据也未与本轮结果重新对齐评分。
- 协议第 6 节明确本轮「不比较新旧效果、不判断论文局限是否缓解、不评优劣」；即便后续要补 Codex 比较，也应另立独立运行目录与协议，不回写本轮产物。
- 因此：**本轮没有 Codex 比较评估的结论，也没有可引用的相对性能数字。**

## 7. 收尾清单状态（2026-11-09）

| # | 收尾项 | 状态 |
|---|---|---|
| 1 | 核对 102 个主实验任务是否都有明确状态 | 已完成：102/102 completed |
| 2 | 检查最终路径、附件和文件哈希是否有效 | 已完成：`logs/final-verification.json`，PASS |
| 3 | 列出辅助实验的实际完成范围与缺失输入 | 已完成：`missing-inputs.md` |
| 4 | 输出 `handoff.md`（版本、任务、失败修订、结果入口、限制） | 已完成：本文件 |
| 5 | 明确说明尚未进行 Codex 比较评估 | 已完成：本文件第 6 节 |

首轮收尾新增 `handoff.md`、`missing-inputs.md`、`logs/final-verification.json`；第二轮按用户追加的 5 项核查，再新增 `logs/deviations.md`、`logs/first-submission-audit.md` + `.csv`、`logs/anomalies-full.md` + `.csv`、`logs/timing-and-calls.md`，以及 `evaluation/analysis/` 下的 4 个复算脚本、输入清单、映射表、4 份结果 JSON 与 `README.md`。**全程未修改冻结技能、102 份任务产物、索引与既有实验文件**（仅补写本文档）。

### 7.1 追加核查（2026-11-09，用户指定 5 项）

| # | 核查项 | 结果 |
|---|---|---|
| 1 | 补齐运行偏离记录 | `logs/deviations.md`：4 类中途追加要求、54 份 repair-log 的修复次数口径、8 类可核实偏离、6 项标「未知」。关键发现：追加要求**未写入 `brief.md`**（102 份归一化模板完全一致），原文与全量生效范围不可还原 |
| 2 | 核实首次提交是否保留 | `logs/first-submission-audit.csv`（102 行）+ `.md`：**「全部保留」不成立**——101 份与最终交付逐字段相同（非独立版本）、8 个任务删除 `delivery/` / `assembled/` 后重建、仅 1 份内容不同 |
| 3 | 更新全量异常清单 | `logs/anomalies-full.csv`（102 行）+ `.md`：四类判据，阶段未执行 4、执行后无依据 2、支持不足 19、工具故障 40；`relations=0` 全量为 6 个（旧快照记 5 个） |
| 4 | 补充分析计算依据 | `evaluation/analysis/`：4 个可运行脚本 + `README.md`（映射规则、分母、复算命令、对照表、不可复算项）+ `input-manifest.json`（15 项输入、102 份模型哈希、分母定义）。全部既有数字实跑复现 |
| 5 | 澄清耗时与调用数口径 | `logs/timing-and-calls.md` + `timing.py`：脚本命令 1020 条 / 786.53 秒、墙钟 882.0 秒、**模型生成耗时与模型调用数 unknown**；harness 从读 `spec.json` 后计时，不能代表完整任务耗时 |

## 8. 后续要做的事（A2 / A3 已完成，其余未执行）

以下按「能不能马上做、要不要另立版本、要不要等输入」分组。**A2、A3 已于 2026-11-09 完成**（见第 7.1 节），其余仍只是说明，在用户明确发话前不执行；本轮的冻结副本 `versions/skills/` 与 102 份交付一律不回写、不重跑、不覆盖。

### A. 数据层：可在本轮产物之外补齐（不改技能、不动交付）

| # | 事项 | 现状 | 具体动作与验收 |
|---|---|---|---|
| A1 | 补齐 26 篇独立语义判定 | `evaluation/` 只有 8/34 篇判定（DOC014–021），3 个判定会话被中断，A / C 组未落盘，`eval-summary.json` 标 `status=PARTIAL` | 按 4–6 篇一组派独立判定会话，每组先验证 JSON 完整性再派下一组，避免再次被一口气掐断；产出 `semantic-A/C.json` 等 → 重算逐文档指标 → 把 `eval-per-document.csv`、`eval-summary.json` 的 `status` 由 `PARTIAL` 改为完成。验收：34 篇的 `reference` 数组与 `eval-input.json` 逐条 id 对应，`coverage` / `extras` 字段齐全 |
| A2 | 处理两份阶段性快照 | **已完成**：`logs/anomalies-full.md` + `.csv` 覆盖 102 任务；旧 `anomalies.md`(35/102)、`replicate-comparison.md`(56/102) 保留为历史快照，本文件与 §3 已改指向全量清单 | 已验收：102 行逐任务、四类判据齐全；`replicate-comparison.md` 仍为计数快照，全量一致性分析改由 `evaluation/analysis/` 复算 |
| A3 | 补 `logs/deviations.md` | **已完成**：`logs/deviations.md` 已补写，未凭空签「无偏离」 | 已验收：4 类追加要求、54 份日志修复次数、8 类可核实偏离、6 项明确标「未知」；`brief.md` 模板一致性已核 |

### B. 规则层：要改技能，必须先另立版本

| # | 事项 | 动作与验收 |
|---|---|---|
| B1 | 补齐四条规则缺口 | 目标粒度切分标准、「受访者称赞现有能力」是否算目标、`contribution` 与 `operationalization` 的边界、精化组充分性判据。先把每条写成**可判定条款 + 正反例**，再新建技能版本目录与冻结副本（不回写 `versions/skills/`），跑回归测试，最后做小规模 3 次重复验证。验收：跨 run 目标 Jaccard / 关系 Jaccard 相对本轮基线（约 0.412 / 0.102）有可复核变化，且不能靠压低目标数取巧 |
| B2 | 检查器补两项校验 | ① `relations=0` 时要求「已检查但无依据」逐条留证——本轮有 3 个任务属阶段未完成仍 `passed`；② 把跨 run 一致性作为独立指标输出，当前结构检查只看引文与格式，不验一致性。验收：补回归用例，旧 102 份产物保持不变 |

### C. 评估层：需要另立目录与协议

| # | 事项 | 动作与前置条件 |
|---|---|---|
| C1 | **Codex 比较评估（第 6 节所说「尚未进行」的那一项）** | 完全没做。若要做：另立独立运行目录与协议，写明比较对象（Codex 基线 vs 本轮 102 交付）、口径（内容对应数量 ≠ precision/recall）、盲测与隔离方式；不回写本轮产物。前置条件：用户确认基线来源，并重新界定「是否允许跨模型比较优劣」——本轮协议第 6 节明令不评优劣，新协议须自己说清楚 |
| C2 | 全量人工 Gold / 未见测试集、独立语义评审、形式证明、人工接受 | 长期能力建设，非本轮可补。当前 `human=pending`、`independent_semantic=not_run`；人工确认子集只有 3 篇且曾用于技能开发，不能当盲测集 |

### D. 输入与元数据层：等外部输入，不能自造

| # | 事项 | 说明 |
|---|---|---|
| D1 | 三项辅助实验 `awaiting_inputs` | `fixed-goals/`（固定目标集）、`challenges/`（挑战题及答案）、`external/`（外部语料）全空。协议禁止自行生成挑战题与答案、禁止自行执行消融；输入到位前保持 `awaiting_inputs`，不伪造输入 |
| D2 | 生成引擎元数据 | 底层模型标识、温度、逐任务 token / 费用均为 `unknown`，本轮无法补；因此等预算对照、精确成本对照做不了，只能在新平台/新运行中记录 |

### 优先级与边界

- **先 A 后 B**：A 只补记录与判定，零风险且能让评估结论从 `PARTIAL` 变完整；B 会改变技能行为，必须在 A 的结论基础上定条款，否则规则改了也没有可比的基线。
- **C 独立于 A/B**：Codex 比较是另一条评估线，不需要等规则修改，但需要用户先确认口径。
- **D 完全依赖外部输入**，不排进可自主执行的队列。
- 任何一项执行后都应另起运行目录或明确标注补充时间，**不修改本轮 102 份交付、不覆盖 `versions/skills/` 冻结副本**；本轮结果保持为可复核的固定基线。

## 9. 产物目录

统计口径：2026-11-09 扫描本实验目录，共 **4102 个文件、约 125.1 MB**（不含 `__pycache__`），已含首轮收尾 3 份与第二轮追加核查 17 份。以下路径均相对本文件所在目录 `extra/runs/workbuddy-newskills-20261103-0015/`。

### 9.1 一级入口（先看这 12 个）

| 路径 | 内容 |
|---|---|
| `handoff.md` | 本文件：版本、任务、失败修订、结果入口、限制、Codex 说明、待办、产物目录 |
| `missing-inputs.md` | 辅助实验实际完成范围与 8 项缺失输入 |
| `protocol.md` | 执行前冻结的实验协议（隔离、流程、判定口径） |
| `task-manifest.json` | 102 个任务的交错顺序、seed、契约与窗口参数 |
| `run-index.jsonl` | **状态权威索引**：102 行，逐任务状态、attempt、计数、覆盖与检查结果 |
| `delivery-index.csv` | **定位权威入口**：102 行，逐任务最终 `delivery/` 路径、首次提交路径、manifest 哈希 |
| `logs/final-verification.json` | 路径 / 附件 / 文件哈希全量重算结果，`verdict=PASS` |
| `evaluation/eval-summary.json` | 参考答案语义评估汇总与口径，`status=PARTIAL` |
| `logs/anomalies-full.csv` + `.md` | **全量 102 任务异常清单**（四类判据） |
| `logs/first-submission-audit.csv` + `.md` | **逐任务首次提交保留审计**（推翻「全部保留」） |
| `logs/deviations.md` | 运行偏离记录：追加要求、修复次数、未知项 |
| `logs/timing-and-calls.md` | 耗时与调用数四口径澄清 |
| `evaluation/analysis/README.md` | 分析复算说明：映射规则、输入清单、分母、不可复算项 |

### 9.2 目录树

```
workbuddy-newskills-20261103-0015/
├── handoff.md  missing-inputs.md  protocol.md
├── run-index.jsonl  delivery-index.csv  task-manifest.json
├── versions/            manifest.json（44 文件哈希 + tree_sha256）
│   └── skills/          goal-extraction / goal-model-building / model-review
├── inputs/              input-inventory.json
│   └── source/          DOC003..DOC036 的 34 份 .json + 34 份 .txt（68 文件）
├── main/                34 个文档目录 × 3 个 run = 102 任务
│   └── <DOCxxx>/runNN/attempt-XX/        （结构见 9.3）
├── evaluation/          eval-input.json / semantic-B.json
│   │                    eval-per-document.csv / eval-summary.json
│   └── analysis/        README.md / input-manifest.json / human-gold-mapping.json
│                        consistency.py / reference_match.py / gold_compare.py / timing.py
│                        + 4 份 *-results.json（脚本实跑输出）
├── logs/                harness.py / index_runs.py / prep_task.py / setup_freeze.py
│   ├── brief-template.md / anomalies.md / replicate-comparison.md（历史快照）
│   ├── final-verification.json
│   ├── deviations.md / timing-and-calls.md
│   ├── anomalies-full.md + .csv / first-submission-audit.md + .csv（各 102 行）
│   └── smoke/           synthetic-source.json/.txt + attempt-01/02 全链路预检
├── fixed-goals/  challenges/  external/   ← 空目录，awaiting_inputs
```

### 9.3 单任务产物结构

`main/<DOCxxx>/runNN/attempt-XX/` 内：

| 位置 | 文件 |
|---|---|
| 输入 / 任务说明 | `brief.md`、`source/`、`spec.json`、`work/`、`build_spec.py` |
| 阶段留存 | `raw-candidates.json`、`coverage-check.json`、`extraction.json`、`judgments.json`、`kaos-decisions.json`、`extraction-ledger.json`、`inspection.json`、`tracing/`、`assembled/`（`first_submission` 路径，**多数与最终交付逐字段相同，不等于独立首次版本**，见 9.1 审计） |
| 记录 | `attempt-summary.json`（工具命令）、`self-review.md`（生成方自检）、`repair-log.md`（54 份，仅修复过的任务有） |
| **最终交付** | `delivery/`：`goal-model.html` / `.json` / `.md`、`goal-model.svg`、`goal-relations.svg`、`manifest.json`、`attachments/`（`extraction.json`、`inspection.json`、`judgments.json`、`kaos-decisions.json`、`source.txt`） |

`main/` 下共 131 个 `attempt-*` 目录，其中 **102 个是 `delivery-index.csv` 指向的最终有效 attempt**（78 个任务的最终目录为 attempt-01、19 个为 attempt-02、5 个为 attempt-03）；其余 29 个为中途尝试，按协议保留不删除。**定位交付一律以 `delivery-index.csv` 为准**，不要自行猜 attempt 编号。

### 9.4 文件分布

| 子树 | 文件数 | 体积 |
|---|---:|---:|
| `main/`（102 任务全部产物） | 3884 | 121.19 MB |
| `logs/`（含 smoke 预检、全量审计） | 83 | 0.54 MB |
| `inputs/` | 69 | 1.92 MB |
| `versions/` | 45 | 0.40 MB |
| `evaluation/`（4 份评估文件 + 11 份复算文件） | 15 | 0.66 MB |
| 顶层 6 个文件 | 6 | 0.42 MB |
| **合计** | **4102** | **125.1 MB** |

### 9.5 空目录说明

`fixed-goals/`、`challenges/`、`external/` 由 `setup_freeze.py` 建为空壳且始终为空，对应三项辅助实验 `awaiting_inputs`；它们**不是**产物缺失，也不是可删除的垃圾目录，清单见 `missing-inputs.md`。
