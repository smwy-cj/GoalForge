# 自检与交付记录（生成方自检）

> 本文件是**生成方自检**，由同一生成会话在交付前编写，**不是独立语义评审**，也不构成形式证明或人工接受。

## 1. 生成方自检

- **是否压薄候选**：原文 142 轮分 70 个 4/2 重叠窗口逐窗处理，共保留 32 条原始候选（P1，无二次采样）。未先压成“主要需求”清单；保留 7 条排除项（导航步骤、页面混用困惑、采访者归纳、点击关闭、手机缓冲等）及其理由。
- **复合目标拆分**：C001 拆为 G001（一般提交）与 G002（代码仓库提交，另有即时自动评分结果）；理由与该路线独立结果写入 entries。C018/C019/C020/C023 属同一“找片”核心动作的方法与条件，合并为 G010 而非拆点。
- **条件/否定/强度**：G002 保留“非最终成绩”；G007 保留“仅 Gradescope 有该功能、Canvas 只能邮件或放弃、偏好 Slack”的条件；G012 保留“不看 Shorts、偏短、可乱序/跳过”；G014 保留 “biggest wish / probably / 玩笑例子”；G016 为明确避免型目标；G015 保留反事实偏好语气。未把偏好升级为强制，未把信念当事实。
- **为凑层级造根**：未造根目标。16 个目标均为多根/孤立结构，G016、G008、G006、G005 等保持独立。
- **精化组判断（逐项说明，非留空）**：groups 为空是逐项检查后的结论，不是省略。
  1. G010 + G011 共同满足 G009：检查后不成立。视频长度匹配不能保证内容合口味；原文亦说若难看看几分钟就离开，存在反例，缺一不可不成立。
  2. G003 + G004 共同满足“知道哪里可改进”：不成立。原文没有该上层目标；评语与 rubric 是两种反馈来源，非共同充分，且无“缺一不可”依据。
  3. G001 由 G002 单项具体化：不成立为组。单一子目标只覆盖代码类作业，不构成完整方案；已按 specialization 联系（R1）记录。
  4. 其余（G005/G006/G007 之间、G012/G013 之间）仅同主题或操作先后，原文无“共同满足”自述，未建组。
  以上均写入 `kaos-decisions.json` 的 model 级 question（target_id=DOC012-goal-model）。
- **关系方向复核**：R1 具体化（代码→一般）、R2 实现方式（找片→娱乐）、R3/R4 贡献（长度匹配、预下载→娱乐）、R5 过程先后（提交→反馈）。逐项核对端点原义，未把“帮助”写成充分精化，未把顺序写成因果。均为 supported，无 proposed/rejected。
- **未解决反例**：R4 保留“这些不一定是想花的时间”的限制，rationale 中说明不等于娱乐需求在所有场景满足；未因此撤回关系，也未据此建组。

## 2. 工程检查实际结果

- coverage_check：`exit_code=0`，`structure=passed`，`workflow=recorded`，`pending=[]`
  - counts：source_segments=142，windows=70，raw_candidates=32，final_goals=16，source_checks=25，actual_passes=1；dispositions：split=1、merge=10、keep=14、exclude=7
- tracing：`status=completed`，declared_vs_effective_downgraded=`[]`
- inspect：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`
- counts：goals=16，relations=5，groups=0（成立组=0），support_labels：direct=16、inferred=0、insufficient=0、contradicted=0；issues=8，blocking_issues=0；warnings=[]

## 3. 未决问题

1. G014：评论者测试愿望夹带 IQ/酒精测试等玩笑式夸张，是否作为正式产品要求（extraction review_question + decisions.question 各一条）。
2. G008：“复核转写并按时提交个人作业”属访谈课程作业流程，是否纳入被访产品范围。
3. G001/G002：代码提交是否应作为一般提交的具体化单列（粒度确认）。
4. G006：评论定位是现状需求还是仅反馈可用性问题。
5. 转写识别不确定：`recreate request`（按上下文解为复核请求）、`grade school/gray scope`（Gradescope）、`cameras`（Canvas）、`10Â h`；已写入 limitations，需回听录音核对。

## 4. 实际执行情况

- 原文读取：`source/DOC012.json` 142 轮全部读完（分 5 段打印阅读），另以 70 个 4/2 窗口核对覆盖。
- 补查：做了一次全篇校正（前后两段角色互换、跨轮指代、条件继承、Shorts 与 short-form 的区别、T118 缓冲与 T055 页面混用等相反/限制证据）；未发现需另记 P2 的新候选。
- 修复次数：0（首次 harness 运行成功，无降级、无 ambiguous 引文）。
- 自报耗时：约 40 分钟（含技能阅读与引文逐字核验）。
- 停止原因：完成一次基础全窗提取与全篇校正，无新的有据意图，保留上述未决问题停止。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件是生成方自检，同一会话不能自称独立）。
- 形式化证明：not_run；精化充分性判断仅为编制者判断。
- 人工接受：pending；`review.status=pending`，未推断任何采纳。
- 未读取任何历史目标、参考模型、其他 run 目录或网络资料。
