# 自检记录（生成方自检，非独立语义评审）

**性质声明**：以下第 1 节由本次生成会话自行编制，只是生成方自检，不是独立语义评审，也不构成形式证明或人工接受。

## 1. 生成方自检

### 1.1 是否压薄候选
未压薄。9 个窗口（4/步2，T000–T018 共 19 轮）逐窗处理，原始候选 20 条；含 2 个重叠窗口（W0002、W0009）无新增意图，也在 `passes` 中写明理由。第 1 节先保留整条复合表达（C002 同时含两个首要目标与一个目的），未先汇总为"主要需求"。

### 1.2 复合目标拆分
- C002（T003"2 of my primary goals"）拆为 G001 扩大连接数、G002 让人看到活跃、G003 获取现职员工推荐，处置记 `split`，并说明三者可独立满足。
- T007 的流程段按独立动作拆为 G004 搜索、G006 发邀请附言、G007 接受后对话；C005（查看经历）与 C008/C009（只选现职+校友）合为一处筛选 G005，理由是同属一个筛选动作，避免把"点击进入资料"这类操作机械建点。
- 未拆：C006/C010/C018 合并为 G006 的备注内容与限制（同一动作的多个限定，含 AND 与可选语气）；C011/C012 作为 G004 关键词选择理由并入 context。

### 1.3 条件/否定/强度是否丢失
- 条件："if they accept, then chat" 保留在 G007 的 context；仅接受后才可能对话，未接受则停留 pending 的例外保留。
- 否定：T009 "would not choose not to connect" 的排除项（前员工、只满足其一或不满足）写入 G005 statement。
- 强度："usually / maybe / sometimes / I think" 分别保留在 G006（可选提及）、G008（usually 且费用高）、G009（sometimes）、C012（信念）。
- 数量与限制：非会员 200 字符保留为 G006 的 context 条件；G001 不虚构阈值。
- 信念未当事实：C012（同校互助倾向）只作为 R3 的 assumption 与 G004 context，未写成事实依据。

### 1.4 精化组与反例
GR1（G003 ← G004/G005/G006/G007）经实际判断：正常场景 supports，异常场景（对方拒绝邀请/接受后仍不愿推荐；结果无合格人选）判为 counterexample，因此保持 `proposed` + `partial`，未标成立组，缺口写入 checks 与 questions。未为凑层级造根：G002 与 G003 为两个独立根，未另设总根；R1 与 R6/R7 只作实现方式/贡献，不合并成组（R6 与 R7 是替代手段，不构成 AND）。

### 1.5 覆盖与回查
每个原始候选恰好一条 `entries`（keep 5 / merge 9 / split 1 / exclude 5），每个最终目标均可追到候选。`source_checks` 16 条覆盖两个首要目标、流程四步、筛选标准、关键词理由、两种应对、200 字符限制，以及 5 条被排除项（话题说明、障碍、平台事实、耗时抱怨、访谈安排），逐条给出可核对理由。

## 2. 工程检查实际结果

- `coverage_check`：exit_code 0，structure `passed`，workflow `recorded`，pending 为空；counts：source_segments 19、windows 9、raw_candidates 20、final_goals 9、source_checks 16、actual_passes 1。
- `inspection`：structure `passed`，readiness `reviewable`；independent_semantic `not_run`，formal_proof `not_run`，human `pending`。
- `counts`：goals 9，relations 9，groups 1，established_groups 0，raw_candidates 20；support_labels：direct 9 / inferred 0 / insufficient 0 / contradicted 0；issues 10，blocking_issues 0；`downgraded` 为空，warnings 为空。

## 3. 未决问题清单

来自 `review_questions`（提取层）与 `decisions.questions`（模型层，已进入 goal-model.json 的 issues，全部 non-blocking）：
1. G003：转写 "for my 3rd company" 指代不明（正在申请的公司 / 确指第三家）。
2. G002："让人看到我在 LinkedIn 上活跃"是独立目标还是仅 G001 的动机。
3. G008：购买 Premium 是常规做法还是偶发替代（"usually" 与 "costs a lot" 并存）。
4. G006：200 字符限制是硬约束还是平台现状描述。
5. R3：同校背景提高推荐意愿属受访者信念，现仅作 assumption。
6. GR1：因推荐取决于对方接受与意愿而保持 proposed/partial，是否需补子目标才可称共同充分。
7. 模型层：是否接受 G002 与 G003 双根、不另造总根的结构。

## 4. 实际执行情况

- 读取原文：完整读 1 遍（19 轮全部），随后按 9 个窗口逐窗捕获 1 遍，再做 1 遍全篇校正（指代、条件继承、否定、例外、障碍与替代方式）。
- 补查：无额外定向补查；无新证据可解决剩余指代/强度问题，故停止该循环（记入 stop_reason）。
- 修复次数：1 次运行失败（`work/` 目录已存在，非 spec 问题），删除自建 `work/` 后原样重跑通过；`spec.json` 语义内容零改动，详见 `repair-log.md`。
- 耗时：自报约 20 分钟（未由工具观测）。模型/温度/token 消耗记 unknown。

## 5. 我没有做的事

- 独立语义审查：not_run（本文件是生成方自检）。
- 形式证明：not_run（组充分性为编制判断，结构检查不证明充分性）。
- 人工接受：pending（review 状态保持 pending；未将任何提问当作已回答）。
