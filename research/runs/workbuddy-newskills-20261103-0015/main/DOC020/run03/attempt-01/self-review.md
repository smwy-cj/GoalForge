# self-review（生成方自检）

> 本文件是**生成方自检**，由本次隔离生成会话自行编写，**不是独立语义评审**；独立语义审查、形式证明与人工接受均未执行。

## 1. 生成方自检

**候选是否被压薄**：原文 104 轮切成 51 个 4/2 重叠窗口，全部标为 processed；共捕获 39 条原始候选，未先压成“主要需求”。无意图的窗口（寒暄、澄清、频率问答、结尾）未造候选。

**复合是否拆分**：T015 的工作流拆成“分诊标记（C007，排除）/删除垃圾邮件（C008，并入 G006）/待办标记（C009，G007）”；T071-T073 的转发与 BCC 拆成 G020、G021，采访者的截止期场景限定由 C033 split 同时附到两者；T019+T021 的“AI 代写”和“字号/加粗”拆成 G008、G009（后者的格式动作在原文是独立一步）。T029 的“编辑已发邮件 + 收件人看到新版本 + 可查编辑历史”未机械拆开，因为三者是同一动作的结果链。

**条件/否定/强度是否丢失**：
- 保留 “rare”（G005）、“would rather receive some spans instead of ignoring some important messages”（G015）、“unless it's really reliable / not fully rely on it”（G017）、“probably not that practical”（G022）、“existing features / important when working on deadlines”（G020、G021）、“second priority / most important, every day”（G018、G019）。
- 明确否定项未转成目标：安全需求（C019）、“BBC/转发为现有功能但并非新要求”之外的现状、崩溃卡顿很少（C030）。“不想要安全”未被写成“避免不安全的系统”。
- 未把“could be one solution”（C027，采访者提议）升级为承诺；未把“market/BBC/routing test/spans”等转写词改写（已在 limitations 说明按原拼写引用）。

**精化组是否有未解决反例**：2 组均判为 `proposed + partial`，未进入成立层级。GR1（G023←G008、G012）的异常场景指出阅读侧还有高亮/提醒、写作侧还有附件检查与改已发邮件，边界未定；GR2（G014←G012、G013）的异常场景指出需按邮件执行任务或看附件时仍要读全文。两组均写了 normal + exception 检查，异常项 outcome=unknown。

**是否有为凑层级造根**：没有。唯一“上层”G023 是原文 T091 明示的“embed some AI assistant to help us read and write emails”，不是分析者概括；未新增任何泛化根目标，未把截止期协作、职业沟通等情境升格为目标。

**关系与组判断确实执行完毕**：逐对核对后仅建 5 条联系（4 supported、1 proposed）。逐条记录“已检查但无依据”的目标对（写入 kaos-decisions.json 的 model 级 question，摘要如下）：
- G002/G003/G004/G005：T009、T011 只是并列列举使用目的，彼此无目的-手段或先后原句；
- G020 与 G021：同属截止期情境下的并列功能，没有相互支撑句；
- G016→G001：投递可靠性的例子是网站注册/验证邮件，不是招聘邮件，未建边；
- G018→G001：只说搜索每天用，未说用于找招聘邮件，未建边；
- G017→G001：通知目标未与招聘邮件场景相连，未建边；
- G010 与 G008：改已发邮件与 AI 代写分属不同环节，无先后结果依据；
- G022：类别寻址与其他目标无任何目的/手段原句；
- 高亮（G013）是否属于“AI 助手”能力：T045 的 “this” 指代含糊，故未建 G013→G023。

## 2. 工程检查实际结果（复制 attempt-summary.json）

- coverage_check：exit_code 0，structure=passed，workflow=recorded，pending=[]；counts：source_segments 104、windows 51、raw_candidates 39、final_goals 23、source_checks 17、actual_passes 1、dispositions {keep 23, merge 8, split 1, exclude 7}。
- tracing：status=completed；declared_vs_effective_downgraded=[]（无 direct/inferred 被降级）。
- inspection：structure=passed，readiness=reviewable，independent_semantic=not_run，formal_proof=not_run，human=pending。
- counts：goals 23、relations 5、groups 2、established_groups 0、raw_candidates 39、support {direct 23, inferred 0, insufficient 0, contradicted 0}、issues 11（全部非阻断）、blocking_issues 0、warnings []。
- 交付：delivery/goal-model.html、goal-model.json、goal-model.md、goal-model.svg、goal-relations.svg、manifest.json 及 attachments（extraction.json、judgments.json、kaos-decisions.json、inspection.json、source.txt）。

## 3. 未决问题清单

来自 review_questions / decisions.questions / blocking issue（blocking 为空）：
1. G022 类别/协议寻址被受访者自称“可能不实用”，是否保留为正式目标。
2. G017 重要邮件提醒是否必须等识别可靠后才提供（条件强度）。
3. G015 垃圾邮件误判与“不漏招聘信息”是否同一情境（决定 R5 由 proposed 是否可升）。
4. G023 “read and write” 的范围是否包含高亮、分类、提醒、附件检查（决定 GR1 完整性）。
5. G014 是否采纳采访者的周期性汇总方案（受访者仅“could be one solution”）。
6. GR2 的异常场景（需按邮件执行任务/看附件）未解决，完整性存疑。
7. R5 的“重要邮件”是否可限定为招聘类邮件。

## 4. 实际执行情况

- 读原文 2 遍：先整篇通读 104 轮（T000-T103），再按 51 个窗口逐窗捕获，最后做一次全篇回查（指代、问答范围、条件继承、例外、相反证据）。
- 补查：对 T029 新旧版本指代、T045-T047 “this”、T053-T055 采访者提议、T071-T075 “BBC”=BCC、T087 三功能排序、T091-T093 自我限定做了定向回查；补查未新增候选，故只有 P1。
- 修复 2 次（见 repair-log.md），均在同一 attempt 内完成。
- 实际耗时：自报约 45–60 分钟（未精确计时）。
- 停止原因：完成一次全量窗口提取与全篇回查；精化未找到可支撑“成立组”的依据，按预算停止并保留 7 项待确认问题。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件是生成方自检，不具独立性）。
- 形式证明（精化充分性、完整性）：not_run；组仅以分析假设场景检查，未证明。
- 人工接受：pending；未代替用户采纳，review 状态保持 pending。
- 未读取仓库其他目录、其他 run、development_reference/baselines，未联网检索答案。
