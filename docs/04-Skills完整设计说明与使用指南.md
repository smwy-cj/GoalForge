# GoalForge Skills 完整设计说明与使用指南

想直接使用三个技能，可先读[用户操作指南](07-Agent与Skills用户操作指南.md)，或在[离线版](07-Agent与Skills用户操作指南.html)选择并复制对话模板。

初版日期为 2026-11-21。2026-12-18 更新目标短名、需求描述、审核和交付流程。

本文全面说明 GoalForge 当前维护的三个核心 Skill——[`goal-extraction`](../skills/goal-extraction/SKILL.md)、[`goal-model-building`](../skills/goal-model-building/SKILL.md) 与 [`model-review`](../skills/model-review/SKILL.md)——的**应用范围、核心应用能力、输入输出契约、内容撰写与发布规范**，以及**背后的核心架构设计逻辑**。

---

## 一、应用范围与使用边界

### 1.1 适用任务场景

GoalForge Skills 面向**“从非结构化需求访谈或业务文档到可核验 KAOS 目标模型”**的全流程需求工程任务，典型适用场景包括：

1. **原始资料忠实接入与目标提取**：从用户访谈记录（含多轮对话 JSON/TXT）、纯文本/Markdown、文档或转写文本中，识别受访者/利益相关方希望**达到、维持、避免或改善**的结果。
2. **目标语义核验与可追溯交付**：针对已有或新提取的目标清单，核对引文位置、识别可靠性、条件例外与反证，给出分级语义支持结论（`direct` / `inferred` / `insufficient` / `contradicted`）。
3. **KAOS 层级与多类型联系建模**：将核验通过的目标组织为支持四类独立有向联系（`specialization` / `operationalization` / `contribution` / `precedes`）与严格共同充分 AND 精化组的模型（`goalforge-kaos-2`），输出可脱离网络离线审核的 HTML、JSON、Markdown 与独立 SVG 图表。
4. **工程一致性审计、语义复核与人审闭环修订**：验证输入哈希绑定、覆盖率台账、遗漏与反例风险；接收用户在浏览页导出的分项意见包（`goalforge-simple-feedback-2`），按影响范围传播失效状态并重评受影响联系与精化组。

### 1.2 三个核心 Skill 的职责与四种调用模式

| Skill | 定位与职责 | 核心契约版本 | 入口文件 |
|---|---|---|---|
| **goal-extraction** | 资料接入与分窗、双清单提取与语义拆合、候选覆盖审计、语义支持判断编制与只读证据定位追溯 | `goalforge-extraction-3` / `goalforge-tracing-draft-1` | [SKILL.md](../skills/goal-extraction/SKILL.md) |
| **goal-model-building** | KAOS 联系发现与边界消歧、AND 共同充分精化组建模、防篡改组装/检查/冻结交付、本地审核回写服务与版本迁移/反馈重建 | `goalforge-kaos-2`（兼容 `goalforge-kaos-1`） | [SKILL.md](../skills/goal-model-building/SKILL.md) |
| **model-review** | 工程完整性与绑定检查、基于原文的独立语义复核（一目标一核心动作、覆盖告警与反例拦截）、真实反馈校验与影响路由 | `goalforge-kaos-check-2` / `goalforge-simple-feedback-2` | [SKILL.md](../skills/model-review/SKILL.md) |

其中 `goal-extraction` 显式区分**四种运行模式**：

| 调用模式 | 允许操作 | 明确禁止事项 |
|---|---|---|
| **默认提取与核验** | 生成原始候选、整理最终目标、核验支持度；发现缺口时保存新版本修订并重核，保留旧版与 ID 映射 | 不直接篡改已有原件；不把同一助手自检冒充独立评审 |
| **仅核验** | 对已有目标执行位置核验与完整语义支持评估，输出修改建议与 `partial_support` 等问题 | 不自动改写目标陈述或删除目标 |
| **反馈修订** | 仅围绕授权范围或真实人工反馈重新读取相关上下文，修订目标并重核 | 不借修订顺手全篇重写未受影响目标；不丢失未决意见 |
| **用户明确只提取** | 完成接入、捕获与候选整理，交付候选清单并标明语义核验 `not_run` | 不标为已支持；不得直接作为成立精化前提 |

