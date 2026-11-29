# -*- coding: utf-8 -*-
"""Batch B3 candidate capture: turns T090-T129 (windows W0045-W0065)."""

CANDIDATES = [
    dict(cid="C051", stmt="把对平台是否可信作为使用的前提条件",
         mod="直接陈述（'Trust especially for me... plays a big role'）",
         ctx=["自称隐私倡导者；承认此点可能因人而异"], origin="explicit",
         ev=[("DOC003:T091", "I think. Trust especially for me, because I'm also a privacy advocate. I think it plays a big role for me personally.", "basis")]),

    dict(cid="C052", stmt="除非能亲自核查源码，否则不相信任何公司对数据的承诺",
         mod="绝对化陈述（'I don't believe any company'）",
         ctx=["即使对方声明不出售数据也不改变"], origin="explicit",
         ev=[("DOC003:T093", "Unless I see the source code myself. I don't believe any company", "basis")]),

    dict(cid="C053", stmt="希望同时并行发起约 500 次检索，以覆盖城市对、国家、日期、人数、舱位的组合",
         mod="直接陈述愿望（'you want to do around 500 searches at the same time'）",
         ctx=["现状是'没有人愿意让你同时查这么多'"], origin="explicit",
         ev=[("DOC003:T095", "you want to do around 500 searches at the same time, because you're doing combinations of city pairs, country pairs, dates. travelers, different classes", "basis")]),

    dict(cid="C054", stmt="缩短检索研究占用的时间",
         mod="对现状的抱怨（'it ends up being a very time intensive thing'）",
         ctx=["研究被自述为最大的障碍"], origin="explicit",
         ev=[("DOC003:T095", "So it ends up being a very time intensive thing.", "basis"),
             ("DOC003:T095", "The research aspect is the biggest obstacle", "basis")]),

    dict(cid="C055", stmt="穷尽所有可能路线，并掌握买到更便宜价格的各类技巧",
         mod="直接陈述需要（'You need to find all the possible routes'）", ctx=[], origin="explicit",
         ev=[("DOC003:T095", "You need to find all the possible routes you need to know the different tricks for getting cheaper prices, better pathways, better deals.", "basis")]),

    dict(cid="C056", stmt="把检索安排在其它任务之间的碎片时间完成",
         mod="直接陈述做法（'I generally do it in my downtime'）", ctx=[], origin="explicit",
         ev=[("DOC003:T097", "I generally do it in my downtime, whenever I'm between any other tasks that I'm doing.", "basis")]),

    dict(cid="C057", stmt="一次检索覆盖 20 个出发机场、5 到 6 个到达机场、7 天出发与 7 天返程区间、2 种舱位",
         mod="直接陈述设想的检索范围（'I'd like to search for all possible airports'）",
         ctx=["以美印航线为例说明一般做法"], origin="explicit",
         ev=[("DOC003:T099", "I'd like to search for all possible airports, let's say, from the Us. All, the top 20 most popular airports from the Us. To the top 5 or 6 most popular airports in India.", "basis"),
             ("DOC003:T099", "Let's just say a date range of 7 days on one side, 7 days on the return side.", "basis")]),

    dict(cid="C058", stmt="承认上述范围会产生约 11,760 个航班与日期组合，需要一次性给出结果",
         mod="直接陈述规模（'that works out to be 11,760 different combinations'）",
         ctx=["用于说明检索量级，不是验收阈值"], origin="explicit",
         ev=[("DOC003:T099", "that works out to be 11,760 different combinations of flights", "basis")]),

    dict(cid="C059", stmt="在单次查询中就能看到整个矩阵里最便宜的选项",
         mod="对其它聚合器能力的肯定（'that is one of the more convenient options'）",
         ctx=["以 Kayak 为例；Skyscanner 仅支持按国家检索"], origin="explicit",
         ev=[("DOC003:T101", "It makes like a whole matrix for you, where you can see the cheapest option among the entire matrix.", "basis")]),

    dict(cid="C060", stmt="借助聚合器获得更大的行程选择灵活性",
         mod="直接陈述理由（'they allow me to have more flexibility'）", ctx=[], origin="explicit",
         ev=[("DOC003:T103", "They allow me to have more flexibility in terms of finding the right itinerary", "basis")]),

    dict(cid="C061", stmt="在锁定行程后比较所有预订选项，拿到该行程的最优价",
         mod="直接陈述理由（'they allow me to find the best price for that itinerary'）", ctx=[], origin="explicit",
         ev=[("DOC003:T103", "they allow me to find the best price for that itinerary. comparing all of the different booking options", "basis")]),

    dict(cid="C062", stmt="获得聚合器提供的交易保护与自有优惠券",
         mod="直接陈述理由（'they also provide a certain level of protection'）",
         ctx=["条件语气：'if that works out in my favor'"], origin="explicit",
         ev=[("DOC003:T103", "they also provide a certain level of protection, and they also provide their own set of coupons", "basis")]),

    dict(cid="C063", stmt="以最熟悉、使用最久的聚合器作为默认入口",
         mod="直接陈述（'that ends up being my default. Go to.'）",
         ctx=["承认它未必最好也未必最差"], origin="explicit",
         ev=[("DOC003:T105", "So I'm most adjusted to that, so that ends up being my default. Go to.", "basis")]),

    dict(cid="C064", stmt="默认平台拿不到最好结果时，改到 Google Flights、Kayak、Skiplagged 等平台",
         mod="条件性做法（'when I'm not getting the best results'）", ctx=[], origin="explicit",
         ev=[("DOC003:T105", "when I'm not getting the best results. That's when I go to Google flights, or to kayak, or various other options like skip lagged", "basis")]),

    dict(cid="C065", stmt="把行程物流、价格与灵活性三者合起来作为'最佳结果'的判断标准",
         mod="直接定义（'Best results for me is a combination of...'）",
         ctx=["自述主要看前两项"], origin="explicit",
         ev=[("DOC003:T107", "Best results for me is a combination of the logistics in terms of the itinerary that I want the price and the flexibility.", "basis")]),

    dict(cid="C066", stmt="凭多年订票经验判断某区域某类航线的价格是否偏高",
         mod="直接陈述能力（'I have a pretty decent understanding'）",
         ctx=["自述无法给出客观标准"], origin="explicit",
         ev=[("DOC003:T109", "I have a pretty decent understanding of what ideal low cost flight for a certain region, or a certain set of bumps might be.", "basis")]),

    dict(cid="C067", stmt="借助与中位价的比较判断当前价格偏高还是偏低",
         mod="直接陈述（'it tells me if the price is above, below, or lower than the Median'）",
         ctx=["该能力来自 Google Flights，而非 Skyscanner"], origin="explicit",
         ev=[("DOC003:T109", "it tells me if the price is above, below, or lower than the Median.", "basis")]),

    dict(cid="C068", stmt="在不熟悉的市场里直接看到价格相对基准的比较结果",
         mod="有条件接受建议（'Sure... it's nice to have'）",
         ctx=["仅在不熟悉市场时需要；熟悉后可不要"], origin="explicit",
         ev=[("DOC003:T111", "it would help out for the times when I'm not familiar with the specific market", "basis")]),

    dict(cid="C069", stmt="找到适合自身情况的好行程",
         mod="明确列为第一项顶层目标（'finding a good itinerary'）",
         ctx=["在被要求归纳 top goals 时自述"], origin="explicit",
         ev=[("DOC003:T115", "finding a good itinerary", "basis")]),

    dict(cid="C070", stmt="找到适合自己的好价格",
         mod="明确列为顶层目标（'finding a good price that works for me'）",
         ctx=["与行程目标并列陈述"], origin="explicit",
         ev=[("DOC003:T115", "finding a good price that works for me", "basis")]),

    dict(cid="C071", stmt="比较不同预订网站，找出选项组合最好的那一家",
         mod="明确列为顶层目标（'I would also use it to compare different booking websites'）",
         ctx=["自述'我只有这三个目标'"], origin="explicit",
         ev=[("DOC003:T115", "I would also use it to compare different booking websites, just to figure out which one is giving me the best possible combination of options.", "basis")]),

    dict(cid="C072", stmt="让航班时刻与要接续的地面交通班次对得上",
         mod="作为'好行程'的分解维度提出（'is it matching up with the schedules of the other modes of transport'）",
         ctx=["自述有主观性、难以客观化"], origin="explicit",
         ev=[("DOC003:T119", "if I'm transiting on or off from the same city, is it matching up with the schedules of the other modes of transport I'm planning to", "basis")]),

    dict(cid="C073", stmt="让航班时刻与要会面的人的安排对得上",
         mod="作为'好行程'的分解维度提出", ctx=[], origin="explicit",
         ev=[("DOC003:T119", "Is it matching up with the schedules of the person who, if I'm going to meet somebody, and that's it. Is it matching up with their schedules.", "basis")]),

    dict(cid="C074", stmt="选择一天中合适的飞行时段，保证夜间能休息（可接受红眼但不优先）",
         mod="带让步的偏好（'I don't mind taking a red eye, but I would rather get my night's sleep'）",
         ctx=["红眼并非禁止，只是不优先"], origin="explicit",
         ev=[("DOC003:T119", "Is it a good time of the day to fly? I would, I mean, I don't mind taking a red eye, but I would rather get my night's sleep.", "basis")]),

    dict(cid="C075", stmt="中转衔接时间至少达到该机场 MCT 的 1.5 倍",
         mod="自定标准（'I am at least 1.5 x the Mct'）",
         ctx=["MCT 为 IATA 定义的最短转机时间；有时用到 2 倍"], origin="explicit",
         ev=[("DOC003:T123", "as long as the I am at least 1.5 x the Mct. For that airport.", "basis")]),

    dict(cid="C076", stmt="避免经停带来签证问题",
         mod="条件性说明（'Unless I have visa issues'）",
         ctx=["除签证外不太在意中转次数"], origin="explicit",
         ev=[("DOC003:T123", "Unless I have visa issues, I generally don't care very much about it", "basis")]),

    dict(cid="C077", stmt="确认中转时段该机场的候机室处于开放状态",
         mod="偏好性陈述（'that's also one factor that goes into it'）",
         ctx=["持有 Priority Pass，喜欢走访各地候机室"], origin="explicit",
         ev=[("DOC003:T123", "I also end up looking. Oh, will the lounge at that airport be open at that point of time?", "basis")]),

    dict(cid="C078", stmt="把候机室准入信息整合进检索平台",
         mod="愿望式但随后附和反偏好（'That would be wonderful' + 'I prefer going to the source of the truth'）",
         ctx=["自述众多信用卡组合导致信息维护复杂；已知同类应用更新不及时"], origin="explicit",
         ev=[("DOC003:T125", "and that would be integrated with skyscanner. That would be wonderful.", "basis"),
             ("DOC003:T125", "generally it doesn't update well, and it doesn't work well", "context")]),

    dict(cid="C079", stmt="候机室信息以发卡行或卡组织等源头为准，不依赖第三方汇总",
         mod="明确偏好（'I prefer going to the source of the truth'）", ctx=[], origin="explicit",
         ev=[("DOC003:T125", "So I prefer going to the source of the truth for the lounge access", "basis")]),

    dict(cid="C080", stmt="研究环节应当给出在时刻与具体情境上都合适的行程",
         mod="复述要求（'It should give me a good itinerary in terms of times, and it should match my situations'）",
         ctx=["在被要求重新归纳 top few things 时提出"], origin="explicit",
         ev=[("DOC003:T129", "It should give me a good itinerary in terms of times, and it should match my situations.", "basis")]),

    dict(cid="C081", stmt="展示理想价格水平，以及城市、日期、时刻与筛选条件的最优组合",
         mod="复述要求（'It should show me what the ideal prices are'）", ctx=[], origin="explicit",
         ev=[("DOC003:T129", "It should show me what the ideal prices are, what sort of combinations of different cities, dates, and times and other filters are available to me that work best for me.", "basis")]),

    dict(cid="C082", stmt="给出一组可能有折扣的预订伙伴供选择",
         mod="复述要求（'it should provide me a set of booking partners that potentially have discounts'）",
         ctx=[], origin="explicit",
         ev=[("DOC003:T129", "and it should provide me a set of booking partners that potentially have discounts.", "basis")]),
]
