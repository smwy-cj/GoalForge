# 目标模型

版本：v1。人工待审。

- Receive news of an event within a couple of days of the event happening.
  适用条件：Applies to fast-moving topics such as Formula 1, technology and politics；A Formula 1 item arriving two weeks before the race weekend is explicitly pointless
- Cite the publication behind each news item so the user can see where the news comes from.
  适用条件：Stated as the reason Google News is one of the best for credibility; maintain-strength, not a new demand；Cited for all sources, with several publications represented
- Show the same news from multiple publications so the user can see more than one side of it.
  适用条件：Compared across sources by the stance they take
- Avoid flooding the user with news notifications so that important updates are not buried.
  适用条件：Notifications turned on for news sites and mobile apps
- Ensure important news that would affect the user is not missed.
  适用条件：Includes time-bound updates such as a concert's ticket opening date；Main channel in the account is app notifications
- Provide articles that are short but cover every aspect of the event.
  适用条件：Especially for large publications whose articles run to about a thousand words；Read within a limited amount of time
- Show news pages without ads that cover or obstruct the article content.
  适用条件：Ads in some articles cover the content and make reading difficult
- Surface recommended news items that match the user's interests and reading habits.
  适用条件：Topics named: technology (devices, AI models, layoffs), Formula 1 and cricket, Indian and American politics；Channels named: recommendations on the Google Search/News page and behaviour-based app notifications
- Show only the headline in a notification, with the article image on the left and a few words of the preface.
  适用条件：Image only when the article has one；Preface words only when a preface exists
- Let the user share an article link directly to WhatsApp without copying it first.
  适用条件：Copying the link and pasting it into chat apps is the current method；Direct share is called the best way to share news
- Let the user define their own topic buckets, add multiple articles to a bucket, and later retrieve all articles on that topic for later reading.
  适用条件：Modelled on topic buckets in Pinterest or Google images；Existing archive/bookmark features are called a good way to save articles
- Do not use the user's interests or stored data to push an agenda or propaganda at the user.
  适用条件：Stated for automated news curation and for the companies publishing the news
