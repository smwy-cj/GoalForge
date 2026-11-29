# 目标模型

版本：v1。人工待审。

- Keep up to date daily with business, politics and programming news.
  适用条件：daily use of the Feedly web app and its mobile app
- Track stock market trends and stocks of interest in order to inform stock trading.
  适用条件：business and politics categories；as an investing enthusiast
- Stay current in the technology industry for the work as a software engineer.
  适用条件：programming category；software engineering job
- Grasp as many articles as possible within a short period of reading.
  适用条件：limited morning reading time；using the article abstract
- Understand what is going on around the world by piecing information together within about 10-15 minutes of reading.
  适用条件：short reading session of roughly 10-15 minutes
- Check each article's publish and receive time to judge whether the news has already affected the US stock market.
  适用条件：article list shows media and publish/receive time on hover
- Save articles of interest for later reading, especially technical/programming articles that need to be read in detail.
  适用条件：when there is no time for a deeper dive；technical/programming articles
- Mark uninteresting news as read or hide it so that it is not shown again.
  适用条件：unwanted or uninteresting news in the feed
- Organize saved read-later articles into categories such as business/finance and programming.
  适用条件：read later tab is currently sorted newest-first without topic categories；proposed as beneficial, not a firm requirement
- Be notified in advance, before being redirected to a media site, that the article requires a subscription or premium sign-in.
  适用条件：before redirecting to the media site
- Avoid losing the current feed position and reading progress when the app refreshes after returning from an external article.
  适用条件：returning to the app after opening an external article
- Avoid opening articles from media that are known to require a subscription.
  适用条件：media known to require a subscription
- Have the app read news aloud in a natural, context-aware voice instead of a robotic voice.
  适用条件：while driving or doing hands-on tasks；stated as the highest-priority improvement
- Listen to news during driving, working out, or walking the dog so that otherwise occupied time is used.
  适用条件：driving commute；working out；walking the dog
- Discuss trending events with coworkers by staying current on the latest hot topics.
  适用条件：at work with coworkers
- Consolidate save-for-later and save-to-board into a single streamlined save option.
  适用条件：save-for-later and save-to-board both exist；personal opinion, not a firm requirement
- Filter out specific topic types from a media while keeping other topics from the same media.
  适用条件：recommendation-driven feed
- Show a user-understandable indication, rather than raw HTTP status codes, when a news source API is down.
  适用条件：when a news provider API is down

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Keep up to date daily with business, politics and programming news. —[有助于]→ Track stock market trends and stocks of interest in order to inform stock trading.
  依据：T025 把三类新闻与 stock buying hobby 直接关联：保持资讯更新有助于跟踪股市，故 G001 对 G002 有贡献；不声称足以保证交易收益。
- 有依据的联系：Keep up to date daily with business, politics and programming news. —[有助于]→ Stay current in the technology industry for the work as a software engineer.
  依据：T025 明说编程新闻与软件工程师工作高度相关，保持更新有益于职业；G001 对 G003 有贡献。
- 有依据的联系：Grasp as many articles as possible within a short period of reading. —[实现方式]→ Understand what is going on around the world by piecing information together within about 10-15 minutes of reading.
  依据：T029 用 so that 把大量快速获取文章与服务“理解世界”的目的相连；G004 是 G005 的实现策略。
- 有依据的联系：Check each article's publish and receive time to judge whether the news has already affected the US stock market. —[有助于]→ Track stock market trends and stocks of interest in order to inform stock trading.
  依据：T041 明说查看发布/接收时间使其能预测美股当天走势；G006 对 G002 有贡献。
- 有依据的联系：Save articles of interest for later reading, especially technical/programming articles that need to be read in detail. —[有助于]→ Stay current in the technology industry for the work as a software engineer.
  依据：T049 说明 read later 主要保存编程技术文章以便有空细读、不错过细节；这服务于保持技术行业更新（G003）。
