# self-review（生成方自检）

> **这是生成方自检，不是独立语义评审。** 同一会话内的自查不构成独立性证明；独立语义审查、形式证明、人工接受均未执行（见第 5 节）。

## 1. 自检结论（按 brief 第 8 节的检查点）

### 1.1 候选是否被压薄

- 29 条原始候选，覆盖 T005–T075 中所有出现意图的轮次；P1 逐窗（41 窗）捕获，未先做“主要需求”摘要。
- 明确保留为候选而非合并掉的软/弱内容：C001（简洁偏好，最终为 inferred 的 G002）、C007（“无法整理会话”的抱怨）、C021（“功能好用是因为高频而非重要”的口径）、C026（“聊天没有障碍”的反向证据）、C031（P2 补查的照片分享能力描述）。
- 复合候选保持原样再整理：C006（发消息全流程）、C028（云存储+三个结果）、C017（双向扫码）。

### 1.2 复合目标拆分是否合理

| 原始候选 | 处理 | 判断 |
|---|---|---|
| C006 搜索姓名→选私聊/群聊→输入发送 | 不拆（G003） | 检索与选会话是同一动作的操作步骤，拆开会产生无独立意图依据的节点；私聊/群聊的“或”保留在 context |
| C028 云存储 + 随时可用 + 省手机空间 + 换机不担心 | 拆为 G010 / G011 | 两个结果可分别验收：只备份不清理仍占空间；只清理不备份则换机不可用 |
| C017 扫对方码 / 出示自己码 | 不拆（G008 的 context） | 原文是并列替代方式，未改成必须同时 |
| C022+C023 传文件 + 网盘发链接 | 不拆（G009） | 网盘链接是原文选定的方式，写入 statement；未把“取消 25 MB 限制”倒推成需求 |
| C007 “无法整理会话” | 并入 G004 | 未把抱怨直接取反成“必须能整理会话”的新目标；置顶是受访者给出的唯一做法 |

### 1.3 条件/否定/强度是否丢失

- 条件：G006“只想找与某人的消息”、G009“超过约 25 MB”、G003“须知道对方姓名”、G004“仅最在意的亲友”、R1“会话内检索且返回图片”均写入 statement/context。
- 否定：C026（聊天无障碍）未转成任何改进目标；C021（不是因重要）未转成优先级；C015（全民不带现金）未转成个人目标。
- 强度：G002 保持“偏好”，未升级为必须；G009 的 25 MB 标注为受访者回忆（"I couldn't remember"）；G010 保留“most important one”的优先级表述。

### 1.4 精化组是否有未解决反例 / 是否凑层级

- 成立组 0 个，未为产出层级造根（未造“提升沟通效率”“信息管理”等原文没有的上层目标）。
- 逐条检查后未成立的组已写入 `kaos-decisions.json` 的 4 条 model 级 question（见第 3 节），不是省略该阶段。
- 未把 R1/R2/R3 任何一条当成立精化使用（groups 为空，不存在“有联系就成立组”的情况）。

### 1.5 关系建模是否真正执行

- 已建 3 条有向联系：R1 specialization（G007→G006，supported）、R2 operationalization（G010→G011，supported）、R3 contribution（G004→G001，proposed，附问题）。
- **已检查但无依据、故未建边**（同样写入 `kaos-decisions.questions` 第 4 条）：
  1. G003→G001：发消息给同事与“与亲友沟通”对象范围不一致（T013 明确是 friends and family），无原句支持。
  2. G009→G001：给朋友传文件可视为沟通的一种，但原文只把它列为“常见场景/障碍”，未归入主要目标。
  3. G008 与 G009/G010/G011 两两：付款、传文件、消息存储分属不同情境，除 R2 外无方式/目的或帮助原句。
  4. G005→G006：全局检索与会话内检索是范围差异而非目的/手段，若强行建 specialization 会把“会话内检索”说成“全局检索”的子情形，与 G005 的 scope 表述矛盾，故不建。
- 反向也做了检查：R3 的方向（置顶→沟通）只有一步推断支撑，故降为 proposed，未写 supported；未评估过的目标对不补写 rejected。