- An aggregated single view provides all information relevant to the user's interests, and not a lot of other content, within a short amount of time.
  适用条件：Answered as the success measure for a news aggregation feature；Tone is tentative ('I don't know ... deem it successful')
- Deliver all of the day's breaking news by the end of the day.
  适用条件：Importance rated 9 out of 10；Explicitly contrasted with delivery four days later
- Let the user disable a topic or event so that fewer news items about it are shown.
  适用条件：Modelled on the 'see less' control in Instagram
- Still show breaking news from a disabled topic, while withholding in-depth articles and analysis about it.
  适用条件：Applies when the user has disabled that topic
- Make navigation clear from the homepage to an article and on to related articles, so the user does not get confused.
  适用条件：Related articles include ones similar to the current article and ones the user has been reading
- Make the interface intuitive so the user does not have to figure out how to perform an action.
  适用条件：An unintuitive UI is given as a reason to switch to another news platform
- Limit the storage and use of the user's reading data to what recommendation requires.
  适用条件：Recommendation use is the only use the user accepts；Explicitly excludes storing everything the user has looked at

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Avoid flooding the user with news notifications so that important updates are not buried. —[有助于]→ Ensure important news that would affect the user is not missed.
  依据：原文明确把通知刷屏与漏掉重要新闻连成因果：刷屏会导致漏掉影响自己的新闻，因此减少刷屏有助于不漏新闻；但帮助不等于充分保证。
  条件／假设：用户开启了该新闻应用的通知；通知是受访者获知重要更新的主要渠道之一
- 有依据的联系：Deliver all of the day's breaking news by the end of the day. —[有助于]→ Ensure important news that would affect the user is not missed.
  依据：把当天全部突发新闻在当日结束前送达，直接减少“别人都知道了而我漏掉”的情形，对“不漏重要新闻”有正向帮助。
  条件／假设：当日突发新闻属于影响用户的重要新闻；受众把突发新闻视为影响自己的重要信息
- 有依据的联系：Deliver all of the day's breaking news by the end of the day. —[范围具体化]→ Receive news of an event within a couple of days of the event happening.
  依据：G014 是“事件发生后两天内获知”这一一般及时性要求在突发新闻情境下的更严特例（当日结束前、且需覆盖当天全部突发），故具体化指向一般目标。
  条件／假设：对象限定为突发事件
- 待确认联系：Show the same news from multiple publications so the user can see more than one side of it. —[有助于]→ Do not use the user's interests or stored data to push an agenda or propaganda at the user.
  依据：原句只说多来源能让人不只看到一面，并未把它与“防止平台推送议程”直接连起来；帮助关系合理但缺直接表述，标为待确认。
  条件／假设：多来源呈现的是对同一事件的不同立场；看到多个立场可降低被单一议程牵引的风险
- 有依据的联系：Surface recommended news items that match the user's interests and reading habits. —[有助于]→ An aggregated single view provides all information relevant to the user's interests, and not a lot of other content, within a short amount of time.
  依据：G013 要求聚合视图只给与兴趣相关的信息；按兴趣与行为匹配的推荐正是“relevant information compared with my interest”的实现手段，二者原句相邻且同指兴趣相关性。
  条件／假设：推荐依据为兴趣与阅读行为
- 有依据的联系：Provide articles that are short but cover every aspect of the event. —[有助于]→ An aggregated single view provides all information relevant to the user's interests, and not a lot of other content, within a short amount of time.
  依据：G013 含“在短时间内取得信息”；原文说明千字长文在有限时间内低效并希望更短内容，因此短而全的文章有助于达成该时间要求，但不保证覆盖全部相关事件。
  条件／假设：用户阅读时间有限

## 需要确认

- “不漏掉重要新闻”是否也包含非突发的时效性信息（如开票、报名截止），还是只针对突发新闻与常规更新？
- 来源标注是必须项（所有条目都要标），还是仅在可信度场景下受偏好的做法？
- “all the relevant information”是否要求跨来源去重聚合，还是只要不遗漏相关条目即可？
- 是否要为“非突发的时效性重要信息（开票、报名截止等）”单列子目标，还是认定其超出本组范围、由用户自行关注？
- 多来源呈现与“防止平台推送议程”之间是否有直接依据？原文只提到看到不止一面，未把两者连起来。
- “重要新闻”的范围如何界定（突发/影响个人/时效性截止）？原文只给出演唱会开票一个实例。
- “all the relevant information”与“not a lot”冲突时如何取舍？原文未给优先级。
- 已检查但无依据（一）：G015 与 G016 不构成 AND 精化组。G016 是对 G015 的例外约束（禁用主题仍看突发、不看深度），二者不是共同满足同一父目标；若建组需自造“兼顾屏蔽与知情”的父目标，属凑层级，故不成立。
- 已检查但无依据（二）：G001 与 G014 未与 G005 组成“及时获知”组。G001/G014 只覆盖时间维度，不含“重要”筛选与渠道到达；且时效性场景中非突发信息无子目标覆盖，充分性不成立，故只保留 G014→G001 的具体化与两条贡献联系。
- 已检查但无依据（三）：G002 与 G003 未精化为“核实新闻可信度”的父目标。原文描述的是他现有的可信度做法（看来源、去 Google 对照），没有“系统须核实可信度”的独立目标表述，父目标需自造，故不建组。
- 已检查但无依据（四）：G011（主题桶）与 G003/G010 之间无联系。主题桶服务于稍后阅读，原文没有把它与多源呈现或分享连起来的原句，相关不等于联系，故不连边。
- 已检查但无依据（五）：G009（通知形态）与 G004/G005 未连贡献边。原文只说这样的通知会让他去读该文章，未说明它能减少漏新闻或降低刷屏，故不连边。
- 已检查但无依据（六）：G017/G018（导航与直觉）与 G013（聚合成功标准）之间无原句依据，仅同属体验话题，按规则不构成联系。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这项联系尚待确认，不表示充分精化。
- 原文为口语访谈转写，含大量重复词与识别误差（如 'law' 疑为 'lot'、'revenue' 疑为 'relevant'、'news caution system' 疑为 'news curation system'），引文按原样保留未做修正。
- 多处强度靠语气词承载（would love / should / can be put / I don't know），未给出可量化阈值；目标中保留语气但无法给出数值。
- 受访者只描述自身使用习惯，未说明多用户或组织级需求，主体范围限于单一受访者。
- 本会话仅读取分配的 DOC035 原文与冻结技能文件，未做外部检索。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
