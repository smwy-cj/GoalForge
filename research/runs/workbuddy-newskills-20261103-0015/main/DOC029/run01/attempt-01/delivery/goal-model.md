# 目标模型

版本：v1。人工待审。

- Notify the user about titles saved in My List that are scheduled to leave Netflix, starting about one month before removal, so the user can prioritise and watch them in time.
  适用条件：The title is already in the user's My List (saved to watch later).；Lead time: about one month before the title is removed.
- Avoid having to pay for an additional streaming subscription (e.g. Hulu or Amazon Prime) in order to watch titles that have just left Netflix.
  适用条件：Applies to titles that recently left Netflix and are carried by other services.
- Offer a recommendation carousel of 2-3 minute clips drawn from a range of genres (e.g. funny, suspenseful, cliffhanger) so the user can sample a new show and decide whether it suits him.
  适用条件：Preview may start when the user hovers over a banner in the carousel.；The stakeholder hedged that the preview could be 'a personalized review, maybe'.
- Provide a play option on the preview clip that takes the user straight into the full show.
  适用条件：Used after the user has decided, from the clip, that he wants to watch the show.
- Retain undecided users on Netflix instead of letting them leave for YouTube, reducing the churn rate.
  适用条件：Applies when a user is undecided about what to watch and would otherwise go to YouTube for clips.
- Refine the few small bugs that remain in Netflix.
  适用条件：The stakeholder rates these bugs as minor and explicitly not a reason to switch platforms.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Notify the user about titles saved in My List that are scheduled to leave Netflix, starting about one month before removal, so the user can prioritise and watch them in time. —[实现方式]→ Avoid having to pay for an additional streaming subscription (e.g. Hulu or Amazon Prime) in order to watch titles that have just left Netflix.
  依据：提前提醒是受访者提出的具体手段，原句用 “this way” 直接指向“不必为看下架内容而额外订阅/花钱”这一目的，属方式目标服务目的目标。
  条件／假设：提前提醒能使用户在下架前看完片单内容；用户会依据提醒调整观看顺序
- 有依据的联系：Offer a recommendation carousel of 2-3 minute clips drawn from a range of genres (e.g. funny, suspenseful, cliffhanger) so the user can sample a new show and decide whether it suits him. —[有助于]→ Retain undecided users on Netflix instead of letting them leave for YouTube, reducing the churn rate.
  依据：受访者自述片段功能“can help reduce the churn rate”“retain the users”“help the user stay on the platform”，是帮助关系而未被声称充分保证留存。
  条件／假设：用户犹豫的原因是 Netflix 内无法试看；片段试看足以覆盖该流失路径的一部分
- 有依据的联系：Offer a recommendation carousel of 2-3 minute clips drawn from a range of genres (e.g. funny, suspenseful, cliffhanger) so the user can sample a new show and decide whether it suits him. —[过程先后]→ Provide a play option on the preview clip that takes the user straight into the full show.
  依据：原句以 “And then I can decide … and if I want to watch them, then … provide me with a play option” 给出先判断、后直接进入正片的时序，仅表示先后，不表示因果或精化。
  条件／假设：用户先看片段再决定是否进正片

## 需要确认

- 原文只说有“几个小 bug”，未指出功能、现象或复现条件；是否需要更具体的缺陷范围，才能把它作为可验收目标？
- “one month before they get removed” 是建议的提前量（about one month），应作为硬性阈值还是可调参数？
- 留存/流失下降是受访者对功能效果的判断，缺少业务指标；该目标应如何验收？
- 试看片段＋直接播放是否足以留住犹豫用户？现有异常场景（因片源下架或价格流失）未被化解，需要原文或业务前提才能升级为成立组。
- 受访者还提到“不知道片子在哪个平台”，但建议只覆盖提前提醒；是否需要单独的跨平台可看性查询目标，原文没有明确要求。
- 关系与精化组检查已完成：六项目标中只有 R1/R2/R3 三处有原句依据；G006 只出现在“小 bug”一句，与其它目标无同场景依据，故孤立；其余目标对（如 G001 与 G005、G003 与 G002）只共享“改善 Netflix”主题，按相关/相似不构成联系处理，未建边。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为语音转写稿，含识别噪声（如 'cities' 应为 titles、'Carousal' 即 carousel、'2, 3Â min' 中夹有异常字符），按上下文判读，未改动原文。
- 仅一位受访者（Stakeholder）与采访者，无其它涉众交叉验证，也未提供用量或业务数据。
- 受访者对影片下架的具体合约期限与提醒可行性未作说明。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
