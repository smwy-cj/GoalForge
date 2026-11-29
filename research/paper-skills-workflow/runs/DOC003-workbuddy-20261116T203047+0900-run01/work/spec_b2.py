# -*- coding: utf-8 -*-
"""Batch B2 candidate capture: turns T045-T089 (windows W0023-W0044)."""

CANDIDATES = [
    dict(cid="C027", stmt="由聚合器把已选行程直接带到预订页，只需确认细节并付款",
         mod="直接陈述（'it's just like a confirmation of details and making the final payment'）",
         ctx=["减少在出票网站重复检索"], origin="explicit",
         ev=[("DOC003:T047", "So Skyscanner directly takes me to the exact booking page with all of my details already added in. So it's just like a confirmation of details and making the final payment.", "basis")]),

    dict(cid="C028", stmt="检索时保持不登录、尽可能匿名",
         mod="明确自述偏好（'I avoid logging in'）",
         ctx=["自称为隐私敏感者"], origin="explicit",
         ev=[("DOC003:T053", "I generally am very privacy conscious. So I avoid logging in, and I try to keep myself as anonymized as possible.", "basis")]),

    dict(cid="C029", stmt="避免因被追踪或检索频繁而被抬高票价",
         mod="直接陈述因果担忧（'they might increase the flight prices for you'）",
         ctx=["担心来源为平台对用户的追踪"], origin="explicit",
         ev=[("DOC003:T053", "if you end up booking flights or searching for specific flights pretty often they might increase the flight prices for you", "basis")]),

    dict(cid="C030", stmt="用积分预订里程票时接受必须登录的例外",
         mod="明确的例外性说明（'unless I'm booking with points'）",
         ctx=["匿名与里程票不可兼得"], origin="explicit",
         ev=[("DOC003:T053", "unless I'm booking with points because you just can't book flights with points without while still being anonymous", "basis")]),

    dict(cid="C031", stmt="积分/里程票改为直接到航司网站办理，而不走聚合器",
         mod="直接陈述（'I will not be using skyscanner. That is something that you do direct.'）",
         ctx=["奖励座位数量有限且需登录才能看到"], origin="explicit",
         ev=[("DOC003:T057", "I will not be using skyscanner. That is something that you do direct.", "basis")]),

    dict(cid="C032", stmt="首页依据所在地自动预填最近的出发机场",
         mod="对现有行为的陈述（'it has already populated the nearest airport'）",
         ctx=["描述现状，未表述为要求"], origin="explicit",
         ev=[("DOC003:T061", "It has already determined that I'm in a city, and it has already populated the nearest airport in the from position", "basis")]),

    dict(cid="C033", stmt="以国家或地区为单位输入，一次查出多个可用机场",
         mod="惯常做法（'I generally put in a country or a region'）", ctx=[], origin="explicit",
         ev=[("DOC003:T065", "I generally put in a country or a region that gives me way. More airports looked up at the same time.", "basis")]),

    dict(cid="C034", stmt="结果页提供最佳、最便宜、最快三种排序供切换",
         mod="对界面的陈述（'a screen with 3 tabs'）", ctx=["描述现状功能"], origin="explicit",
         ev=[("DOC003:T067", "We get a screen with 3 tabs for sorting the best option, the cheapest option, the fastest option.", "basis")]),

    dict(cid="C035", stmt="主要在最便宜与最佳两个标签之间取舍",
         mod="直接陈述使用习惯（'mostly I just switch over to the cheapest or the best tabs'）",
         ctx=[], origin="explicit",
         ev=[("DOC003:T069", "So mostly I just switch over to the cheapest or the best tabs. Those are the 2 ones I'm taking a look at.", "basis")]),

    dict(cid="C036", stmt="需要时用筛选器限制在空中的总时长与起降时段",
         mod="条件性做法（'If I also have a hard limit on the number of hours'）", ctx=[], origin="explicit",
         ev=[("DOC003:T069", "If I also have a hard limit on the number of hours I want to spend in the sky.", "basis")]),

    dict(cid="C037", stmt="预订国际航班时避免 40 至 60 小时一类的超长行程",
         mod="避免型直接陈述（'that I would rather not indulge in'）",
         ctx=["超长行程多集中在最便宜档"], origin="explicit",
         ev=[("DOC003:T073", "the cheapest section ends up being filled with a lot of stuff that's like 40, 50, 60\u00c2\u00a0h that I would rather not indulge in", "basis")]),

    dict(cid="C038", stmt="预订国内航班时以最便宜标签为主要入口",
         mod="直接陈述使用习惯（'it's mostly going through the cheapest tab'）",
         ctx=["国内可选范围小，足以自行筛出可用方案"], origin="explicit",
         ev=[("DOC003:T073", "when I'm booking domestic, it's mostly going through the cheapest tab", "basis")]),

    dict(cid="C039", stmt="查看中转等待时长、当地时间与到达日等细节信息",
         mod="直接陈述关注点（'How many hours am I gonna have to wait'）",
         ctx=["当地时间用于安排中转期间的行程"], origin="explicit",
         ev=[("DOC003:T075", "How many hours am I gonna have to wait in the Istanbul airport?", "basis"),
             ("DOC003:T075", "All the times are given in the local timestamps as well.", "basis")]),

    dict(cid="C040", stmt="在同一行程下逐一比较多个提供商的最终费用与折扣",
         mod="直接陈述做法（'I often visit multiple providers from this page'）", ctx=[], origin="explicit",
         ev=[("DOC003:T077", "you can compare discounts on different providers. The final costs on different providers.", "basis"),
             ("DOC003:T077", "I take a look at the rating, and I often visit multiple providers from this page.", "basis")]),

    dict(cid="C041", stmt="参考提供商的评分来判断其可靠程度",
         mod="直接陈述关注点（'I take a look at the rating'）", ctx=[], origin="explicit",
         ev=[("DOC003:T077", "I look at the price. I take a look at the rating", "basis")]),

    dict(cid="C042", stmt="行程细节不符预期时重跑全部选项，确认没有漏掉更合适的方案",
         mod="直接陈述做法（'I try to just rerun through all of my options'）",
         ctx=["发生在已进入行程详情页之后"], origin="explicit",
         ev=[("DOC003:T081", "I try to just rerun through all of my options. Make sure I'm not missing something.", "basis")]),

    dict(cid="C043", stmt="紧急且别无更好方案时，接受现有唯一可订的行程并完成预订",
         mod="让步性陈述（'I don't really have a choice'）",
         ctx=["时间紧迫时放弃行程偏好"], origin="explicit",
         ev=[("DOC003:T081", "If it's an urgent booking, and I do not have any other good alternative itineraries. I don't really have a choice.", "basis")]),

    dict(cid="C044", stmt="让航班到达时刻赶得上当晚最后一班地面交通，以便当晚到家",
         mod="情境化的明确期望（'so that I would be able to make sure that I get home that night, and I don't miss my train'）",
         ctx=["以 Chennai-Kolkata 夜航转末班火车为例，自述为学生时代反复发生的情形"], origin="explicit",
         ev=[("DOC003:T083", "something that just maybe lands like 1\u00c2\u00a0h earlier, so that I would be able to make sure that I get home that night, and I don't miss my train", "basis")]),

    dict(cid="C045", stmt="避免因赶不上车而在车站枯等 6 到 7 小时",
         mod="避免型陈述（'I don't end up having to stay up for like 6, 7 h'）",
         ctx=["与末班车衔接失败后的后果"], origin="explicit",
         ev=[("DOC003:T083", "I don't end up having to stay up for like 6, 7\u00c2\u00a0h, waiting for the next train early in the morning", "basis")]),

    dict(cid="C046", stmt="当更稳妥方案的价差过大时，放弃稳妥而选便宜方案",
         mod="让步性直接陈述（'I just couldn't afford to... Spend that much extra as a college student'）",
         ctx=["价格优先于减少旅途风险；自述随年龄与收入变化"], origin="explicit",
         ev=[("DOC003:T083", "If the price. Differential was way too high. Then I just couldn't afford to like, you know. Spend that much extra as a college student", "basis")]),

    dict(cid="C047", stmt="在价格下跌时收到提醒，以免错过低价",
         mod="弱化提议（'there could be better alert options'），同时称改进空间有限",
         ctx=["同一轮回答中说'我不认为这里有多大改进空间'"], origin="explicit",
         ev=[("DOC003:T085", "there could be better alert options to just let me know when flight prices drop down", "basis")]),

    dict(cid="C048", stmt="同时对多条候选航线设置价格提醒，任一跌价即下单",
         mod="真实使用经历（'that was the only time I set up an alert'）",
         ctx=["唯一一次真实使用，经 Google Flights 设置"], origin="explicit",
         ev=[("DOC003:T087", "I needed a reminder on a few different routes, just to make sure that if any one of them goes down in price. I I book it", "basis")]),

    dict(cid="C049", stmt="不把个人数据再交给额外的一家平台",
         mod="直接陈述（'I generally don't want my data to be shared'）",
         ctx=["以 Skyscanner 与 Google 作对比"], origin="explicit",
         ev=[("DOC003:T089", "plus skyscanner is a Chinese company, and I generally don't want my data to be shared. Google already has my data. Why give it to another party as well.", "basis")]),

    dict(cid="C050", stmt="借用已有的登录状态省去新建账号的麻烦",
         mod="直接陈述动机（'I didn't have to go through the pain of setting up an account'）",
         ctx=["该次为使用提醒功能而例外登录"], origin="explicit",
         ev=[("DOC003:T089", "it already knew who I was, and I didn't have to go through the pain of, you know. setting up an account.", "basis")]),
]
