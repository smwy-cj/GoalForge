# 生成方语义自检（第一轮，针对首次组装模型 v1）

- 复核对象：`stageG_assemble/assembled/model-input.json`（41 目标 / 37 联系 / 3 候选组 / 128 条证据索引）
- 执行者：生成方同一助手（非独立审查；独立语义审查与形式证明均 not_run，人工为 pending）
- 依据：`semantic-review.md` 分类、`goal-boundaries.md` 粒度、`evidence-rules.md` 支持口径、`relation-discovery.md` 联系定义
- 上下文可见性：本文件编写时仅使用本次 RUN 内产物与冻结原文，未读取论文产物或对照答案

## 一、发现的问题

| 编号 | 类别 | 对象 | 原句 | 依据 | 建议 | 状态 |
|---|---|---|---|---|---|---|
| SR-01 | 语义偏差（强度） | C075「中转衔接时间至少达到该机场最短转机时间（MCT）的 1.5 倍」 | T123「as long as the I am at least 1.5 x the Mct ... I generally tend to at least go for 1.5 x or 2 x of that for a stopover」 | 原文为「generally tend to」的通常做法，且给出 1.5–2 倍的区间；原表述写成单一阈值的硬性下限，强度被抬高、上界被截断 | 改为「通常取 MCT 的 1.5 至 2 倍」，把强度写回 context | 待修订（本轮执行） |
| SR-02 | 表达不足（条件缺失） | C054「缩短检索研究占用的时间」 | T151「If I'm not busy, I don't mind taking slightly longer instead of having to go through the learning curve」 | 省时诉求随忙碌程度与学习成本变化，conditions 未承接该限定 | 把该限定写入 C054 的 conditions | 待修订（本轮执行） |
| SR-03 | 联系依据偏弱 | R30（C086→C087，contribution，supported） | T147「the mental load makes you take more time」 | 该引文支持「心智负担」，不直接支持「减少跨站访问→降低负担」；原文未并列两者，属分析性推断 | 降为 proposed，并在 rationale 标明为分析判断 | 待修订（本轮执行） |
| SR-04 | 联系端点不对称 | R32（C057→C014，precedes，supported） | T031「if I'm finding something that I'm liking, I might search for that in more detail」 | C057 是期望能力、C014 是现行做法，把两者排成先后缺少同一层面的依据 | 降为 proposed，保留顺序线索 | 待修订（本轮执行） |
| SR-05 | 语义偏差（相反证据未解决） | C078「把候机室准入信息整合进检索平台」 | T125「that would be integrated with skyscanner. That would be wonderful.」与「I prefer going to the source of the truth ... instead of relying on any 3rd party service」 | 同一轮内方向相反，目标表述未承接「以原始出处为准」的限定；当前支持 insufficient、处置 uncertain | 不静默改写：保留目标与 blocking issue，作为待人工裁决项（已写入 review_questions 与 questions） | 未解决 |

## 二、核对后未发现问题的对象（覆盖登记）

**目标（41/41 全查）**
- 顶层三项 C069 / C070 / C071：与 T115「those are my only 3 goals」一致，未混入其他动作。核对通过。
- 时刻与衔接类 C072 / C073 / C074 / C016 / C037：均对应 T119、T031、T073 的自述；C074 保留「would rather」的软偏好强度，未升级为禁止红眼（边界案例，判断正确）。核对通过。
- 经停类 C076 / C077：C076 为 inferred（由例外从句反推），判断理由已写明；C077 与 T123 的查询动作一致。核对通过。
- 价格类 C070 / C003 / C009 / C010 / C068 / C029 / C048 / C062：C003 的提前量保留「1 至 1.5 个月」并记录近期行为偏离；C068 保留 nice-to-have 强度与「陌生市场」条件。核对通过。
- 预订与出票类 C019 / C020 / C027 / C023 / C005 / C031 / C025 / C071 / C040：C023 属「动作与直接结果」边界（填写+支付为完成预订的必要动作），按目标边界表保留，未拆成点击级步骤（边界案例，判断正确）。核对通过。
- 检索效率类 C054 / C057 / C014 / C085 / C086 / C087 / C092 / C064 / C024：C057 的「整批矩阵最优」部分有 T101 支撑；C085/C086/C092 为 inferred，来自缺失陈述与条件意愿，理由已写明。核对通过（C054 见 SR-02）。
- 隐私与信任类 C028 / C049 / C052 / C079：C028 的例外（积分票必须登录）写在 conditions；C052 保留「除非能核查源码」的条件方向。核对通过。

**联系（37/37 全查）**
- 具体化 R01–R10：端点原义与方向核对通过（C040→C071、C006→C005 的范围收窄成立）。
- 待确认 R11 / R12：已如实在页面保留 proposed，未当成成立层级。核对通过。
- 实现方式 R13–R17：C003→C070、C010→C070、C028→C029、C019→C070、C024→C070 的「方式→目的」方向核对通过；C028→C029 未被写成「匿名就是价格目标」。
- 贡献 R18–R29：均标 supported 但保留「不等于充分保证」的理由，无一处把贡献写成精化。核对通过（R30 见 SR-03）。
- 先后 R31 / R33：仅记录顺序，未声称因果。R32 见 SR-04。
- 已否定 R34 / R35 / R36：三条均保留实际否定理由，未被隐藏。核对通过。
- 待确认 R37：端点 C078 支持不足，未标 supported，方向标注待确认。核对通过。

**精化组（3/3 全查）**
- G1（好行程，8 子）：反例（T083 价差否决）已记录，status=proposed/partial，未进入成立精化图。核对通过。
- G2（好价格，7 子）：反例（T085 航司控价）已记录，proposed/partial。核对通过。
- G3（省时，3 子）：unknown（复核成本未覆盖）已记录，proposed/partial。核对通过。
- 三个组的 relation_ids 均只引用组内端点的联系，端点未越界。

**处置回查（92 条）**
- 合并 33 条抽查：C001→C069（同一目的）、C089 三项分别由 C054/C057/C092 承接、C044/C045 并入 C072/C016 的情境例，未见独立结果被吞。
- 排除 16 条逐条核对：C007/C008/C017/C043/C046/C090/C091 为偏好、优先级或取舍规则，不构成独立意图；C022/C058 为量级与现状说明；C032/C034/C050/C056/C065/C083 为界面现状或流程复述。理由成立，改判为目标的证据不足。
- 拆分 2 条（C055→C057+C024、C081→C070+C057）与待定 1 条（C078）核对通过。

## 三、本轮未查部分与限制
- 未做独立第二遍人工采样；同一位助手连续提取、核验、建模与自检，不构成独立评审。
- 「好行程」「好价格」是否存在受访者未列出的维度，属候选遗漏风险，已在 `review_questions` 保留问题，未据推断补节点。
- 检查不覆盖可实现性与领域可发生性；结构无环不证明语义正确。

## 四、结论
发现 5 项问题：4 项可在本轮局部修复（SR-01–SR-04），1 项保留未解决（SR-05，方向冲突需人工裁决）。修复后需重跑受影响的提取、判断、核验、覆盖、组装与检查，并保留本文件与首次模型。
