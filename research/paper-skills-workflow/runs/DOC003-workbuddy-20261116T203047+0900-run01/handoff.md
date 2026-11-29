# 交接说明（DOC003 单篇全过程追踪）

交接对象：Codex。以下内容只描述本次 RUN 实际做了什么、产物在哪里、哪些已完成、哪些没做。不包含两种方法的优劣判断，也不含论文侧对齐结论。

---

## 1. RUN 路径、输入与技能版本、实际完成范围

**RUN 绝对路径**

```
D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01
```

**业务输入（唯一）**
- `datasets/processed/goalforge-v1/source/DOC003.json`（副本 `inputs/DOC003.json`，sha256 `c46dd484…`）
- `datasets/processed/goalforge-v1/source/DOC003.txt`（副本 `inputs/DOC003.txt`；标准全文 sha256 `3032b7ea3172c5caf65b213b02082dc97c1a99d5a9bf23baafeb27d45937f39e`，54951 字符、163 段、81 窗口）

**技能版本**：`skills/goal-extraction`、`skills/goal-model-building`、`skills/model-review` 的完整冻结副本在 `versions/skills/`，逐文件 SHA-256 与源路径见 `versions/manifest.json`（49 个文件）。三个技能均为任务书预期的 extraction-3 / kaos-2 入口（extraction schema `goalforge-extraction-3`，模型 schema `goalforge-kaos-2`），未发现入口差异，未修改任何源技能文件。

**实际完成范围**：A–I 全部阶段走完并交付；一次完整主轮 + **1 轮局部修复**（预算 2 轮，余 1 轮未用）。交付状态 `readiness=blocked`，`human=pending`，原因与范围见 §6。

---

## 2. 每阶段文件入口

| 阶段 | 入口文件 |
|---|---|
| 协议 | `protocol.md`、`run-metadata.json`、`versions/manifest.json` |
| A | `stageA_source/source.txt`、`source-input.json`、`source-windows.json`、`stageA-verification.json`（核对脚本 `work/verify_stageA.py`） |
| B | `stageB_capture/batch-B1-T000-T044.json`、`batch-B2-T045-T089.json`、`batch-B3-T090-T129.json`、`batch-B4-T130-T162.json`、`raw-candidates-v01.json`（91 条，冻结） |
| C | `stageC_extraction/full-context-review.md`、`raw-candidates-v02.json`（92）、`extraction.json`（41 目标）、`dispositions.json`（92 处置）、`extraction-ledger.json`、`coverage-check.json`；修订版 `extraction-v02.json`、`dispositions-v02.json`、`extraction-ledger-v02.json`、`coverage-check-v02.json` |
| D | `stageD_judgments/judgments-template.json`、`judgments.json`、`tracing/tracing.json`、`tracing/goal-tracing-review.md`、`stageD-notes.md`；修订版 `judgments-template-v02.json`、`judgments-v02.json`、`tracing-v02/` |
| E | `stageE_relations/kaos-decisions-template.json`、`relations-decisions-v02.json`（37 条联系，独立阶段记录）、`relations-decisions-v03.json`（修订后）、`relations-decisions-v01-invalid.json`（失败版，保留） |
| F | `stageF_refinement/kaos-decisions-final-v03.json`（首次完整决策包）、`kaos-decisions-final-v05.json`（修订后完整决策包）、`kaos-decisions-*-invalid.json`（失败版，保留） |
| G | **首次模型** `stageG_assemble/assembled/model-input.json` + `inspection.json`；**修订模型** `stageG_assemble/assembled-v02/model-input.json` + `inspection-v02.json` |
| H | `stageH_review/self-review-v01.md`（5 项问题）、`self-review-v02.md`（处置与复核） |
| I | **最终交付** `stageI_delivery/`：`goal-model.html`、`goal-model.json`、`goal-model.md`、`goal-model.svg`、`goal-relations.svg`、`attachments/`（extraction / judgments / source / kaos-decisions / inspection）、`manifest.json` |
| 追踪 | `trace/lineage.jsonl`（173 条）、`trace/逐项追踪.md`、`trace/阶段总表.md` |
| 日志 | `logs/events.jsonl`（53）、`logs/commands.jsonl`（54）、`logs/model-activity.jsonl`（5）、`logs/deviations.md`、`logs/cmd/*.stdout|stderr.txt` |
| 自编脚本 | `work/` 下 25 个文件，每个文件头注明它生成哪些内容；`work/` 只做机械装配与定位，语义判断均由助手编写在 spec/判断文件中 |

