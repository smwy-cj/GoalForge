# 执行协议（生成内容前冻结）

- run_dir: `D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01`
- protocol_frozen_at: 2026-11-16T20:36:00+09:00（本地时钟；机器时区 +09:00，与提示注入的 GMT+8 相差 1 小时，两者记录同一时刻）
- 本文件在生成任何候选/目标之前写成，之后不再改写；后续变更只追加到 `logs/deviations.md`。

## 1. 任务范围

单篇 DOC003，一次主流程，三个技能按 extraction → model-building → review 顺序执行。
不运行其他文档，不复用历史结果，不复现论文实验，不判断两种方法优劣。
目标数、联系数、精化组数不设预期值；不宣称严格预算受控实验。

## 2. 输入与技能版本

业务输入（唯一）：

| 文件 | SHA-256 |
|---|---|
| `datasets/processed/goalforge-v1/source/DOC003.json` | 见 `versions/manifest.json` |
| `datasets/processed/goalforge-v1/source/DOC003.txt` | `3032b7ea3172c5caf65b213b02082dc97c1a99d5a9bf23baafeb27d45937f39e` |

技能入口核对（冻结副本，非工作副本）：

| 技能 | SKILL.md `name` | 是否符合预期入口 |
|---|---|---|
| `skills/goal-extraction/` | `goal-extraction` | 是，输出契约 schema `goalforge-extraction-3` |
| `skills/goal-model-building/` | `goal-model-building` | 是，默认模型契约 `goalforge-kaos-2` |
| `skills/model-review/` | `model-review` | 是，检查契约 `goalforge-kaos-check-2` |

结论：三个技能即预期的 extraction-3 / kaos-2 入口，无目录差异需要记录。
逐文件哈希与副本路径见 `versions/manifest.json`（49 条：2 输入 + 47 技能文件）。

所有脚本调用一律使用 `RUN/versions/skills/...` 下的冻结副本，不使用 `skills/` 工作副本。

## 3. 执行者与环境

- 执行者：单一助手会话（WorkBuddy 桌面会话，本会话为新建会话）。
- 平台：Windows，bash (Git Bash)，Python 3（`python`）。
- 底层模型标识：会话运行时声明 `DeepSeek-V4.1-Flash`。该标识来自平台注入的会话说明，不是 API 响应字段，observability=limited；不用产品名 WorkBuddy 替代底层模型名。
- 温度：unknown（会话内不可观察、不可设置）。
- token 用量：unknown（无 usage 回执）。
- 费用：unknown（无计费回执）。
- 模型请求计数：unknown。窗口数、脚本调用数、pass 数均不冒充模型请求数。

## 4. 已知上下文来源（运行环境自动加载）

| 来源 | 内容 | 是否影响执行 | 处理 |
|---|---|---|---|
| 会话系统指令（身份/风格/工具使用规范） | 语气、称呼“山抹微云”、中文回答、工具选择规则 | 影响表述风格，不影响提取语义 | 已登记；不构成案例答案 |
| `SOUL.md` / `IDENTITY.md` / `USER.md`（自动注入） | 人格与用户偏好 | 不影响 DOC003 语义判断 | 已登记 |
| 项目文件树快照（project_layout） | 仅目录名与文件计数 | 不含目标内容 | 已登记 |
| 本任务书 `02-WorkBuddy单篇全过程追踪提示词.md` | 允许读取 | 定义流程 | 已登记 |

未发现任何包含 DOC003 案例答案的自动注入内容。污染状态：**clean**（截至协议冻结时）。若后续误读答案，将立即在 `logs/deviations.md` 登记 contamination 并停止声称清洁生成。

## 5. 读取白名单与黑名单

允许：本任务书、`inputs/DOC003.json`、`inputs/DOC003.txt`、`RUN/versions/skills/` 下三个技能及其依赖、`RUN/` 内本次产物。

禁止：论文代码与论文产物、`datasets/baselines`、`datasets/benchmarks`、`development_reference`、`upstream_reference`、`extra/` 下历史运行/输出/评审、其他 DOC 输入、`paper-skills-workflow` 下 01 对照文档与代码索引、项目已有总结（含根目录 `论文结果对比与Skills 两轮修改总结.md`、`全过程记录.md`）、含本案例答案的记忆。

不做全仓库目标内容搜索，不联网查案例答案，不调用 `trace`/知识库检索获取案例答案。

## 6. 窗口参数

- `--window-size 4 --window-stride 2`，单位为 turn（DOC003 全部 163 轮均有原轮次定位，`unit=turn`）。
- 完整基础捕获（initial pass 覆盖全部窗口）后，再做全篇校正（`full_context_review`）。
- 不强制每窗另开模型调用；按明确小批次连续读取并在批次完成时保存候选增量，`context=shared`。
- 允许批次重叠，不假装每窗独立调用。

## 7. 预算与停止条件

- 预算：一次完整主轮（A–I）+ 至多两轮局部修复。修复属于同次运行，不计为独立重复实验。
- 局部修复仅修正定位到的引用/记录/经原文重新判断的对象；不为通过而删除有依据目标或改状态凑通过。
- 无新证据的语义疑点保持未决，不循环重判。
- 完整性检查失败：保留失败现场与报错；预算耗尽仍失败则交付实际部分与阻碍，不伪造 `passed`。
- 达到预算、完成预定轮次或连续补查无新有据意图时停止。

## 8. 阶段产物路径（预先声明）

| 阶段 | 目录 | 主要产物 |
|---|---|---|
| A 忠实源文与窗口 | `stageA_source/` | source.txt、source-input.json、source-windows.json |
| B 局部候选捕获 | `stageB_capture/` | window-batch-*.json、raw-candidates-v01.json、raw-candidates.json |
| C 全篇校正与覆盖 | `stageC_extraction/` | full-context-review.md、raw-candidates-v02.json、extraction.json、extraction-ledger.json、coverage-check.json |
| D 证据核验 | `stageD_judgments/` | judgments-template.json、judgments.json、tracing/tracing.json |
| E 联系发现 | `stageE_relations/` | relations-v01.json、relations-notes.md |
| F 精化组 | `stageF_refinement/` | refinement-groups-v01.json、kaos-decisions.json |
| G 首次组装与检查 | `stageG_assemble/` | assembled/、inspection.json |
| H 语义自检与修订 | `stageH_review/` | self-review.md、修订版文件 |
| I 最终交付 | `stageI_delivery/` | HTML/JSON/MD/SVG/manifest |
| 追踪 | `trace/` | lineage.jsonl、逐项追踪.md、阶段总表.md |
| 日志 | `logs/` | events.jsonl、commands.jsonl、model-activity.jsonl、deviations.md |

## 9. 记录规则

- 所有时间戳来自实际时钟（`datetime.now()`），不做回溯填写。
- 事件、命令、模型活动分别写入 `logs/events.jsonl`、`logs/commands.jsonl`、`logs/model-activity.jsonl`。
- 助手自编辅助脚本保存在 `RUN/work/`，说明其生成内容；辅助脚本不补语义判断。
- 最终文件可汇总已有记录，但不把最终目标倒写成早期候选。
- 未执行分支（独立语义审查、形式证明、人工反馈）保持 `not_run` / `pending`，不虚报。
