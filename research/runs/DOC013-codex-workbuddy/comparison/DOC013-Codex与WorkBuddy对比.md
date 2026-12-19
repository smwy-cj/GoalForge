# DOC013｜Codex 与 WorkBuddy（Hy4）的目标提取和精化对比

[访谈原文](../../../../datasets/processed/goalforge-v1/source/DOC013.txt)　·　[Codex 模型](../codex/模型/goal-model.html)　·　[WorkBuddy 模型](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html)　·　[教学包操作指南](../../../../docs/archive/教学/codex/docs/Agent与Skills用户操作指南.md)

本报告中的 WorkBuddy 指 Hy4。两次运行处理的是同一份访谈。**差异首先出现在如何决定一项目标的边界。** WorkBuddy 常把同一场景的目的、功能和条件写在一项里。Codex 更常保留总体结果，再把可以单独检验的部分也列成目标。建模时，两边可用于检验父子关系的目标集合已经不同。

就教学指南要求的“分别核对总体目标和可以单独验收的子目标”而言，Codex 对浏览和会员权益的处理更容易复核。WorkBuddy 保留了更多演示细节，在编辑功能上也更克制。两者都有需要收窄的地方。

文中 T 表示访谈轮次，C 表示整理前的候选，G 表示各自模型的目标编号，F 表示精化组，R 表示普通联系。**同号目标只在各自模型内有效。** 精化组要回答的是，在同一适用范围内，子目标全部达成时，上层结果还有没有可能失败。

## 1　从同一句访谈追到两种模型

T012 中，观众希望看到 “a large volume of different options and click through it”，接着谈到缩略图和 “with a description”。T024 中，受访者演示了如何查看同一批缩略图的详细介绍并逐个切换。

