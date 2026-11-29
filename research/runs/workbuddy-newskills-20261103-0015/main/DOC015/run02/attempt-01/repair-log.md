# repair-log

## 第 1 次修正（同一 attempt 内，未新建目录）

- 触发原因：首次 harness 运行已通过（ok=true，无 downgraded、无 warning），但生成方在结果自检时发现 G037 与其原始候选 C045 的表述使用了 "only at the start or end"，而原文为 "we place ads **usually just** at the start or just at the end of podcasts"，属于把可让步习惯强化为排他规则，违反“保留强度/不把偏好变强制”。
- 修改对象：
  - `raw_candidates` C045 的 statement：改为 "Place ads at the start or end of podcasts rather than in between, e.g., ..."（引文未改）。
  - `goals` G037 的 statement：同义修正；context 仍保留 "Reported as usual practice ('usually'), not an absolute rule"。
- 未改动：证据引文与偏移、judgment、relations、groups、ledger、覆盖记录。
- 处理方式：保留 spec.json 与 source/，清除上一次 harness 生成物（work/、raw-candidates.json、extraction.json、judgments.json、tracing/、extraction-ledger.json、coverage-check.json、kaos-decisions.json、assembled/、inspection.json、delivery/、attempt-summary.json），在同一 attempt 内重跑 harness。
- 重跑结果：ok=true；goals 49 / relations 24 / groups 1（成立 0）；support direct 49，insufficient/inferred/contradicted 0；downgraded []；warnings []；coverage structure=passed、workflow=recorded、pending=[]；inspection structure=passed、readiness=reviewable。
- 说明：本次为表述忠实性修正，不涉及语义支持变化，故未重编 judgment 结论。
