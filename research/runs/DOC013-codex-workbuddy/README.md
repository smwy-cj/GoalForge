# DOC013 · 视频平台访谈的四组结果

四组使用[同一份英文访谈](../../../datasets/processed/goalforge-v1/source/DOC013.txt)。阅读时先看第 12 轮关于选片的描述，再看第 24 轮的界面演示。可以对照 [Codex 的浏览目标](codex/模型/goal-model.html#G012)与 [Hy4 的浏览目标](workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G004)，观察各自如何处理缩略图、切换和简介。

## 查阅交付

在线浏览仓库时先读简报。要操作审核页，请将仓库下载到本机，打开对应的 `goal-model.html`。需要保存意见时，在同一目录运行 `start-review.cmd`。

| 平台与模型 | 目标 | 普通联系 | 完整且有依据的精化组 | 待确认组 | 文件 |
|---|---:|---:|---:|---:|---|
| Codex · GPT-6.3 Astra | 47 | 27 | 4 | 1 | [提取](codex/goal-candidates.md) · [简报](codex/模型/goal-model.md) · [审核页](codex/模型/goal-model.html) · [清单](codex/模型/manifest.json) |
| WorkBuddy · Hy4 | 21 | 10 | 0 | 0 | [提取](workbuddy/hy4/output-doc013（Hy4+workbuddy）/目标清单.md) · [简报](workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.md) · [审核页](workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html) · [清单](workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/manifest.json) |
| WorkBuddy · DeepSeek V4.1 Flash | 25 | 10 | 0 | 2 | [提取](workbuddy/deepseek-v4.1-flash/output-doc013-r2（deepseek+workbuddy）/目标清单.md) · [简报](workbuddy/deepseek-v4.1-flash/delivery-doc013-r2（deepseek+workbuddy）/goal-model.md) · [审核页](workbuddy/deepseek-v4.1-flash/delivery-doc013-r2（deepseek+workbuddy）/goal-model.html) · [清单](workbuddy/deepseek-v4.1-flash/delivery-doc013-r2（deepseek+workbuddy）/manifest.json) |
| WorkBuddy · GLM 5.4 | 28 | 12 | 2 | 2 | [提取](workbuddy/glm-5.4/goal-extraction-doc013（GLM5.4+wrokbuddy）/goal-candidates-r2.md) · [简报](workbuddy/glm-5.4/goal-extraction-doc013（GLM5.4+wrokbuddy）/delivery/goal-model.md) · [审核页](workbuddy/glm-5.4/goal-extraction-doc013（GLM5.4+wrokbuddy）/delivery/goal-model.html) · [清单](workbuddy/glm-5.4/goal-extraction-doc013（GLM5.4+wrokbuddy）/delivery/manifest.json) |

上表按各份模型中的编制判断统计。四份模型均待人工审核。各组独立编号，同号目标可能表达不同需求。模型名称沿用原展示页及工作目录标签，数字只描述本次输出。

## 分析与复核

- [Codex 与 Hy4 逐项对比](comparison/DOC013-Codex与WorkBuddy对比.md)及[网页版本](comparison/DOC013-Codex与WorkBuddy对比.html)只分析这两组。[技能版本核对](comparison/DOC013-Skills版本核对.md)说明了当时用于交叉检查的脚本差异。
- [Codex 复核记录](codex/复核/模型复核.md)与 [Hy4 建模判断](workbuddy/hy4/model-work-doc013/fill_decisions.py)可用于回查编制依据。
- [DeepSeek 精化分析](workbuddy/deepseek-v4.1-flash/model-work-doc013-r2/refinement-analysis.md)与 [GLM 修订记录](workbuddy/glm-5.4/goal-extraction-doc013（GLM5.4+wrokbuddy）/revision-r1-to-r2.md)分别说明候选关系和目标修订。GLM 的初稿保留 26 项，修订后增加两项上层目标。表中采用修订版。
- [原始教学包](../../../outputs/DOC013-教学/GoalForge教学.zip)保存 Codex 使用的技能及练习输入。[12 月 18 日](evidence/workbuddy-notes/2026-12-18.md)与[12 月 19 日](evidence/workbuddy-notes/2026-12-19.md)的工作记录保留当时的文件名。原始检查数据中的绝对路径反映运行环境，查阅当前交付请以上表为准。

## 校验与来源

四组的 `attachments/source.txt` 均与数据集原文逐字节相同。每组的 `manifest.json` 分别登记 12 个文件及其 SHA-256 内容校验值。请在各自目录核对，避免同名文件互相覆盖。实验附带的编制脚本保留运行时路径，供查阅判断过程。

[访谈数据说明](../../../datasets/README.md) · [上游许可](../../../datasets/processed/goalforge-v1/LICENSE.upstream.md) · [返回研究索引](../../README.md)
