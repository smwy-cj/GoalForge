# 目标模型

版本：v1。人工待审。

- Stay up to date every day with business, politics and programming news, so as to understand what is going on around the world.
  适用条件：Daily use；Categories: business, politics, programming；Motivated by stock trading and software-engineering work
- Get caught up with the latest financial and political news within about 10-15 minutes of reading.
  适用条件：Only when reading time is limited to a short window
- Read the in-app abstract of each article instead of the full article, so as to take in as many articles as possible in a short reading window.
  适用条件：Browsing in short windows such as the morning or while walking the dog；Successive batches are loaded by marking the current batch as read
- Check an article's published and received time to judge whether its impact has already been reflected in the US stock market.
  适用条件：Mainly for overnight or overseas news
- Mark unwanted or already-read news as read or hide it so that it is not shown again.
- Save technical and programming articles for later in-depth reading when more time is available, so that no details are missed.
  适用条件：For technical/programming articles that deserve detail；Reading happens later, when more free time is available
- Allow the read-later list to be organized into topic categories such as business and programming.
  适用条件：Read-later list is currently only ordered newest-first
- Warn the user in advance, before redirecting to the publisher, that an article requires a subscription or an account login.
  适用条件：Only for articles behind a subscription or login wall
- Keep the current feed position and reading progress when returning from an external article, instead of refreshing and restarting from the top.
  适用条件：After returning from an external publisher page
- Allow excluding one type of news from a given media while still receiving that media's other categories, without unsubscribing.
  适用条件：Without unsubscribing from the media
- Provide a read-aloud reading mode that narrates the news naturally with context instead of a robotic, motionless voice.
  适用条件：Reading mode to be used while driving or doing other tasks
- Consume news while driving, working out, walking the dog or doing other hands-on tasks.
  适用条件：Driving, working out, walking the dog, other hands-on activities
- Use a single streamlined save-for-later action instead of two near-duplicate save options.
  适用条件：Two options exist: save for later and save to board
- Stay current on the latest trending topics so as to have common topics to discuss with coworkers.
  适用条件：US and world news

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Read the in-app abstract of each article instead of the full article, so as to take in as many articles as possible in a short reading window. —[实现方式]→ Stay up to date every day with business, politics and programming news, so as to understand what is going on around the world.
  依据：受访者描述的具体做法是：留在应用内读每篇摘要，从而每日跟上世界动态。摘要是实现“每日了解三类新闻”的选定方式，故为实现方式→目的；不声称摘要足以覆盖全部信息。
  条件／假设：When reading time is limited and the abstract is available；摘要能代表原文要点
- 有依据的联系：Provide a read-aloud reading mode that narrates the news naturally with context instead of a robotic, motionless voice. —[实现方式]→ Consume news while driving, working out, walking the dog or doing other hands-on tasks.
  依据：T093 直接说“朗读新闻”将使他能在开车时收听，并在健身、遛狗等场景更容易浏览。朗读模式是达成“在开车等场景获取新闻”的方式，方向为方式→目的。
  条件／假设：While driving or doing hands-on tasks；语音播报可替代屏幕浏览
- 有依据的联系：Allow the read-later list to be organized into topic categories such as business and programming. —[有助于]→ Save technical and programming articles for later in-depth reading when more time is available, so that no details are missed.
  依据：T053 认为 read later 按主题分类“有益”，理由是商业长文与编程教程混在同一列表；T054 把“额外组织会有助于实现目标”的归纳得到 T055“Exactly”。分类有助于之后的细读，但不构成细读的充分条件，故为贡献而非精化。
  条件／假设：When saved items span several topics；分类后更容易在有空时找到待细读文章
- 有依据的联系：Warn the user in advance, before redirecting to the publisher, that an article requires a subscription or an account login. —[有助于]→ Keep the current feed position and reading progress when returning from an external article, instead of refreshing and restarting from the top.
  依据：T057 说明提前提示可省去“点进去才发现要订阅、再返回”的往返；T059 说明正是这种往返导致无警告刷新并丢失进度。提示减少触发丢失进度的情形，故有助于 G009，但不能保证进度一定保留。
  条件／假设：When the user acts on the warning and skips the article；提示能阻止部分无效跳转
- 有依据的联系：Consume news while driving, working out, walking the dog or doing other hands-on tasks. —[有助于]→ Stay up to date every day with business, politics and programming news, so as to understand what is going on around the world.
  依据：T085 说这样可以“利用本来被占用的时间，多掌握一点各行业正在发生的事”，即扩大当日信息摄入，对“每日跟上三类新闻”有帮助；它不是充分条件，故为贡献。
  条件／假设：In driving, workout or dog-walking time；语音获取的信息能计入当日新闻覆盖

## 需要确认

- 原文尚不足以支持这项目标，或存在相反证据。
- T105 中 10-15 分钟阈值所在句为“What if I can't understand ... I'll call it a success”，是否应按“若能在该时间内了解局势即为成功”理解并保留阈值？
- 不同媒体重复报道同一事件被视为约 80% 滚动的原因，受访者只说“没有办法绕开”；是否应补为“减少重复报道”类目标？
- 已检查但无依据的联系：G004（时间判断）→G001 仅服务交易解读、不提升信息覆盖，未建联系；G005（隐藏不感兴趣）→G003 属换批机制而非帮助阅读量，未建联系；G002（10-15 分钟追赶）缺两端可核验支持，未与其他目标连边。
- 已检查但未成立的精化组：{G003,G004}→G002（时间判断不覆盖新闻覆盖度，异常场景下追赶失败）；{G008,G009} 对“避免中断”非缺一不可（任一单独即可减少中断）；{G006,G007}→G006（分类不保证细读发生）；G011→G012 为单子目标，不构成 AND 组。以上均无充分性依据，故只保留 GR1 为待确认候选。
- G009 为推断目标：原文只陈述丢失进度与“ruin my viewing”，未直接提出保留请求，请确认是否作为需求。
- G010 为推断目标：原文是对推荐算法无法按类型区分、退订无益的抱怨，请确认是否作为需求。
- GR1 保留为 proposed/partial：异常场景（现场日不用朗读仍完成浏览）说明 G012 非必需，不能声称共同充分。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为英文访谈自动转写，存在多处识别错误（如 “Ab track” 应为 abstract、“1015Â min” 缺连字符、“What if I can't” 处否定与句意冲突）；引文按原字串保留，理解依据上下文。
- 仅依据受访者叙述，未核对 Feedly 产品实际界面，涉及功能现状与默认行为的描述均来自受访者报告。
- T000-T008 与 T110-T117 为访谈流程、示例录制与寒暄，无目标意图。
- 重复报道、API 状态码、极简优点等片段按障碍或背景处理，未建目标，理由见 source_checks 与 kaos questions。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