### 1.3 明确的不适用边界

为保证科学诚实与工程可审计性，当前 Skills **不宣称、也不支持**以下能力：

- **不是形式化证明器**：`inspection.json` 中 `formal_proof` 保持 `not_run`，结构检查与“正常/异常场景检查”记录的是人类/模型概念层判断，不等于数学或时序逻辑证明。
- **不保证真实需求穷尽或自动产出准确度数字**：除非已知输入是业务全部范围，否则默认 `coverage.scope = provided_material`；脚本只能检查记录一致性，不能自动证明语义无遗漏或准确率提升。
- **脚本不做语义裁决或替人类批准**：Python 工具链全程零 LLM 调用，仅做哈希校验、原文精确定位、台账映射检查、环路检查与导出打包；人类最终决定权保留在 `review.status = pending` 与独立人工反馈包中，不根据自然语言对话猜测“已批准”。
- **不跨边界读取外部参考**：研究或复测生成阶段严禁读取 `development_reference`、`upstream_reference`、`baselines/` 或历史对比文档补全答案。

---

## 二、核心应用能力

对照论文 *Generative Goal Modeling* 的完整方法链路，并结合项目前两轮实证复评发现的 5 大问题，当前 Skills 具备以下 6 项核心能力：

1. **忠实资料接入与可控重叠分窗**
   - 保留原件只读，转换为 UTF-8、LF 换行的规范全文（`source.txt`），保留否定、犹豫、说话者与 Unicode 码点半开区间 `[start_char, end_char)` 坐标，禁止“先摘要再提取”。
   - 通过 `prepare_source.py` 支持以“4 轮窗口、步长 2”（或按材料调整）自动切分 `source-windows.json`，同时严格遵循 `capture_order = window_before_full_text`（先逐窗捕获，再全篇校正），防止模型一上来通读全篇并过早压缩为少数“主要改进需求”。
2. **双清单捕获、边界识别与“一目标一核心动作”语义整理**
   - 同步扫描**既有日常核心用途（维持型目标 Maintain Goals）**与**痛点/改进愿望**，明确禁止因“功能已存在”或“当前表现满意”而将其当背景排除，同时区分平台固有极限与纯闲聊背景。
   - **愿望与替代做法解耦**：愿望型目标与第三方/现状下的临时替代做法（workaround）不互判为“同条件矛盾”；忠实保留“至少/不少于 X”等开放下限，严禁自创上限闭区间。
   - 按“**一目标一核心动作及其预期结果**”拆合：有独立意图依据的不同动作拆分为不同目标并继承公共条件/证据，同时避免按“点击步骤”或机械数动词过度拆分；保留状态、维持、避免与软目标。
3. **覆盖台账审计与五类非阻塞告警（Stage 2 新增强化）**
   - 通过 `raw-candidates.json` → `extraction-ledger.json` → `check_coverage.py` 建立强哈希绑定台账，确保每个原始候选都有明确的 `keep`/`merge`/`split`/`exclude`/`uncertain` 去向与语义理由，每个最终目标都有候选来路。
   - 新增 5 项向后兼容 `warnings` 检测：
     - `window_order_deviation`（未先逐窗再全篇的偏离告警）
     - `existing_usage_review_unconfirmed`（未声明已复查既有日常用途）
     - `exclude_claims_inheritance`（标为 `exclude` 却在理由中声称“已并入/已保留/引用目标 ID”）
     - `dropped_evidence_sources`（`keep`/`merge`/`split` 后遗漏原候选 `basis` 证据来源）
     - `uninherited_context`（原候选含条件 `context`，承接目标却全部为空）
4. **定位与语义解耦的证据核验及引用绑定检查**
   - `trace_candidates.py` 对每条引文在标准全文中执行精确偏移比对（`exact`/`ambiguous`/`not_found`）与识别状态审计，并与辅助判断包 `judgments.json` 中的整句支持结论分开记录：一旦 `direct`/`inferred` 目标仍含非空 `unsupported_parts`，脚本强制将有效支持降级为 `insufficient` 并记录 `partial_support`。
   - **引用绑定防断链**：自动检查目标 `context`、`rationale` 与 `reasoning_steps` 中提及的源片段编号（支持规范 `source_id` 与无歧义短后缀），若未写入该目标的 `evidence_candidates`，在顶层 `warnings` 发出 `unlinked_referenced_source` 并在 `--review-md` 单独渲染“## 告警”。
