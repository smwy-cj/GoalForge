# 修复记录（attempt-01 内修正，未新建 attempt）

## 第 1 次运行失败

- 命令：`python ../../../logs/harness.py "."`
- 失败步骤：`judgment_template`（exit 1）
- 报错：`ValueError: Unknown inference reference`（trace_candidates.py → render_review.validate）
- 原因：G015 是 inferred 目标，其 `inference.basis_candidate_ids` 写成了原始候选 `C024`；契约要求该字段只能指向最终目标集合（extraction.candidates）内的 ID。

## 修改内容

| 对象 | 字段 | 修改前 | 修改后 | 理由 |
|---|---|---|---|---|
| G015 | inference.basis_candidate_ids | ["C024"] | ["G011"] | G011 是“连接新人扩展职业人脉”的一般目标，T021 描述该目的在网络外、隐私设严格对象上的受阻情形；推断依据应指向目标而非原始候选记录。 |
| G015 | inference.reason | 引用“原文只陈述障碍…” | 补充说明由 G011 加上 T021 受阻情形推断 | 使推断链在目标层可核对。 |

未修改其他目标、判断、联系、组、覆盖记录。失败运行产物（work/、extraction.json、judgments.json、raw-candidates.json 等）已归档到 `_run1-artifacts/`，未删除。

## 重跑结果

第 2 次运行成功：coverage `structure=passed / workflow=recorded / pending=[]`，tracing `completed`，`declared_vs_effective_downgraded=[]`，inspect `structure=passed / readiness=reviewable`，blocking=0。

修复轮次：1 次（预算内 ≤2）。
