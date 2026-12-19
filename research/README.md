# GoalForge 研究对照与实验档案

本目录整合了**论文 vs. Skills 全过程机制对照**与**三代 Skills 的生成模型及正式评估产物**。

## 本轮对比

[DOC013 · Codex 和 WorkBuddy 三个模型](runs/DOC013-codex-workbuddy/README.md) 汇集同一篇访谈的四份交付、过程证据和已有的两组细读报告。

[第四轮技能配置试验](../docs/archive/refinement-v4/README.md) 使用同一个模型比较技能版本，另存于文档归档。

## 1. 方法机制与单篇全过程追踪 (`paper-skills-workflow/`)

详见 [paper-skills-workflow/README.md](paper-skills-workflow/README.md)：

| 文件 | 内容 |
|---|---|
| [01-全过程对照.md](paper-skills-workflow/01-全过程对照.md) | 论文 11 个公开 Notebook 与当前三技能脚本/规范的 18 步逐阶段静态对比与差异清单（D01~D13） |
| [代码与证据索引.md](paper-skills-workflow/代码与证据索引.md) | Notebook 逐 cell 视图、Skills 函数行号索引及产物哈希核查 |
| [02-WorkBuddy单篇全过程追踪提示词.md](paper-skills-workflow/02-WorkBuddy单篇全过程追踪提示词.md) | DOC003 单篇全过程隔离追踪任务书 |
| [03-DOC003-WorkBuddy全过程核查.md](paper-skills-workflow/03-DOC003-WorkBuddy全过程核查.md) | DOC003 单篇运行（92 候选 → 41 目标、37 联系、3 组）后验核查，揭示 P01~P04 与 S01~S10 |

## 2. 三代 Skills 全量生成产物（34 篇访谈）

| 目录 | 对应版本 | 核心产出规模 | 说明入口 |
|---|---|---|---|
| `output/` | v0：初始四技能（2026-10-16） | 34 篇，398 个目标，5 条精化边 | 见 [01-项目全过程记录 §5](../docs/01-项目全过程记录.md#5-历史-output34-篇-398-目标以及-2026-10-19-全量工程审计) |
| `output1/` | v1：第一轮修改（`kaos-1`，2026-10-24） | 34 篇，559 个目标，44 组（3 成立） | [处理总结](output1/处理总结.md) |
| `runs/workbuddy-newskills-20261103-0015/` | v2：第二轮修改（`kaos-2`，2026-11-03—09） | 34 篇 × 3 次 = 102 份模型；1,901 目标、679 联系、72 组（4 成立） | [handoff.md](runs/workbuddy-newskills-20261103-0015/handoff.md) · [一致性复算说明](runs/workbuddy-newskills-20261103-0015/evaluation/analysis/README.md) |
| `runs/stage3-v3-20261121/` | v3：Stage 2 修复后 4 篇盲态复测（`kaos-2`，2026-11-21） | 4 篇（DOC003/004/009/015）：157 目标、87 联系、5 组（0 伪充分组），全 0 告警通过 | [Stage3-复测与前后对比报告.md](runs/stage3-v3-20261121/Stage3-复测与前后对比报告.md) |
| `runs/codex-v3-20261122/` | v3：Codex 全量 34 篇盲态运行与独立复核（`kaos-2`，2026-11-22—24） | 34 篇：1,245 目标、843 联系、93 组（0 成立），RQ2 83.1%（有效子集 96.8%）、补充 92.6%，34/34 项 0 告警 | [Codex-v3-全量34篇复核与对比报告.md](runs/codex-v3-20261122/evaluation/Codex-v3-全量34篇复核与对比报告.md) · [v3-content-summary.json](runs/codex-v3-20261122/evaluation/v3-content-summary.json) |

## 3. 论文对照与正式评估运行 (`runs/`)

| 目录 | 评估范围 | 核心入口 |
|---|---|---|
| [refinement-v4-20261215](../docs/archive/refinement-v4/refinement-v4-20261215/) | 第四轮目标精化开发 | [实施记录、逐篇基线与先导复核](../docs/archive/refinement-v4/refinement-v4-20261215/README.md) |
| [refinement-v4-pilot-20261215](../docs/archive/refinement-v4/refinement-v4-pilot-20261215/) | A/B/C 两轮先导对照 | [交互对照](../docs/archive/refinement-v4/refinement-v4-pilot-20261215/comparison.html) · [Markdown 报告](../docs/archive/refinement-v4/refinement-v4-pilot-20261215/comparison.md) |
| `runs/codex-comparison-2026-10-22/` | 初始四技能（398 目标）vs. 论文 `summarized.json`（1,600 项） | [summary.md](runs/codex-comparison-2026-10-22/summary.md) |
| `runs/codex-comparison-revised-2026-10-25/` | 第一轮修改旧版（559 目标）vs. 论文 `summarized.json`（1,600 项） | [新版与论文对比.md](runs/codex-comparison-revised-2026-10-25/新版与论文对比.md) |
| `runs/codex-evaluation-20261109/` | **最新全量正式复评**：34 篇 411 项参考、论文 RQ2 157 项同口径重评、4 个成立 AND 组核查与论文 550 对关系审计 | [final-content-summary.json](runs/codex-evaluation-20261109/full-comparison/final-content-summary.json) · [semantic-findings.md](runs/codex-evaluation-20261109/semantic-findings.md) · [报告03](../docs/03-全部34篇正式复评与最终优化结论.md) |