| 环节 | Codex | WorkBuddy |
| --- | --- | --- |
| 初次提取 | 原始候选 C008 记录大量选项和逐项浏览，C009 另记简介。 | 原始候选 C004 已将大量选项、逐项点看和缩略图信息写在一起。 |
| 整理目标 | C008 拆成总体目标 G012 和子目标 G013、G014、G015。C009 补入 G015。 | C004 整体保留为 G004，图上只有一个可审核的浏览目标。 |
| 建模 | [F04](../codex/模型/goal-model.html#F04) 要求同一批视频可见大量缩略图、可逐项切换、各有相应简介。 | [G004](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G004) 包含上述语义，但没有单独的子目标可供成组。 |
| 验收影响 | 可分别指出“能切换却看不到简介”或“简介与视频错配”。 | 需要在同一目标中说明具体哪项未达成。展示文件还把创作者和演员写进了必要标准。 |

**原文支持到哪里？** T012 提到创作者和演员时使用了 “perhaps” 和 “or”。若某条视频有对应简介但没有演员资料，仍可以完成受访者描述的浏览。WorkBuddy [展示文件](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-presentation.json)中 G004 的达成标准写成“缩略图需附描述、创作者、演员等信息”，比原话更强。Codex 将后两项保留为例子更合适。另一方面，“每个缩略图都有对应简介”是对这批选项的验收解释，原文没有给出全站覆盖率。

## 2　哪些差异改变了需求含义

### 搜索时，先明确要验收哪一个结果

T012 的 “try to get a specific type” 说明观众想尝试按类型查找。T014 又说 “meaningful results”，并提到明明有内容却找不到。T024 演示篮球查询时，先出现橄榄球广告，随后才有篮球集锦。以下三个结果可以分别发生。

- **检索确实执行了。** Codex G009 至 G011 表达检索任务及其方式。WorkBuddy G003 直接写成获取特定类型内容。
- **结果与问题有关。** 双方都保留模糊检索要求。WorkBuddy G005 还合入避免找不到，Codex G026 单独讨论有意义的结果。
- **命中了想找的具体视频。** 即便搜到篮球集锦，所找的那场比赛仍可能不在结果里。Codex G025 从障碍推断出这一目标。这个反例是分析假设，并非受访者的实际经历。

T024 的 “I see a search with your voice option which I could use” 仅说明界面有语音入口。WorkBuddy 将它并入 G003，并在展示标准中要求包含语音。Codex 把它记为原始候选 C023，未列为正式目标。建议保留这项观察供客户确认，暂不把它与明确提出的文字检索等量齐观。

### 上传、开播、发布的条件要各自归位

T012 写明 “the streamer, or somebody uploading for them”，还有 “upload a video or start a stream”。T026 演示的是初次创建并上传文件，T028 单独解释开播时间。

- WorkBuddy G010 合写上传、开播、建号、填写信息和发布。它的条件虽提到上传者，主句却只写主播，且容易让人以为建号和填写视频资料适用于每次开播。
- Codex G016 保留代为上传者，G017 与 G037 分别记录允许开播的时间边界和提前开播禁令。两条涉及同一时间约束，统计业务规则时只计一次。T028 还提到通知，能否推为每次都须提前通知仍不明确。
- T018 的 “Do they have to sit and wait” 是问题。WorkBuddy G014 已标为推断，但直接写入“无需等待整个视频上传完成”，选定了一种解决办法。Codex G035、G036 保留发布结果和简化过程的愿望，将等待问题单列。允许后台上传、允许提前提交发布请求、允许提前公开是不同决定，原文没有选定其中之一。

**直接影响联系方向。** 教学包的[联系规则](../../../../skills/goal-model-building/references/relation-discovery.md)规定先发生的结果指向后发生的结果。WorkBuddy [R1](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#R1) 标为有依据，从 G011 加描述与字幕指向 G010 上传或开播发布，而[判断脚本](../workbuddy/hy4/model-work-doc013/fill_decisions.py)第 24 至 29 行说明先上传文件、再填资料。若终点取“上传”，箭头与理由相反。若取“发布”，就只覆盖 G010 的一部分。T026 也没有交代字幕的时点。应先拆开终点，记录“出现上传提示、随后要求填写简介、最后出现发布入口”的演示顺序。文件传完的时点仍待核实，直接翻转整条箭头也不准确。

同一脚本第 30 至 35 行的 R2 画成“编辑先于添加描述”，假设却写描述先于剪辑。该条本已待确认，T012 仅列功能，建议不保留固定先后。

### 演示中的功能和推断出的目的，各有取舍

T022 主动提出演示工作流，T024 明说使用 “a generic video streaming service”。因此后面的陈述需要分清哪些是产品现状、哪些是希望延续的结果。

- **WorkBuddy 留下了有用的功能信息。** T030 的待看列表对应 G008。T032 的个人月付或年付、家庭最多 5 人、学生 1 个月免费试用和付款提示对应 G017。T038 的播放、暂停、音量、字幕和全屏等集中在 G018。Codex 将前两类留在提取记录，播放器主要归为 G043 的播放控制，直接看最终清单会少看到不少细节。建议作为“现有能力，是否沿用待确认”保留。付款提示本身无法证明提供了多种支付方式。
- **Codex 对角色和运营模式推断更多。** T004 为选片和分享提供角色背景，也有后续愿望印证。T010 用 “I think in in most cases” 描述常见的托管公司，能否据此要求特定托管方分别控制上传、观看和下载更值得怀疑。WorkBuddy 在这里按背景处理更稳妥。Codex G006 至 G008 应继续保持为待核实的运营假设。
- **两个模型的主体字段用法不同。** WorkBuddy 在模型数据中统一写受访者，展示时再分别写观众、主播或平台。Codex 在目标中直接区分使用者、代传者和运营方。比较时应核对目标原句与条件，不能仅凭角色字段推定实施责任。
- **举例是否需要单独建点？** T012 的 “add sound effects. Trim crop. that sort of thing” 支持保留编辑示例。WorkBuddy G012 放在一项里便于阅读。Codex G021 至 G024 让每种操作可分别讨论，且只建立具体化联系。原文没有要求三项同时交付。若未单独验收，可沿用 WorkBuddy 的写法。

## 3　逐组核对精化成立的条件

WorkBuddy 的[建模判断脚本](../workbuddy/hy4/model-work-doc013/fill_decisions.py)第 87 至 92 行明确将精化组置空，理由是访谈主要列出并行结果，缺乏共同充分的上层目标。最终模型也保存了这一解释。它没有把普通联系误算成精化。现有交付中未见对下列组合分别做正常和异常情境检验的记录。

| Codex 方案 | WorkBuddy 如何表达 | 对照原文后的判断 |
| --- | --- | --- |
| [F01](../codex/模型/goal-model.html#F01)　G004 与 G005 共同实现 G003 | G001、G002 分别保留限制观看和禁止分享，没有归纳父目标。 | **有条件保留。** T006 的 “from the other side” 支持把两端放在一起讨论。若只拦观看却允许禁发内容传播，仍缺一端。父目标限于这两项时成立，但它是 Codex 归纳的上层意图，不能外推为平台全面合规。 |
| [F02](../codex/模型/goal-model.html#F02)　G010 单独实现 G009 | G003 合并了内容获取和多种搜索手段。 | **窄范围成立。** 实际按文字指定的类别执行检索，足以完成一次类型检索。对 T014 所说的找对视频并不充分。若改用 WorkBuddy 的“获取内容”作父目标，不能沿用这条结论。 |
| [F03](../codex/模型/goal-model.html#F03)　G011 单独实现 G009 | G003 把筛选写作备选手段，未单独检验。 | **维持待确认。** T012 是 “or perhaps by filters”。若筛选只在文字查询后可用，就不能单独开始检索。T024 未排除此情境。筛选是一种可能方式，尚未证明它独立充分。 |
| [F04](../codex/模型/goal-model.html#F04)　G013、G014、G015 共同实现 G012 | G004 一项涵盖浏览结果与主要属性。 | **建议保留。** T012 和 T024 指向同一批可浏览视频。大量不同缩略图、逐项切换、相应简介均满足时，所述浏览可以完成。若简介错配，子目标本身已失败。 |
| [F05](../codex/模型/goal-model.html#F05)　G041、G042 共同实现 G040 | G016 合写全部内容与免广告。G017 讲套餐和付款，R5 将其列为实现方式。 | **建议保留并限定范围。** T032 的 “all content” 和 “without the aforementioned ads” 必须针对同一会员、权益期和内容集合。能访问所有视频仍可能有广告，免广告也可能缺片。两项共同满足才达到承诺。T006 的观看限制仍需另核。 |

**为什么没有已成立的二选一方案？** 教学包允许单个子目标构成一套方案，但要求每条替代路径都能独立完成同一个上层任务。文字查询通过了较窄的检索检验，独立筛选尚不确定。两条路径不能一起算为已成立的二选一。若目的只是展示检索手段，也可以将 F02 记录为普通实现方式，避免让单成员分支显得比实际证据更强。

**工作流不能替代精化。** WorkBuddy 的 R5 说明套餐选择有助于取得会员权益。即使已经收到付款提示，权益仍可能未生效。Codex 的 R019 说明连续缓冲有助于减少卡顿，即使数据到达，播放器仍可能卡住。两者都应留在普通联系中。另一个可讨论的组合是 T040 的“容易发现并辨认控件”。Codex 拆出了两个子结果，WorkBuddy 保留了复合表述。若要补成精化，应先确认是否需要共同验收这两项，且不能直接推到“控制播放成功”，因为按钮仍可能无响应。

## 4　差异的来源和数量

我用同一套教学包脚本重新检查了双方的提取记录和交付模型。两份文件都通过检查，原文逐字节相同，50 轮说话者、内容、位置和 24 个重叠窗口逐项一致。结构检查能发现缺文件、错引和版本变化，无法替人判断时序方向或整组是否充分。

| 实际落盘记录 | Codex | WorkBuddy |
| --- | ---: | ---: |
| 原始候选 | 42 | 23 |
| 候选处置为保留、合并、拆分 | 9、7、18 | 21、2、0 |
| 候选处置为排除、待确认 | 6、2 | 0、0 |
| 最终目标 | 47 | 21 |
| 其中直接支持、根据原文推断 | 29、18 | 16、5 |
| 目标引文记录，含上下文和重复引用 | 97 | 41 |
| 精化组成立、待确认 | 4、1 | 0、0 |
| 参与任一精化组的不同目标，含待确认 | 13 | 0 |
| 普通联系有依据、待确认 | 24、3 | 2、8 |

**多出的 26 个节点怎样理解？** 第 5 节按目标主旨归类，每个编号只计一次。双方都涉及的 17 个主题内，Codex 有 42 项，WorkBuddy 有 19 项，净差 23 项。另有 Codex 单列的角色用途和托管权限共 5 项，WorkBuddy 单列的观看列表和套餐付款共 2 项。即 23 加 5 减 2 等于 26。同一主题下仍可能有范围差异，这个分解只说明节点从哪里来，不能换算成多找出了多少真实需求。

还有三点影响原因判断。

1. **提取策略有记录可查。** [Codex 处置记录](../codex/work/v1/extraction-ledger.json)登记整篇初读和全文回查。第二遍补入两端限制的共同目标，浏览和会员的拆分已有首遍候选来源。[WorkBuddy 处置记录](../workbuddy/hy4/work-doc013/extraction-ledger.json)登记一次逐窗捕获，也明确做过全文校正。零拆分是已登记候选的处置统计，不能据此说它没区分过同一段里的多种意图。
2. **对推断的使用尺度不同。** WorkBuddy [填写记录的脚本](../workbuddy/hy4/work-doc013/fill_ledger.py)第 97 行写明，推断目标需人工确认后才作成立精化前提。教学包[模型规则](../../../../skills/goal-model-building/references/output-contract.md)允许有依据的推断在满足其他条件后参与精化。这个差别与 F01 有关，无法解释全部差额，尤其 F04、F05 的成员在 Codex 中均为直接支持。
3. **不能由这一次运行判定模型能力高低。** Codex 记录了教学包校验值和指南提示，WorkBuddy 记录的是默认提取提示和技能名，缺少可比的完整用户提示及技能快照。两边同一原文、同一输出格式，不能据此确认调用条件完全相同。这里能证实的是两份交付如何取舍。两边原模型都仍待人工审核，这次是同一 Codex 助手的对照复核。

## 5　逐项目标对照

点击编号可打开各自模型的对应目标。“未单列”表示该主题没有分配到独立目标，可能已在条件、演示记录、原始候选或其他目标中出现。每行按主旨比较，编号之间不预设语义等价。

| 主题与轮次 | Codex | WorkBuddy | 对照判断 |
| --- | --- | --- | --- |
| 角色用途<br>T004、T012、T024、T028 | [G001](../codex/模型/goal-model.html#G001)、[G002](../codex/模型/goal-model.html#G002) | 未单列 | Codex 从选择和分享用途推断了两个目的。WorkBuddy 将角色视为背景。可用于解释后续任务，仍需确认是否独立验收。 |
| 内容限制<br>T005、T006 | [G003](../codex/模型/goal-model.html#G003)、[G004](../codex/模型/goal-model.html#G004)、[G005](../codex/模型/goal-model.html#G005) | [G001](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G001)、[G002](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G002) | 双方都识别了观众侧与主播侧的不同限制。Codex 额外归纳出共同的上层目标。 |
| 托管与管理<br>T009、T010 | [G006](../codex/模型/goal-model.html#G006)、[G007](../codex/模型/goal-model.html#G007)、[G008](../codex/模型/goal-model.html#G008) | 未单列 | Codex 推断托管方控制上传、观看、下载。WorkBuddy 只作背景。原文推测常见托管模式，后者较稳妥。 |
| 按类型检索<br>T012、T024 | [G009](../codex/模型/goal-model.html#G009)、[G010](../codex/模型/goal-model.html#G010)、[G011](../codex/模型/goal-model.html#G011) | [G003](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G003) | Codex 分开一次检索、文字和备选筛选。WorkBuddy 还纳入语音并写成获取内容，成功条件更强。 |
| 可视化浏览<br>T012、T024 | [G012](../codex/模型/goal-model.html#G012)、[G013](../codex/模型/goal-model.html#G013)、[G014](../codex/模型/goal-model.html#G014)、[G015](../codex/模型/goal-model.html#G015) | [G004](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G004) | WorkBuddy 在一项中保留浏览内容。Codex 另列三项可单独失败的结果。作者、演员是示例。 |
| 查找与模糊结果<br>T014 | [G025](../codex/模型/goal-model.html#G025)、[G026](../codex/模型/goal-model.html#G026) | [G005](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G005) | 有意义的结果可能仍未命中所找视频。Codex 区分明确的模糊检索愿望与从障碍推断的找到目标。 |
| 缓冲与卡顿<br>T014 | [G027](../codex/模型/goal-model.html#G027)、[G028](../codex/模型/goal-model.html#G028) | [G007](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G007) | WorkBuddy 保留完整体验。Codex 分开数据接收与播放质量，两者有帮助关系。 |
| 个人使用目的<br>T016 | [G029](../codex/模型/goal-model.html#G029)、[G030](../codex/模型/goal-model.html#G030)、[G031](../codex/模型/goal-model.html#G031)、[G032](../codex/模型/goal-model.html#G032) | [G006](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G006) | Codex 分列娱乐、学习、获取信息、快速查询。WorkBuddy 合写目的和方式。受访者未要求每次娱乐都用搜索。 |
| 上传、直播与等待<br>T012、T026、T028 | [G016](../codex/模型/goal-model.html#G016)、[G017](../codex/模型/goal-model.html#G017)、[G037](../codex/模型/goal-model.html#G037) | [G010](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G010)、[G015](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G015) | WorkBuddy 另列等待期，但上传和开播共用目标。Codex 区分两条路径和提前开播禁令。发布结果另见下行相关主题。 |
| 简介与字幕<br>T012、T026 | [G018](../codex/模型/goal-model.html#G018)、[G019](../codex/模型/goal-model.html#G019)、[G020](../codex/模型/goal-model.html#G020) | [G011](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G011) | Codex 区分简介、可选文字稿和字幕。WorkBuddy 合写，省去了代传者，弱化了后两项的可选语气。 |
| 视频编辑<br>T012 | [G021](../codex/模型/goal-model.html#G021)、[G022](../codex/模型/goal-model.html#G022)、[G023](../codex/模型/goal-model.html#G023)、[G024](../codex/模型/goal-model.html#G024) | [G012](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G012) | WorkBuddy 在编辑目标内举例。Codex 把三项例子也列为可选目标，便于讨论但有过度拆分风险。 |
| 成片上传限制<br>T018 | [G033](../codex/模型/goal-model.html#G033)、[G034](../codex/模型/goal-model.html#G034) | [G013](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G013) | 双方均按顾虑推断。格式兼容和时长限制可以分别失败，Codex 分开验收。 |
| 发布和等待<br>T018、T026 | [G035](../codex/模型/goal-model.html#G035)、[G036](../codex/模型/goal-model.html#G036) | [G014](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G014) | WorkBuddy 把无需等上传完成列入推断。Codex 将是否要等留作问题。发布操作在 WorkBuddy 的 G010 也有提及。 |
| 观看列表<br>T030 | 未单列 | [G008](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G008) | WorkBuddy 单列加入待看列表。Codex 仅保留在原始候选和处置理由中。原文说明已有能力，是否要求沿用待核。 |
| 订阅与看更新<br>T030 | [G038](../codex/模型/goal-model.html#G038)、[G039](../codex/模型/goal-model.html#G039) | [G009](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G009) | WorkBuddy 还涵盖关注各类内容。Codex 聚焦订阅创作者后集中查看更新，拆为两个推断目标。 |
| 会员权益<br>T032、T038 | [G040](../codex/模型/goal-model.html#G040)、[G041](../codex/模型/goal-model.html#G041)、[G042](../codex/模型/goal-model.html#G042) | [G016](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G016) | 双方均保留全部内容与免广告。Codex 将内容范围和广告打断分开验收。 |
| 套餐和付款<br>T032 | 未单列 | [G017](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G017) | WorkBuddy 保留个人月付或年付、家庭最多5人、学生试用1个月和付款提示。Codex 记为演示现状。 |
| 播放控制<br>T038、T040 | [G043](../codex/模型/goal-model.html#G043) | [G018](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G018) | WorkBuddy 记录各个控件。Codex 只推断可控制播放状态，检视具体功能时需回查原文。 |
| 新用户操作困难<br>T040 | [G044](../codex/模型/goal-model.html#G044)、[G045](../codex/模型/goal-model.html#G045) | [G019](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G019) | 双方均为推断。能找到按钮仍可能看不懂图标，Codex 分别保留。 |
| 自动字幕质量<br>T040 | [G046](../codex/模型/goal-model.html#G046) | [G020](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G020) | 双方都从顾虑推断准确性诉求，特别关注英语非母语观众。原文未给出误差阈值。 |
| 色盲观众配色<br>T040 | [G047](../codex/模型/goal-model.html#G047) | [G021](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/goal-model.html#G021) | 双方都保留改进建议。Codex 在目标句中写明可以考虑，WorkBuddy 在条件中注明采纳未知。 |

## 6　如何取舍

以教学包练习为目的，**优先用 F04 浏览、F05 会员权益讲共同满足，用 F02 与 F03 讲独立方案的证据门槛。** F01 适合说明归纳父目标的边界。WorkBuddy 的编辑示例和套餐信息适合补充讨论“例子、现状与需求怎样分开”。最先应处理的是上传与发布的目标边界及 R1 的方向，不宜按精化组数量给模型打分。

### 核验材料

- 双方原始交付均未修改。对比使用 [Codex 提取清单](../codex/goal-candidates.md)、[Codex 精化分析](../codex/model-work/精化分析.md)、[WorkBuddy 提取清单](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/目标清单.md)和[WorkBuddy 建模判断](../workbuddy/hy4/output-doc013（Hy4+workbuddy）/goal-model/attachments/kaos-decisions.json)。整理时已核实 Hy4 的两份交付逐字节一致，现保留一份。
- 重新运行的检查分别保存在 [Codex 覆盖检查](核验/Codex-coverage-check.json)、[Codex 模型检查](核验/Codex-inspection.json)、[WorkBuddy 覆盖检查](核验/WorkBuddy-coverage-check.json)、[WorkBuddy 模型检查](核验/WorkBuddy-inspection.json)。四份结果均与各自原记录一致。
- [对照数据](核验/对照数据.json)保留原文与模型校验值、分主题编号、按类型统计的普通联系。两个模型使用相同的文档号和版本名，内容校验值不同。对照时请保留各自的目录。
