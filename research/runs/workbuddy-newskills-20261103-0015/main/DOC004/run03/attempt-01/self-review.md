# DOC004 run03 attempt-01 自检记录

> 本文是**生成方自检**，不是独立语义评审，也不构成人工接受。

## 1. 生成方自检

- **候选是否被压薄**：按 4 轮/步长 2 的 33 个窗口逐窗捕获，共 33 条原始候选（含复合表达），未先压成“主要需求”；无意图窗口（寒暄、确认登录、访谈指令）只记 processed 不造候选。
- **复合目标拆分**：T045 一段拆为 G011（预约日期）、G012（重复转账）、G013（发送前确认），各自有独立结果与独立收益表述；T021 的“设目标+每月应收支+跟踪进度”作为同一目标的组成保留，未按动词数拆分；T015 的账户概览与近期交易合并为 G003，避免同一“一眼可见”愿望重复建点。
- **条件/否定/强度**：保留 T017 的总体肯定（作为相反证据，未删）、T037 “that feature” 的指代、T035 的失败查找、T059 的“七八次点击”举例（未写成点击数阈值）、T028 的 100 美元示例（未写成需求阈值）、T055 的 “either...through an AI bot” 可选方式。
- **精化组反例**：未建立任何成立组；4 类候选组均在 `kaos-decisions.json` 的 questions 中逐条写明“已检查但无依据”的理由（见第 4 节），未留空。
- **是否为凑层级造根**：未造根目标；14 个目标均为可独立满足的句子级目标，4 条联系只连已成目标。

## 2. 工程检查实际结果

- coverage_check：`structure=passed`，`workflow=recorded`，`pending=[]`，`errors=[]`。
  - counts：source_segments 67，windows 33，raw_candidates 33，final_goals 14，source_checks 13，actual_passes 2；dispositions keep 14 / merge 8 / exclude 11。
- inspection：`structure=passed`，`readiness=reviewable`，`independent_semantic=not_run`，`formal_proof=not_run`，`human=pending`。
- counts：goals 14，relations 4，groups 0，established_groups 0，raw_candidates 33；support_labels direct 14 / inferred 0 / insufficient 0 / contradicted 0；issues 10（blocking 0）。
- 声明与生效支持：`downgraded=[]`，`warnings=[]`。

## 3. 未决问题清单

1. G014（T019）：首次在新设备登录的两步验证是否应单列为维持型目标（已排除，但可能低估安全意图）。
2. G005：分类明细是否应只限商户消费类别，不含已存在的渠道分类。
3. G007：借记卡限额指每笔限额、每日限额还是两者（原文 T025/T028 不一致）。
4. G008：“重要功能更易达”是否应限定在锁定/解锁等低频卡片操作。
5. R3（G005→G004，proposed）：仅有 “valuable insight” 邻近表述，缺少分类明细直接服务目标达成的原句。
6. 自动附加的 proposed 提示：R3 待确认，不表示充分精化。

以上均非 blocking；`readiness=reviewable`。

## 4. 精化组“已检查但无依据”逐条记录

1. 父“在网站上管理借记卡” + {G007, G008}：原文无该父目标表述，构造即摘要根；两子目标共同不覆盖挂失/补卡/PIN；异常场景（仅查限额）下 G008 不必要。
2. 父“提供聊天式支持” + {G009, G010}：AI 机器人是聊天支持的可选形态（“either...through an AI bot”），与人工代表构成替代/包含，应为 OR 或普通联系，不是 AND 共同满足。
3. 父“控制支出” + {G004, G005}：原文无该父目标；分类明细只被称为有价值的洞察，未声称与目标跟踪共同足以控制支出。
4. 父“可靠转账” + {G011, G012, G013}：原文无该父目标；日期选择、重复设置、发送前确认三者可各自独立缺失，原文也未声称整组充分。
5. 单子目标组（{G006}→G001、{G005}→G004 等）：AND 充分性对单子目标无意义，已改用 specialization / contribution 联系表达。

## 5. 实际执行情况

- 原文读取：完整读取 `source/DOC004.json` 67 轮两次（首次通读，第二次全篇校正）；未读其他 run 目录、仓库其他目录，未联网。
- 窗口：33 个窗口全部 processed，P1（initial）与 P2（full_context）各 33 条记录。
- 修复次数：0（首次 harness 通过，无 downgraded）。
- 耗时：自报约 10 分钟（开始 21:57:41，结束 21:57:52 为工具执行段；语义编制在此之前）。
- 停止原因：完成逐窗捕获与全篇校正，无新增有据意图；保留 6 项待确认问题。

## 6. 没有做的事

- 独立语义审查：not_run（本次仅为生成方自检）。
- 形式证明：not_run（结构通过不证明精化充分性）。
- 人工接受：pending（`review` 保持 pending）。
- 未声称网站真实功能已验证：仅依据受访者口述，转写同音误识按原样引用。

## 7. 交付

`delivery/`：goal-model.json、goal-model.html、goal-model.md、goal-model.svg、goal-relations.svg、manifest.json，附件含 extraction.json、judgments.json、kaos-decisions.json、inspection.json、source.txt。
