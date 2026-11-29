# 目标模型

版本：v1。人工待审。

- Search by product term, adding a location term when the first results do not show what he wants, so that vendor accounts in his area come up.
  适用条件：applies when he already knows what product he wants；location term is a fallback, not a default
- Browse a vendor's product gallery with an open mind to discover and pick an item when he has no particular product in mind.
  适用条件：applies when he starts without a specific product in mind
- Screen vendor accounts by whether likes and comments are consistent across the gallery, in order to avoid buying from malicious accounts.
  适用条件：heuristic, not a verified rating: he says it only tells him which accounts are probably good
- Require the product to be delivered before paying when the vendor account looks suspicious, so that he does not lose his money.
  适用条件：conditional: applied to accounts he distrusts; his normal routine with trusted vendors is payment first
- Reach the vendor on the phone number given in the account bio, by call or WhatsApp, rather than through the in-app chat, because that gets a quicker reply.
  适用条件：phone number is taken from the account bio；stated as a preference (always prefer), not an absolute rule
- Show the price of products on business pages, which currently list products without prices.
  适用条件：stated as a request about the platform pages, not about his own behaviour
- Complete the purchase by paying the vendor and confirming the delivery address, so that the product is dispatched and he can collect it when the dispatch call comes.
  适用条件：payment number is obtained from the vendor；pickup follows the vendor's call
- Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  适用条件：occasions such as Valentine's Day；product chosen to match what the recipient likes
- Search and view vendor profiles without signing in, so that he can use the app without an account session.
  适用条件：explicitly includes viewing a vendor profile；he still signs in when he plans to buy
- Keep his online presence visible only to very close friends, so that strangers cannot tell when he is browsing.
  适用条件：applies to online status while using the app
- Keep his account private so that only very close friends can see what he posts.
  适用条件：he already runs a private account; goal is to keep that state
- Confine his use of the app to occasions when he has a concrete need, logging out, deleting the app and clearing the history so that it is not easy to open.
  适用条件：reason: social browsing influences purchases and consumes time；exception: he stays logged in during a planned shopping period such as Valentine's Day
- Keep previously searched vendors in a saved list so that a repeat purchase does not require searching again.
  适用条件：based on his appraisal of the saved-search dropdown
- Quickly find local vendors and their location, phone number and product range when he is new to a place and staying only briefly.
  适用条件：arises when he has moved to a new place；he uses Instagram out of convenience, not as a deliberate platform choice
- Preview a vendor's designs on Instagram to identify what to look for at a physical market.
  适用条件：second shopping use case, beside ordering through the app

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Search by product term, adding a location term when the first results do not show what he wants, so that vendor accounts in his area come up. —[实现方式]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：搜索返回卖家账号是他在 Instagram 完成购买的第一步；T016 也描述搜索后进入账号 bio 再联系。方向为方式→目的，不声称搜索保证买到。
  条件／假设：他在已知道要买什么时先搜索卖家，再从该卖家下单
- 有依据的联系：Reach the vendor on the phone number given in the account bio, by call or WhatsApp, rather than through the in-app chat, because that gets a quicker reply. —[实现方式]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：原句明确必须联系卖家才能让对方把货发出，联系方式目标是完成购买的手段。
  条件／假设：卖家可电话或 WhatsApp 联系
- 有依据的联系：Complete the purchase by paying the vendor and confirming the delivery address, so that the product is dispatched and he can collect it when the dispatch call comes. —[实现方式]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：付款并确认地址是完成下单的实际方式，原句给出该步骤与“发货到我给的地址”的目的。
  条件／假设：卖家接受先付款后发货
- 有依据的联系：Screen vendor accounts by whether likes and comments are consistent across the gallery, in order to avoid buying from malicious accounts. —[有助于]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：按互动一致性筛选账号帮助他决定从谁那里买，能降低买到假货的风险，但不保证购买成功。
  条件／假设：他的判据只是启发式
- 有依据的联系：Require the product to be delivered before paying when the vendor account looks suspicious, so that he does not lose his money. —[有助于]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：先交付后付款是他避免在购买中损失钱的防护做法，帮助而非保证购买完成。
  条件／假设：仅对可疑账号采用
