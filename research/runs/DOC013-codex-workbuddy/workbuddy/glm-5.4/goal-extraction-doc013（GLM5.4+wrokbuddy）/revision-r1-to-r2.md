# DOC013 目标提取修订记录：r1 → r2

修订模式：反馈修订（建模回查发现遗漏的上层目的）。r1 文件保持不变，r2 另存新文件。

## 起因

建模回查 G005（文本/筛选搜索）、G006（可视化浏览）与 G007（上传视频）、G008（开始直播）时，发现两组各自缺少有原文依据的共同上层目的。回查原文，T004 中涉众以能力定义两类主要用户：“people who are able to choose various things to watch videos” 与 “streamers where somebody who's going to share, content with the platform”。r1 曾把这句当作角色说明排除（候选 C001）。

## 变化

| 项目 | r1 | r2 |
|---|---|---|
| 最终目标数 | 26 | 28 |
| C001 处置 | exclude | split → G027、G028 |
| 新增目标 | — | G027 观看者能从各类视频等内容中选择要观看的内容（推断）；G028 主播（或代其上传的人）能向平台分享内容（推断） |

其余 26 条目标的编号、表述、依据与判断均未变化，编号映射为一一对应（G001–G026 不变）。

## 复核

- 定向复核 T004 所在窗口（P2），并重读 T012 确认两种观看者方式与两种主播选项分别对应这两条上层目的。
- G027、G028 的语义判断为 inferred：原文以能力描述用户群体，平台需提供该能力属推断，假设已记录。
- 覆盖检查 passed / recorded；28 条目标证据全部 exact 定位；判断 20 direct / 8 inferred。
- 新增待确认问题：这两条上层目标是否成立。

## 文件

- r2 目标：`work/extraction-r2.json`；判断：`work/judgments-r2.json`；追溯：`work/tracing-r2/`；覆盖：`work/extraction-ledger-r2.json`、`work/coverage-check-r2.json`；阅读清单：`goal-candidates-r2.md`
- r1 文件：`work/extraction.json` 等（未修改）
