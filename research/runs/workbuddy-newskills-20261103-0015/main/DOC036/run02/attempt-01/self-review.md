# DOC036 run02 attempt-01 自检

> 本文件是**生成方自检**，不是独立语义评审。生成、判断与自检由同一隔离会话完成，不构成独立复核或人工采纳。

## 1. 生成方自检

**候选是否被压薄。** 首轮按 38 个窗口（4 轮/步长 2）逐窗捕获，未先做"主要需求"摘要：28 条原始候选中，15 条 keep、13 条 merge，无 exclude/uncertain。寒暄窗与采访者独白窗记 processed 但无候选，均写了理由。

**复合目标拆分。** 3 处原始复合候选被拆或收窄：
- C003（看到联系方式→致电/WhatsApp）保留为独立联系目标 G003，不把"取联系方式"单列；
- C024（商家页标价）与 C025/C026（询价、付款）拆为 G015、G016，因为标价是页面能力、付款是交易动作，可独立满足；
- C027/C028（确认地址、派送电话后取货）合并为 G017，二者是同一交付结果的两个环节，不构成两个可独立验收的结果。

**条件、否定、强度是否丢失。**
- 否定/避免：G005（先交货再付款）保留为避免型目标，未改写成"要求平台担保"。
- 强度：G015 保留 "I feel like they should" 的建议强度；G007 保留 "good feature" 的偏好强度；G003 保留"优先指定号码而非站内聊天"的偏好及理由（更快、卖家不一定在线）。
- 条件：G002 保留"结果不足时追加地点词"这一选定方式；G013 保留"登出并删除应用"这一具体做法；G005 保留"卖家身份不可核实"的适用情境。
- 例外/更正：采访者 T061 的"排名系统"被 T062 明确否定（"It doesn't really run"），因此没有建"排名"目标，只保留按互动模式判断可信度的 G008，并写入 source_check S14。
- 未把抱怨直接当目标：无限滚动/成瘾描述只作为 G013 的动机，未单独造"反成瘾功能"目标；恶意账号只作为 G005 的背景，未造"账号审核"目标。
- 未把现状当要求：hashtag/群组机制（T044）判为现状说明，excluded（S15）。

**精化组是否有反例未解决（逐条记录"已检查但无依据"）。**
1. 曾评估 G016（付款）+ G017（收货）→ "取得所购商品"：付款与收货在流程上缺一不可，但父目标在原文只有流程叙述（T058），无独立目标表述，另造父目标即为凑层级造根；且恶意账号收钱不发货（T014、T062）是明确异常反例 → 不建组。
2. G002（按品名搜索）+ G006（无目标浏览）→ "找到合适卖家"：二者是"知道要买什么/不知道要买什么"的替代路径，任一单独成立，属 OR 而非 AND → 不建组。
3. G010（在线状态）+ G011（帖子可见性）→ "个人状态仅好友可见"：父目标为分析者抽象，原文分述两件事；且私有账号能否限制在线状态无依据 → 不建组。
4. G015（看到标价）+ G003（联系卖家）→ G016（付款）：二者只是付款前提，不能共同充分实现付款 → 不建组。
结论：`groups` 为空，成立组 0；上述判断同时写入 `kaos-decisions.json` 的 model 级 questions，未以空数组掩盖该阶段。

**联系是否成立、方向是否写反。** 10 条全部 supported，每条另有原文关系句：specialization 1（G001 具体场合→G014 一般"新地点找本地卖家"）、operationalization 1（G002 搜索→G001 找礼物卖家）、precedes 3（找账号→联系、联系/询价→付款、付款→收货）、contribution 5（标价→付款、可信度判断→付款、先交货后付款→付款、免登录→找卖家、历史搜索复用→找卖家）。未把"相关/同主题/先后"升级为精化；贡献边未被当作充分性。另逐对检查但未建边：G010/G011、G004 与 G001/G014、G012 与购物目标、G013 与 G009、G006 与 G014，理由已写入 model 级 question。

**是否有为凑层级造根。** 无。唯一较上位的 G014 是受访者自述（T056"would quickly help you to see where vendors are... which number to call which products they have"），不是分析者概括；其余目标均为并列或过程目标，模型呈现多根。

## 2. 工程检查实际结果（来自 attempt-summary.json）

```
coverage_check = {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
 "counts": {"source_segments": 77, "windows": 38, "raw_candidates": 28, "final_goals": 17,
            "source_checks": 16, "actual_passes": 1, "dispositions": {"keep": 15, "merge": 13}}}
tracing_status = "completed"
declared_vs_effective_downgraded = []
inspection = {"structure": "passed", "readiness": "reviewable",
              "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
counts = {"goals": 17, "relations": 10, "groups": 0, "established_groups": 0,
          "raw_candidates": 28,
          "support_labels": {"direct": 17, "inferred": 0, "insufficient": 0, "contradicted": 0},
          "issues": 8, "blocking_issues": 0}
warnings = []
```

有效支持分布：direct 17 / inferred 0 / insufficient 0 / contradicted 0。声明的 direct/inferred 无一被降级，`unsupported_parts` 全部为空，与"整句受支持"一致。

## 3. 未决问题

来自 review_questions（均为非阻断）：
1. G009：T072 的 "Yeah. Yes." 同时回应匿名浏览与匿名发布，是否应另立"匿名发布"目标？（现只保留 T052 明说的免登录浏览）
2. G015：商家页标价是否应为强制要求？（原句为建议强度，且 T058 给出商家不标价可保留价格咨询反馈的反面理由）
3. G008：以点赞/评论判断可信度依赖平台既有互动数据；新概念若无该类数据，该目标是否仍成立？

来自 decisions.questions（model 级，均为非阻断）：4 条精化组"已检查但不成立"的记录（见第 1 节）与 1 条"已检查但未建联系"的目标对清单。

blocking issue：0。readiness=reviewable 仅表示结构、引文与绑定通过，不表示语义已被独立确认。

## 4. 实际执行情况

- 原文读取：`source/DOC036.json` 77 轮全部读完（分 4 批输出），另按 38 个窗口逐窗过一遍；无跳读。
- 补查：1 次全篇校正（指代、条件继承、例外、相反证据），未新增 P2 候选；T062 的更正与 T072 的合并确认均回查了相邻轮次。
- 修复次数：0 次重跑（首次 harness 成功）；运行前用脚本校验了全部引文的逐字符唯一命中，修正 1 处 T062 引文大小写（"It just helps…"），属写入前的自校验，不在 attempt 内另立修复轮。
- 实际耗时：约 40 分钟（自报，粗略估计；harness 本身 8 秒）。
- 停止原因：全部窗口处理完毕且全篇校正后无新的有据意图；3 项语义问题保留，不追求目标/组数量。

## 5. 本会话没有做的事

- 独立语义审查：not_run（同一会话的自检不构成独立评审）。
- 形式证明：not_run（精化充分性来自编制判断，工具只验证结构与引文）。
- 人工接受：pending（review 状态保持 pending，未推断任何采纳）。
- 未联网查证 Instagram 实际功能、地区差异或转写音频。
