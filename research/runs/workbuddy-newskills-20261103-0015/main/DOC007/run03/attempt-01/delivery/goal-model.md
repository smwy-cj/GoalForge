# 目标模型

版本：v1。人工待审。

- Complete the week's grocery shopping online when the week is busy and there is no time to go to the store in person.
  适用条件：约每两周采购一次的家庭日常采买
- Avoid spending time on random exploration of grocery items online, and keep any exploration of new items to the physical grocery store.
  适用条件：受访者自述不太做饭，其偏好不代表爱做饭的用户；线上食品采购场景
- Select the Whole Foods store before searching and adding items, so that products not carried by the local Whole Foods are not put in the cart and do not have to be re-searched at checkout.
  适用条件：Amazon 与 Whole Foods 共用同一搜索与购物车
- Make the Whole Foods availability marker on search results visible enough that an item not carried by Whole Foods is not added by mistake.
  适用条件：搜索结果混有 Amazon 全站与 Whole Foods 商品
- Have the app build a grocery list from past orders, instead of working out from memory what is needed for the coming two weeks or month.
  适用条件：每两周或每月一次的常规补货
- Reuse a saved grocery list template for each order, with separate customized lists such as a weekly list and a party-planning list, instead of reconstructing the list item by item.
  适用条件：需要区分日常周清单与聚会清单等不同用途
- Make the reused list comprehensive enough that no needed item is forgotten and no extra trip to the physical store is needed.
- Present a proposed grocery list every two weeks for the user to sign off on before the order is placed for pickup.
  适用条件：每两周触发；需用户确认后才下单
- Suggest features that may be useful to the user, based on how the user is using the platform.
- Reduce the overwhelming feel of the interface that comes from presenting the full Amazon catalogue when only a small subset of items is relevant.
  适用条件：以 Amazon 全站为底座的页面，实际只需其中一小部分商品
- For low-cost items such as pasta, accept the store associate's closest alternative when the item is out of stock.
  适用条件：缺货且为低价日用品（如意面）
- For recipe-specific or more expensive items, have the item left without a replacement rather than accept the store associate's closest alternative.
  适用条件：缺货且商品为食谱专用或价格较高
- Offer the user a per-item choice when an item is out of stock: pick an own alternative, accept the store associate's closest alternative, or receive nothing.
  适用条件：Target 与 Whole Foods 缺货时
- Make the quantity in a listing unambiguous, for example whether the price is for one bag or ten, without having to read the fine print.
  适用条件：线上购物看不到实物包装
- Provide an ingredient list for products so that nut content can be checked before buying.
  适用条件：受访者对坚果过敏
- Choose store pickup over delivery for online grocery orders so that neither a shipping fee nor time walking the aisles is incurred.
  适用条件：门店距离近；Target 自提免费；Whole Foods 自提费用未知
- Recommend items in a feed-like way while the user scrolls within a product category such as snacks.
  适用条件：在某一品类内浏览（如零食）时，不是在寻找确定商品
- Enable the user to find out how purchase data shared between the physical Whole Foods store and the online account is used.
  适用条件：线下 Whole Foods 购买与线上账户关联

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：For recipe-specific or more expensive items, have the item left without a replacement rather than accept the store associate's closest alternative. —[范围具体化]→ Offer the user a per-item choice when an item is out of stock: pick an own alternative, accept the store associate's closest alternative, or receive nothing.
  依据：G012 是 G013 的一般逐项选择在“食谱专用/较贵商品”情境下的具体化：受访者在鱼露缺货时选择不替换，正是该一般选择的一个分支。
  条件／假设：缺货商品为食谱专用或价格较高；逐商品选择包含“不替换”这一分支
- 有依据的联系：For low-cost items such as pasta, accept the store associate's closest alternative when the item is out of stock. —[范围具体化]→ Offer the user a per-item choice when an item is out of stock: pick an own alternative, accept the store associate's closest alternative, or receive nothing.
  依据：G011 是 G013 在低价日用品情境下的具体化：意面缺货时接受店员推荐的最近替代，对应一般目标的第二个分支。
  条件／假设：缺货商品为低价日用品（如意面）；逐商品选择包含“接受店员最近替代”这一分支
- 有依据的联系：Make the Whole Foods availability marker on search results visible enough that an item not carried by Whole Foods is not added by mistake. —[有助于]→ Select the Whole Foods store before searching and adding items, so that products not carried by the local Whole Foods are not put in the cart and do not have to be re-searched at checkout.
  依据：原句把“标识不够可见、容易漏看”直接与误加不可售商品相连；提高标识可见性有助于避免误加，但不构成充分保证。
  条件／假设：搜索结果混有 Amazon 全站与 Whole Foods 商品；受访者会依据该标识判断是否可加入购物车
