# 生成方自检（self-review）

> 本文件是**生成方自检**，不是独立语义评审；同一会话中的自查不构成独立复核。

## 1. 生成方自检

- 候选是否被压薄：未压薄。33 个窗口逐窗记录，共 24 条原始候选，包含现状使用（C001–C003）、现状能力与满意项（C004–C007、C009、C017、C019、C023、C024）、障碍/背景（C010、C011、C016、C020）、采访者任务（C012）与明确诉求（C008、C013、C014、C018、C021、C022）。没有把访谈压成“几条主要需求”。
- 复合目标拆分：C013 一句同时含“找不到限额设置”与“卡区不直观、要更好”，拆为 G003（限额能力）与 G004（可达性），共同条件与局部条件分别保留；C014 的“以后会用、当前资金多在储蓄账户”写入 G003 的 context，未升级为当前紧迫需求。
- 条件/否定/强度：保留 “at some point”“most of my funds are in my savings account”“not really sure”“would be great / would really like”（愿望而非强制），“no text chat”“no limit option”等否定均保留；未把“可以考虑”式偏好写成必须。
- 现状未自动变要求：C004/C005/C009/C017/C019/C023/C024 均以“正面评价但无维持/改进意图”排除，并在 entries 写明理由；未因“已实现”删掉真正诉求。
- 相反证据：T017“完美、无缺失功能”与 T021/T037 的具体缺口冲突，已在 S3 记录并以后续具体操作证据为准；G002/G003 的判断理由中未掩盖该张力。
- 精化组反例：逐个检查潜在父目标（G003、G004、G005）与子目标组合。G004 仅对 G003 有贡献（帮助找到限额设置），不构成“共同满足即充分”的 AND 组；其余目标为独立结果。异常场景（只减少点击但网站仍无限额功能、只有聊天入口但不能办理业务）均无法由现有子目标共同覆盖，故不建成立组。
- 是否造根：未造。没有把“让网站替代手机 app”等泛化目的写成根目标；G001–G005 均为可直接引用的具体诉求。
- 关系方向：唯一的 R1 为 G004（更少点击到达卡管理）→ G003（网站设置限额），方向为“有帮助的目标 → 受帮助的目标”，未写成因果或精化。

## 2. 工程检查实际结果

- coverage_check：`structure=passed`，`workflow=recorded`，`pending=[]`；counts：segments 67、windows 33、raw_candidates 24、final_goals 5、source_checks 18、actual_passes 1；dispositions：exclude 18 / keep 5 / split 1。
- tracing：`completed`；declared_vs_effective_downgraded = `[]`。
- inspection：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`。
- counts：goals 5，relations 1，groups 0，established_groups 0，issues 4，blocking_issues 0；support_labels：direct 5 / inferred 0 / insufficient 0 / contradicted 0。

## 3. 未决问题清单

1. G003：限额功能在手机 app 可用而网站缺失，但受访者称资金多在储蓄账户、当前影响有限，仅表示“以后会用”；应视为当前需求还是有条件的后续偏好。
2. G004：“七八次点击才能锁卡”是单次经验，是否足以概括“重要功能应更易访问”，还是仅针对锁卡/解锁。
3. 模型级：已逐对检查 5 个目标 × 4 种联系类型，仅 G004→G003 有原文依据，其余无关系原句，不建边。
4. 模型级：已检查以 G003/G004/G005 为父目标的 AND 组，无共同充分性依据，不建成立组；异常场景未能由现有子目标覆盖。

## 4. 实际执行情况

- 原文通读：完整读取 67 轮 1 遍；随后按 33 个 4/2 窗口逐窗捕获；全篇校正阶段针对性回查 T017、T021、T023、T025、T035、T037、T041、T043、T045、T053、T055、T059、T061。
- 补查：1 次全篇回查（无新增 pass_id，未发现首轮之外的新有据意图）。
- 修复：0 次（首次 harness 即通过，无降级、无 warning）。
- 实际耗时（自报）：约 25 分钟。
- 停止原因：完成全量窗口处理与全篇校正；无新增有据意图，剩余不确定项已记录并停止。

## 5. 没有做的事

- 独立语义审查：not_run（本文件仅为生成方自检）。
- 形式证明：not_run。
- 人工接受：pending（模型 review 状态为 pending，未冒充用户采纳）。
- 未读取仓库其他目录、其他 run 或任何参考答案；未联网检索论文或案例。
