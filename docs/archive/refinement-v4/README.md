# 第四轮技能验证资料

本阶段用同一个 Codex 模型处理八篇访谈，比较修改前、固定提取结果、完整修改后三种技能配置。复核者在完整修改版中发现一组错误，另有三组待判，先导验收未通过。平台与模型的对比另见 [DOC013 四组实验](../../../research/runs/DOC013-codex-workbuddy/README.md)。

## 阅读顺序

1. 先读[验证计划](../../06-第四轮Skills修改与目标精化验证计划.md)和[实施记录](refinement-v4-20261215/README.md)，查阅[合成输入](../../../datasets/fixtures/refinement-v4/)及[原文复核依据](refinement-v4-20261215/pilot-reference.md)。
2. 对照[当时的技能包](refinement-v4-pilot-20261215/frozen-C.zip)、[清单](refinement-v4-20261215/validation/skill-manifest.json)和[运行配置](refinement-v4-pilot-20261215/controlled-design.json)。
3. 查看[先导结果](refinement-v4-pilot-20261215/README.md)、[可筛选的报告](refinement-v4-pilot-20261215/comparison.html)及[逐模型裁决表](refinement-v4-pilot-20261215/semantic-review/verdicts.csv)。表中匿名号能定位当时的复核意见。

## 库外归档

2026 年 12 月 19 日整理时，将运行日志、逐份模型、交互页面和专用脚本保存在项目外的 `20261219-DOC013-53db28d/before-cleanup.zip`。包内路径相对于原项目根目录，开发验证位于 `research/runs/refinement-v4-20261215/`，两轮对照位于 `research/runs/refinement-v4-pilot-20261215/`。在后者的 `refreshed-views/repeat-轮次/文档号/组别/` 下可查原始阅读页。还原时在独立副本中解压，保留各级相对目录。此处的报告记录当时的运行环境及验收结果。
