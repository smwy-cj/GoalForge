# 自检记录（生成方自检）

> **这是生成方自检，不是独立语义评审。** 同一上下文、同一作者完成提取、判断与建模，未引入第三方复核；
> 独立语义审查、形式证明均为 not_run，人工接受仍为 pending。

## 1. 生成方自检要点

**候选是否被压薄**：按 4 轮/步长 2 生成 58 个窗口，逐窗捕获后保留 40 条原始候选（含复合表达），未先压成
“十几条主要需求”。T009/T011/T015/T019/T025/T027/T029/T031/T037/T041/T045/T049/T053/T057/T059/T067/T071/
T075/T081/T083/T093/T095/T097/T101/T105/T107/T091/T073/T043 均进入了候选或有明确排除理由；
T000-T008、T110-T117 为寒暄/收尾，无意图，未造候选。

**复合目标是否拆分**：C016（极简+摘要→有限时间获取信息）按结果分为时间目标 G007 与维持目标 G019；
C014（两个最常用功能）拆为 G009（保存待读）与 G010（隐藏/标记已读）；C006（编程类+科技股）把个股行情归 G002、
行业跟踪归 G004。未按动词数机械拆分（如“点击 mark as read→换批”保留为单一目标 G011）。

**条件/否定/强度是否丢失**：G005 保留 “usually” 的可让步性，并在 context 注明“想细读仍会跳原站”，避免升级为
“一律不跳转”；G008 限定为“感兴趣的新闻”；G013/G015 保留 appreciate / would be beneficial 的建议强度；
G007 的阈值按原文 “1015 min” 记为“约 10-15 分钟”，未编造更精确阈值；G014 保留“返回时无提示刷新”的条件；
G010 保留“mark as read 或 hide”的或选项。

**样本外推/现状变要求**：C012（应用会学习用户行为）判为 uncertain 未建目标；C036（明确表示时间显示无需改进）
作为相反证据排除；C037/C038/C039 为满意表态、使用事实与故障描述，均未升格为目标；G019 作为维持意图明确标为
inferred 并留问题，未当既成事实。

**精化组是否有未解决反例**：只有 GR1（父 G001，子 G002/G003/G004）标为 supported+complete，依据是 T015 自述
只设三类 + T025 把“跟上三类”整体列为主目标，且 3 条 normal/exception 场景检查全部 supports。GR2（父 G007，
子 G006/G019）因“跨媒体重复报道约 80% 滚动”这一自述反例无法在 10-15 分钟内覆盖足够多不同事件，仍为
proposed+partial，反例写进 checks 与 questions，未强行成立。

**是否为凑层级造根**：未造泛化根节点。G020（交易判断目的）由 T016 归述 + T017 “Exactly” 直接确认；
G001（跟上三类）为受访者自述的“main goals”，二者都不是为连边新增的摘要节点。G016、G008 保持孤立，未补边。

**引文与支持**：所有 quote 均逐字符匹配原文（脚本核验 0 处 miss / 0 处 ambiguous）；direct/inferred 目标的
`unsupported_parts` 全为空，工具未发生降级。原文转写误差（“market train”、“beatly/Feed LY”、“1015 min”）
在 limitations 中说明，引用保留原样。

## 2. 工程检查实际结果（摘自 attempt-summary.json）

```json
"coverage_check": {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
  "counts": {"source_segments": 118, "windows": 58, "raw_candidates": 40, "final_goals": 20,
             "source_checks": 10, "actual_passes": 2,
             "dispositions": {"merge": 10, "keep": 20, "uncertain": 2, "split": 1, "exclude": 7}}}
"tracing_status": "completed"
"inspection": {"structure": "passed", "readiness": "reviewable",
               "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
"counts": {"goals": 20, "relations": 14, "groups": 2, "established_groups": 1, "raw_candidates": 40,
           "support_labels": {"direct": 17, "inferred": 3, "insufficient": 0, "contradicted": 0},
           "issues": 11, "blocking_issues": 0}
"declared_vs_effective_downgraded": []; "warnings": []
```

## 3. 未决问题清单（全部 non-blocking，来自 review_questions 与 decisions.questions）

1. G016：按类型屏蔽单一媒体的新闻，是明确要求还是仅对现状的抱怨？强度与采纳未知。
2. G019：极简与摘要优先是否需作为维持要求？
3. G011：“换一批新闻”是独立目标还是浏览流程步骤？
4. G014：避免进度丢失是否要求记住已读位置并在返回后恢复？机制未知。
5. GR2：摘要+极简版式是否足以在约 10-15 分钟内完成信息覆盖？组仍为 proposed+partial。
6. model 级（DOC016-goal-model）：
   - 跨媒体重复报道（C019）是否应作为需消除的障碍单列；
   - 已检查但未成立的联系逐条记录在 `kaos-decisions.json` 的 model 级 question 中：
     C019→G007（仅障碍、受访者称无规避方式）、G016→G007（原文只谈算法灵活性、未涉及时长）、
     G008→G007（读全文与限时多读方向相反）、G010→G011 与 G012→G008（仅界面操作先后，不构成 precedes）、
     G017→G020（无原文联系）、G002/G003/G004 之间（并列无具体化或贡献依据）、G020 与 G018 之间（并列目的）；
   - 即“关系建模与精化组判断已真正执行”，不成立项均写明理由，未留空。

## 4. 实际执行情况

- 读原文：整篇通读 1 次（118 轮，分 3 段读取）+ 全文校正回查 1 次（P2，58 窗全部标记 processed）；
  另对 12 处关键原句做定位核验（含 T033/T037 重复报道、T045 屏蔽粒度、T057/T059/T067 订阅墙与刷新、
  T101 优点、T105/T107 成功标准）。
- 补查：有，见 P2；未新增有据意图，故未再开第 3 轮。
- 修复次数：1 次（补齐 3 个 inferred 目标的 inference 字段，详见 repair-log.md）。
- 实际耗时（自报，含读技能与写 spec）：约 40 分钟；模型/温度/token 用量未知，记 unknown。
- 停止原因：58 窗全覆盖、全文校正完成、无新增有据意图，未决问题已落到具体目标/组，按预算停止。

## 5. 没有做的事

- 独立语义审查：not_run（本文件为生成方自检，不等于独立评审）。
- 形式证明（精化充分性/完整性的形式化验证）：not_run；supported+complete 仅为编制者判断。
- 人工接受：pending；未从分项意见推断任何认可。
- 未读取仓库其他目录、同文档其他 run、任何参考答案或历史标注；未联网检索。
