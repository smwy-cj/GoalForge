# 全篇校正记录（P2, full_context）

- 执行时间：2026-11-16T20:53 – 21:05（实际记录时间见 `logs/events.jsonl` 的 `C0x` 事件）
- 执行者：助手（同一会话，非独立评审）
- 输入：`inputs/DOC003.json` 全部 163 段（= `stageA_source/source.txt`）
- 冻结前候选：`stageB_capture/raw-candidates-v01.json`（91 条）
- 输出：`stageC_extraction/raw-candidates-v02.json`、`extraction.json`、`extraction-ledger.json`
- 方法限制：本阶段是同一遍阅读之后的结构化复核（见 `logs/deviations.md` D06），
  不是独立的第二次采样。以下"复核结论"是助手判断，不是工具观测。

## 1. 复核范围

逐段回看全部 163 段，重点落在四类现象：**指代、条件继承、让步、相反证据**，
以及访谈者提问对回答性质的影响（受访者主动陈述 vs 对提问的附和）。

## 2. 逐类复核结论

### 2.1 访谈者设定了全篇的题域边界（影响所有目标的适用范围）

- `T006` 访谈者把"travel apps on the web"限定为"browse different flights"；
  `T008` 进一步声明"in this interview, I'm only going to focus on those apps in the context of the
  activity that you've mentioned, which is browsing different flights"。
- `T046` 又追问是否只讨论 Skyscanner，`T047` 答"I'm I'm okay with either concept… we could go into both"。
- 复核结论：全部最终目标的适用范围是**在线检索与预订航班**，不含酒店、租车。
  `T043` 提到聚合器"also does this for hotels for cars"，属能力背景，不作为目标（见 L-01）。

### 2.2 三个顶层目标有明确的口径限定

- `T112` 问"the top 5 goals of the application"，`T113` 答"It depends on the perspective"，
  `T114` 采访者补"Your your perspective"，`T115` 才给出三条，并说"those are my only 3 goals"。
- 复核结论：`C069`/`C070`/`C071` 的成立条件必须写成**该受访者视角下的使用目标**，
  不能表述为"该应用的普适目标"。`C065`（"best results"的定义）属评估口径，
  不另立目标（见 L-02）。

### 2.3 "好行程"的子维度由受访者当场推测，且自认不确定

- `T116` 问能否把 good itinerary 分解为 sub goals，`T117`"Let me think about it"，
  `T119` 开口即"It's it's quite subjective and situational, so I'm not fully sure how to do it.
  But a way to do it would be to say that…"。
- 复核结论：`C072`/`C073`/`C074` 属受访者主动提出但自认不完整的分解，
  因此组 G2 的 `completeness` 只能记 `partial`，不能记 `complete`。

### 2.4 Chennai–Kolkata 情形是"重构的典型场景"，不是可核实的具体事件

- `T083` 明确说"there have been many such scenarios, but I I cannot exactly recall a specific one
  with all the details about it. But I could walk through a potential scenario with you"。
- 复核结论：`C044`（赶末班车、当晚到家）与 `C045`（避免枯等 6–7 小时）不能当独立目标立项，
  按目标边界"以假设地点/日期演示一般能力时先作为情境例保留"，分别并入
  `C072`（与地面交通衔接）与 `C016`（避免长时间空等）。已在 `lineage` 中标注为情境例。
- 同时该段含明确让步："but it again depends on the price differential. If the price. Differential
  was way too high. Then I just couldn't afford…"，故 `C046` 记为让步/取舍规则，不立项（L-03）。

### 2.5 相反证据：价格提醒功能其实已经存在

- `T085` 说"I don't think this is like more of an app issue"，并在同段收尾"I don't see much scope
  for improvement here. No."；
- `T088` 访谈者问是否希望本应用具备 Google Flights 的同类功能，`T089` 直接答
  **"It does have the same functionality."**（指 Skyscanner 已有提醒功能）。
- 复核结论：`C047`（"应当有更好的跌价提醒"）**不是对缺失能力的诉求**，
  而是在承认功能存在的前提下对提醒规则准确性的怀疑，并自评改进空间有限。
  故 `C047` 并入 `C048`（多航线跌价提醒的真实使用），并在判断中把
  "功能已存在"写入 unsupported_parts 的解释；不得把 `C047` 立为
  "应用缺少价格提醒"一类目标。这是本轮最重要的一处相反证据。

