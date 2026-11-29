# 目标模型

版本：v1。人工待审。

- Send instant Zelle payments to friends and family to split shared costs.
  适用条件：Small person-to-person payments；Recipient identified by phone number
- Transfer surplus funds from the checking account to the savings account to earn interest.
  适用条件：Separate checking and savings accounts
- Show all account balances, deposits and withdrawals together with recent transactions on the dashboard so spending can be reviewed at a glance without opening multiple screens.
  适用条件：After signing in, on the dashboard
- Track progress toward a self-set monetary goal by showing the monthly income and spending required, and actual progress, within a specified timeframe.
  适用条件：Goal has a specified deadline
- Show a breakdown of spending by expense category (for example groceries or fuel) so users can see where their money goes.
  适用条件：Beyond the existing plan and track totals
- Make Zelle person-to-person payments available on the website so the user does not need the mobile phone to send money.
  适用条件：On the bank's website rather than the mobile app
- Let the customer set or change a spending limit on the debit card from the website.
  适用条件：On the website；Limit applies to debit card transactions
- Make important, less frequently used card controls such as locking or unlocking the debit card reachable in fewer steps.
  适用条件：Card controls that are used less often than daily functions
- Provide a chat-based support channel on the website so customers can text a bank representative instead of calling.
  适用条件：When only the website is available；Customer needs help from the bank
- Offer an AI-bot chat on the website that answers questions for users who do not know how to navigate the site.
  适用条件：For users unfamiliar with navigating the website
- Let the customer choose a transfer date when scheduling a transfer.
  适用条件：When the transfer should execute on a chosen date
- Let the customer set up recurring transfers with a chosen frequency and an end date or number of transfers.
  适用条件：Repeating a transfer instead of re-entering it each time
- Show a confirmation summary of the transfer details before the money is sent so the customer can check the amount and recipient.
  适用条件：Before the transfer is submitted
- Notify the customer on their phone for every card transaction so they can verify it and contest it if needed.
  适用条件：Each card transaction

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Make Zelle person-to-person payments available on the website so the user does not need the mobile phone to send money. —[范围具体化]→ Send instant Zelle payments to friends and family to split shared costs.
  依据：G006 把 G001 的 P2P 付款限定到网站这一具体渠道，目标是让原本在手机 App 上的 Zelle 付款可在网页完成；这是具体情境目标指向一般目标，未声称网页渠道覆盖全部付款情境。
- 有依据的联系：Offer an AI-bot chat on the website that answers questions for users who do not know how to navigate the site. —[有助于]→ Provide a chat-based support channel on the website so customers can text a bank representative instead of calling.
  依据：原文把 AI 机器人作为聊天支持的一种形态提出，专门帮助不会在网站上操作的用户获得回复；它能分担简单咨询，但不替代人工代表，故为贡献而非充分实现。
  条件／假设：用户不熟悉网站导航时；AI 机器人能回答基础的网站导航问题
- 待确认联系：Show a breakdown of spending by expense category (for example groceries or fuel) so users can see where their money goes. —[有助于]→ Track progress toward a self-set monetary goal by showing the monthly income and spending required, and actual progress, within a specified timeframe.
  依据：T021 只把分类明细称为有价值的洞察，并紧接着谈目标跟踪；原文没有直接说分类明细帮助达成目标，故按流程语义推断为有帮助但待确认。
  条件／假设：用户已设定月度金额目标；按类别看清钱花在哪能帮助用户调整支出以达成目标
- 有依据的联系：Show a confirmation summary of the transfer details before the money is sent so the customer can check the amount and recipient. —[有助于]→ Send instant Zelle payments to friends and family to split shared costs.
  依据：发送前的详情确认可防止款项发给错误的人，直接降低 P2P 付款出错的风险；原文以“send ... to the wrong person”明示该帮助关系，但确认本身不保证付款达成。

## 需要确认

- T019 中首次在新设备登录时强制两步验证，是否也应单列为维持型目标？
- 分类明细是否应只限商户消费类别，不含已有的渠道分类（card/Zelle/fee/transfer）？
- 借记卡限额目标是每笔限额、每日限额还是两者都要？
- 精化组检查（已检查但无依据）：考虑过以“在网站上管理借记卡”为父目标、G007 与 G008 为子目标的 AND 组。原文没有该父目标的表述，构造它等于造摘要根；且两子目标共同不足以覆盖卡片管理（挂失、补卡、PIN 等仍缺），异常场景（用户只想查限额）下 G008 并非必要，故不成立。
- 精化组检查（已检查但无依据）：考虑过把 G009 与 G010 组到“提供聊天式支持”父目标下。原文中 AI 机器人是聊天支持的一种可选形态（either...through an AI bot），与人工代表聊天构成替代/包含关系而非共同满足，应为 OR 或普通联系，不构成 AND 成立组。
- 精化组检查（已检查但无依据）：考虑过以“控制支出”为父目标、G004 与 G005 为子目标。原文没有该父目标；分类明细只被称作有价值的洞察，没有声称与目标跟踪共同足以控制支出，异常场景（已设定目标但不想看分类）无依据支持，故不成立。
- 精化组检查（已检查但无依据）：考虑过以“可靠转账”为父目标、G011/G012/G013 为子目标。原文没有该父目标；三项分别是日期选择、重复设置与发送前确认，各自可独立缺失，原文也未声称整组充分，故不成立。
- G005→G004 的贡献仅有“valuable insight”这一邻近表述，缺少分类明细直接服务目标达成的原句，是否保留为 proposed 或降为其他关系？
- “重要功能更易达”是否应限定为锁定/解锁等低频卡片操作，而非所有重要功能？原文举例只涉及卡片锁定与限额查找。
- 这项联系尚待确认，不表示充分精化。
- 英文访谈转写含同音误识（如 Zelle 被转写为 sell、Chase 处出现 chase 小写、settings account 指 savings account），引用按原文逐字保留，未做修正。
- 只能依据受访者口述判断网站实际功能，未获网站访问或截图核对。
- 按任务要求未联网检索论文或参考答案，也未读取仓库其他目录。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