5. **KAOS v2 多类型联系发现、严格 AND 精化与冻结交付**
   - **四类独立联系消歧**：明确区分目标之间的 `specialization`（概念特化）、`operationalization`（具体实现方式）、`contribution`（促进/阻碍贡献，非充分精化）与 `precedes`（操作时序先后），支持按类型检测有向环（允许 `contribution` 双向互助，严禁细化/具体化/时序成环），所有联系均附独立原文引文与条件/假设。
   - **零关系显式排查留证（`relation_review`）**：当多目标 v2 模型的 `relations` 为空时，强迫提供 `relation_review`（含 `checked_scope` 与非空 `reason`）；未排查即报告 `relation_stage = "unverified_empty"` 与 `zero_relations_unverified` 告警，并将 `readiness` 置为 `blocked`。
   - **严格 AND 共同充分组（`groups`）与三类反例禁令**：只有具备足够正常+异常场景检查且全部 `outcome = "supports"`、依赖联系全为 `supported` 的组才能标为 `supported/complete` 进入正式精化图；明确禁止把“检查/评估动作直接推出质量达标”、用无依据假设缩窄广义父目标，或编写与假设矛盾的 `source` 场景。
   - **目标短名与需求描述**　按[目标表述规范](../skills/goal-model-building/references/goal-presentation.md)编制 `goal-presentation.json`。图和清单采用“结果动词＋业务对象＋必要限定”，优先 8–20 字，最多 26 字。用户和业务需求分别按固定句式呈现，缺少依据的场景、价值、指标留空。审核时可查看模型原句、原文依据及待确认项。版本对比单列展示文字变化。
   - **不可变交付包与本地闭环预览**：`kaos_model.py inspect/finalize` 对全套附件做防篡改重建校验后生成 `goal-model.json`、`goal-model.md`、离线 `goal-model.html` 与两张分离 SVG（`goal-model.svg` / `goal-relations.svg`）；`serve_model.py` 提供仅绑定 `127.0.0.1`、带同源令牌校验的离线预览与审核导出写回。
6. **独立复核与反馈传播重建**
   - `model-review` 定义六类语义问题分类（语义偏差、来源与推断偏差、表达不足、候选遗漏风险、精化问题、正确/边界案例），优先从 `coverage-check.json`、`tracing.json` 与 `inspection.json` 的 `warnings` 回查原文。
   - 真实人工反馈通过 `kaos_model.py feedback` 生成 `affected_goal_ids`、`affected_relation_ids` 与 `affected_group_ids`，任何目标、联系、条件或原文改动都必须通过 `reassessments` 与 `feedback_dispositions` 重新判定，拒绝“仅更新哈希沿用旧结论”。

---

## 三、输入、输出与契约体系

### 3.1 端到端数据流与校验闭环

```mermaid
flowchart TD
    S0["原始输入 (访谈 JSON / TXT / MD / 文档)"] --> P["prepare_source.py"]
    P -->|"source.txt, source-input.json, source-windows.json"| W1["逐窗捕获与双清单扫描 (window_before_full_text)"]
    W1 -->|"raw-candidates.json (candidates-1)"| F1["全篇校正、边界整理与一目标一核心动作"]
    F1 -->|"extraction.json (extraction-3)"| L["check_coverage.py template & check"]
    L -->|"extraction-ledger.json -> coverage-check.json"| T["trace_candidates.py"]
    S0 -.->|"编制语义支持判断 (judgments.json)"| T
    T -->|"tracing.json (含 warnings) + goal-tracing-review.md"| D["kaos_model.py template -> assemble (kaos-decisions-2)"]
    D -->|"assembled/model-input.json & attachments/*"| I["kaos_model.py inspect"]
    I -->|"inspection.json"| FIN["kaos_model.py finalize --presentation … --svg"]
    D -->|"model-input.json"| GP["presentation-template，逐项编制并核对"]
    GP -->|"goal-presentation.json"| FIN
    FIN -->|"HTML、JSON、MD、SVG 与清单"| H["serve_model.py 本地审核"]
    H -->|"提交意见并保存至 reviews"| FB["review_workflow.py 准备工作副本"]
    FB -->|"依据原文修订并重新评估受影响对象"| D
    FIN -->|"新版及修改对比"| V["versions 中的待审新版本"]
```