- 有依据的联系：Browse a vendor's product gallery with an open mind to discover and pick an item when he has no particular product in mind. —[有助于]→ Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.
  依据：无既定目标时浏览图集并当场挑选，帮助他决定买什么，属对购买的帮助而非充分实现。
  条件／假设：他一开始没有明确商品
- 有依据的联系：Search and view vendor profiles without signing in, so that he can use the app without an account session. —[有助于]→ Keep his online presence visible only to very close friends, so that strangers cannot tell when he is browsing.
  依据：免登录使用直接减少暴露在线状态的机会，因此帮助实现只让好友看到在线状态；但不等于完全隐身（IP、设备等未讨论）。
  条件／假设：他希望搜完即走、不留下在线痕迹
- 有依据的联系：Search by product term, adding a location term when the first results do not show what he wants, so that vendor accounts in his area come up. —[实现方式]→ Quickly find local vendors and their location, phone number and product range when he is new to a place and staying only briefly.
  依据：按产品词搜索并返回本地区卖家，是新到一地时快速找到本地卖家的具体方式。
  条件／假设：他在新地方、停留时间短

## 需要确认

- 先交付后付款（T014）与先付款再确认地址（T058）如何并存？是否只对可疑账号采用先交付后付款？
- 先交付后付款（T014）与先付款再确认地址（T058）如何并存？是否只对可疑账号采用先交付后付款？
- 页面标价是否会削弱他向卖家询价的现有做法？他提到标价后人们可能不再询问产品、卖家也就得不到价格反馈，这一顾虑是否应写入目标条件？
- 页面标价是否会削弱他向卖家询价的现有做法？他提到标价后人们可能不再询问产品、卖家也就得不到价格反馈，这一顾虑是否应写入目标条件？
- 免登录浏览（G009）与把使用限制在有需要的场合（G012）之间如何取舍？更省事的匿名访问是否会增加他原本刻意限制的使用？
- 免登录浏览（G009）与把使用限制在有需要的场合（G012）之间如何取舍？更省事的匿名访问是否会增加他原本刻意限制的使用？
- 点赞/评论一致性只是他自己的启发式判断，是否需要保留为“不保证识别准确”的显式条件？
- GR1 目前只是 partial：异常场景（伪装互动的账号收款不发货）无法由子目标覆盖，是否应把交付保障/申诉手段作为独立目标补入后再评估成立？
- 先交付后付款只适用于可疑账号，还是对所有卖家都适用？T058 描述的是先付款再确认地址。
- 页面标价是否应附带“可能减少询价、卖家少获价格反馈”的顾虑？原句紧接着给出这一反向猜测，含义不确定。
- 免登录浏览与 G012（把使用限制在有需要的场合）方向相反，是否需要明确优先顺序或限制条件？
- 已检查但未成立的组候选：(1) 以 G008 为父、{G001,G002} 为子——搜索与浏览是不同情形下的替代选品方式，属 OR 而非共同必要；(2) 以 G014 为父、{G001,G013} 为子——搜索与保存历史是可互换的召回手段，非缺一不可；(3) 以隐私为父、{G010,G011} 为子——父目标为分析者构造，且未覆盖资料页、关注列表等其他泄露渠道，异常场景有缺口。
- 已检查但未建立的联系：G006→G007（标价是否促成付款，原文未述）；G011→G010（私密账号与在线状态是两套独立控制，互不覆盖）；G015→G008（实体市场购买与线上下单是并列渠道，非手段—目的）；G012→G009（方向相反，不构成支持）。
- R5 的帮助关系以“只对可疑账号先交付后付款”为条件；若该条件不成立（他对所有卖家都先付款），R5 应改判为 proposed 或移除。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 访谈为单次英文转写，存在明显识别噪声：wonder 疑为 Rwanda、purchase address / this plot 疑为 dresses、T047 出现 30Â min 乱码；相关目标只保留可判读含义并在此登记。
- 原文未给出任何量化阈值（响应时间、点赞数、价格区间），目标中不补造数值。
- 受访者对采访者提出的 anonymous posting 只回“Yeah. Yes.”，未展开，故不单独建目标。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
