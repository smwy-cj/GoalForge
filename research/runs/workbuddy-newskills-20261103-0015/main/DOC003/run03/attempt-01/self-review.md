# 自检记录（DOC003 / run03 / attempt-01）

> **本文件是生成方自检，不是独立语义评审。** 同一会话完成提取、核验与建模，不具备独立性；人工接受状态仍为 pending。

## 1. 生成方自检

**输入范围**：`source/DOC003.json` 全部 163 轮按 4 段连续读完（T000–T044 / T045–T094 / T095–T139 / T140–T162），未跳读、未抽样；另按 4 轮/步长 2 生成 81 个窗口（`work/source-windows.json`），81 个窗口在 `ledger.passes` 中全部记为 processed。只读取了本任务目录与冻结技能目录。

**是否被压薄**：未先压缩成"主要需求"。逐窗捕获 59 条原始候选（含寒暄、事实描述、被收回的建议、纯障碍陈述），处置为 keep 17 / merge 17 / split 8 / exclude 17，每个候选恰好一条 entries，理由可回查。所有 25 个最终目标都能追到原始候选（覆盖检查已核对）。

**复合目标是否拆分**：8 条 split 均有独立意图依据，例如 C007（"要好价格"与"按间隔反复比价"是两个可独立满足的结果）、C039（受访者自述三个目标：好行程/好价格/比较订票网站）、C042（转机缓冲倍数、休息室开放时段、维持 Priority Pass 准入三项）、C045。拆分后共同条件随目标传递（如"非临时行程""除非签证问题"），局部条件只绑对应目标。

**条件/否定/强度是否丢失**：
- 否定与回避：不登录、不共享屏幕（已排除为访谈约束）、不依赖第三方休息室信息、不把红眼读成禁止。
- 例外：积分票必须登录（G009 例外、G010 独立）；签证问题可放宽对经停的挑剔（G005）。
- 强度：`ideally / mostly aim`（G002）、`nice to have`（G018）、`I don't mind ... but I would rather`（G008）、`some examples / not fully sure`（组 GR1 只到 partial）。
- 数量：1–1.5 个月、1.5–2×MCT、20×5–6 机场、7 天区间、两类舱位、约 11,760 组合、10–12 个站点、80/20。
- 未被升级的项：T085"可以有更好的提醒"随即被本人收回 → 排除；T137"信息分散/无一键平台"是障碍陈述 → 不取反造目标，转为整体问题；T053"常搜会被抬价"是信念 → 只写入 R9 的 assumptions。

**精化组是否有反例未解决**：有，且已据实降级。
- GR1（G004 ← G005/G008/G006）：正常场景 supports；异常场景取自原文 T083（Chennai→Kolkata 夜航 22:20 落地、末班车 23:45），三个子目标可同时满足而行程仍失败 → counterexample，故 `proposed/partial`，未进入成立 DAG。
- GR2（G025 ← G004/G001）：T107 自述"三方面组合"，第三方面"灵活性"未落成有独立依据的子目标；积分票情境 outcome=unknown → `proposed/partial`。
- 已检查但不建组：{G002,G003}→G001、{G014,G022}→G001 只是"有助于"而非共同充分；未出现其他声称整组充分的语句。
- 成立组数 = 0，属如实结果，未为产出层级造根/造边。

**是否凑层级**：没有为层级新增根目标；G025 有 T107 的直接自述依据，但仍以问题形式请人工判断它是否只是阅读摘要（若判定为摘要，应删除该节点及其组）。

**关系**：16 条，其中 contribution 15、operationalization 1（G012→G013）、specialization 0、precedes 0。已逐项核对方向（帮助方→受助方、方式→目的未写反）。specialization / precedes 为空的原因已写入 `kaos-decisions.json` 的 model 级问题（"已检查但无依据"），而非省略该阶段。

## 2. 工程检查实际结果（复制 `attempt-summary.json`）

```json
{
  "coverage_check": {
    "exit_code": 0,
    "structure": "passed",
    "workflow": "recorded",
    "pending": [],
    "counts": {
      "source_segments": 163,
      "windows": 81,
      "raw_candidates": 59,
      "final_goals": 25,
      "source_checks": 16,
      "actual_passes": 1,
      "dispositions": {"merge": 17, "split": 8, "keep": 17, "exclude": 17}
    }
  },
  "inspection": {
    "structure": "passed",
    "readiness": "reviewable",
    "independent_semantic": "not_run",
    "formal_proof": "not_run",
    "human": "pending"
  },
  "counts": {
    "goals": 25,
    "relations": 16,
    "groups": 2,
    "established_groups": 0,
    "raw_candidates": 59,
    "support_labels": {"direct": 25, "insufficient": 0, "inferred": 0, "contradicted": 0},
    "issues": 12,
    "blocking_issues": 0
  }
}
```

tracing 状态 completed；declared_vs_effective_downgraded 为空（无 direct/inferred 被降级）；warnings 为空（无 ambiguous 引文）。

## 3. 未决问题

提取级（`review_questions`，4 条）：
1. G019 替家人朋友订票是否属于本次以 Skyscanner 为核心的建模范围。
2. G020"最大化在空时间"与 G004"行程契合计划"在休闲/赶时间两种情境下方向相反，并列是否合适。
3. G013 把"更快"与"更多组合"合成一个目标，是否掩盖两项可独立验收的结果。
4. 全文无界面证据，界面行为只能依据受访者回忆（模型级）。

建模级（`decisions.questions`，6 条）：
5. GR1 只覆盖转机缓冲/时段/休息室三个判断项，且受访者自称只是举例；是否应把"与地面交通、他人日程衔接"单列为子目标后重评。
6. GR2 的第三方面"灵活性"未落成子目标，是否需回到提取确认其独立依据。
7. R14（cheapest 标签→好价格）是否更像界面操作步骤而非独立目标。
8. G025 是否只是阅读摘要而非独立意图。
9. specialization / precedes 已检查但无依据的具体理由。
10. 已检查但未成立的其他精化候选及理由。

模型 issues 12 条（0 blocking）：上述 4 + 6 条问题，加"两组层级仍需确认"2 条。readiness=reviewable，但 0 个成立组，故 HTML 精化图为平铺清单，两组仅以候选形式保留。

## 4. 实际执行情况

- 读原文：1 遍，分 4 段连续覆盖 163 轮；随后做了 1 次全篇回查（指代/条件/例外/相反证据，主题链见 `full_context_review.reason`），不是重复采样。
- 补查：全篇回查中未发现需要新建目标的新依据；T085 与 T087 的冲突（先说提醒可改进、后说没空间，但另有一次真实使用）已分开处置。
- harness 失败次数：0。构造阶段引文预检修正 9 处（不换行空格 `Â\xa0`、句首大小写、跨句拼接），属编写期修正，未产生 repair 轮，故无 `repair-log.md`。
- 重建次数：1（仅追加 2 条 model 级"已检查但无依据"说明，删除本目录已生成产物后同目录重跑，未新建 attempt）。
- 实际耗时：自报约 10 分钟（本地时钟 22:00 建目录 → 22:09 第二次构建完成）。
- 停止原因：窗口与全篇回查均完成，剩余分歧属语义取舍（见未决问题），无新证据可解，按预算停止。

## 5. 没有做的事

- 独立语义审查：**not_run**（本文件是生成方自检）。
- 形式化证明：**not_run**；结构无环、引文精确不等于精化充分。
- 人工接受：**pending**，未从前述问题推断任何认可。
- 未读取仓库其他目录、其他 run（run01/run02）、参考答案或任何外部资料，未联网。