- 有依据的联系：Reuse a saved grocery list template for each order, with separate customized lists such as a weekly list and a party-planning list, instead of reconstructing the list item by item. —[有助于]→ Make the reused list comprehensive enough that no needed item is forgotten and no extra trip to the physical store is needed.
  依据：原句把“点开一张清单读过去、减少输入点击”与“更完整、少凭记忆”并列在同一改造设想中；复用清单有助于完整性，但原文未声称足以杜绝漏项。
  条件／假设：复用清单以过去实际买过的商品为内容来源
- 有依据的联系：Present a proposed grocery list every two weeks for the user to sign off on before the order is placed for pickup. —[实现方式]→ Reuse a saved grocery list template for each order, with separate customized lists such as a weekly list and a party-planning list, instead of reconstructing the list item by item.
  依据：T068 先提出模板清单复用，紧接着提出“每两周展示清单—签认—下单”的做法，是把复用落到周期流程上的一种实现方式，服务于免除每次重建的目的。
  条件／假设：每两周触发且需用户签认后才下单；周期展示的清单来自可复用的模板清单
- 有依据的联系：Reduce the overwhelming feel of the interface that comes from presenting the full Amazon catalogue when only a small subset of items is relevant. —[有助于]→ Suggest features that may be useful to the user, based on how the user is using the platform.
  依据：原句把“界面过于庞杂”作为 Buy again 不直观、没被点开的原因；降低压迫感有助于按使用情况推荐功能被看见，但原文未证明充分。
  条件／假设：功能入口位于以 Amazon 全站为底座的页面中；降低压迫感会提高功能被发现的概率

## 需要确认

- T046 说偶尔会按品类（零食）浏览并希望有信息流推荐，T028/T050 又说从不、也不愿在线浏览；这两句的适用范围应如何划？
- T046 说偶尔会按品类（零食）浏览并希望有信息流推荐，T028/T050 又说从不、也不愿在线浏览；这两句的适用范围应如何划？
- 缺货时的三种选择是受访者报告的现有机制，是否应作为需要保留的产品要求，还是仅作背景？
- 对数据用途的好奇（“一直好奇”“从未真的点进账户设置”）是否足以构成一个目标？
- GR1 仅覆盖低价接受替代与食谱专用/较贵拒绝替代两端，缺“自选具体替代品”和中间价位分支；是否补第三个子目标，或将该组保持为候选？
- G017（品类内信息流推荐）与 G002（避免在线探索、探索留在实体店）范围如何划：T046 说偶尔按品类看零食，T028/T050 说从不也不愿在线逛；两者是否互斥？
- 缺货三选项是受访者报告的现有机制，G013 按“受访者实际依赖的逐商品选择”保留；若只视为背景，R1/R2 的具体化方向与 GR1 都需重评。
- G018 来自“一直好奇数据怎么用”，强度远低于其它要求且受访者从未进入账户设置；是否保留为低强度目标？
- G003 未推断“应用必须先强制选店”：T031 问应用是否先让选店，受访者改用结算分单作答，未直接回答；该强制流程是否需要另立目标？
- 关系检查（已检查但无依据）：G001 与 G016（忙碌周线上采购 ↔ 门店自提）只同属线上下单流程，无原句构成具体化/实现方式/贡献/先后，故不建边。
- 关系检查（已检查但无依据）：G005（由历史订单生成清单）与 G006（复用模板清单）为并列设想，T038/T068 未说明一者服务另一者，故不建 operationalization 边。
- 关系检查（已检查但无依据）：G014/G015（数量、配料信息）与 G003/G004（店铺可用性与标识）同属“商品信息可见”，但无原句说明前者帮助后者，故不建贡献边。
- 精化组检查（已检查但无依据）：G003+G004 无独立上层父目标可承接——若父目标写作“避免把不可售商品加入购物车”即等同于 G003 本身，属自环，故不建组。
- 精化组检查（已检查但无依据）：G006 与 G007 是贡献关系（R4）而非共同充分；G007 为 G006 的结果质量，缺“足以实现”的依据，故不建 AND 组。
- 精化组检查（已检查但无依据）：G001、G002、G016 等可视为效率取向，但原文未把任一目标表述为其余目标的总体目的，故不造根目标，也不建 OR 替代组（未发现两个各自完整满足同一父目标的方案）。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为口语访谈转写，含重复、断句与自我更正；引文按原样保留，不做润色。
- T026 末尾“so it'll be like an way to shop”语义不完整，未据此建立目标。
- T053 仅有“20”等无内容片段，未产生候选。
- 说话者身份仅依据 speaker 字段，未做声纹或外部核实。
- 未使用任何外部资料、论文或其他 run 的产物；语义判断仅基于本文件。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
