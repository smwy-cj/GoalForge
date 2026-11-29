# 目标模型

版本：v1。人工待审。

- Decide each day what to wear and what to carry, based on the weather forecast.
  适用条件：daily use；the forecast for that day is the basis of the decision
- Plan outdoor activities with friends according to the weather.
  适用条件：outdoor activities planned with friends；weather at the activity location is checked beforehand
- Check the week-long weather forecast for a trip destination before buying tickets, especially for a place I have not been to before.
  适用条件：trip planning, especially an unfamiliar destination；tickets are bought after the forecast check
- Get the morning weather from Siri or a voice assistant, and when the assistant does not work or is not detailed enough, finish the check in the app without going to the website.
  适用条件：morning routine；opening the app is triggered by assistant failure or insufficient detail
- Check the weather every time before leaving the apartment, including short errands such as getting food or coffee.
  适用条件：every departure from the apartment；triggered by the observed unreliability of the weather
- Use the weather app to learn the weather conditions of a new place I am staying in.
  适用条件：only while staying in an unfamiliar place；not needed in a place lived in for a long time (Pakistan)
- Postpone the planned event and avoid going out at all when extreme weather such as thunderstorms or flooding is forecast.
  适用条件：extreme weather seen in the weather app；applies to the entire planned event
- Receive notifications or alerts from the weather app for extreme weather conditions.
  适用条件：extreme weather conditions；in addition to the county email or text alerts currently received
- Receive weather notifications three times a day, in the morning, in the afternoon and in the evening, at the times I usually go out.
  适用条件：three times a day: morning, afternoon, evening；timed to the usual outing times；more frequent pop-ups were found unnecessary
- Receive frequent notifications during ongoing rain about when the rain stops and starts again.
  适用条件：during ongoing rain；covers the rain stopping and starting/adding
- Get real-time weather updates that reflect current conditions rather than only periodic forecasts.
  适用条件：most important for rain and other unfavorable weather；no numeric accuracy or latency threshold is stated in the source
- See no ads in the weather app, including when I have not subscribed.
  适用条件：stated as a preference (would prefer), not a hard must；ads are currently shown when not subscribed
- Get weather information that is consistent across the app, the website and all platforms.
  适用条件：preference among the three stated in T071；app and website currently show different conditions
- Use the daily forecast, rather than the weekly forecast, for ordinary day-to-day weather checks.
  适用条件：ordinary day-to-day checks；the week-long horizon is reserved for trip planning

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Receive weather notifications three times a day, in the morning, in the afternoon and in the evening, at the times I usually go out. —[有助于]→ Check the weather every time before leaving the apartment, including short errands such as getting food or coffee.
  依据：T041 明确说三次通知的时点正是通常出门的时间，因此定时通知直接服务于出门前获知天气这一目标。
  条件／假设：the outing falls at the usual morning, afternoon or evening times；notifications are delivered before the user leaves
- 有依据的联系：Receive notifications or alerts from the weather app for extreme weather conditions. —[有助于]→ Postpone the planned event and avoid going out at all when extreme weather such as thunderstorms or flooding is forecast.
  依据：T035 说明看到极端天气信息就推迟整个活动并不出门；T039 期望 app 对极端天气给提醒，提醒是触发该判断的信息来源。
  条件／假设：the extreme weather alert arrives before the planned event
- 有依据的联系：Get real-time weather updates that reflect current conditions rather than only periodic forecasts. —[有助于]→ Check the weather every time before leaving the apartment, including short errands such as getting food or coffee.
  依据：T051 的买菜例子说明出门前的步行/坐车决定依赖实时更新；数据未及时更新导致被淋湿，故实时更新帮助出门前查看这一目标。
  条件／假设：a short-term decision such as walking or taking the bus；real-time data is closer to actual conditions than a periodic forecast
- 有依据的联系：Check the week-long weather forecast for a trip destination before buying tickets, especially for a place I have not been to before. —[有助于]→ Plan outdoor activities with friends according to the weather.
  依据：T017 说明查目的地天气正是为了决定和朋友能安排哪些户外活动，购票在之后；查整周预报对户外活动安排有帮助。
  条件／假设：the trip destination weather is checked before booking

## 需要确认

- 早晨先用语音助手、失败再用 app 的流程是受访者描述的既有习惯；把它作为产品要求是否成立，还是只应记录为现状？
- 日常查看用日预报、仅出行时看整周，是偏好还是必须的使用方式？
- 三时点之外的临时外出、以及通知间隔内发生的降雨变化没有覆盖；是否需要把父目标收窄为'通常出门时点'，或补充目标？
- 实时更新是否需要明确时延或精度指标？原文只给出'未来 10 分钟'的失败例子，且 T055 说技术尚未达到，无法据此定阈值。
- 已检查但未建的关系与组：G013→G011（一致性有助实时准确）只有问题描述、没有关系原句，未建边；G008+G011 对 G007 只在信息层面有帮助，不能保证'不外出'的行为结果，无充分性依据，未建组；G012/G013/G011 对'理想体验'没有显式父目标，不造根，故未建组。
- 无广告是否意味着可接受付费订阅？原文只描述未订阅时出现随机广告，商业模式信息缺失。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 转写稿存在识别噪声（如用 whether 代 weather、the AI 疑为 area），引文按原样保留，未做文字更正。
- 访谈由采访者引导，通知渠道（T040 widget/email/pop-up）只有提问没有回答，未作为目标。
- 原文未给出实时更新的精度、时延指标，也未说明无广告与订阅模式的关系，相关判断留待确认。
- 受访者的偏好强度以 usually / would prefer / like 表述，目标按原强度保留，未升级为必须。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
