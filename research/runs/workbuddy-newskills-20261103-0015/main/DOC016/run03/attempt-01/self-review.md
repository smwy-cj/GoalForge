# self-review（生成方自检）

> 本文件是**生成方自检**，不是独立语义评审，也不代表人工接受。语义复核、形式证明与人工决定均未执行。

## 1. 生成方自检

### 候选是否被压薄

- 逐窗（4 轮/步长 2，共 58 窗）捕获 **77 条**原始候选，覆盖 118 轮全部窗口；没有先压成“十几条主要需求”。
- 处置分布：keep 16、merge 43、exclude 17、split 1。合并多因受访者反复用不同说法描述同一动作（如 read later、hide、发布时间判断），每条合并均在 `ledger.entries` 给出理由；不是按出现频次抽一条代表。
- 排除项均给出具体理由：现状能力（应用学习行为）、功能描述（save to board、favorites、排序）、操作步骤（从顶部滚动、刷新取批次）、满意陈述（时间显示无改进）、障碍/应对（重复文章、看图识别）、收尾语。

### 复合目标是否拆分

- C015（T025“主要目标 + 股市 + 职业”）拆为 G001/G002/G003：总体资讯更新与两个独立目的分别有意图依据。
- C017/C018（T029）拆为 G004（快速大量获取）与 G005（整合理解），并用 R3 记录 `so that` 的实现方式关系。
- C072/C073/C074（T105 成功标准）分别归入 G005/G001/G015，未把一句成功标准压成一个混合目标。
- 未把点击、滚动、刷新、打开外部文章等步骤机械拆成目标；G007 保留“保存后细读”的动作与结果，步骤不入节点。

### 条件、否定、强度是否丢失

- 保留否定/避免：G008（不再显示）、G011（避免丢失进度）、G012（不点击已知收费媒体）、G018（不显示原始状态码）。
- 保留条件：G004/G005 的时间限制、G006 的发布/接收时间、G007 的“无时间深读/技术文章”、G010 的“跳转前”、G012 的“已知需订阅媒体”、G018 的“源 API 宕机”。
- 保留强度：G009“beneficial / great addition”、G016“to my personal opinion”、G003“often required”、G013“最高优先改进”、G005“10–15 分钟为成功标准”。未把偏好升级为强制。
- 未把现状当要求：应用“学习用户行为”、极简/抽象优点仅作背景，未建维持目标；未把抱怨直接当已证明障碍。
- 主体均为 Stakeholder；未把实现责任分配给软件或采访者。

### 精化组是否有反例未解决

- **成立组 0**，不是省略判断。逐族检查后均因不满足“共同充分 + 异常场景无缺口”而否决：
  1. 父 G005（10–15 分钟理解世界），子 G004（快速大量获取）+ G006（发布时间判断市场）：G006 只服务股市判断，不服务一般理解；且无法覆盖跨来源矛盾/重复信息的整合，异常场景有缺口。
  2. 父 G011（避免丢失进度），子 G010（订阅预警）+ G012（回避收费媒体）：两者是替代路径而非缺一不可，且都不能阻止应用自身无警告刷新。
  3. 父 G014（驾驶/运动中收听），子 G013（自然朗读）：单子目标不构成 AND 精化；收听还依赖移动端/音频输出，原文未提出相应目标。
- 以上均写入 `decisions.questions`（model 级，target_id=DOC016-goal-model），未把候选组绘成成立层级。
- R11（G009→G007）因“分类便于日后找到待细读文章”只有间接依据，标 `proposed`，不进入任何成立组。

### 是否有为凑层级造根

- 未造根目标、未固定层数；18 个目标保持多根结构（G001/G002/G003/G004/G005/G008/G009/G010/G011/G012/G013/G014/G015/G016/G017/G018 等均无父组）。
- 未为连边新增节点；11 条关系均引用已核验目标，方向按 contribution/operationalization 定义。

## 2. 工程检查实际结果