## 2. 工程检查实际结果（复制自 `attempt-summary.json`）

```
coverage_check = {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
 "counts": {"source_segments": 84, "windows": 41, "raw_candidates": 29, "final_goals": 11,
            "source_checks": 10, "actual_passes": 2,
            "dispositions": {"keep": 9, "merge": 13, "exclude": 6, "split": 1}}}
tracing_status = "completed"
declared_vs_effective_downgraded = []
inspection = {"structure": "passed", "readiness": "reviewable",
              "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
counts = {"goals": 11, "relations": 3, "groups": 0, "established_groups": 0, "raw_candidates": 29,
          "support_labels": {"direct": 10, "inferred": 1, "insufficient": 0, "contradicted": 0},
          "issues": 9, "blocking_issues": 0}
warnings = []
windows = {"count": 41, "size": 4, "stride": 2}
```

- 无 `downgraded`：声明的 10 个 direct + 1 个 inferred 全部被工具接受，`unsupported_parts` 均为空数组。
- 无 ambiguous 引文警告：全部引文在所属 source_id 内逐字符唯一命中（写 spec 前用脚本逐条核对过 count==1）。
- `readiness=reviewable` 而非 ready：因存在 9 条非阻断 issue（问题与待确认联系），符合“未确认项保留为问题”的要求。

## 3. 未决问题清单

| 编号 | 对象 | 问题 | 来源 |
|---|---|---|---|
| Q1 | G002 | “简单直接”只是选用微信的理由，是否应作为软性质量目标而非背景偏好 | review_questions |
| Q2 | G007 | T045 “go to the chat box” 未点明是全局搜索还是会话内搜索 | review_questions |
| Q3 | R3 | 置顶最在意的亲友会话，是对“与亲友沟通”的帮助，还是仅属会话列表整理 | decisions.questions |
| Q4 | model | 精化组检查未成立：G001←{G003,G004} 共同充分性无据 | decisions.questions |
| Q5 | model | 精化组检查未成立：G010/G011 无独立父目标，是同一方式的并列结果 | decisions.questions |
| Q6 | model | 精化组检查未成立：G005/G006/G007 无“找到所需信息”父目标，且非共同充分 | decisions.questions |
| Q7 | model | 联系检查未成立：G003→G001、G009→G001 等 4 组无原句依据 | decisions.questions |
| Q8 | G002 | 工具提示“来源与支持标签不同”（origin=explicit，label=inferred） | inspection（非阻断） |
| Q9 | R3 | 工具提示“这项联系尚待确认，不表示充分精化” | inspection（非阻断） |

**阻断问题：0 条。** Q8 已在 G002 的 rationale 中解释：origin 指“偏好被明确说出”，label 指“目标表述依赖一步推断”，两者回答不同问题。

## 4. 实际执行情况

- 读原文：完整通读 `source/DOC032.json` 全部 84 轮 1 遍；P1 按 41 个 4/步2 窗口逐窗捕获；P2 全篇校正（指代、问答范围、条件继承、让步、例外、相反证据）并定向补查 W0005–W0006，补记 1 条候选（C031）。
- 补查结论：除 C031 外无新增有据意图；T061/T073/T075/T077 的“almost correct / Yeah”仅作确认，未产生新目标。
- 修复次数：1 次（C031 origin 非法值），之后 1 次重跑成功；见 `repair-log.md`。
- 耗时：自报约 25 分钟（含读技能、逐窗提取、两次 harness）。
- 停止原因：完成首轮全窗覆盖 + 一次全篇校正后，补查无有据新意图，按预算停止；未决项保留为问题而非继续循环。

## 5. 我**没有**做的事

- 独立语义审查：**not_run**（本次自检由生成方完成，不具独立性）。
- 形式证明 / 充分性证明：**not_run**（R1/R2 的“supported”是编制者判断，工具只核对结构与位置）。
- 人工接受：**pending**（`review.status=pending`，未替用户采纳）。
- 未读取任何其他 run 目录、development/baseline/benchmark 目录或论文答案；未联网。
- 未对转写噪声（We Chat/wechat、Ping=Pin、三位点图标命名不一）做人工听音核对，已在 limitations 中记录。