最终交付绑定的版本：源文 `3032b7ea…`（两次交付同一份，未改源文）、提取 `1cf3874ab0c7…`（extraction-v02）、判断 `f435c13916b4…`（judgments-v02）、决策包 `885ffdf36746…`（kaos-decisions-final-v05）、模型 `ad2851b4ec79…`、`goal-model.html` `43bf6d6a49b2…`。

---

## 3. 数量与状态（仅为本次产物统计，不是对论文方法的评估）

| 项 | 数量 | 状态 |
|---|---|---|
| 源文片段 / 窗口 | 163 / 81 | 全部处理（size=4, stride=2） |
| 原始候选 | 92（窗口捕获 91 + 全篇校正补记 1） | 冻结 v01 后未改；v02 为增量版 |
| 候选处置 | merge 33 / keep 40 / exclude 16 / split 2 / uncertain 1 | 每条有去向与理由 |
| 最终目标 | 41 | direct 33 / inferred 7 / insufficient 1（C078） |
| 证据核验 | 87 条提交证据（修订后）全部 `exact` + `full_text` + `verified` | 7 条 `origin_mismatch` 已在理由中解释 |
| 联系 | 37 | supported 29 / proposed 5 / rejected 3 |
| 精化组 | 3 | 全部 `proposed/partial`；**成立组 0** |
| 模型 issue | 28（blocking 1） | blocking 项即 C078 |
| 待确认问题 | 7 | 均在模型 `issues` 与决策包 `questions` 中 |
| 交付文件 | 10 | manifest 记录逐文件哈希 |

**重要**：`established_groups=0` 意味着最终 HTML 的精化图是平的，只有联系视图与目标清单。这不是工具故障，而是本轮判断结果：原文没有任何可核验的「整组共同充分」声明，且三组各有已记录的反例或未知（G1 价格权衡、G2 航司控价、G3 复核成本）。不要把它读成"目标之间没有层级"——候选组与联系都在，只是未升级为成立精化。

---

## 4. 修复次数、失败、偏离与污染

- **修复轮次**：1 轮（预算 2 轮）。触发原因为生成方自检发现 5 项问题，修复 4 项（C075 表述强度、C054 条件、R30/R32 联系状态），保留 1 项（C078 方向冲突）。
- **失败的命令尝试**：共 12 次，全部保留在 `logs/commands.jsonl` 与 `logs/events.jsonl`（`status=failed`）。分类：
  - 宿主 shell 策略阻断 2 次（D01，改 argv 直执行）；
  - 自编核对/构建脚本缺陷 5 次（D02、D08、D12、D13、C03 缺处置）；
  - spec 字段或引文错误 4 次（D07、D10、D11、D09）；
  - 因上游缺陷连带失败 1 次（G02）。
- **偏离记录**：`logs/deviations.md` 共 16 条（D01–D16）。其中对分析影响最大的三条：
  - **D06**：全文先整篇读、再分段落候选，因此"局部捕获→全篇校正"在本轮**不是**两次独立发现，不能用来评估该机制本身的增益。
  - **D14**：自检修复无真实用户反馈，未使用 `--previous/--feedback` 通道，修订版模型 `parent=null`、`version=v1`，与首次模型只有文件层面并存，没有工具层面的父绑定。
  - **D16**：`trace/`、`run-summary.json`、`artifact-manifest.json`、本文件都是事后汇总件。
- **污染状态**：`clean`。未读取论文代码/产物、baselines、benchmarks、development_reference、upstream_reference、extra 下历史运行、其他 DOC 输入、01 对照文档或项目已有总结；未联网检索案例答案；未做全仓库目标内容搜索。

---

## 5. 模型 / 调用 / token / 费用 / 时间

- **实际模型标识**：`DeepSeek-V4.1-Flash`（会话运行环境声明的底层模型标识）。**未**用 WorkBuddy 产品名替代底层模型名。
- **可观察**：每条阶段命令的执行窗口（`logs/commands.jsonl` 的 `started_at`/`ended_at`）、退出码、stdout/stderr；RUN 建立时间 `2026-11-16T20:30:47+0900`；结束时间 `2026-11-16T21:07+0900`（含交互等待）。
- **unknown**：模型请求次数、温度、上下文窗口实际占用、token 用量、费用、采样次数。`logs/model-activity.jsonl` 的 5 条均为 `assistant_authored`、`observability=limited`，保存的是实际阶段产物与语义操作说明，**不是**底层请求。
- **不要使用**：工具执行耗时（约 2 分钟纯脚本时间）不能当作语义生成用时；本轮的语义工作时间远大于脚本时间，且未单独计量。

---

## 6. 未解决问题、未执行分支、建议 Codex 重点核查

