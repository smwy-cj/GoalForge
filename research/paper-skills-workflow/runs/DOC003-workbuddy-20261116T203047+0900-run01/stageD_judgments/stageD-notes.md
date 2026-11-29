# 阶段 D 说明：证据核验与支持判断

## 产物
| 文件 | 说明 |
|---|---|
| `judgments-template.json` | `trace_candidates.py --judgment-template` 生成，仅预填 41 个目标 ID、statement 与 `input_binding`，判断留空 |
| `judgments.json` | 依据 `stageA_source/source.txt` 实际原文逐条编制；保留模板的 `data_sha256` / `input_sha256`，未改写绑定 |
| `tracing/tracing.json` | 核验结果，`status=completed`，41 条 trace，`review_questions` 为空 |
| `tracing/goal-tracing-review.md` | `--review-md` 生成的人工可读报告 |

## 判断分布（tool 实际读到的结果，非估计）
- direct 33、inferred 7、insufficient 1（C078）、contradicted 0。
- 全部 41 个目标、共 100 条提交证据的 `location_status=exact`、`verification_scope=full_text`、`source_version_status=verified`；来源哈希与 `stageA_source/source.txt` 一致（3032b7ea…）。
- `unsupported_parts` 仅在 C078 非空，故不发生 direct/inferred 被降级为 insufficient 的情况；C078 直接以 insufficient 提交。

## 关于 7 条 `origin_mismatch`
C076、C029、C062、C054、C085、C086、C092 的 `origin` 为 `explicit`（这些表述在原文中确有对应语句），`support` 为 `inferred`（整句目标需要一步推断才成立）。按 `evidence-rules.md`「origin 与 support 回答不同问题，差异需解释，不为凑标签改写判断」，此处保留差异，不修改 extraction 的 origin，也不为消除 issue 而把 label 抬为 direct。差异解释已写入各条 rationale：

- C076：由「除非签证问题，否则我不太在意」的例外从句反推。
- C029：由「因此我偏好匿名」反推规避抬价意图。
- C062：原文在解释选择聚合器的理由（且带 `if that works out in my favor`），非独立目标句。
- C054：原文为耗时抱怨与迁移条件，未写成「缩短时间」的目标句。
- C085、C086：以「没有一键平台」「拿不到全部信息」的缺失陈述反推。
- C092：条件句「if I was able to more accurately research」+ 自查行为「not missing something」共同支持。

## 未改写目标的确认
阶段 D 未收窄、拆分或改写任何目标，因此无 ID 映射需要保存，覆盖账本中的处置无需重算；`extraction-ledger.json` 与 `coverage-check.json` 仍绑定 `extraction.json`（46631fec…）这一版，未被本阶段改动。

## 待人工确认（不由工具自动裁决）
- C078「把候机室准入信息整合进检索平台」：同一轮内既有 `that would be integrated ... would be wonderful`，又有 `I prefer going to the source of the truth ... instead of relying on any 3rd party service`。保留 insufficient 与 `uncertain` 处置，留待人工判断。
- 全部 41 条 trace 的 `review_status` 为 `pending`：本轮无真实用户反馈，人工确认未发生。
