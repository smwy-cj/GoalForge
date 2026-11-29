# self-review（生成方自检；**不是**独立语义评审）

> 本文件由同一生成会话编写，属编制者自检，不构成独立审查、形式证明或人工接受。

## 1. 生成方自检

### 1.1 候选是否被压薄
- 98 轮全文按 4 轮窗口 / 步长 2 切为 48 个窗口，逐窗捕获，共 33 条原始候选（C001–C033），未先压缩成“主要需求”。
- 无意图的窗口（如 T007“Say that again”、T027–T028 追问、T085–T088“Hmm/let me think”）确实没有候选，已在 pass 记录中记为 processed。
- 覆盖 10 exclude 条目，均给出可核对理由（评价、现状、假设性能力、障碍/症状、传闻），并非以“出现少”为由删除。

### 1.2 复合目标是否拆分
- C015（“小频道也烦人 + 提示音不好听”）split 为 G005（避免听到提示音）与 G006（换成更悦耳音效），两者是可独立满足的不同结果；其中“小频道也烦人”未升级为目标。
- C001（偏好群聊/通话/私信而非发帖）未单独成目标，作为 G001 的所选方式保留在 statement 与 context，属“操作方式随目标保留”。
- C003（次要平台承载视频通话）有独立触发条件，未并入 G001。
- C007（小圈子一起玩 Valorant）并入 G001 的社交游戏情境，未另立目标。

### 1.3 条件 / 否定 / 强度是否丢失
- 条件：G002 保留“既有平台不支持通话时”；G004 保留“较大的公开频道”；G007 保留“长时间离开后返回”；R1 条件与之一致。
- 否定：G001 保留“而非发帖类功能”；G004 保留“不再持续触发”；G008 保留“不转向支持资源”。
- 强度：G006 保留 `ideally/should` 的建议强度并写入 context；G007 保留 `usually`（对应 “a lot of times”）；G010 明确只推断“可控”，不推断阈值。
- 未把抱怨直接当需求：C020（陌生人好友请求）虽属受访者困扰，但原文未提出任何希望改变的结果或措施，按“抱怨不自动成为目标”处理为 exclude，并在 `source_checks.S8` 记录。这是一处可能被读作“抽取偏保守”的判断，已在未决清单中标出。

### 1.4 精化组是否有未解决反例
- 只有 1 个候选组 GR1（父 G010，子 G004+G005），`status=proposed`、`completeness=partial`。
- 异常场景明确给出反例：小频道仍会烦人、提示音本身仍不好听，故“静音大频道 + 常开勿扰”不构成共同充分；已在 checks 与 questions 中保留，不计入成立组。
- 成立组数 0，未为凑层级补节点或把贡献/替代关系画成精化。

### 1.5 是否为凑层级造根
- 唯一推断出来的上层目标 G010 有正面依据（T047 的 overwhelming 评价 + T049/T053 两项应对），并以 G004、G005 为 `basis_candidate_ids`；未再向上造更泛的根。
- 未新增“使用 Discord”这类泛化根目标。

### 1.6 关系建模实际执行情况（逐项）
- R1 `G002 → G001` operationalization/supported：方式（次要平台承载视频通话）→ 目的（与朋友在线交谈），原句 T013 直接支持。
- R2 `G004 → G010` contribution/supported：静音大频道减少持续通知，原文给出“会持续触发”的理由。
- R3 `G005 → G010` contribution/supported：勿扰抑制提示音与提醒，条件与假设写明只声称部分帮助。
- **已检查但无依据、故未建边的目标对**（同时写入 `kaos-decisions.json` 的 model 级 question）：
  1. G003 与 G001 / G002：仅同属 Discord 使用场景，原文没有说阅读频道内容会帮助通话或交谈（相关≠帮助）。
  2. G006 与 G005：同一提示音困扰的两种应对，互为替代，一种做法不实现另一种。
  3. G007 与 G004 / G005：仅同属通知处理流程，原文未说明清理积压会帮助静音或勿扰。
  4. G008 与 G001：障碍应对与受阻目的，原文未把“等待恢复”当作实现交谈的手段，避免把操作先后当精化。
  5. G009 与 G001：DM 菜单可用性影响私信使用属分析者推断，原文未给出该因果句，故不建边。
- 方向复核：未出现把目的写成 source 的情况；R1 的方向为“具体方式→一般目的”，符合 operationalization 定义。

## 2. 工程检查实际结果

- coverage_check：`exit_code=0`，`structure=passed`，`workflow=recorded`，`pending=[]`；
  counts：`source_segments=98`，`windows=48`，`raw_candidates=33`，`final_goals=10`，`source_checks=15`，`actual_passes=1`，
  dispositions：`keep=10 / merge=12 / split=1 / exclude=10`。
- inspection：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`。
- counts：`goals=10`，`relations=3`，`groups=1`，`established_groups=0`，`issues=7`，`blocking_issues=0`；
  support_labels：`direct=9 / inferred=1 / insufficient=0 / contradicted=0`；
  `declared_vs_effective_downgraded=[]`，`warnings=[]`，tracing_status=`completed`。

## 3. 未决问题清单

1. G009（`decisions.questions` + `review_questions`）：“把私信与添加联系人分开”是受访者明确方案，还是由其对比其他应用推出的分析者推断？当前标 direct，理由写在其 judgment 中。
2. G010（同）：通知负担是否应保留为独立的推断目标，还是仅作为对现状的评价？其成立与否影响 R2、R3 与 GR1。
3. GR1：是否补入覆盖小频道的子目标，或改为“换音效 / 静音 / 勿扰”的 OR 方案，再评估成立性。
4. 隐私困扰（C020）与账号被黑传闻（C021）只记录为背景，未建目标；如需按软目标处理，应回提取阶段补候选并重核，不能在本阶段补节点。
5. 转写识别异常（如 “Palm think”、“bomb is is not”、“Russian presentation”）按原文逐字引用，未做修正；含义依赖上下文判断。

## 4. 实际执行情况（自报）

- 读原文：3 次。第 1 次通读全部 98 轮（T000–T097）；第 2 次按 48 个窗口逐窗编号回溯（依窗口坐标表）；第 3 次做全篇校正（指代、条件继承、例外与相反证据）。
- 补查：有。重点复核 T003/T005/T013（交谈与次要平台）、T047–T059（通知痛点的评价与三项应对）、T067–T083（专业用途与连接问题应对）、T089–T095（DM 菜单）；未发现首轮之外的新有据意图，故未设 P2。
- 修复次数：1 次局部修复（S7 映射，见 `repair-log.md`），未改语义内容。
- 实际耗时：约 40 分钟（自报估算，含两次 harness 运行）。
- 停止原因：完成 1 轮初始窗口捕获 + 全篇校正；连续回查未出现新的有据意图，剩余问题属原文表述强度问题，无新证据可解，按技能要求停止该问题循环。

## 5. 没有做的事

- 独立语义审查：**not_run**（本文件是生成方自检，不是独立评审）。
- 形式化证明：**not_run**（精化充分性仅为编制判断，工具只验证结构与绑定）。
- 人工接受：**pending**（`review.status=pending`，未推断任何采纳）。
- 未联网核对 Discord 功能，未参考任何历史目标、关系、评分或其他 run 目录。
