# 自检记录（DOC036 / run01 / attempt-01）

> **这是生成方自检，不是独立语义评审。** 未执行独立语义审查、形式证明，也未取得人工接受。

## 1. 生成方自检

**是否压薄候选**：按 4 轮窗口 / 步长 2 的 38 个窗口逐窗捕获，未预设数量上限，冻结 43 条原始候选（含寒暄、groups 使用事实、社交功能评价等无目标片段），处置为 keep 14 / merge 19 / exclude 9 / uncertain 1。43 条全部有去向，未出现“只留十几条主要需求”的压缩。

**复合是否拆分**：拆开的是有独立意图依据的多动作，如“搜索卖家 / 看图集选品 / 筛选账号 / 联系卖家 / 完成付款”分别成为 G001/G002/G003/G005/G007，且各自条件独立核验。未机械拆的：搜索＋补地点词合为 G001（同一动作的触发条件）；付款＋确认地址＋等发货电话合为 G007（一个“完成下单”动作的步骤与预期结果）；“取得 bio 电话”只作为 G005 的条件。

**条件/否定/强度**：保留“prefer”而非强制（G005）、“should”请求（G006）、条件性规则（G004 仅对可疑账号先交付后付款）、例外（G012 在 Valentine's 期间保持登录）、否定（G009 明确“不登录也要能用”）。未把信念当事实：G003 的点赞/评论判据在语境中注明是本人启发式，且原文说明排名功能并不真正运行（C040）。

**精化组反例**：GR1 为 `proposed/partial`，异常场景写明“伪装互动的账号收款不发货”为反例（源自 T014 的亲身经历，按分析假设标注），另一异常（卖家只在应用内回复）为 unknown，故未升为成立组。成立组数 = 0，未为凑层级修改状态。

**是否造根**：G008 是原文自述的购物目的（“I use Instagram mainly to shop… I order from there”），不是分析者造的通用根；除此之外没有新增上层摘要节点。两个隐私目标（G010/G011）保持并列，没有合成“保护隐私”这样的构造性父目标。

**已知薄弱处（自认）**：G013（保存搜索结果）与 G007（完成下单）取自“现有做法＋正面评价”，其目标资格弱于带明确愿望/请求的目标；已在 disposition 理由中写明依据，供复核者优先检查。

## 2. 工程检查实际结果（复制 attempt-summary.json）

```json
"coverage_check": {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
  "counts": {"source_segments": 77, "windows": 38, "raw_candidates": 43, "final_goals": 15,
             "source_checks": 14, "actual_passes": 2,
             "dispositions": {"keep": 14, "merge": 19, "exclude": 9, "uncertain": 1}}}
"tracing_status": "completed"
"declared_vs_effective_downgraded": []
"inspection": {"structure": "passed", "readiness": "reviewable",
               "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
"counts": {"goals": 15, "relations": 8, "groups": 1, "established_groups": 0, "raw_candidates": 43,
           "support_labels": {"contradicted": 0, "insufficient": 0, "direct": 15, "inferred": 0},
           "issues": 15, "blocking_issues": 0}
"warnings": []
```

harness 输出：`ok=true, readiness=reviewable, coverage_workflow=recorded, downgraded=[], warnings=[]`。

## 3. 未决问题清单

1. **G004 / G007 付款顺序相反**：T014“先交付后付款”与 T058“先付款再确认地址”。现按情境区分（对可疑账号才先交付），未解决。
2. **G006 标价的反向顾虑**：他提出页面应标价，紧接着又猜测标价后人们不再询问、卖家得不到价格反馈，语义不确定，未写入条件。
3. **G009 与 G012 的张力**：免登录更方便，与他刻意限制使用（登出/删应用）方向相反，原文未给优先级。
4. **G003 判据强度**：仅“probably good”，且他明确说排名功能并不真正运行；已保留为条件，但仍可能被误读为系统能力。
5. **GR1 缺口**：异常场景（伪装互动账号收款不发货）无子目标覆盖，未把“交付保障/申诉”另立目标（原文无依据）。
6. **C042 匿名发帖**：仅采访者提出、受访者回“Yeah. Yes.”，保留 uncertain，未建目标。

### 关系与组：已检查但无依据 / 不成立的项（逐条）

- **未成立的组候选 1**：父 G008、子 {G001, G002}。搜索（已知买什么）与浏览图集（不知道买什么）是不同情形下的替代选品方式，属 OR，不同时必要。
- **未成立的组候选 2**：父 G014、子 {G001, G013}。搜索与“复用历史卖家”都是召回卖家的手段，可互相替代，非缺一不可。
- **未成立的组候选 3**：父“保护隐私”、子 {G010, G011}。父目标为分析者构造（原文只说“which is good”“helps weed away the evils”，未提出统一目的），且未覆盖资料页、关注列表、评论等其他泄露渠道，异常场景有缺口，故不建组。
- **未建立的联系**：G006→G007（标价是否促成付款，原文未述）；G011→G010（私密账号管发布内容、在线状态是另一套控制，互不覆盖）；G015→G008（实体市场购买与线上下单是并列渠道，非手段—目的）；G012→G009（方向相反，不构成支持）；G013→G008（“回头再买”只说明复用卖家，未说明帮助某次具体礼物购买，证据不足，故不连边）。
- 以上均写入 `kaos-decisions.json` 的 model 级问题（`target_id=DOC036-goal-model`），未以空数组掩盖。

## 4. 实际执行情况

- 原文：完整通读 2 遍（首读打印全部 77 轮；第二遍按 38 窗口＋跨窗回查）。
- 补查：P2 一轮，补入 T058 页面标价请求（C036）与 T071/T072 匿名发帖回应（C042）；核对采访者的复述（T015/T019/T033/T051/T053/T059/T061/T069/T071）是否被误当受访者意图。
- harness 调用 4 次：3 次失败（两次产物冲突、一次 source 场景缺证据），均在本目录修正后重跑，详见 `repair-log.md`；成功 1 次。
- 耗时：自报约 25 分钟（单会话，未计时）。
- 停止原因：38 窗口全部处理、整篇回查后无新有据意图；剩余分歧（付款顺序、标价顾虑、匿名与限用）原文无法解决，按未决问题保留。

## 5. 没有做的事

- 独立语义审查 **not_run**（本文件是生成方自检，同一助手的自检不构成独立评审）。
- 形式证明 **not_run**（未证明精化充分性、完整性或可实现性）。
- 人工接受 **pending**（review 状态保持待审，未从任何分项意见推断认可）。
- 未读取 development_reference / baselines / benchmarks / 其他 run 目录，未联网检索论文或参考答案。

## 6. 交付

`delivery/`：goal-model.html、goal-model.json、goal-model.md、goal-model.svg、goal-relations.svg、manifest.json、attachments/（extraction.json、judgments.json、source.txt、kaos-decisions.json、inspection.json）。