`coverage_check`（来自 attempt-summary.json）：

```json
{"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
 "counts": {"source_segments": 118, "windows": 58, "raw_candidates": 77,
            "final_goals": 18, "source_checks": 20, "actual_passes": 1,
            "dispositions": {"merge": 43, "exclude": 17, "keep": 16, "split": 1}}}
```

`inspection`：

```json
{"structure": "passed", "readiness": "reviewable",
 "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
```

`counts`：

```json
{"goals": 18, "relations": 11, "groups": 0, "established_groups": 0,
 "raw_candidates": 77,
 "support_labels": {"direct": 15, "contradicted": 0, "insufficient": 0, "inferred": 3},
 "issues": 14, "blocking_issues": 0}
```

- `downgraded` 为空：声明的 15 个 direct、3 个 inferred 均未被工具降级。
- 全部 77 条候选的 evidence quote 在对应 `source_id` 内逐字符唯一命中；无 ambiguous/not_found。
- 覆盖记录 20 条 source_checks，含重要原句、合并簇、排除项与不确定项。

## 3. 未决问题清单

来自 `decisions.questions`（8 条）：

1. **G011**：避免刷新丢失进度系由抱怨与绕行推断，是否应保留为目标而非仅作障碍记录？
2. **G016**：只保留一个保存入口，是产品要求还是个人偏好（原文限定 To my personal opinion）？
3. **G017**：按主题过滤同一媒体内容，是明确需求还是对推荐算法的不满？
4. **G018**：源 API 宕机时应显示何种“可理解提示”？原文未指定替代形式。
5. **G005**：10–15 分钟是硬性时间约束还是成功标准？
6. **model**：精化组候选（父 G005，子 G004+G006）已检查，不成立（G006 不服务一般理解；跨来源整合无覆盖）。
7. **model**：精化组候选（父 G011，子 G010+G012）已检查，不成立（替代路径而非缺一不可；无法防止应用自身刷新）。
8. **model**：精化组候选（父 G014，子 G013）已检查，不成立（单子目标；设备/音频依赖未成目标）。

另：R11 为 `proposed`（分类对细读的帮助只有间接依据），待确认；不表示充分精化。

`review_questions` 中 5 条与上述目标级问题内容重叠，分别服务提取阶段与建模阶段的记录；工具因此计 14 issues，但 `blocking_issues=0`。

## 4. 实际执行情况

- 读原文：完整通读 118 轮 1 遍；全篇校正与引文核验阶段再次逐轮回查关键片段，并逐条核对 77 条引文的唯一性。
- 窗口：58/58 全部 `processed`，无 `skipped`；`full_context_review.status=completed`。
- 补查：未新增 P2 候选；跨窗指代（the app/this web app=Feedly）、确认性问答（T016/T017、T028/T029、T098/T099、T102/T103）、条件继承、让步与相反证据均在 P1 内完成校正。
- 修复次数：2 次（prepare_source 目录占用；推断目标缺 inference.reason），均在同一 attempt-01 内修正，详见 `repair-log.md`。
- 实际耗时：约 10 分钟（自报，未计时）。
- 停止原因：完成 P1 全窗口提取、全篇校正、一次成功建模与交付；无新增有据意图，按预算停止补查。

## 5. 没有做的事

- 独立语义审查：**not_run**（本文件只是生成方自检，同一助手的自检不构成独立评审）。
- 形式证明：**not_run**（结构无环与引用有效不证明精化充分性）。
- 人工接受：**pending**（模型 review 为 pending；未把未反对视为采纳）。
- 未联网查找论文、案例答案或参考答案；未读取同文档 run01/run02、development_reference、baselines、benchmarks 等目录。

## 6. 交付

`delivery/`：`goal-model.html`、`goal-model.json`、`goal-model.md`、`goal-model.svg`、`goal-relations.svg`、`manifest.json`，附件含 extraction/judgments/kaos-decisions/source/inspection。
