# -*- coding: utf-8 -*-
"""Batch B1 candidate capture: turns T000-T044 (windows W0001-W0023).

Statements here are TENTATIVE captures (compound allowed) written while reading
this batch. Reconciliation happens later in stage C; nothing here is deleted.
"""

CANDIDATES = [
    dict(cid="C001", stmt="通过多个旅行网站检索并规划出可供比较的行程方案",
         mod="陈述性说明用途（'to plan out different itineraries'）",
         ctx=["使用场景由访谈者限定为在线浏览航班"], origin="explicit",
         ev=[("DOC003:T007", "So to plan out different itineraries. I take a look at different traveling related websites", "basis")]),

    dict(cid="C002", stmt="在价格、座位与其它权益上找到最优的备选方案",
         mod="直接陈述（'I explored various different options to find...'）",
         ctx=["目标是多维权衡，不只价格"], origin="explicit",
         ev=[("DOC003:T009", "to find what's like the best alternative in terms of price and seating and other benefits", "basis")]),

    dict(cid="C003", stmt="提早规划与预订，以便拿到更好的价格",
         mod="直接陈述（'so that I can get it at a better price'）", ctx=[], origin="explicit",
         ev=[("DOC003:T009", "looking for good itineraries to plan to book things early so that I can get it at a better price", "basis")]),

    dict(cid="C004", stmt="把预订时点定在出发前约 1 至 1.5 个月，以换取更好的价格与更划算的交易",
         mod="倾向性但明确的做法（'I try to aim for at least one to 1.5 months out'）",
         ctx=["近几次国内航班实际只提前 1-2 周，价格偏高"], origin="explicit",
         ev=[("DOC003:T015", "Mostly I try to aim for at least one to 1.5 months out, just to get like a better price at a better deal.", "basis"),
             ("DOC003:T015", "Ideally, I like to do it at least a couple of months before.", "context")]),

    dict(cid="C005", stmt="为父母、姐妹、女友与朋友代订机票",
         mod="现在持续进行的做法（'I book their flights. In many cases.'）",
         ctx=["自报比例约为本人 80%、他人 20%"], origin="explicit",
         ev=[("DOC003:T017", "I book their flights. In many cases. I also end up booking flights for my friends.", "basis")]),

    dict(cid="C006", stmt="用掉手上剩余的积分或礼品券，同时帮朋友把机票订得更便宜",
         mod="直接陈述（'so I can help friends book their own flights... it's like a win-win'）",
         ctx=["被描述为双赢安排"], origin="explicit",
         ev=[("DOC003:T017", "if I've got like extra points, or like gift vouchers left over, so I can help friends book their own flights", "basis")]),

    dict(cid="C007", stmt="尽量增加在途与中转时间，把飞行本身当作旅程享受",
         mod="明确的个人偏好（'I try to maximize my time in the air'、'give me all the stops you want'）",
         ctx=["与多数人偏好直飞的取向相反；自称航空爱好者"], origin="explicit",
         ev=[("DOC003:T019", "So I try to maximize my time in the air.", "basis"),
             ("DOC003:T019", "give me all the stops you want. I'll visit all the different cities.", "basis")]),

    dict(cid="C008", stmt="预订时以保证拿到非常好的价格为首要目标",
         mod="直接陈述且带优先级（'my primary focus'）", ctx=[], origin="explicit",
         ev=[("DOC003:T025", "my primary focus is to like get a really good deal when I'm actually booking my flights", "basis")]),

    dict(cid="C009", stmt="按固定间隔反复回查价格，确认自己拿到的仍算划算",
         mod="直接陈述现在做法（'I keep on checking at regular intervals'）", ctx=[], origin="explicit",
         ev=[("DOC003:T025", "So I keep on checking at regular intervals, just to make sure. Hey, am I getting a good deal?", "basis")]),

    dict(cid="C010", stmt="同时查几十个不同网站，以确保拿到可能的最好交易",
         mod="直接陈述现在做法（'I check like dozens of different websites'）", ctx=[], origin="explicit",
         ev=[("DOC003:T025", "I check like dozens of different websites to just make sure I'm having the best deal possible.", "basis")]),

    dict(cid="C011", stmt="以 3 到 4 个聚合器作为检索起点",
         mod="描述惯常流程（'generally my process starts with an aggregator'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "So generally my process starts with an aggregator. I generally have 3 to 4 aggregators that I take a look at.", "basis")]),

    dict(cid="C012", stmt="以国家或地区对（而非具体机场）作为起降范围进行检索",
         mod="描述惯常做法（'I generally do country to country pairs'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "I generally do country to country pairs, or like a relative area of the destination", "basis")]),

    dict(cid="C013", stmt="把邻近机场与备选日期一起混入检索，以覆盖更多选项",
         mod="描述惯常做法（'I try to mix it up with all sorts of options'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "So like nearby airports, potential dates. So I try to mix it up with all sorts of options.", "basis")]),

    dict(cid="C014", stmt="对中意的城市对或日期再展开更细的检索",
         mod="条件性做法（'if I'm finding something that I'm liking'）",
         ctx=["先粗后细的两段式检索"], origin="explicit",
         ev=[("DOC003:T031", "if I'm finding something that I'm liking, I might search for that in more detail", "basis")]),

    dict(cid="C015", stmt="让航班时刻与酒店安排及其它交通方式相互衔接",
         mod="直接陈述（'How does that connect with other modes of transport?'）",
         ctx=["在印度常需再转火车等地面交通"], origin="explicit",
         ev=[("DOC003:T031", "how that would factor it into whether I have to book a hotel. How does that connect with other modes of transport?", "basis")]),

    dict(cid="C016", stmt="避免在中转城市无事可做地空等约 20 小时",
         mod="避免型直接陈述（'I don't end up having to stay in a city for like 20 h doing nothing'）",
         ctx=[], origin="explicit",
         ev=[("DOC003:T031", "I don't end up having to stay in a city for like 20\u00c2\u00a0h doing nothing.", "basis")]),

    dict(cid="C017", stmt="按价格优先、其次城市/国家对、再日期、最后时刻与整体物流的顺序做取舍",
         mod="明确自述的优先顺序（'So my 1st priority starts with getting the price down'）",
         ctx=["自述为流程中的次序，非硬性阈值"], origin="explicit",
         ev=[("DOC003:T031", "So my 1st priority starts with getting the price down, getting the city pairs slash country pairs down. Then I move on to the dates. and finally onto like time and overall logistics.", "basis")]),

    dict(cid="C018", stmt="当候选价格偏高时，改用 Google Flights、Kayak 等其它聚合器交叉核对",
         mod="条件性做法（'depending on how expensive they are'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "depending on how expensive they are, I might check out other aggregators like Google flights, Kayak.", "basis")]),

    dict(cid="C019", stmt="到实际出票方网站核对最终费用、可用的优惠券与升舱选项",
         mod="描述惯常做法（'I'll check out what sort of coupon options I have'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "I'll go to the actual providers website. I'll check out how much it costs me. I'll check out what sort of coupon options I have upgrade options I have.", "basis")]),

    dict(cid="C020", stmt="确认航站楼与整体物流信息准确无误",
         mod="直接陈述（'I'll just make sure all the terminal, all the logistics. Information is correct.'）",
         ctx=[], origin="explicit",
         ev=[("DOC003:T031", "I'll just make sure all the terminal, all the logistics. Information is correct.", "basis")]),

    dict(cid="C021", stmt="绕开聚合器直接向提供商询价，以取得更好的折扣",
         mod="偶发但明确的意愿（'Sometimes you can get a better discount that way'）",
         ctx=["自述为偶发而非固定步骤"], origin="explicit",
         ev=[("DOC003:T031", "I also sometimes check out providers directly without going through an aggregator. Sometimes you can get a better discount that way.", "basis")]),

    dict(cid="C022", stmt="在做出预订决定前投入至少约一小时以上的检索研究",
         mod="现状与成本描述（'I end up taking, like at least an hour or so'）",
         ctx=["用于说明流程强度，未表述为期望"], origin="explicit",
         ev=[("DOC003:T031", "I end up taking, like at least an hour or so, just to scar out different options", "basis")]),

    dict(cid="C023", stmt="选定行程与提供商后填写旅客信息、申报表并完成支付",
         mod="直接陈述（'I just pay the amount'）", ctx=[], origin="explicit",
         ev=[("DOC003:T031", "I just fill out my information. If they need my passport details, my date of birth. My legal name and other details fill out the declaration forms. And I just pay the amount through my credit card website.", "basis")]),

    dict(cid="C024", stmt="运用 FlyerTalk 等渠道的购票技巧，在价格上压过航司定价",
         mod="直接陈述（'that's how you sort of get ahead of the airlines'）",
         ctx=["技巧来自论坛经验，非平台官方功能"], origin="explicit",
         ev=[("DOC003:T033", "you just try to apply them as as you're doing your own searches. and that's that's how you sort of get ahead of the airlines", "basis")]),

    dict(cid="C025", stmt="在一个界面里汇总各家可预订网站的结果",
         mod="对现有能力的陈述（'gives you the results in a convenient interface'）",
         ctx=["描述 Skyscanner 的聚合作用，属现状"], origin="explicit",
         ev=[("DOC003:T043", "So it aggregates the results from all of these and gives you the results in a convenient interface.", "basis")]),

    dict(cid="C026", stmt="只把研究环节留在聚合器，最终预订交给实际出票网站完成",
         mod="直接陈述使用分工（'All of the research takes place on Skyscann directly.'）",
         ctx=["聚合器本身不出票"], origin="explicit",
         ev=[("DOC003:T047", "All of the research takes place on Skyscann directly.", "basis"),
             ("DOC003:T045", "the booking is not actually made on site scanner", "basis")]),
]
