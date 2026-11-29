# repair-log（同一 attempt 内修复）

## 修复轮 1

**触发原因**：首次运行 harness 在 `judgment_template` 阶段失败，`trace_candidates.py` 抛出 `ValueError: Unknown inference reference`。根因：G007 的 `origin=inferred`，其 `inference.basis_candidate_ids` 填了原始候选 `C024`，而 `render_review.validate` 要求 basis 必须是目标集合中的 candidate_id（G 编号），原始候选不在此集合。

**修改对象与理由**（仅改 G007，未动其他目标）：

- G007（避免陌生人无共同频道添加好友）
  - `origin`: `inferred` → `explicit`
  - `inference`: 对象 → `null`
  - `judgment.label`: `inferred` → `direct`
  - `judgment.rationale`: 改写为说明该诉求出现在“隐私方面希望看到哪些改进”的追问下、受访者明确称该情形“quite concerning”，属可读作避免意图的明确负面表达；仍注明未提出防护机制、强度仅为担忧。
  - 理由：原文中该避免意图由同一轮的“改进”问答直接承载，不需要跨目标推断；改为 explicit/direct 可消除非法的 inference 引用，且不提升任何不受支持的部分（目标仍不写具体机制）。

**重跑处理**：harness 的 `prepare_source` 拒绝复用已存在的 `work/`，故先删除首轮自动生成且可再生的中间产物（`work/`、`extraction.json`、`judgments.json`、`raw-candidates.json`），spec.json 的语义内容未删除、未改写（除上述 G007）。

**结果**：第二次运行全部阶段通过；`warnings` 为空，`downgraded` 为空，coverage_check exit 0、workflow=recorded，inspection structure=passed、readiness=reviewable，blocking_issues=0。

## 重跑 2（无语义修改）

为在 `kaos-decisions.json` 留下“联系已逐对检查但无依据”的 model 级记录，向 `decisions.questions` 追加 1 条说明后重跑；为满足 `prepare_source` 的 fresh 目录要求，再次删除可再生中间产物。目标、判断、关系、组结论均未改动，结果同上（issues 10，blocking 0）。

**重跑次数**：共运行 3 次（1 次失败 + 2 次成功）；语义修复 1 次。
