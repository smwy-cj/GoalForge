# 目标模型

版本：v1。人工待审。

- Complete online grocery orders efficiently, minimizing the time spent on each order.
  适用条件：Online grocery shopping, typically when a week is too busy for an in-person trip or when buying the same regular stock
- Avoid spending time randomly exploring grocery items online.
  适用条件：She still prefers exploring in a physical grocery store when exploration is needed
- Create customizable grocery list templates (e.g., weekly list vs. party planning list) that can be reused for each order.
  适用条件：Preference strength: 'it would be nice' (suggestion, not mandatory)
- Generate a grocery list from the stakeholder's past orders.
  适用条件：Preference strength: 'it would be cool'；Existing 'Buy Again' feature is not treated as the same as an auto-generated list
- Every two weeks, present a prepared grocery list and place the order only after the stakeholder signs off, for pickup.
  适用条件：Preference strength: 'it would be interesting'；Order is placed only after sign-off
- Reduce typing and clicking when assembling a recurring order by opening one saved list and reading through it instead of reconstructing the list each time.
- Keep the order comprehensive enough that no items are forgotten, avoiding an extra in-person store trip.
  适用条件：Trigger: ordering from memory each time
- Keep items added to the cart limited to those available at the selected store, so no refiltering or re-searching is needed.
  适用条件：When shopping the Whole Foods assortment inside Amazon
- Make the store-availability marker on products clearly visible so it is hard to miss.
  适用条件：Marker currently appears under items available at Whole Foods but is described as hard to see
- Show package quantity clearly so the fine print does not have to be read to know whether one bag or ten is being bought.
  适用条件：Example: one bag of cat litter versus ten
- Have ingredient lists available for products so they can be checked for nuts before buying.
  适用条件：Stakeholder is allergic to nuts；Example: fresh brownies
- Suggest useful features based on how the platform is used, so existing features are not buried.
  适用条件：Features seen in the interview: 'Buy Again' and 'Your List'
- Show news-feed-style product recommendations while scrolling through a category such as snacks.
  适用条件：Tentative suggestion ('would be kind of interesting')；Applies to category browsing for snacks, not to the efficiency-driven search flow
- For out-of-stock recipe-specific or expensive items, decline substitution rather than accept an unsuitable replacement.
  适用条件：Example: fish sauce would not be replaced with soy sauce；Applies when the recipe does not need the substitute and the alternative is too expensive
- Pick up grocery orders in person instead of having them delivered, to save shipping cost while saving in-store time.
  适用条件：Preference ('I typically like picking it up')；Pickup is free at Target
- Reduce the overwhelming feel of the interface caused by seeing the whole Amazon catalog when only a small store subset is needed.
  适用条件：Soft quality complaint ('a little bit overwhelming at times')

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Make the store-availability marker on products clearly visible so it is hard to miss. —[实现方式]→ Keep items added to the cart limited to those available at the selected store, so no refiltering or re-searching is needed.
  依据：她指出 Whole Foods 图标就标在可用商品下方，但不够显眼、容易漏看，随后才出现加入不可用商品与回退重找；把标记做清楚是避免不可用商品进入购物车的一种实现方式。
  条件／假设：用户未先选定门店就开始搜索商品时；标记可见性是判断商品是否属于所选门店的主要途径之一
- 有依据的联系：Create customizable grocery list templates (e.g., weekly list vs. party planning list) that can be reused for each order. —[实现方式]→ Reduce typing and clicking when assembling a recurring order by opening one saved list and reading through it instead of reconstructing the list each time.
  依据：她把“点击一份清单逐项过一遍”与“每次重建清单”对照，作为减少打字与点击的方式；模板清单正是这种可复用清单。
  条件／假设：常规/重复性采购；模板清单可覆盖一次订单的大部分商品
- 有依据的联系：Create customizable grocery list templates (e.g., weekly list vs. party planning list) that can be reused for each order. —[有助于]→ Keep the order comprehensive enough that no items are forgotten, avoiding an extra in-person store trip.
  依据：同一段里她把“用一份现成清单”的改动评价为 reduce typing 之外还会 more comprehensive，因为现在每次靠记忆会漏项；模板清单对该完整性结果有贡献，但不保证覆盖所有商品。
  条件／假设：模板清单基于过往常买项，能减少凭记忆下单
- 待确认联系：Generate a grocery list from the stakeholder's past orders. —[有助于]→ Keep the order comprehensive enough that no items are forgotten, avoiding an extra in-person store trip.
  依据：她希望系统看历史订单替她生成清单，动机是规划清单很难、凭记忆容易漏；原文未直接说明历史清单能提高完整性，故仅作待确认的贡献。
  条件／假设：历史订单能代表本次要买的常买商品；以历史订单生成的清单减少遗漏
- 有依据的联系：Avoid spending time randomly exploring grocery items online. —[有助于]→ Complete online grocery orders efficiently, minimizing the time spent on each order.
  依据：她把“不浪费时间随机浏览”与“我线上买菜就是为了效率、不是来看的”直接对照，避免线上探索服务于效率目标。
  条件／假设：线上采购情境
- 有依据的联系：Reduce typing and clicking when assembling a recurring order by opening one saved list and reading through it instead of reconstructing the list each time. —[有助于]→ Complete online grocery orders efficiently, minimizing the time spent on each order.
  依据：她把减少打字与点击视为“更 streamlined”的核心结果，而 streamlined 正是她对效率目标的具体化；该目标帮助效率目标但不等于全部效率。
  条件／假设：重复性下单；打字与点击是当前下单耗时的主要部分

## 需要确认

- 模板清单、历史订单生成、双周自动生成并签核三条，是同一需求的不同强度表述，还是可并存的独立功能？
- 模板清单、历史订单生成、双周自动生成并签核三条，是同一需求的不同强度表述，还是可并存的独立功能？
- 模板清单、历史订单生成、双周自动生成并签核三条，是同一需求的不同强度表述，还是可并存的独立功能？
- 零食分类浏览时的信息流推荐，是否与“不在线上随机探索”相冲突？
- 零食分类浏览时的信息流推荐，是否与“不在线上随机探索”相冲突？
- “overwhelming”是界面密度问题，还是可见商品范围问题？
- “overwhelming”是界面密度问题，还是可见商品范围问题？
- 自取偏好是否应作为产品要求，还是仅为受访者的个人履约选择？
- 双周自动清单与签核下单，是否与模板清单（G003）、历史订单清单（G004）并存，还是同一需求的不同强度表述？
- “overwhelming”要求的是收敛可见商品范围到所选门店，还是仅改善界面密度？原文两种解读都说得通。
- 拒绝替代的条件是否只适用于食谱专用/价格敏感品项？对普通品项她仍接受店员推荐的最接近替代。
- 历史订单生成清单对完整性（G007）的帮助是否有原文依据？目前只有“规划清单很难/凭记忆会漏”的间接线索。
- 模板清单与历史订单清单是否足以覆盖常规采购？异常场景（聚会、新品类）缺少来源，组是否应降为 partial 之外还需补充第三类来源？
- 本次未建立配送/自取切换、账户与隐私方面的目标；是否确无意图，还是仅因受访者未展开？
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这项联系尚待确认，不表示充分精化。
- 原文为口语转写，含大量自我修正、断句与重复（如 T068 的 'I'm about like, if you once you sign off'），关键含义按整段理解，未做文字规范化。
- 受访者边操作边描述界面，关于图标可见性与功能埋没程度的判断依赖其当时的屏幕与记忆，未核对应用实况。
- 单一样本、单次访谈；目标仅代表该受访者的表述，不代表其他用户。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