### 2.6 让步与例外的继承关系

- `T053` 匿名偏好带明确例外："unless I'm booking with points because you just can't book flights
  with points without while still being anonymous" → `C030` 并入 `C028` 作条件。
- `T081` 紧急情形："If it's an urgent booking… I don't really have a choice" → `C043` 为让步，
  并入 `C069` 的例外条件，不立项（L-04）。
- `T093` 绝对化强度："I would probably never log in… unless I'm forced, or my hands are tied"
  → 支撑 `C028` 的强度为"强偏好/近乎规则"，而非"绝不"。
- `T074`（红眼）："I don't mind taking a red eye, but I would rather get my night's sleep"
  → `C074` 保留为**软偏好**，不得写成禁止红眼。

### 2.7 受访者对访谈者提议的附和（需降强度）

- `T090` 访谈者先下判断"There does need to be, some amount of trust involved in these things.
  Is that right?"，`T091` 答"Correct, I think." → `C051` 为对提问的附和，
  并入 `C052`（更具体的绝对化陈述"Unless I see the source code myself. I don't believe any company"）。
- `T110` 访谈者问"would it help if this comparison was also showed on skyscanner"，
  `T111` 答"Sure. Yeah, it would help out…it's nice to have" → `C068` 降为"有条件的附带愿望"，
  并在 `unsupported_parts` 写明"仅在不熟悉市场时需要，熟悉后不需要"。
- `T124` 访谈者问"do you think having lounge information also displayed would be helpful"，
  `T125` 答"Sure. But there, there's a lot of logistics…"，随后"I prefer going to the source of the
  truth" → `C078` 与 `C079` **方向相反**，`C078` 记 `uncertain` 并保留问题 Q-02。

### 2.8 跨段指代

- `T149`"just just the goals that I mentioned" → 回指 `T115` 的三条顶层目标，
  故 `C089`（换平台条件）中的"更快/更多组合/更准"应挂在顶层目标之下解释，而不是新造题域。
- `T071`"like I said, I'm not logged in" → 回指 `T053`，佐证 `C028`。
- `T097`"The like, I said. The search pattern isn't 1 fixed pattern" → 回指 `T027` 的
  "very situationally dependent"，说明检索时长与频次都随情境变化（影响 `C054` 的口径）。
- `T057`"I use skyscatter when I'm not planning to make an award booking" → 与 `C030`/`C031` 一致，
  构成"现金票 vs 里程票"两条路径的分工，而不是同一目标的两个方式。
- `T133`/`T135` 对 `T047` 的补充：聚合器"doesn't like do bookings"，只把人带到伙伴的行程页。

### 2.9 阶段 B 未捕获、本轮补记的候选

| 新候选 | 首见阶段 | 原句 | 说明 |
|---|---|---|---|
| `C092` | P2 全篇校正 | `T149` "if I was able to more accurately research for things while spending less time at it" | 阶段 B 只把"更快/更多组合"记入 `C089`，漏掉并列的**准确性**诉求；且 `T042`（"Make sure I'm not missing something"）与本句互证，构成独立结果。补记为候选，不能冒充窗口初轮已发现。 |

`C092` 仅补一条，未新增其他候选。阶段 B 的 91 条全部保留，无删除。

## 3. 与阶段 B 的差异汇总

| 差异 | 数量 | 处理 |
|---|---|---|
| 新增候选（P2 发现） | 1（`C092`） | 写入 `raw-candidates-v02.json`，`pass_id=P2` |
| 候选表述修订 | 0 | 冻结的 `C001`–`C091` 原样保留，修订只发生在最终目标层 |
| 删除候选 | 0 | — |

## 4. 本阶段自身的问题（留给自检）

1. 子目标组 G2 的完整性只能到 `partial`，因为受访者自认分解不确定（2.3）。
2. `C078`/`C079` 的方向冲突未能在原文内解决，保留 `uncertain` 与问题 Q-02。
3. `C068` 属于"对访谈者提议的附和"，其目标资格偏弱，已在支持判断中降级处理。
4. 全篇复核与阶段 B 出自同一遍阅读（D06），不能证明独立第二遍的增益。
