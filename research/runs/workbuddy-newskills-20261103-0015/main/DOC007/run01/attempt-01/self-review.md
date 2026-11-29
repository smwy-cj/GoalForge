# self-review（生成方自检，非独立语义评审）

## 1. 生成方自检

**声明：以下为生成方自检，不是独立语义评审；独立语义审查 not_run，形式证明 not_run，人工接受 pending。**

- 候选是否被压薄：未压成“主要需求摘要”。42 个窗口逐窗捕获，共 25 条原始候选，覆盖寒暄/背景/现状/抱怨/愿望/偏好/已实现能力；每窗均记录 `processed`，无 skipped。
- 复合目标是否拆分：T078 拆为 G006（减少输入点击）与 G007（更完整、不漏项）；T032 拆为 G008（门店可用性返工）与 G009（标记可见性）与 G016（压迫感）；T038 拆为 G003（模板清单）、G010（数量）、G011（成分）；T034 拆为 G004（历史清单）与 G012（功能发现）。拆分均保留共同条件与局部条件。
- 条件/否定/强度是否丢失：
  - 否定保留：G002“不在线上随机浏览”、G014“不替换鱼露”。
  - 条件保留：G008 限于 Whole Foods 门店；G014 限于食谱专用/过贵品项；G011 限于坚果过敏；G015 提到 Target 自取免费与住得近。
  - 强度保留：模板/历史清单/双周流程分别标注 `it would be nice / would be cool / would be interesting`，未升为强制；G013 标为试探性；G016 限“a little bit overwhelming”。
- 精化组是否有反例未解决：有。唯一候选组 GR1（G007←G003+G004）在异常场景（聚会采购、首次购买新品类不在模板与历史中）存在反例，故 `status=proposed`、`completeness=partial`，未进入成立 DAG（established_groups=0）。
- 是否有为凑层级造根：没有新增泛化根目标。G001（效率）与 G007（完整性）都是受访者自述，不是分析者造的摘要层；无成立组时不硬编层级。
- 已实现能力未自动变要求：Buy Again / Your List / 两段式结账 / 三种缺货选项 / Target 自取免费均只作背景或旁证；其中“功能被埋没”的抱怨单列为 G012。

## 2. 工程检查实际结果（复制 attempt-summary.json）

- `coverage_check`: exit_code=0, structure=`passed`, workflow=`recorded`, pending=`[]`；counts：source_segments=86, windows=42, raw_candidates=25, final_goals=16, source_checks=15, actual_passes=2，dispositions: keep=16 / merge=4 / exclude=5。
- `inspection`: structure=`passed`, readiness=`reviewable`, independent_semantic=`not_run`, formal_proof=`not_run`, human=`pending`；note：已核验结构、实际原文与版本绑定；精化充分性来自编制判断，未做形式化证明。
- `counts`: goals=16, relations=6, groups=1, established_groups=0, support_labels: direct=11 / inferred=5 / insufficient=0 / contradicted=0, issues=16, blocking_issues=0；`downgraded=[]`。
- 交付：`delivery/`（goal-model.html / goal-model.json / goal-model.md / goal-model.svg / goal-relations.svg / manifest.json / attachments）。

## 3. 未决问题清单

1. G003/G004/G005 三条清单类需求是同一愿望的不同强度，还是可并存功能（影响是否会构成 OR 方案）。
2. G013（零食信息流推荐）与 G002（不线上随机浏览）是否冲突，原文未划界。
3. G016 的 overwhelming 是界面密度还是可见商品范围，两种解读对应不同改法。
4. G015 自取偏好是产品要求还是个人履约选择。
5. G014 拒绝替代是否只适用于食谱专用/价格敏感品项（普通品项她接受店员推荐替代）。
6. R4（G004→G007 贡献）只有间接线索，标为 proposed。
7. GR1 异常场景缺口：模板与历史订单都不覆盖聚会采购/新品类，是否需要第三类来源。
8. 模型层：本次未建立配送/自取切换、账户与隐私目标，是否确无意图或仅受访者未展开。

以上 1–8 均写入 `review_questions` 与 `decisions.questions`（target_id 均为已有目标/联系/组或 `DOC007-goal-model`），在 inspection 中以非阻断问题呈现（blocking=0）。

