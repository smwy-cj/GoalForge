# self-review（生成方自检，不是独立语义评审）

> 明确声明：本文是**生成方自检**。独立语义评审 not_run，形式证明 not_run，人工接受 pending。

## 1. 生成方自检

### 1.1 候选是否被压薄
- 逐窗（4 轮/步长 2，共 70 窗）捕获后共冻结 62 条原始候选，未先压成“主要需求”。处置分布：keep 26 / merge 20 / exclude 14 / split 2，全部 62 条各有一项 entries。
- 无意图窗口（寒暄、录音转写检查、访谈计时、收尾、课堂流程 T133/T134）记录为 processed 且给排除理由，未制造候选。
- 原文含两段互为采访的对话（T000-T071 作业提交；T072-T141 流媒体）。两段均逐窗处理，未因“同文档”合并成一份需求，也未整段丢弃；主体分别标注 `Stakeholder` 与 `Interviewer (interviewee on streaming)`。

### 1.2 复合目标是否拆分
- T031（提交过程）拆成 G002（取细节）/G003（文档上传）/G004（代码提交+即时自动评分），按“独立结果 + 按文件类型分流”拆，未按动词数机械拆。
- T049（Gradescope 功能）拆成 G004（自动评分）与 G012（剩余时间提示），两个功能各有独立价值陈述。
- T059 拆成 G007（评分细则子分）与 G008（实时估算成绩），用途不同（改进定位 vs 时间/加分决策），未合并。
- 未拆的：T039 的点击路径（dashboard→course→list）保留为操作步骤，排除不立目标，其直接结果由 G005 承接。

### 1.3 条件/否定/强度是否丢失
- 条件：“before the due date”（G001）；按文件类型选路线（G003/G004 context）；评论被放在全局位置（G006）；Canvas 有 rubric 而 Gradescope 没有（G007）；仅有教授开 Slack 时才有便利渠道（G010）；剩余骑行时间已知（G015）；事前好网络 + 高级版下载（G029）。
- 否定/避免：G023“不打扰他人”，G024“不再继续看劣质视频”，G014“不看 Shorts”。
- 强度：“almost always watch” 保留为几乎总会（G021）；“wish / biggest wish” 保留为愿望，不升级为强制（G025）；“pretty happy / big part of it” 保留为维持而非承诺（G028）。
- 比较基准：G014 对照 Shorts，G027 对照连续剧与电影，两者未合并，避免把“短/长”抹平成一个要求。

### 1.4 精化组是否有反例未解决
- GR1（G001←G002+G003）：异常场景核到反例——代码作业走 G004 而非 G003，且未覆盖截止时间与外部网站发布路线，故 `proposed + partial`，未进入成立 DAG。
- GR2（G013←G018+G015）：异常场景为“推荐无可看候选”与“视频质量差”，前者需 G020、后者需 G024，两者不在组内，判 `unknown`，故 `proposed + partial`。
- 因此成立组（supported+complete）为 0，符合“不为产出层级硬造”的要求。已另行在 questions 中提出是否改为 OR 方案、是否补入 G020/G024。

### 1.5 是否有为凑层级造根
- 未造根。唯一新增的推断上层目标是 G011（错误扣分被重审），依据是 T061 把“应用内申诉”与“联系教授解释问题”并列描述为对同一不满的处理（P2 记录为整理期发现，未伪称首轮）。
- 其余目标均为多根/孤立节点，未强加公共父目标。

### 1.6 支持标签
- direct 25，inferred 4（G010 便利渠道、G011 推断目的、G012 剩余时间软目标、G026 分类偏好），insufficient 0，contradicted 0，`downgraded=[]`（无 direct/inferred 被降级）。
- 全部 direct/inferred 的 `unsupported_parts` 为空；缺口只写在 rationale 与 limitations。
- 未把采访者归纳当事实：T056（“你的高层目标是提交与拿反馈”）受访者以“You know.”未确认，排除为 C019；T136 的收尾归纳同样排除（C059）。

## 2. 工程检查实际结果（复制 attempt-summary.json）

coverage_check:
```json
{"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
 "counts": {"source_segments": 142, "windows": 70, "raw_candidates": 62, "final_goals": 29,
            "source_checks": 12, "actual_passes": 2,
            "dispositions": {"keep": 26, "exclude": 14, "split": 2, "merge": 20}}}
```

inspection:
```json
{"structure": "passed", "readiness": "reviewable", "independent_semantic": "not_run",
 "formal_proof": "not_run", "human": "pending"}
```

counts:
```json
{"goals": 29, "relations": 12, "groups": 2, "established_groups": 0, "raw_candidates": 62,
 "support_labels": {"direct": 25, "inferred": 4, "insufficient": 0, "contradicted": 0},
 "issues": 19, "blocking_issues": 0}
```

其他：`downgraded=[]`、`warnings=[]`、`tracing_status=completed`、12 条关系全部 `supported`、2 组均 `proposed/partial`。

## 3. 未决问题清单

来自 review_questions（3 条）：
1. G005/G006：评论定位应作为独立目标还是仅作为查看反馈的受阻条件。
2. G013/G014/G027：Shorts 与短内容的比较基准不同，是否保持为两个目标。
3. G002/G011：两个归纳性目的的层级是否成立。

来自 decisions.questions（8 条，含 3 条“已检查但无依据”说明）：
4. model：一个文件含两段互为采访的对话，是否应拆分建模。
5. G011：应作为推断上层目标，还是把 G009/G010 视为 OR 替代。
6. GR1：文档路线与代码路线是否应拆成两个 OR 方案。
7. GR2：是否补入 G020/G024 后再判共同充分性。
8. G006：在评论被放在全局位置的课程中是否属受阻目标。
9-11. 已检查但无联系依据的逐条说明：提交域（G003/G004、G001/G012、G007/G008、G005/G008）、流媒体域（G016/G017/G021/G022/G023/G024/G025/G026/G027 之间及与 G013；G014 与 G027；G028 与 G018/G020）、跨域与组候选（两域无共同依据；G009+G010 为 OR；G006+G007 不足以满足 G005；G018+G020+G021 不足以覆盖视频质量）。

blocking issue：0。

## 4. 实际执行情况

- 原文读取：完整读取 142 轮（JSON 全文分段读完，另对 T031/T059/T061/T098 四个长轮次单独复核全文）。全篇回查 1 轮（P1 内的 full_context_review），定向补查 1 轮（P2，仅 W0030-W0032）。
- 补查：针对 T061 的申诉主题做了 P2，产出 C062→G011；其余窗口在 P2 记为 skipped 并写明理由。
- 修复次数：2 次重跑，均在同一 attempt-01 内完成（详见 repair-log.md）：①prepare_source 目录冲突；②补写“已检查但无依据”说明条目后重建。
- 耗时（自报）：约 55 分钟，其中读原文约 20 分钟、逐窗捕获与整理约 25 分钟、核验与重跑约 10 分钟。
- 停止原因：全部窗口处理完毕，关系与组判断已逐项给出结论；剩余未决项属需人工确认的语义取舍，无新证据可解，停止该循环。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件只是生成方自检）。
- 形式证明：not_run（结构无环与引文精确不构成充分性或完整性的证明）。
- 人工接受：pending（未提交任何真实用户意见，未把“未反对”当作采纳）。
- 未联网检索论文或参考答案；未读取仓库其他目录、其他 run 目录或任何参考结果。
