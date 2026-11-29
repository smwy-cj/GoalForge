# repair-log

任务：DOC033 / run03 / attempt-01（同一 attempt 内修正，按任务指令不新建 attempt 目录）

| 轮次 | 触发 | 报错 | 修改对象 | 理由 |
|---|---|---|---|---|
| R1 | harness 第 3 步 judgment_template | `ValueError: Unknown inference reference` | spec.json 中 G013 的 `inference.basis_candidate_ids`：`["C029"]` → `["G004"]` | 该字段被校验为指向目标集合（extraction 的 candidates），原始候选 C029 不在其中；G013 的推断依据本就是"入睡时留视频播放"的 G004。语义未变，仅改引用对象。 |
| R2 | prepare_source | `Use a fresh output directory` | 无 spec 改动；删除上一轮残留的 `extraction.json`/`judgments.json`/`raw-candidates.json`/`work/` 后重跑 | 工具要求输出目录未被占用；这些均为本任务可再生成的中间件。 |
| R3 | kaos assemble | `ValueError: Source scenario requires evidence` | GR1 的 exception check：`origin` `source` → `analysis_assumption`（rationale 中仍标注 T151 的原句依据） | source 场景必须有 evidence_ids 绑定；该场景是我基于 T151 构造的检查场景，按契约应标为分析假设，不应冒充源文场景。 |

R4 运行成功：`ok: true`，无 downgraded，覆盖检查 `structure=passed / workflow=recorded`。

未修改任何目标表述、支持标签、引文或证据；三次失败均未产生对外交付，最终交付来自 R4。