## 4. 关系与精化组判断的实际执行（含“已检查但无依据”）

### 4.1 已建立的联系（6 条，均带原句）

- R1 G009→G008 operationalization：门店标记可见性是避免不可用商品入车的方式（T032）。
- R2 G003→G006 operationalization：复用一份清单是减少重建/输入的方式（T078）。
- R3 G003→G007 contribution（supported）：现成清单让清单更完整（T078）。
- R4 G004→G007 contribution（**proposed**）：历史订单生成清单可能有助完整，但原文未直接说明。
- R5 G002→G001 contribution：不线上乱逛服务于效率（T050）。
- R6 G006→G001 contribution：减少打字点击服务于效率（T078 + T050）。

### 4.2 已检查但不成立的组合（逐条写明理由，绝不静默省略）

- G003 与 G005：同属“清单”，但 G005 含双周节奏、签核、下单、自取四个要素，原文未把模板当作其实现步骤 → 不建 operationalization。
- G004 与 G006：原文未说“历史订单清单”用于减少打字 → 不建联系（只对 G003 有原句依据）。
- G005 与 G015：双周流程句里出现 pickup，但自取偏好有独立的成本/时间理由 → 不建目的关系。
- G008 与 G001：返工被称 annoying，未提耗时 → 不建 supported 贡献（避免过度推断；效率归因仅写在 G008 理由中）。
- G012 与 G003/G004：功能推荐未具体指向清单功能（她说的是“features that might be useful to me”）→ 不建联系。
- G010 与 G011：同属商品信息，但一个是数量确认、一个是过敏成分，目的不同 → 不合并、不建联系。
- G016 与 G008：都涉及“只需要 Amazon 一小部分”，但一个是范围正确性、一个是主观压迫感 → 不建联系，改为问题。
- G013 与 G002：存在潜在张力，但情境不同（零食探索 vs 日常采购），原文未划界 → 不建冲突/贡献，改为问题。
- G015 与 G014：都与履约/缺货有关，但无共同目的句 → 不建联系。

### 4.3 已评估但未成立的精化组

- 父 G001（效率）＋子 G003/G006/G008：常规采购之外还有搜索、缺货替代、结账等步骤，无法声称“共同满足即足以实现效率”，异常场景缺口明显 → 不建组（哪怕是 proposed，也因缺口过大不列入）。
- 父 G005（双周清单+签核+自取）＋子 G004/G015：父目标含“每两周生成、签核后下单”两个要素，子目标都不覆盖 → 不建组。
- 父 G007＋子 G003/G004：**唯一保留的候选组 GR1**，normal 场景 supports，但 exception 场景（聚会/新品类）为 counterexample → proposed + partial，不进入成立 DAG。
- 父 G003＋子 G004：二者更像替代来源而非 AND 共同满足，且原文未给共同父目标 → 不建组（也不硬造 OR 组）。
- 结论：成立组 0 个；这不是遗漏，而是整组充分性与异常场景检查未通过。

## 5. 实际执行情况

- 读原文：整篇通读 1 次（86 轮全部），逐窗处理 42 个窗口（4 轮/步长 2），再全篇回查 1 次（P2，补入 C008/C017/C024/C025）。
- 补查：跨窗回查 T022–T038 的动机/门店/清单线索、T050–T058 的效率与履约条件、T066–T072 的隐私与功能发现、T078–T082 的改动意愿与访谈者总结。
- 修复次数：2 次（同一 attempt 内，见 repair-log.md）；首次成功构建前另有 1 次工程清理。
- 实际耗时（自报）：约 25 分钟。
- 停止原因：完成全部窗口与全篇校正；剩余为原文无法判定的需求粒度/替代关系，已转问题清单，不再循环。

## 6. 我没有做的事

- 独立语义审查：not_run（同一会话的自检不构成独立评审）。
- 形式化证明（精化充分性/完整性）：not_run。
- 人工接受或采纳：pending；目标 `review_status`/模型 `review` 保持待审。
- 未读取仓库其他目录、其他 run 目录、参考答案或联网检索；仅使用本任务目录与冻结技能。