**未解决（本轮明确保留）**
1. **C078**「把候机室准入信息整合进检索平台」：同一轮内 `would be wonderful` 与 `I prefer going to the source of the truth … instead of relying on any 3rd party service` 并存，支持判断为 `insufficient`，处置 `uncertain`；这是 `readiness=blocked` 的唯一原因，**仅影响该目标与其 1 条待确认联系（R37）**，其余 40 个目标不受影响。
2. **R11 / R12 / R30 / R32 / R37（5 条 proposed）**：C057 与 C085 是否同一诉求、C025 与 C086 是否构成具体化、C086→C087 的帮助关系、C057→C014 的先后关系、C078→C077 的方向，均待人工确认。
3. **候选遗漏风险**：「好行程 / 好价格」是否存在受访者未列出的维度，属访谈未穷尽，已写入 `review_questions` 与 `questions`，未据推断补节点。
4. **未纳入任何联系的目标**（未评估 ≠ 无关系）：C031、C049、C052、C079、C092。

**未执行分支（均为 not_run，不是失败）**
- 独立语义审查：`not_run`；形式证明：`not_run`；人工决定：`pending`。
- 用户反馈分支（`feedback` / 反馈重建）：`not_run`，原因"尚无真实用户反馈"。
- v1→v2 迁移分支：不适用（本轮直接产出 v2）。
- `serve_model.py` 本地预览与页面保存：未执行（无预览需求）。

**建议重点核查**
1. 41 个目标的粒度是否符合 `goal-boundaries.md`，特别是 C023（填写+支付）、C057（检索+整批最优）、C006（用掉权益+帮朋友省钱）三个边界案例——本轮判定为单目标，理由写在 `self-review-v01.md` §二。
2. 7 条 `inferred` 的推断链路是否成立（C076、C029、C062、C054、C085、C086、C092），以及 `origin=explicit` 与 `support=inferred` 并存的解释是否可接受。
3. 37 条联系的方向与类型：特别是 R09（C040→C071 具体化）、R15（C028→C029 实现方式）、R16（C019→C070 实现方式）、R31/R33（precedes 是否被误用为因果）。
4. 3 个候选组的子目标集合是否合理、反例是否足以否定共同充分性。
5. 16 条 `exclude` 与 33 条 `merge` 是否有吞掉独立意图的情况（`trace/逐项追踪.md` 第一节有完整对照表）。

---

## 7. 日志是否实时形成

- **实时形成**：`logs/commands.jsonl`、`logs/events.jsonl`（A–B 段随阶段写入；C–I 段由 `work/build_events.py` 从命令记录回填，时间取该命令的真实 `ended_at`，**不是**臆造时间）、`logs/cmd/*.stdout|stderr.txt`、各阶段产物 JSON。
- **事后补记**：C–I 的 events（回填，字段来自真实命令记录）；12 条失败事件（从命令记录回填）；`logs/model-activity.jsonl`（阶段结束后统一写入，但它描述的对象即当时产物）。
- **事后汇总件**：`trace/lineage.jsonl`、`trace/逐项追踪.md`、`trace/阶段总表.md`、`run-summary.json`、`artifact-manifest.json`、本文件（D16）。
- **已知记录缺失**：
  1. 驱动 `logtool.py` 的外层交互命令与若干只读查看命令（如打印某轮原文）未逐条进 `commands.jsonl`，其效果体现在 events 的 `files_read`（D09）。
  2. C01 那次"定点复核"只记录读到的轮次范围，未保存 stdout 全文到独立文件（stdout 在 `logs/cmd/C01-fullcontext-targeted-read.stdout.txt`，实际是内联输出到命令通道）。
  3. 未记录逐次阅读的字数与时长。

---

## 8. 人工反馈 / 独立语义审查 / 形式证明

| 项 | 状态 | 说明 |
|---|---|---|
| 人工反馈（含 `feedback_dispositions`） | `not_run` | 尚无真实用户反馈；未伪造 feedback 驱动自检修复（D14） |
| 独立语义审查 | `not_run` | 同一助手连续提取、核验、建模、自检，不构成独立评审 |
| 形式证明 | `not_run` | 仅结构/引用/绑定检查，未做形式化证明 |
| 人工决定 | `pending` | 41 个目标的 `review_status` 全为 pending；模型 `review.status=pending` |
| 结构检查 | `passed` | `coverage-check-v02`：structure=passed、errors=[]、pending=[]；`inspection-v02`：structure=passed |
| 语义完整性 | `not_assessed` | 覆盖检查不评定语义穷尽性 |

交付成功不等于语义问题已解决：`readiness=blocked` 是真实状态，请勿改成可交付后再分析。
