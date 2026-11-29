# 自检记录（生成方自检，非独立语义评审）

> 本文件由生成该模型的同一助手编写，属于**生成方自检**，不构成独立语义审查、形式证明或人工接受。

## 1. 语义自检

- **候选是否被压薄**：27 轮全文按 4/步2 生成 13 个重叠窗口，逐窗捕获 25 条原始候选，覆盖 W0001–W0013（每窗至少一条候选；W0013 为道别语，确实无意图）。未先归并成“十几条主要需求”。
- **复合目标拆分**：T003 的 “either connect with someone new / or see the post / or browse job postings” 拆为 G004、G005、G006 三条，并在各自 context 标注“或”的替代关系，未改成 AND；T003 的网络扩展与行业更新拆为 G002、G003；T011 的组内看帖并入 G005（帖子来源），组内连接独立为 G011。
- **条件/否定/强度是否丢失**：保留 “usually want to”（G004–G006）、“if I find a group that looks active and relevant”（G010）、“once I'm a member”（G011）、“after turning on job alerts”“app 或 email 取决于设置”（G012）、“每日或每周”（G013）、弱市场让步（G001）。未把偏好升级为强制，未编造阈值/频率。
- **是否把功能走查当目标**：C018（saved jobs 导航）、C020（上传简历）、C021（open to work）为 “you can” 通用描述，无第一人称意图，排除并留理由；C016 的 “I believe 推荐基于已保存筛选” 只作假设，未当事实。
- **精化组是否有反例未解决**：GR1 的 exception 场景（隐私设置导致请求被忽略，T021）为 counterexample，故只保留 proposed/partial，未作为成立层级。
- **是否为凑层级造根**：未造根目标；15 条目标全部来自原始候选（keep 15 / merge 3 / exclude 7），无无来路节点；无成立精化组。

### 关系建模与精化组判断的实际执行

**联系（9 条，均 supported，端点均 direct）**：R1 G004→G002、R2 G009→G002（operationalization）；R3 G011→G002、R4 G005→G003、R7 G012→G006（contribution）；R5 G006→G001、R6 G007→G001（specialization）；R8 G007→G008、R9 G010→G011（precedes）。方向均按“具体→一般 / 方式→目的 / 有帮助→受帮助 / 先→后”核对，未出现自环或同型重复。

**精化组：逐对检查后成立 0 组，仅 1 个 proposed 候选组。** 已检查但无成立依据的组合及理由：

1. `G001 ← {G006, G007}`：二者是**逐项替代**的探索方式（原文 “various job boards” 说明渠道多样），不是缺一不可的 AND；任一条子目标都能独立满足“探索机会”的一部分，无共同充分性依据 → 不建组。
2. `G012 ← {G013}`：只有单一子目标，无法构成“共同满足”组；且 G013 是配置告警的手段，不是与 G012 互补的第二个结果 → 不建组。
3. `G002 ← {G004, G009}` / `G002 ← {G009, G011}`：子集之间是替代渠道，单独都无法覆盖网络扩展（内容曝光、档案可见度等未表达）→ 不成立。
4. `G007 ← {G007 的筛选条件, G015}`：G015 是当前**未实现**的期望（wish），不能充实现有条件组的子目标 → 不成立。
5. `G005/G006`、`G009/G011`、`G014/G015` 之间：仅同主题或同流程，无“缺一不可”的显式自述或流程语义 → 不建组。
6. 唯一保留的 GR1（`G002 ← {G004, G009, G011}`）因 T021 的隐私限制反例，标 proposed/partial 并写入 questions，不进入成立精化 DAG。

## 2. 工程检查实际结果（复制 attempt-summary.json）

- coverage_check：exit_code=0，structure=`passed`，workflow=`recorded`，pending=[]；counts：source_segments=27，windows=13，raw_candidates=25，final_goals=15，source_checks=10，actual_passes=1；dispositions：keep=15 / merge=3 / exclude=7。
- inspection：structure=`passed`，readiness=`reviewable`，independent_semantic=`not_run`，formal_proof=`not_run`，human=`pending`。
- counts：goals=15，relations=9，groups=1，established_groups=0，raw_candidates=25，support_labels：direct=15 / inferred=0 / insufficient=0 / contradicted=0；issues=9，blocking_issues=0。
- tracing_status=`completed`；downgraded=[]；warnings=[]（引文全部唯一精确命中）。
- delivery：`delivery/goal-model.html`、`goal-model.json`、`goal-model.md`、`goal-model.svg`、`goal-relations.svg`、`manifest.json`、`attachments/`。

## 3. 未决问题

来自 review_questions / decisions.questions（均无 blocking）：

1. G007：筛选粒度不足（T021）是否应作为 G007 的改进要求，而非仅由 G015 独立承接？
2. G009：隐私设置严格/非同一网络导致请求被忽略，是否需要补救目标？原文未提补救方式。
3. G012：“推荐基于已保存筛选”属受访者信念，未验证。
4. G013：未说明实际选用的频率与通知类型。
5. GR1（proposed）：组内连接属贡献而非充分途径，组内效果未知。
6. 覆盖记录工作流已 recorded，但 semantic_completeness=not_assessed，语义完整性仍需人工/独立复核。

## 4. 实际执行情况

- 读原文：完整读 1 遍（27 轮，8.3k 字符），并按 13 个重叠窗口逐窗回看；全篇校正阶段再核对指代、问答范围、条件继承、让步与例外（T003/T005/T007/T011/T013/T015/T017/T019/T021/T023）。
- 补查：0 次额外 pass（首轮窗口已覆盖全部窗口与全部关键句，未另立 P2）。
- 修复次数：0（首次 harness 即通过，无降级；未新建 attempt-02）。
- 耗时：约十余分钟（自报，未计时）。
- 停止原因：全部窗口 processed、处置无 pending、无可新增的有据意图；剩余分歧记入 questions。

## 5. 没有做的事

- 独立语义审查：not_run（本文件为生成方自检）。
- 形式证明 / 充分性机器验证：not_run（结构检查不等于语义成立）。
- 人工接受：pending。
- 未读取仓库其他目录、其他 run 目录或任何参考答案；未联网。