### 3.2 核心脚本输入、输出与契约总览

> 提示：项目里还保留了早期成对关系与草案流水线的兼容脚本（如 `simple_candidates.py`、`assemble_model.py`、`reconcile_model.py`、`review_model.py`、`process_feedback.py`），供历史测试与兼容验证使用；**日常新任务一律使用下表所列当前主链路 CLI 入口**。所有生产脚本遇到已存在输出路径均**拒绝覆盖**，修订时须另存新路径。

| 所属 Skill / 阶段 | CLI 工具与命令模式 | 核心输入 | 核心输出与 Schema 版本 | 关键校验与状态含义 |
|---|---|---|---|---|
| **goal-extraction**（资料准备） | `prepare_source.py <input> <out_dir> [--canonical-text <txt>] [--window-size 4 --window-stride 2]` | 原始 TXT 或访谈源 JSON | `source.txt`、`source-input.json`、`source-windows.json`（`goalforge-source-windows-1`） | 计算规范 UTF-8 SHA-256 与全文 Unicode 半开偏移；窗口末段遇文末停止 |
| **goal-extraction**（候选与覆盖审计） | `check_coverage.py capture-template \| template \| check` | `source-input`、`source`、`windows`、`raw-candidates`、`extraction`、`extraction-ledger` | `raw-candidates.json`（`goalforge-extraction-candidates-1`）、`extraction-ledger.json`（`extraction-ledger-1`）、`coverage-check.json`（`goalforge-coverage-check-1`） | 核对文件绑定哈希、窗口重算一致、全候选处置、全篇校正记录与 5 类非阻塞 `warnings`；退出码 `0`（通过且 recorded）、`1`（通过但 partial）、`2`（结构/绑定错误） |
| **goal-extraction**（待审短清单） | `render_review.py <extraction.json> <out.md>` | `extraction.json`（`goalforge-extraction-3`） | `goal-candidates.md` | 仅提取交付或阶段性目标清点时渲染可读 Markdown |
| **goal-extraction**（证据与支持追溯） | `trace_candidates.py <extraction.json> [--judgment-template <j.json> \| <out_dir> --source <source.txt> --judgments <j.json> [--review-md]]` | `extraction.json`、`source.txt`、`judgments.json`（`goalforge-semantic-judgments-1`） | `tracing.json`（`goalforge-tracing-draft-1`）、可选 `tracing-review.md` | 校对全文引文与编码偏移，强制含 `unsupported_parts` 的正向判断降级 `insufficient`，在顶层 `warnings` 报 `unlinked_referenced_source` |
| **goal-model-building**（组装与交付） | `kaos_model.py template \| upgrade-template \| assemble \| inspect \| presentation-template \| finalize` | `extraction.json`、`judgments.json`、`source.txt`、`kaos-decisions.json`（`goalforge-kaos-decisions-2`；兼容 `-1`） | `assembled/model-input.json`、`inspection.json`（`goalforge-kaos-check-2`）、`delivery/`（`goal-model.json`、`goal-model.md`、`goal-model.html`、`goal-model.svg`、`goal-relations.svg`、`goal-presentation.json`、`manifest.json`） | `build` 校验 `relation_review` 与环路；`inspect` 强制附件哈希+全模型防篡改重建比对并汇报 `relation_stage` 与 `warnings`；`finalize` 比对最新检查报告与目标表述绑定，保留未解决问题 |
| **goal-model-building**（本地审核） | `serve_model.py <delivery_dir> --open --latest` | 模型交付目录 | 提交到当前版本的 `reviews/`，单独导出到 `exports/` | 仅监听 `127.0.0.1`，校验同源请求、令牌与模型版本 |
| **goal-model-building**（修订） | [review_workflow.py](../skills/goal-model-building/references/tools.md#本地审核与版本记录) | 已归档的提交、原文和修订后的判断 | `revisions/` 存放工作副本，首版的 `versions/` 保存各版交付和修改对比 | 旧版保留。生成后仍需人工复审 |
| **model-review**（反馈处理） | `kaos_model.py feedback <goal-model.json> <feedback.json> <out_dir>` | `goal-model.json`、`review-feedback.json`（`goalforge-simple-feedback-2`） | `revision-request.json`（`goalforge-kaos-revision-request-2`）与待办意见副本 | 传播受影响目标/联系/组依赖，供 `assemble --previous ... --feedback ...` 重建下一修订版 |
| **工程发布** | `scripts/release_skills.py build \| verify \| install \| verify-installed` | `skills/` | 版本化发布压缩包、清单哈希、`.agents/skills/` 目标安装副本 | 校验发布清单中的受管文件哈希与核心模块可导入性，拒绝越权路径与静默覆盖 |

### 3.3 面向用户交付物 vs. 助手内部审计附件

- **面向最终用户的核心可读交付物**：仅提取模式下交 `goal-candidates.md`；完整建模交 `delivery/` 下的 `goal-model.html`（核心交互审阅入口）、`goal-model.md`（短说明）、`goal-model.json`（模型数据）、`goal-presentation.json`（目标短名、需求描述与审核要素）与两份 `.svg` 图，以及必要的待确认问题清单和人审导出回执。
- **由助手/系统维护的契约与审计中间件**：`prepared/*`、`raw-candidates.json`、`extraction-ledger.json`、`coverage-check.json`、`judgments.json`、`tracing/*`、`kaos-decisions.json`、`assembled/*`、`inspection.json`、`manifest.json`。其中 `coverage-check.json` 单独存放提取过程审计，当前建模组装器不读取它，但在交付/复核报告中须如实引用其状态与告警。

---

## 四、Skills 内容如何撰写与维护

GoalForge 的每个 Skill 严格按照开源 Agent Skills 规范组织，遵循**单一维护源 + 分层渐进披露 + 规则脚本互补**的编写方法：

### 4.1 目录解剖与分层分工

```text
skills/<skill-name>/
├── SKILL.md          # 唯一主入口（YAML frontmatter + 模式路由 + 端到端精简流程 + 工具索引）
├── references/       # 按职责拆分的规范、境界规则与 JSON Schema 契约（由 SKILL.md 按需引用）
├── scripts/          # 确定性 Python CLI 工具（只读校验/模板生成/确定性构图与导出；零模型调用）
└── assets/           # 离线交互预览所需的静态前端资源（如 viewer.html / review-core.js）
```

### 4.2 各层编写规范（How to Author）

1. **YAML Frontmatter 与 `SKILL.md`（控制上下文窗口成本）**：
   - Frontmatter 只写 `name` 与精准触发条件 `description`（一句话讲清输入、能力、核验机制与交付物）。
   - `SKILL.md` 保持精练（当前三个核心 `SKILL.md` 均控制在 25–35 行以内），**只放角色定位、调用模式表、端到端主步骤顺序、关键红线与引用链接**；把具体字段定义和复杂边缘规则下沉到 `references/`，实现“需要写台账时才读 `coverage-contract.md`，需要核验边界才读 `goal-boundaries.md`”的渐进式披露。
2. **`references/` 规范文档撰写要点**：
   - **契约与规则分离**：例如 `goal-boundaries.md` / `extraction-strategy.md` / `evidence-rules.md` 讲语义判断与提取策略；`output-contract.md` / `coverage-contract.md` / `tracing-contract.md` 讲精确字段、枚举值与状态迁移，避免一份文档又讲业务启发式又堆字段名。
   - **正反例并重，但严禁污染基准**：规则必须能独立操作（例如“先逐窗再全篇”“愿望与替代做法不互判矛盾”“下限不自创闭区间”“检查动作不保证质量达标”）。**所有示例一律采用虚构的合成场景与抽象表达，绝对禁止把真实语料编号（如某份具体 `DOCxxx` 的特定题干）或基准标准答案写入 `skills/`**，防止规则库过拟合特定评测集或泄露答案。
   - **正交与不静默扩表原则**：禁止在规范中临时发明契约之外的新字段（如擅自加 `kind`、`atomicity`、`mandatory`），所有扩展先明确契约版本、绑定哈希与测试覆盖。
3. **`scripts/` 校验脚本撰写要点**：
   - **职责划界**：脚本负责**防止模型“自我感觉良好”**（例如忘记做 `full_context_review`、篡改引文、忽略旧版失效依赖、在 `direct` 里掩盖 `unsupported_parts`、多目标模型却空置 `relations` 不加排查），但**绝不替模型或用户硬编码自然语言分类器或语义打分器**。
   - **幂等只读与拒绝覆盖**：输入路径只读打开，UTF-8-SIG 容错读取、UTF-8 紧凑输出；任何已有输出路径拒绝直接覆盖，迫使修订过程留下可对比版本轨迹。
   - **向后兼容的告警设计**：当增强对已交付模型的审计能力（例如 Stage 2 新增 `warnings` 与 `unlinked_referenced_source`）时，绝不能破坏已有冻结产物结构一致性校验（例如不应擅自往 `traces[*].issues` 或旧契约必填字段强插数据导致历史模型的 `inspect` 防篡改重算失败），而是挂载到非破坏性的顶层 `warnings` 或可追踪新状态（如 `relation_stage`）。

### 4.3 维护路径、打包同步与工程回归红线

- **唯一编辑源**：所有修改必须在仓库根目录 [`skills/`](../skills) 下完成，**禁止直接手改 `.agents/skills/` 副本**。
- **确定性同步发布**：改完 `skills/` 后，必须通过 [`scripts/release_skills.py`](../scripts/release_skills.py) 执行 `build` -> 替换 `.agents/skills/` 旧目录 -> `install` -> `verify-installed`，确保 `skills/` 与 `.agents/skills/` 在排除 `__pycache__` 后保持全部受管文件逐字节完全一致（`identical: True`）。
- **双端回归与兼容抽查**：每次修改规则或脚本后，必须配套新增或更新 [`tests/`](../tests) 回归用例（用合成夹具测试正例与边界异常），跑通全量 **126 项 Python 单元测试 + 13 项 JavaScript 交互测试**，并对历史已冻结模型抽查 `kaos_model.py inspect` 验证向后兼容性。

---

## 五、为何这样设计（核心架构决策与演进逻辑）

GoalForge 当前的 Skills 结构不是凭空拍脑袋设计出来的，而是先后经历 **v0（初始四技能）→ v1（一轮合并与语义加固）→ v2（二轮分窗捕获+KAOS 联系层）→ v3（Stage 2 基于 34 篇实证复评与全过程追踪的 5 大病灶定点修补）** 四轮实证演化逐步收敛的结果。核心设计动因如下：

1. **为什么把最初四个 Skill 合并为三个（将 `goal-tracing` 迁入 `goal-extraction`）？**
   - 在 v0 阶段，提取和追溯是两个独立入口，导致提取改写目标后容易忘记重核或沿用旧支持结论；把追溯工具和语义判断规范收口进 `goal-extraction` 后，“改目标即重建模板、重新核验”成为同一闭环，外部入口由 4 个缩减为更清晰的“提取与核验 → 建模与交付 → 独立复核与反馈”。
2. **为什么让 LLM 负责语义判断、用 Python 脚本死守绑定与一致性，而不是全靠 Prompt 或全靠代码？**
   - 纯 Prompt 约束极易在大模型长上下文执行中发生流程跳步（例如报告 `DOC003:P01` 曾发现大模型先通读全文再回头按全文记忆补写“伪窗口候选”）、条件丢失、空置关系或改了目标不改支持理由。
   - 反过来，如果 Python 脚本用关键词或句法规则“帮大模型打语义标签”，又会重蹈脆弱启发式的覆辙。因此把边界划成“**语义判断全归大模型并在 JSON 写明理由与引文；结构约束、精确引文切片匹配、哈希绑定、版本重算、环路与反例检查全归确定性脚本**”。
3. **为什么采用“4 轮/步长 2 重叠分窗 + 全篇校正 + 覆盖台账”，而不是论文里的直接聚类摘要？**
   - 论文公开流程通过全篇/局部提取后再做摘要合并，往往把多个具体条件、方式与动作压平，导致细节损失（同口径复评中论文 RQ2 机器条目完整对应率仅 41.8%，低于三轮迭代前的 v1/v2）。
   - 但实证中也发现，单纯“加上分窗说明”如果没有过程留证，模型仍会在 v2 中出现 `DOC004`（run01 仅 4/20）、`DOC009`（run01 0/6）、`DOC029` 把日常既有核心用途当背景滤掉的惨重回退，或在合并候选时把 `context`/来源证据丢掉（`DOC003:S03/S04/S08`）。因此用 `raw-candidates` 保存未压缩的原始捕获，再用 `extraction-ledger` 配合 Stage 2 的 5 类自动化覆盖告警与双清单规则，把“不能丢老用途、合并必须继承证据与条件、不能用 exclude 伪装合并”变成机器可查项。
4. **为什么要区分 `relations` 独立联系层与 `groups` 精化组（升级到 `kaos-2`）并强制 `relation_review`？**
   - 论文与早期的 v0 模型把贡献（`contribution`）、具体实现（`operationalization`）、时序前后（`precedes`）全部混成模糊的 `related` 或伪精化边（如把单一“持续降雨更新”当成完整“极端天气告警”的充分精化）。
   - v2 引入 `relations` 独立层和严格 `normal + exception` 场景共同充分检查后，确实拦截了乱立精化边的问题，却也引发另一个极端：大模型若未完成或懒得排查联系，会把 `relations` 留空且模型依然显示可审阅。因此在 Stage 2 强制新增 `relation_review` 与 `relation_stage`（未排查零关系自动置 `blocked`），并针对 `DOC015` 复核发现的“用检查动作推质量达标”“用假设缩小父目标”补充反例禁令。
5. **为什么 Stage 2 坚持把 `unlinked_referenced_source` 和 `zero_relations_unverified` 放在 `warnings` / `relation_stage` 里保持向后兼容？**
   - 工程上 `kaos_model.py inspect` 会使用附带的原始 `extraction.json` + `judgments.json` + `source.txt` 从头重跑 `trace()` 和 `build()`，并逐字段核对 `rebuilt == model` 来防止篡改。如果在 Stage 2 中直接改动 `trace()` 的 `issues` 返回字段或改变旧模型结构，所有 Stage 2 之前生成并冻结的历史模型（例如 `DOC004/run02`）在重新核验时都会被直接判定“模型被篡改”而崩溃。把新增检测放进 `tracing.json` / `coverage-check.json` / `inspection.json` 的顶层 `warnings` 与状态字段后，历史资产既能零报错通过防篡改检验，又能立刻被新版诊断规则扫描出原有瑕疵。
6. **为什么严格要求生成隔离与“允许空集合 / 保留 `uncertain` / 人类在环”？**
   - 任何以基准答案反推的规则修补都会制造虚高的内部评测分数，因此不仅测试夹具全量采用合成数据，`skills/` 文案也禁用真实 `DOCxxx` 特例与答案提示。
   - 同时，原始访谈材料常含大量含糊偏好或无法独立证实的要求（如缺乏依据的技术能力扩展、采访者引导发问）。允许空输出、允许 `proposed`/`uncertain` 与 `partial` 长期可见，而非为了追求“好看的高覆盖率或满屏成立组”把猜测写成事实，是 GoalForge 将“可信需求工程交付”置于单纯追求生成数量之上的根本取舍。

---

## 六、延伸参考文档

- 项目全局与三轮历史演进：[01-项目全过程记录.md](01-项目全过程记录.md)
- v0 / v1 / v2 与论文对比及 5 大病灶诊断详情：[02-论文结果对比与Skills两轮修改总结.md](02-论文结果对比与Skills两轮修改总结.md)
- 全部 34 篇正式复评基准结论：[03-全部34篇正式复评与最终优化结论.md](03-全部34篇正式复评与最终优化结论.md)
- 论文 11 个 Notebook 与三技能 18 步静态机制核对：[01-全过程对照.md](../research/paper-skills-workflow/01-全过程对照.md)
