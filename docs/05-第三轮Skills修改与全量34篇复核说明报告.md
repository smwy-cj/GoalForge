# 第三轮 Skills 修改与全量 34 篇复核说明报告

报告日期：2026-11-24。适用范围：记录 **Stage 2（第三轮 Skills 精准修改，`v2 → v3`）** 的全部规则与脚本改动，以及随后完成的 **4 篇盲态试跑** 与 **Codex 全量 34 篇（`DOC003`–`DOC036`）盲态生成 + 独立复核** 的系统结果与下一轮优化建议。

---

## 一、摘要与核心结论

本次工作围绕上一轮全量复评与 DOC003 显微镜追踪诊断出的 **5 大核心病灶**（见 [02-论文结果对比与Skills两轮修改总结](02-论文结果对比与Skills两轮修改总结.md#64-全过程对照与-doc003-单篇追踪揭示的-5-大核心病灶)），对三套正式 Skill 的 **15 个规范与脚本文件** 实施定向加固（同步为 44 文件正式版，新增 3 组回归测试，全量 **126 Python + 13 JS** 测试通过），随后先后开展 4 篇难点样本盲跑与 Codex 全量 34 篇盲跑，并完成了独立工程重验与 **411 项人工参考全量同口径对照**。

**核心结论如下**：

1. **工程可靠性与盲态合规达到 100%**：Codex 全量 34 篇交付中，`340/340` 交付清单文件哈希、`34/34` 原始 `source.txt` 哈希全部匹配；覆盖、追溯与模型检查告警逐份均为 **`0 / 0 / 0`**；34 个 `work/` 目录防污染扫描 **0 命中**；`33 reviewable / 1 blocked`，其中唯一 `blocked`（`DOC036:G032` 匿名发帖）经原文回查确属捆绑式引导提问，保留 `insufficient` 堪称规范典范。
2. **内容完整性首次在全部口径上全面超越论文、`v2` 与 `v1` 旧版，且无边界注水**：
   - **论文 RQ2 15 篇（249 项人工 G/A）**：`codex-v3` 完整对应率达 **`83.1%`（207/249）**，较论文 RQ2 重评（`41.8%`）高 **+41.3 个百分点**，较 `v2` 均值（`74.2%`）高 **+8.9 个百分点**，较 `v1` 旧版（`77.5%`）高 **+5.6 个百分点**；其中 `supported` 子集达 **`113/113`（100.0%）**、`supported+qualified` 有效子集达 **`96.8%`（151/156）**，同时 `overstated`、`unsupported_part`、`historical` 合计 27 项保持 **0 项虚高**。
   - **补充 19 篇（162 项人工 Goals）**：完整对应率达 **`92.6%`（150/162）**，彻底收复 `v2` 均值（`81.7%`）丢失日常既有用途造成的 `-9.7` 个百分点回退，并超过 `v1` 旧版（`91.4%`）。
   - **五大病灶全量闭环**：`DOC004`（4→17/20）、`DOC009`（0→6/6）、`DOC029`（4→10/12）、`DOC016`（6.7→9/10）与 `DOC020` 彻底摆脱既有核心用途塌陷；`DOC015`（`SEM-001`）与 `DOC011`（`SEM-002`）伪充分 AND 组被正面拦截；4 篇同技能跨引擎盲跑（Antigravity vs. Codex）内容得分完全一致（均为 **53/61 = 86.9%**）。
3. **同步识别出下一阶段（v3.1）必须治理的四类新隐患**：目标总量翻倍至 **1,245 个（篇均 36.6，约 `v2` 的 2 倍）** 带来了一定程度的**微步骤过拆与非目标升格**（相对 `v1` 多出的 `+14` 项 RQ2 完整分中 `+11` 项来自 `background` 类）；全库存在 **`27.3%`（340/1,245）非否定图孤立节点**、**`17.2%`（16/93）退化单子 AND 组**、至少 8 组 OR/前置混入 AND 组、`0/93` 成立组引发的精化图空置张力，以及跨文档 `inferred` 判准漂移（`0%`–`85.7%`）与局部 `actor`-主谓错配。

---

## 二、第三轮 Skills 修改说明（Stage 2：`v2 → v3`）

### 2.1 修改目标与 5 大病灶映射

上一轮 [34 篇正式复评](03-全部34篇正式复评与最终优化结论.md) 与 [DOC003 全过程核查](../research/paper-skills-workflow/03-DOC003-WorkBuddy全过程核查.md) 表明，`v2` 虽补齐了分窗与独立联系框架，却在实测中出现 5 类高频失误。本轮不推倒既有 `extraction-3` / `kaos-2` 契约，而是按“**规则明晰 + 确定性脚本告警 + 100% 向后兼容**”原则，精准修改了 `skills/` 下 **15 个文件**：

| 针对病灶 | 修改文件 | 规范与脚本核心改动 |
|---|---|---|
| **病灶 1：既有核心用途（Maintain Goals）被当背景排除** | [goal-boundaries.md](../skills/goal-extraction/references/goal-boundaries.md)<br>[extraction-strategy.md](../skills/goal-extraction/references/extraction-strategy.md)<br>[check_coverage.py](../skills/goal-extraction/scripts/check_coverage.py) | • 增补 4 条硬规则与 3 个合成边界例：明确区分**应保留的既有日常核心用途**、平台固有能力限制与纯闲聊背景，禁止因功能已存在而排除<br>• 要求逐窗捕获与全篇校正同步扫描“既有核心用途 + 痛点改进”双清单<br>• 在 `full_context_review` 新增 `existing_usage_checked` 布尔字段，未确认时脚本发出 `existing_usage_review_unconfirmed` 告警 |
| **病灶 2：合并/排除声称继承但条件与证据丢失** | [extraction-strategy.md](../skills/goal-extraction/references/extraction-strategy.md)<br>[evidence-rules.md](../skills/goal-extraction/references/evidence-rules.md)<br>[coverage-contract.md](../skills/goal-extraction/references/coverage-contract.md)<br>[tracing-contract.md](../skills/goal-extraction/references/tracing-contract.md)<br>[check_coverage.py](../skills/goal-extraction/scripts/check_coverage.py)<br>[trace_candidates.py](../skills/goal-extraction/scripts/trace_candidates.py) | • 禁止对实际被承接的候选标 `exclude`；要求 `merge`/`split` 将基线证据与条件落入承接目标<br>• `check_coverage.py` 新增 3 项继承告警：`exclude_claims_inheritance`、`dropped_evidence_sources`、`uninherited_context`<br>• `trace_candidates.py` 新增 `build_source_ref_map()`，当 `context`/`rationale`/`reasoning_steps` 提及未写入 `evidence_candidates` 的源片段时，在顶层 `warnings` 报 `unlinked_referenced_source` 并在 `--review-md` 渲染 `## 告警` |
| **病灶 3：愿望与替代做法误判冲突 & 下限封闭** | [goal-boundaries.md](../skills/goal-extraction/references/goal-boundaries.md)<br>[evidence-rules.md](../skills/goal-extraction/references/evidence-rules.md)<br>[goal-extraction/SKILL.md](../skills/goal-extraction/SKILL.md) | • 明确愿望型目标与第三方/现状受限下的当前替代做法（workaround）属于不同成立条件，不互判为矛盾<br>• 要求忠实保留 `at least` 等开放下限，将凭空引入的封闭上限直接计入 `unsupported_parts`<br>• 明确区分动作执行者 `actor` 与受益人 |
| **病灶 4：绕过先分窗后全篇顺序** | [extraction-strategy.md](../skills/goal-extraction/references/extraction-strategy.md)<br>[coverage-contract.md](../skills/goal-extraction/references/coverage-contract.md)<br>[check_coverage.py](../skills/goal-extraction/scripts/check_coverage.py) | • 在 `extraction-ledger.json` 的 `run` 新增 `capture_order`（`window_before_full_text` / `full_text_before_window` / `full_document` / `unknown`），偏离时发出 `window_order_deviation` 告警，非法取值结构报错 |
| **病灶 5：联系边界模糊、零关系过检与伪充分 AND 组** | [relation-discovery.md](../skills/goal-model-building/references/relation-discovery.md)<br>[modeling-rules.md](../skills/goal-model-building/references/modeling-rules.md)<br>[output-contract.md](../skills/goal-model-building/references/output-contract.md)<br>[goal-model-building/SKILL.md](../skills/goal-model-building/SKILL.md)<br>[kaos_model.py](../skills/goal-model-building/scripts/kaos_model.py)<br>[model-review/SKILL.md](../skills/model-review/SKILL.md)<br>[semantic-review.md](../skills/model-review/references/semantic-review.md) | • 增加四类有向联系边界消歧条款与 `relation_review` 零关系排查留证契约<br>• 增加 3 条 AND 反例禁令：拦截“仅检查/评估动作直接推出质量达标”、禁止借无依据 `assumptions` 缩窄广义父目标、`source` 场景须有不与假设矛盾的 `evidence_ids`<br>• `kaos_model.py inspect()` 汇总 `unlinked_referenced_source` 与 `relation_stage`（`recorded` / `migration_pending` / `unverified_empty`）；多目标而 `relations=[]` 且缺 `checked_no_relations` 留证时发出 `zero_relations_unverified` 并将 `readiness` 置为 `blocked` |

### 2.2 关键架构约束：顶层 `warnings` 保障历史模型 100% 向后兼容

修改验证期间，对历史冻结模型 `DOC004/run02` 抽查 `kaos_model.py inspect` 时曾发现：若把新检测出的 `unlinked_referenced_source` 写入 `traces[*].issues`，会导致 `kaos_model.inspect()` 防篡改重建比对（`model['issues'] == rebuilt['issues']`）误报历史模型被篡改。因此最终统一采用**顶层非破坏性 `warnings` 架构**：
- `coverage-check.json`、`tracing.json` 与 `inspection.json` 三套脚本全部通过顶层 `warnings` 输出 Stage 2 新增审计提醒，保持既有 `traces` 与 `model['issues']` 字节级兼容。
- 实测历史冻结产物验证结果：
  - `DOC023/run01`：`structure="passed"`, `relation_stage="recorded"`, `readiness="reviewable"`, `warnings=[]`；
  - `DOC004/run02`：`structure="passed"`, `relation_stage="unverified_empty"`, `readiness="blocked"`，在不触发防篡改误报的前提下精准检出 4 条 `unlinked_referenced_source` + 1 条 `zero_relations_unverified`。

### 2.3 同步发布与工程回归验收

- **分发同步**：经 [release_skills.py](../scripts/release_skills.py) 重建并安装至 `.agents/skills/`，**44 个正式文件逐字节完全一致**（`manifest_sha256: 85b31fab89db723411f8fbcc7a93e2dcf24a2f8e09b94120f0e0f3b1988a0992`），且 `skills/` 内未写入任何 `DOCxxx` 基准答案。
- **回归测试**：在 [test_extraction_coverage.py](../tests/test_extraction_coverage.py)、[test_evidence_trace.py](../tests/test_evidence_trace.py) 与 [test_kaos_relations.py](../tests/test_kaos_relations.py) 新增 3 组定向回归用例；最终全量测试 **126 / 126 Python 单元测试** 与 **13 / 13 JavaScript 交互测试** 全部通过。
- **配套说明文档**：同步新增 [04-Skills完整设计说明与使用指南.md](04-Skills完整设计说明与使用指南.md)，完整梳理三技能的应用范围、能力、契约、撰写规范与架构设计动因。

---

## 三、盲态实验执行与全量工程核验结果

### 3.1 两步盲态验证设计

1. **先导 4 篇盲跑（2026-11-21）**：选取覆盖 5 大病灶的 4 篇代表性难点文档（`DOC003`、`DOC004`、`DOC009`、`DOC015`）在严格盲区隔离下先行验证，4 篇全部 0 告警通过，参考得分达 **53/61（86.9%）**，详参 [Stage3-复测与前后对比报告](../research/runs/stage3-v3-20261121/Stage3-复测与前后对比报告.md)。
2. **Codex 全量 34 篇盲跑与独立复核（2026-11-22—24）**：使用同一版 44 文件 `.agents/skills/` 由 Codex 对全部 34 篇（`DOC003`–`DOC036`）逐篇完成盲态端到端生成（落盘于 `research/runs/codex-v3-20261122/`），随后由独立复核流程完成全量工程重验、防污染扫描与 411 项同口径语义评估（详参 [Codex-v3-全量34篇复核与对比报告](../research/runs/codex-v3-20261122/evaluation/Codex-v3-全量34篇复核与对比报告.md)）。

### 3.2 全量 34 篇独立工程重验摘要

| 核验项 | 独立重验实测值 | 说明 |
|---|---|---|
| 交付文档与文件哈希 | **34 / 34 篇，340 / 340 文件匹配** | 全部 `manifest.json` 字节哈希与原始数据集 `source.txt` 哈希 100% 吻合 |
| 源段 / 窗口 / 候选规模 | **2,692 源段 / 1,319 窗口 / 1,635 → 1,659 候选** | 14 篇在全篇校正阶段净增 `+24` 条候选；处置分布 `keep:1,038 / merge:391 / split:151 / exclude:66 / uncertain:13` |
| 模型产出规模 | **1,245 目标 / 843 联系 / 93 精化组** | 目标支持标签：`direct:854`、`inferred:390`、`insufficient:1`；联系状态：`supported:714`、`proposed:73`、`rejected:56`；联系类型：`contribution:334`、`operationalization:244`、`precedes:177`、`specialization:88` |
| 过程合规与三项告警 | **`capture_order`: 34/34；`existing_usage_checked`: 34/34；告警 `0 / 0 / 0`** | 覆盖 `passed/recorded`、追溯 `completed`、模型检查 `passed`、`relation_stage="recorded"` 全员通过；`DOC026`/`DOC027` 保留初版失败台账与 v2 修复留痕 |
| 交付就绪状态与盲态隔离 | **33 `reviewable` / 1 `blocked`；防污染 0 命中** | 唯一 `blocked` 为 `DOC036:G032`（匿名发帖，原文 `T071–T072` 属捆绑诱导发问，保留 `insufficient` 完全合理）；全部 34 个 `work/` 目录未检出参考数据关键词 |

---

## 四、全量 34 篇（411 项参考）同口径对比与病灶闭环效果

### 4.1 四代版本全景数据对比

| 对比维度 | 论文公开产物 (`study1` / RQ2) | `v0` 初始四技能 (`output`) | `v1` 一轮修改 (`output1`) | `v2` 二轮修改（3 次平均 / 最优次） | **`v3` Codex 全量 34 篇** |
|---|---:|---:|---:|---:|---:|
| 目标总数（篇均） | 1,600 (47.1) / RQ2: 157 | 398 (11.7) | 559 (16.4) | 633.7 (18.6) | **1,245 (36.6)** |
| 独立联系数（篇均） | 不分独立层 | 342 `related` | 无独立层 | 226.3 (6.7) | **843 (24.8)**（含 56 `rejected`） |
| 精化组数（成立组） | 340 张图二元边 | 5 条二元边 | 44 组（3 成立） | 24.0 组（总 4 成立，仅 1 组可接受） | **93 组（0 成立，0 伪充分）** |
| **RQ2 全部 15 篇（249 项）** | **41.8%** (104) | — | **77.5%** (193) | **74.2%** (184.7) / 最优 77.9% (194) | **83.1% (`207/249`)** |
| ↳ RQ2 人工目标 G（127 项） | 46.5% (59) | — | 87.4% (111) | 82.4% (104.7) / 最优 84.3% (107) | **89.0% (`113/127`)** |
| ↳ RQ2 人工动作 A（122 项） | 36.9% (45) | — | 67.2% (82) | 65.6% (80.0) / 最优 71.3% (87) | **77.0% (`94/122`)** |
| **RQ2 有效子集（156 项 `supported+qualified`）** | **50.0%** (78) | — | **94.9%** (148) | **90.2%** (140.7) / 最优 92.3% (144) | **96.8% (`151/156`)** |
| **RQ2 去重复与历史（234 项）** | 40.6% (95) | — | 77.4% (181) | 74.1% (173.3) / 最优 77.8% (182) | **83.3% (`195/234`)** |
| **补充 19 篇 Goals（162 项）** | — | — | **91.4%** (148) | **81.7%** (132.3) / 最优 84.0% (136) | **92.6% (`150/162`)** |

### 4.2 收益结构拆解：真提升 vs. 背景细化扩张

按 RQ2 7 类参考资格拆解，可清晰看到 `codex-v3` 相对 `v1` 旧版净增 `+14` 项完整对应的真实构成：
- **有效需求端实现高质量补齐**：`supported` 达 **`113/113`（100.0%）**（较 `v2` 均值 +5、较 `v1` +1）；`qualified` 达 **`38/43`（88.4%）**（较 `v2` 均值 +5.3、较 `v1` +2）；
- **边界约束端零注水**：`overstated`（0/13 满分，全守 1 分）、`unsupported_part`（0/12 满分）、`historical`（0/2 满分）全部 **0 项虚高**；全 411 项仅 10 项得 0 分，其中 8 项为合理拒收无据/历史/重复参考；
- **增量主来源位于 `background` 细化**：`background` 类（53 项）由 `v1` 的 33 项升至 **44 项（+11 项，占总增量 +14 的 78.6%）**。这说明规则改进一方面彻底稳住了有效需求召回，另一方面也因动作拆得更细而将更多界面步骤与使用背景吸纳为独立目标。

### 4.3 五大病灶修复闭环与跨引擎稳定性

| 病灶 | 修改前典型表现（`v2`） | 本轮 `v3` 全量 34 篇实测结果 | 闭环判定 |
|---|---|---|---|
| **1. 日常核心用途丢失** | `DOC004 run01` 4/20、`DOC009 run01` 0/6、`DOC029 run01` 4/12、`DOC016` 6.7/10、`DOC020` 漏未读筛读 | `DOC004` **17/20**、`DOC009` **6/6**、`DOC029` **10/12**、`DOC016` **9/10**、`DOC020` **5/5**（全补回 `SEM-005`），全库 34 篇无一出现塌陷 | **全面修复** |
| **2. 继承丢失与引用断链** | `DOC003:S03/S04/S08` 处置声称继承但目标丢条件/轮次；`DOC004 run02` 4 条未绑定引用 | 全库 34 篇 102 次工程审计中，继承告警与 `unlinked_referenced_source` 均为 **0**；仅余 1 处语义漏承接（`DOC034:H17` 工作动力滞留在 `rationale`） | **基本闭环** |
| **3. 愿望/替代做法误冲突 & 下限封闭** | `DOC003:S01` 卡片愿望与回源误判冲突；`S02` `at least 1.5x` 被封成 `1.5–2x` | 全库广泛实现愿望与绕行分条件并存（`DOC003`/`DOC009`/`DOC016`/`DOC026`/`DOC028`/`DOC029`/`DOC035`/`DOC036`）及开放下限保真（`DOC003`/`DOC013`/`DOC030`/`DOC035`） | **全面修复** |
| **4. 绕过先窗后文顺序** | `DOC003:P01` 先读全文再补批次候选 | 34/34 声明 `window_before_full_text`，14 篇呈现初冻候选 → 全篇校正净增 +24 条的真实两阶段轨迹 | **流程落地（含过程声明属性）** |
| **5. 联系与 AND 精化失真** | 6 篇 `relations=0`、`DOC015` `SEM-001` 与 `DOC011` `SEM-002` 伪充分成立 | 0 篇未排查零关系；56 条 `rejected` 边精准拦截误连；`DOC015` 与 `DOC011` 均正面拦截伪充分；**但衍生出单子组与 0/93 空成立图新问题** | **防误判达成，结构需精修** |

此外，在 `DOC003`、`DOC004`、`DOC009`、`DOC015` 四篇重叠样本上，Antigravity 与 Codex 两套独立引擎执行完全相同的 44 文件 `v3` 技能，得到**完全一致的参考得分（53/61 = 86.9%）**，且均盲态拦截 `DOC015` `SEM-001` 与修复 `DOC004`/`DOC009` 塌陷，印证了本轮技能规则本身的跨引擎稳健性。

---

## 五、深度语义复核揭示的四类新风险（必须正视）

复核并未止步于“工程全绿 + 覆盖新高”，通过 6 批次逐篇细审与全库结构扫描，发现了以下 **4 类突出隐患**：

1. **目标数翻倍（1,245 个）引发的过细拆分与非目标升格**：
   - **微步骤过拆**：`DOC015`（77 目标）、`DOC022`（57 目标，CI/CD 演示拆 10 步）、`DOC013`（50 轮拆 47 目标，播放器逐按钮拆 7 项）、`DOC027`（43 目标，为 `v2` 的 2.7 倍）、`DOC030`（常规做题读题/编码/提交拆 6 项）、`DOC034`（27 轮拆 30 项含三重曝光重复）。
   - **非目标/背景/玩笑升格**：典型如 `DOC012:G044`（将 T110 调侃评论区应做智商/酒精测试的玩笑升格为 `explicit/direct` 目标并单建组 `RG003`）、`DOC014:G034–G036`（已关闭通知、Chrome 权限走查与缓存猜测）、`DOC017:G028`（采访者引导的 HR 第三方受益）、`DOC010:G022`（采访者复述回声）、`DOC019`（四年前一次性试错历程）、`DOC029:G025`（三轮追问试探提及的游戏标 `direct`）。
   - **具体语义误读/漏目的**：全库查实 2 项对参考分有直接影响的失误（`DOC005:G013` 反转友人歌单方向致 `A7=0`；`DOC034:G005/G006` 漏写入 T003 保持工作动力目的致 `H17=0`）及若干单点语义瑕疵（如 `DOC013:G014` 将 `video streaming` 误译为“视频直播”、`DOC010:R012` 将看窗外绕行误标为 `operationalization`）。
2. **图连通性与 AND 精化组的结构瑕疵**：
   - **非否定图孤立节点高达 `27.3%`（340 / 1,245）**：6 篇文档孤立率超 40%（`DOC029` 16/25、`DOC026` 15/27、`DOC034` 16/30、`DOC027` 19/43、`DOC035` 16/37、`DOC030` 16/40），甚至 `DOC022:G001` 顶层主目标完全孤立。
   - **退化单子 AND 组占 `17.2%`（16 / 93）**：分布在 12 篇文档，仅含 1 个子目标，纯粹重复已有单边联系。
   - **OR 分支与 `precedes` 误编入 AND 组**：至少 8 组出现此缺陷（如 `DOC005:FG001`、`DOC006:F001`、`DOC013:A001/A002`、`DOC018:RF001`、`DOC025:AG001` 混入 OR 替代；`DOC007:RG005`、`DOC011:RG004` 把前置步骤当下游步骤的 AND 精化）。
   - **双边混型与负贡献极性缺失**：9 组同向 `(source, target)` 同时挂 `operationalization`/`contribution` 与 `precedes`；3 条负向贡献（如 `DOC031:R006`）仅靠 `rationale` 文本注明“Negative contribution”，缺乏结构化极性字段。
3. **“`0 / 93` 成立 AND 组”的方法论张力**：
   - 93 组中 92 组给出实质性 `counterexample`、1 组 `unknown`，成功将伪充分错误清零；但也揭示出一个结构现实——当目标按“一目标一核心动作”拆分（如“搜索”+“查资料”），而外部环境意外（如资料过期、设备差异、网络延迟）又可自由构造 `analysis_assumption` 反例时，非正式访谈几乎不可能产生严格演绎成立的 `supported/complete` 组，导致全部 34 篇的 `goal-model.svg` 均无成立精化边，实际结构完全由 `goal-relations.svg` 承担。
4. **跨文档支持标签漂移与 `actor`-主谓错配**：
   - 各篇 `inferred` 目标占比在 **`0.0%`（`DOC033`: 0/27）至 `85.7%`（`DOC036`: 24/28）** 之间剧烈摆动，反映规范尚未就“直述日常既有习惯但缺愿望情态词”应标 `direct` 还是 `inferred` 给出统一标准。
   - `DOC035` 约 14 项及 `DOC018:G025`、`DOC029:G020`、`DOC030:G039/G040`、`DOC036:G029` 存在 `actor` 字段与 `statement` 动作执行主语不一致；`DOC031` 全部 12 项目标 `conditions` 均为空列表。

---

## 六、证据边界与下一轮（v3.1）精修路线图

### 6.1 解释与评估边界

- **评审口径**：411 项内容对照由本会话基于 `docs/03` 基准执行后验非盲评定（经脚本 100% 校验映射有效性与统计一致性），不替代第三方独立人工裁决。
- **因果边界**：`codex-v3` 与 11 月 WorkBuddy `v2` 使用了不同执行引擎，跨版本大幅提升同时包含“Stage 2 技能加固”与“执行引擎差异”，尚未开展同引擎 `v2` vs. `v3` 对照消融；1,245 项目标尚未逐条完成第三方人工 precision 定真。

### 6.2 推荐的 v3.1 轻量精修清单（高投入产出比）

| 优先级 | 建议改动项 | 落点位置 | 预期直接收益 |
|---|---|---|---|
| **P0** | 拦截 `len(child_ids) < 2` 退化单子 AND 组；增加高孤立节点率（如 >35%）与全篇空 `conditions` 顶层 `warnings` | `kaos_model.py` + `modeling-rules.md` | 一举清除 `17.2%` 单子组噪音，倒逼修复 `27.3%` 孤立节点与 `DOC031` 空条件盲区 |
| **P0** | 增补“反过度拆分与非目标排除”硬边界（排除调侃玩笑、已关闭功能、多年历史试错、采访者回声/第三人受益及逐按钮微步骤） | `goal-boundaries.md` + `extraction-strategy.md` | 抑制目标数盲目膨胀，显著提升真实 precision |
| **P1** | 明确 Maintain Goals 的 `direct` vs. `inferred` 统一判准与 `actor`-主谓一致约束 | `evidence-rules.md` + `goal-boundaries.md` | 收敛 `0%`–`85.7%` 跨篇漂移，消除 `DOC035` 式批量主谓错配 |
| **P1** | 严禁 OR 并列替代与 `precedes` 前置链编入同一 AND 组；澄清“定义域闭合充分性”与“开放环境意外反例”的界线，并评估 `contribution` 极性字段 | `modeling-rules.md` + `relation-discovery.md` | 提升精化组语义准确度，避免负贡献被程序误读为正向支持 |
| **P2** | 优化 `goal-model.md` 对 `insufficient` 阻塞目标的行内警示与末尾 `review_questions` 去重 | `kaos_model.py` | 提升人审文档可读性 |

---

## 七、关联资料与证据索引

- 技能使用与架构设计全解：[04-Skills完整设计说明与使用指南.md](04-Skills完整设计说明与使用指南.md)
- Codex 全量 34 篇复核详报与原始统计：[Codex-v3-全量34篇复核与对比报告.md](../research/runs/codex-v3-20261122/evaluation/Codex-v3-全量34篇复核与对比报告.md) · [engineering-audit.json](../research/runs/codex-v3-20261122/evaluation/engineering-audit.json) · [v3-content-summary.json](../research/runs/codex-v3-20261122/evaluation/v3-content-summary.json) · [v3-all-comparisons.csv](../research/runs/codex-v3-20261122/evaluation/v3-all-comparisons.csv)
- 先导 4 篇盲态复测报告：[Stage3-复测与前后对比报告.md](../research/runs/stage3-v3-20261121/Stage3-复测与前后对比报告.md)
- 历史基线对照报告：[02-论文结果对比与Skills两轮修改总结.md](02-论文结果对比与Skills两轮修改总结.md) · [03-全部34篇正式复评与最终优化结论.md](03-全部34篇正式复评与最终优化结论.md)