- 有依据的联系：Be notified in advance, before being redirected to a media site, that the article requires a subscription or premium sign-in. —[有助于]→ Avoid losing the current feed position and reading progress when the app refreshes after returning from an external article.
  依据：T057 明说提前订阅提示可省去来回跳转；避免无效跳转即避免返回时刷新丢进度，故 G010 对 G011 有贡献（含一步情境推断）。
- 有依据的联系：Avoid opening articles from media that are known to require a subscription. —[有助于]→ Avoid losing the current feed position and reading progress when the app refreshes after returning from an external article.
  依据：T071 明说绕行目的是 get away from the refreshing and losing my progress；G012 对 G011 有直接贡献。
- 有依据的联系：Have the app read news aloud in a natural, context-aware voice instead of a robotic voice. —[实现方式]→ Listen to news during driving, working out, or walking the dog so that otherwise occupied time is used.
  依据：T083 用 Because that allows me to listen 说明朗读模式是开车收听的手段；G013 是 G014 的实现方式。
- 有依据的联系：Listen to news during driving, working out, or walking the dog so that otherwise occupied time is used. —[有助于]→ Keep up to date daily with business, politics and programming news.
  依据：T093 明说收听使其能在做其他事时消费更多信息；G014 对 G001 的日常资讯更新有贡献。
- 有依据的联系：Keep up to date daily with business, politics and programming news. —[有助于]→ Discuss trending events with coworkers by staying current on the latest hot topics.
  依据：T107 明说保持热点更新是为了与同事有共同话题；G001 对 G015 有贡献。
- 待确认联系：Organize saved read-later articles into categories such as business/finance and programming. —[有助于]→ Save articles of interest for later reading, especially technical/programming articles that need to be read in detail.
  依据：T053 只说明分类会让 read later beneficial，未说明分类如何帮助细读；按“便于日后按主题找到待细读文章”推断有贡献，故标 proposed。
  条件／假设：分类使编程类待读文章更容易在有空时被找到

## 需要确认

- “避免刷新丢失进度”是由抱怨与绕行推断的目标，是否应作为目标保留，还是仅作为障碍记录？
- “只保留一个保存入口”是产品要求还是个人偏好？
- 按主题过滤同一媒体内容是明确需求，还是对推荐算法的不满？
- 源 API 宕机时应显示何种“可理解提示”？
- 10–15 分钟是硬性时间约束还是成功标准？
- 精化组检查（父 G005，子 G004+G006）：G006 仅服务股市判断，不服务一般性理解；且该组无法覆盖跨来源矛盾/重复信息的整合，正常与异常场景均不能声称共同充分，故不建组。
- 精化组检查（父 G011，子 G010+G012）：两者是替代路径而非缺一不可，且都不能阻止应用自身无警告刷新；异常场景存在缺口，故不建组。
- 精化组检查（父 G014，子 G013）：单子目标不构成 AND 精化；收听还依赖移动端与音频输出，原文未提出相应目标，故不建组。
- “只保留一个保存入口”是否应视为产品要求而非个人偏好？原文限定 To my personal opinion。
- 按主题过滤同一媒体内容是明确需求还是对现状的抱怨？原文未直接提出功能请求。
- 源 API 宕机时应显示何种可理解提示？原文只说状态码对普通读者无意义，未指定替代形式。
- 避免刷新丢失进度是由抱怨与绕行推断的目标，是否应保留为目标而非仅作障碍记录？
- 10–15 分钟是成功标准还是硬性时间约束？原文在 success 描述中给出。
- 这项联系尚待确认，不表示充分精化。
- 原文为英文访谈自动转写，含识别错误与编码异常（如 “1015Â min”、“market train”、“Ab track”）；引文保留原样，语义按上下文理解并已在相关 judgment 说明。
- 单一受访者、单次访谈；未进行独立语义审查或人工接受。
- 部分目标（G011/G017/G018）由抱怨或现状推断，替代形式与强度存在未决问题。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
