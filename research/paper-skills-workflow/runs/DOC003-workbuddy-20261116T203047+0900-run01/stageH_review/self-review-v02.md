# 生成方语义自检（第二轮，针对修复后的模型 v02）

- 复核对象：`stageG_assemble/assembled-v02/model-input.json`（41 目标 / 37 联系 / 3 候选组，sha256=ad2851b4…）
- 与 v01 的差异：仅 C075 表述与 conditions、C054 conditions、R30/R32 状态与理由、问题条目 8→7（见 `self-review-v01.md` SR-01–SR-04）
- 执行者与限制：同一助手；独立语义审查 not_run、形式证明 not_run、人工 pending

## 一、对第一轮问题的处置

| 编号 | 处置 | 落地位置 | 状态 |
|---|---|---|---|
| SR-01 | C075 改为「通常取 MCT 的 1.5 至 2 倍」，conditions 写明强度为通常做法、1.5 倍为常见下限 | `extraction-v02.json` → `judgments-v02.json`（C075 重编）→ 模型 C075 | 已解决 |
| SR-02 | C054 conditions 补入「省时诉求随忙碌程度与学习成本变化（T151）」 | `extraction-v02.json`（C054 conditions）→ 模型 C054 | 已解决 |
| SR-03 | R30 降为 proposed，理由改写为「原文分属不同轮次、未并列」 | `relations-decisions-v03.json` R30 | 已解决 |
| SR-04 | R32 降为 proposed，理由写明端点层面不同 | `relations-decisions-v03.json` R32 | 已解决 |
| SR-05 | 未修改：C078 支持不足且方向冲突，保留 blocking issue 与 uncertain 处置 | 模型 C078 + `questions`（goal C078） | 未解决（待人工裁决） |

## 二、修复后的复核

- 重跑链：`check_coverage.py`（structure=passed、errors=[]、pending=[]）、`trace_candidates.py`（41 条 trace，87 条证据全部 exact/full_text/verified）、`assemble`、`inspect`（structure=passed）。
- 修订未新增或删除目标，因此无 ID 映射需要保存；处置表 92 条与账本条目未变，仅随新提取重建绑定。
- 修订后复核 R04（C075→C069）：具体化方向不受表述修订影响，仍为 supported；G1 的 relation_ids 仍全部落在组内端点。
- 修订后复核问题清单：C054 的条件问题已消除；G3 问题改写为「组本身未覆盖人工复核成本」。其余 6 条保持开放。

## 三、仍存在但本轮不再改动的问题
1. **C078 方向冲突**（SR-05）：同一轮内「整合进平台会很好」与「更愿回原始出处」并存。未改写目标，未删除节点；模型 readiness=blocked 即由此单项引起，其余 40 个目标不受影响。
2. **候选遗漏风险**：「好行程」「好价格」是否有受访者未列出的维度，属访谈本身未穷尽，已在 `review_questions` 与 `questions` 保留，不据推断补节点。
3. **端点为愿望与做法的混排**：C057（期望能力）与 C014（现行做法）之间的顺序线索已降为 proposed，但是否应改为其它关系类型仍待人工判断。
4. **本次修订不是反馈驱动**：无真实用户意见，未使用 `--previous/--feedback`，因此模型 `parent=null`、`version=v1`；工具层面无法用作者自检冒充反馈修订。这一点在 handoff 中如实标注。

## 四、覆盖登记
41 个目标、37 条联系、3 个精化组全部复核；其中 C075、C054、R30、R32 因本轮修改重新判断，其余对象沿用第一轮结论并确认未被修订波及（修订只触及 4 个对象，其余目标正文与证据字节未变）。
