# 修复记录（同一 attempt-01 内）

harness 共调用 4 次，前 3 次失败，均在本目录修复后重跑，未新建 attempt 目录。语义内容仅在 spec.json 中修正一次（第 2 次失败）。

| 次序 | 报错位置 | 原因 | 修改 | 是否改语义 |
|---|---|---|---|---|
| 1 | prepare_source | 我先前用 prepare_source.py 手工生成 `work/` 以便读取窗口，工具要求全新输出目录 | 删除自建 `work/`（仅本次会话生成物），让 harness 自行准备 | 否 |
| 2 | assemble → `ValueError: Source scenario requires evidence` | GR1 的异常场景写了 `origin: "source"` 但 `evidence_ids` 为空；K 前缀证据由 assemble 生成，无法预先填写 | 将该场景 origin 改为 `analysis_assumption`，并在 scenario 文本中标明依据 T014 的亲身经历构造（分析假设不冒充访谈事实） | 是（仅来源标注，场景与结论不变） |
| 3 | judgment_template → `FileExistsError: judgments.json` | 第 2 次失败前已生成 `judgments.json` 等中间产物，harness 拒绝覆盖 | 删除 harness 生成的中间物（extraction/judgments/ledger/coverage-check/raw-candidates/kaos-decisions/tracing，均为本次会话产物），保留 spec.json | 否 |
| 4 | 成功 | — | — | — |

未做无关改写：15 个目标、8 条联系、1 个候选组、14 条回查记录与 P1/P2 两轮记录均与第 3 次失败前一致。
