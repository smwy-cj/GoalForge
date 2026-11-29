# -*- coding: utf-8 -*-
"""Stage D: fill the version-bound blank judgment template with authored judgments.

The template is produced by the frozen trace_candidates.py (--judgment-template);
this script only inserts label / rationale / parts / assumptions / steps for each
target ID. It performs no semantic inference of its own: every text below was
authored while reading the quoted turns.

Usage: python work/build_judgments.py   (RUN-relative, writes stageD_judgments/judgments.json)
"""
import json
import os

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(RUN, "stageD_judgments", "judgments-template.json")
OUT = os.path.join(RUN, "stageD_judgments", "judgments.json")

# label, rationale, supported_parts, unsupported_parts, assumptions, reasoning_steps
J = {
    "C069": dict(
        label="direct",
        rationale="受访者自述三类目标的第一项即'finding a good itinerary'，并在收尾复述'should give me a good itinerary in terms of times, and it should match my situations'；主体、对象一致。",
        supported_parts=["T115 明确把'找到好行程'列为使用目标之一",
                         "T129 复述该目标，并给出'times'与'match my situations'两个限定",
                         "T007 描述为实现该目标而浏览多个旅行网站"],
        unsupported_parts=[],
        assumptions=["'好行程'按受访者自述视为情境依赖，不作客观化改写"],
        reasoning_steps=["比对 T115 的目标陈述与当前表述", "核对 T129 是否在同一含义上复述"],
    ),
    "C072": dict(
        label="direct",
        rationale="T119 直接以问句形式提出'is it matching up with the schedules of the other modes of transport I'm planning to'；T083 以夜航接末班火车为例说明'land 1 h earlier ... I don't miss my train'。",
        supported_parts=["T119 明确把地面交通班次衔接列为行程判断项",
                         "T083 给出落地时刻与末班车衔接的具体机制与后果",
                         "T031 提及把是否需要订酒店纳入衔接考虑"],
        unsupported_parts=[],
        assumptions=["T083 自述为'potential scenario'式重构，按机制而非具体事件采信"],
        reasoning_steps=["确认衔接对象是地面交通时刻而非仅航班间隔", "核对该目标与 C016 的区别：前者是时刻对齐，后者是等待时长"],
    ),
    "C073": dict(
        label="direct",
        rationale="T119 原文追问'Is it matching up with the schedules of the person who, if I'm going to meet somebody ... Is it matching up with their schedules'，与当前表述主体、对象一致。",
        supported_parts=["T119 明确把会面对象日程列为行程判断项"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["检查该问句是否属于受访者自己提出的分解项，而非访问者提示"],
    ),
    "C074": dict(
        label="direct",
        rationale="T119 自述'Is it a good time of the day to fly? ... I don't mind taking a red eye, but I would rather get my night's sleep'，支持'选择合适时段、尽量保证夜间休息'，强度为偏好。",
        supported_parts=["T119 明确提出起飞时段是好行程的判断项", "T119 同时说明可接受红眼航班，故为软偏好"],
        unsupported_parts=[],
        assumptions=["'would rather'按偏好而非硬性禁止处理，与 C069 的情境依赖一致"],
        reasoning_steps=["区分偏好强度：可接受红眼但不首选"],
    ),
    "C016": dict(
        label="direct",
        rationale="T031 自述规划目标是'things fall into place, and I don't end up having to stay in a city for like 20 h doing nothing'；T083 补充车站等 6、7 小时的同类后果。",
        supported_parts=["T031 给出中转城市长时间空等的避免意图与时长量级", "T083 给出赶不上末班车后在车站长时间等待的同类后果"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["确认两处证据指向同一避免类目标而非两个独立诉求"],
    ),
    "C037": dict(
        label="direct",
        rationale="T073 自述国际航线的最便宜分区'filled with a lot of stuff that's like 40, 50, 60 h that I would rather not indulge in'；T069 补充对空中时长设硬上限的做法。",
        supported_parts=["T073 给出不愿接受的空中总时长量级", "T069 说明可用筛选器对总飞行时长设上限", "T073 说明国际订国际票时改用'best'分区以避开这批行程"],
        unsupported_parts=[],
        assumptions=["40/50/60 h 为口语量级举例，不作为精确阈值"],
        reasoning_steps=["核对'避免过长'与'选 best 分区'是否为同一意图的表现"],
    ),
    "C075": dict(
        label="direct",
        rationale="T123 自述'as long as the I am at least 1.5 x the Mct ... I generally tend to at least go for 1.5 x or 2 x of that for a stopover'，阈值与对象一致。",
        supported_parts=["T123 给出 MCT 的 1.5 倍下限", "T123 补充有时取到 2 倍", "T123 说明 MCT 为 IATA 定义的最短转机时间"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对阈值方向为下限而非上限"],
    ),
    "C076": dict(
        label="inferred",
        rationale="T123 以例外从句表述'Unless I have visa issues, I generally don't care very much about it'，原文未直接提出'避免签证问题'这一目标，需由例外条件反推其为唯一在意的经停约束。",
        supported_parts=["T123 表明对经停次数本身不在意", "T123 把签证问题列为该不在意的唯一例外"],
        unsupported_parts=[],
        assumptions=["例外从句中的条件被视为实际会左右选择的因素，而非纯假设"],
        reasoning_steps=["从'除 X 外都不在意'推出'X 是在意项'", "将该在意项表述为规避类目标"],
    ),
    "C077": dict(
        label="direct",
        rationale="T123 自述'I also end up looking. Oh, will the lounge at that airport be open at that point of time?'，并说明持 Priority Pass、喜欢走访各地候机室。",
        supported_parts=["T123 明确把中转时段候机室是否开放列为判断因素", "T123 说明动机为走访不同候机室"],
        unsupported_parts=[],
        assumptions=["该因素为判断因素之一，非否决条件，与 T123 自述一致"],
        reasoning_steps=["确认查询动作发生在中转时刻而非出发时刻"],
    ),
    "C070": dict(
        label="direct",
        rationale="T115 把'finding a good price that works for me'列为三目标之一；T129 复述'ideal prices'。受访者明确表示给不出客观金额标准，故表述保留'适合自身处境'。",
        supported_parts=["T115 明确列为使用目标", "T129 复述并要求展示'ideal prices'", "T109 说明价格判断依赖经验与情境"],
        unsupported_parts=[],
        assumptions=["'好价格'按受访者自述视为情境依赖，不设绝对阈值"],
        reasoning_steps=["核对表述是否被加上了原文没有的金额阈值"],
    ),
    "C003": dict(
        label="direct",
        rationale="T015 自述'Mostly I try to aim for at least one to 1.5 months out, just to get like a better price at a better deal'，提前量与目的均一致。",
        supported_parts=["T015 给出 1 至 1.5 个月的提前量", "T015 说明目的是拿到更好价格", "T009 提及提前规划以获更好价格"],
        unsupported_parts=[],
        assumptions=["近几次国内航班实际只提前 1–2 周，视为行为偏离而非目标否定"],
        reasoning_steps=["区分自述意愿与实际最近行为", "核对提前量区间是否被夸大"],
    ),
    "C009": dict(
        label="direct",
        rationale="T025 自述'So I keep on checking at regular intervals, just to make sure. Hey, am I getting a good deal?'，动作（按间隔回查）与目的（确认划算）一致。",
        supported_parts=["T025 明确按固定间隔回查", "T025 明确目的为确认是否拿到好价"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对'固定间隔'未被具体化为原文没有的周期数值"],
    ),
    "C010": dict(
        label="direct",
        rationale="T025 自述'check like dozens of different websites to just make sure I'm having the best deal possible'；T031 自述'3 to 4 aggregators'。",
        supported_parts=["T031 给出聚合器数量 3–4", "T025 给出数十个网站的量级", "T025 说明目的为确保拿到可能最优价"],
        unsupported_parts=[],
        assumptions=["'数十个'为口语量级，不作精确计数"],
        reasoning_steps=["核对数量与目的分别来自哪一轮"],
    ),
    "C068": dict(
        label="direct",
        rationale="T109 自述在陌生市场会用 Google Flights，因其'tells me if the price is above, below, or lower than the Median'；T111 承认搬到 Skyscanner 上'would help out for the times when I'm not familiar'，强度为 nice to have。",
        supported_parts=["T109 说明现已在用中位价比较判断高低", "T111 说明该能力对陌生市场有帮助", "T111 说明熟悉市场后不再需要"],
        unsupported_parts=[],
        assumptions=["该目标按现有实践（在其它平台完成）记录，不预设必须在检索平台内实现"],
        reasoning_steps=["核对表述是否被强化为必需功能", "区分现有实践与期望迁移"],
    ),
    "C029": dict(
        label="inferred",
        rationale="T053 陈述机制'if you end up booking flights or searching for specific flights pretty often they might increase the flight prices for you'，紧接'so I prefer going the anonymous route'；规避抬价作为匿名理由被间接表达，原文未单独提出该目标。",
        supported_parts=["T053 给出被追踪/高频检索导致抬价的判断", "T053 把该判断作为选择匿名的理由之一"],
        unsupported_parts=[],
        assumptions=["受访者对平台定价机制的判断按自述采信，不核实其真实性"],
        reasoning_steps=["从'因此我选择匿名'推出规避抬价是意图之一"],
    ),
    "C006": dict(
        label="direct",
        rationale="T017 自述'if I've got like extra points, or like gift vouchers left over, so I can help friends book their own flights ... it's like a win-win'，同时支持用掉剩余权益与帮朋友省钱两个并列结果。",
        supported_parts=["T017 明确以剩余积分/礼券帮朋友订票", "T017 明确自述为双方受益（win-win）"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["确认'用掉剩余权益'与'帮朋友订得更便宜'在同一句中被同时表达"],
    ),
    "C048": dict(
        label="direct",
        rationale="T087 自述'needed a reminder on a few different routes ... if any one of them goes down in price I book it'，多航线与跌价即下单两点均被原文支持。",
        supported_parts=["T087 明确需要多条航线的提醒", "T087 明确任一跌价即下单"],
        unsupported_parts=[],
        assumptions=["该诉求来自唯一一次真实使用，频次不作推断"],
        reasoning_steps=["核对'多航线'与'即下单'是否同时出现"],
    ),
    "C071": dict(
        label="direct",
        rationale="T115 自述会用平台'to compare different booking websites, just to figure out which one is giving me the best possible combination of options'。",
        supported_parts=["T115 明确比较不同预订网站并选组合最优者"],
        unsupported_parts=[],
        assumptions=["范围为现金票；积分票按 C031 另走航司网站"],
        reasoning_steps=["核对比较对象为预订网站而非航司"],
    ),
    "C040": dict(
        label="direct",
        rationale="T077 自述在结果页常访问多个提供商，'compare discounts ... The final costs on different providers'，并看评分；T129 期望平台给出'booking partners that potentially have discounts'。",
        supported_parts=["T077 明确比较不同提供商的最终费用与折扣", "T077 说明会从结果页跳转多个提供商", "T129 期望平台提供可能有折扣的预订伙伴"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对比较发生在同一行程下，而非跨行程"],
    ),
    "C062": dict(
        label="inferred",
        rationale="T103 陈述聚合器'also provide a certain level of protection, and they also provide their own set of coupons. So if that works out in my favor, I go with them'；原文是在解释选择理由，不是独立提出的目标句。",
        supported_parts=["T103 说明交易保护与自有优惠券是选择聚合器的理由", "T103 给出条件语气'if that works out in my favor'"],
        unsupported_parts=[],
        assumptions=["条件语气视为偏好而非硬性要求"],
        reasoning_steps=["把'选择理由'转写为意图表述，并保留条件"],
    ),
    "C019": dict(
        label="direct",
        rationale="T031 自述' I'll go to the actual providers website. I'll check out how much it costs me. I'll check out what sort of coupon options I have upgrade options I have'，并说明有时直连提供商可拿到更好折扣。",
        supported_parts=["T031 明确到提供方网站核对费用、优惠券与升舱选项", "T031 说明直连的动机为更好折扣"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对动作清单三项均出现在同一轮"],
    ),
    "C020": dict(
        label="direct",
        rationale="T031 自述预订前会'I'll just make sure all the terminal, all the logistics. Information is correct'，与当前表述一致。",
        supported_parts=["T031 明确核对航站楼与物流信息"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["确认该动作发生在付款前"],
    ),
    "C027": dict(
        label="direct",
        rationale="T047 自述'Skyscanner directly takes me to the exact booking page with all of my details already added in'；T135 复述'flight details will already be filled in'。'减少重复录入'为该机制的预期结果。",
        supported_parts=["T047 明确跳转到已预填的预订页", "T135 复述行程信息已填好", "T047 说明只需确认信息与付款"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["由'已预填'推出'减少重复录入'这一结果表述"],
    ),
    "C023": dict(
        label="direct",
        rationale="T031 自述' fill out my information ... passport details ... declaration forms. And I just pay the amount through my credit card'，与实际表述逐项对应。",
        supported_parts=["T031 列明旅客信息、护照信息与申报表", "T031 明确以信用卡完成支付"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对清单是否被加入原文没有的字段"],
    ),
    "C005": dict(
        label="direct",
        rationale="T017 明确列举'plans for my parents, my sister, my girlfriend. I book their flights ... I also end up booking flights for my friends'，并给出约 80/20 的自用与他用比例。",
        supported_parts=["T017 明确列出父母、姐妹、女友", "T017 明确也替朋友订票", "T017 给出约 80/20 比例"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对主体为他人而非本人，与 C006 区分"],
    ),
    "C031": dict(
        label="direct",
        rationale="T057 自述积分票'I will not be using skyscanner. That is something that you do direct'；T053 补充积分票无法匿名办理。",
        supported_parts=["T057 明确积分票不走聚合器而直连航司", "T053 说明积分票必须登录"],
        unsupported_parts=[],
        assumptions=["'有忠诚度账户的航司网站'由'用积分必须登录'推得具体入口"],
        reasoning_steps=["核对'不走聚合器'与'直连'是否为同一表述的两面"],
    ),
    "C025": dict(
        label="direct",
        rationale="T043 自述聚合器'aggregates the results from all of these and gives you the results in a convenient interface'，与'同一界面看到汇总结果'一致。",
        supported_parts=["T043 明确汇总多家结果并集中在同一界面呈现"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["确认主体为聚合器而非单一供应商"],
    ),
    "C054": dict(
        label="inferred",
        rationale="T095 陈述'it ends up being a very time intensive thing'与'The research aspect is the biggest obstacle'，T149 表示若能'spending less time at it'就会迁移平台；原文以抱怨与条件意愿表达，未直接写成'缩短时间'的目标句。",
        supported_parts=["T095 说明检索耗时强度与障碍位置", "T149 把更少时间列为迁移条件"],
        unsupported_parts=[],
        assumptions=["把反复陈述的时间成本视为需要改善的目标"],
        reasoning_steps=["由障碍陈述推出改善方向"],
    ),
    "C057": dict(
        label="direct",
        rationale="T099 自述'I'd like to search for all possible airports ... top 20 ... top 5 or 6 ... a date range of 7 days on one side, 7 days on the return side ... 2 classes'；T095 给出同时约 500 次检索的量级；T101 说明矩阵式结果可看全局最便宜项。",
        supported_parts=["T099 给出机场数、日期区间与舱位维度的组合意愿", "T095 说明希望同时发起数百次检索", "T101 说明期望结果为整批矩阵中的最优项", "T031/T065 说明现以国家或地区为单位输入以扩大机场范围"],
        unsupported_parts=[],
        assumptions=["11,760 为受访者自估，不作为精确需求规模"],
        reasoning_steps=["核对'一次发起'与'给出整批最优'是否均有原文依据"],
    ),
    "C014": dict(
        label="direct",
        rationale="T031 自述'if I'm finding something that I'm liking, I might search for that in more detail ... around that'，支持两段式检索中的细化一步。",
        supported_parts=["T031 明确对中意城市对或日期再细化检索"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对细化触发条件为中意候选"],
    ),
    "C024": dict(
        label="direct",
        rationale="T033 自述从 FlyerTalk 学到技巧并'you just try to apply them as you're doing your own searches. and that's how you sort of get ahead of the airlines'。",
        supported_parts=["T033 明确技巧来源为论坛经验", "T033 明确目的为在价格上胜过航司"],
        unsupported_parts=[],
        assumptions=["技巧为个人经验性做法，非平台功能，与表述一致"],
        reasoning_steps=["核对'压过航司定价'是否被强化为必然结果"],
    ),
    "C085": dict(
        label="inferred",
        rationale="T137 以缺失形式陈述'There's no one click platform where I can just give it all of my parameters, and it will find the best option for me'；期望由否定句反推，原文未正面提出该目标。",
        supported_parts=["T137 描述理想形态：给定全部参数即返回最优选项", "T137 说明现状需自行投入大量时间寻找"],
        unsupported_parts=[],
        assumptions=["对缺失的抱怨按期望处理"],
        reasoning_steps=["把否定陈述还原为正面期望"],
    ),
    "C086": dict(
        label="inferred",
        rationale="T137 以缺失形式陈述'I don't get to have all of my information at one pace I end up having to visit at least 10 to 12 different sites'；'在一处取得全部信息'由该抱怨反推。",
        supported_parts=["T137 给出至少 10–12 个站点的实际访问量", "T075 举例说明需要的中转等待时长、当地时间与到达日等信息"],
        unsupported_parts=[],
        assumptions=["'全部所需信息'的范围按 T075 举例的中转与时刻信息理解"],
        reasoning_steps=["把分散访问的抱怨还原为集中获取的期望"],
    ),
    "C087": dict(
        label="direct",
        rationale="T145 说明换平台会多花 30 秒至 1 分钟并需'actively having to search for it'；T147 在被问到是时间还是心理负担时回答'it's sort of both ... the mental load makes you take more time'。",
        supported_parts=["T145 给出操作熟练度带来的时间差", "T147 明确承认心理负担与时间双重成本", "T143 说明熟悉界面后可快速走完既定步骤"],
        unsupported_parts=[],
        assumptions=["'心智负担'用词直接对应 T147 的 mental load"],
        reasoning_steps=["核对表述是否只保留时间维度而漏掉心理负担，或反之"],
    ),
    "C064": dict(
        label="direct",
        rationale="T105 自述默认用 Skyscanner，'When I'm not getting the best results. That's when I go to Google flights, or to kayak'；T031 补充按价格高低决定是否换聚合器。",
        supported_parts=["T105 给出切换条件为结果不理想", "T031 给出按价格判断是否换站", "T105/T031 列出备选聚合器"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对触发条件与备选清单是否均有原文依据"],
    ),
    "C092": dict(
        label="inferred",
        rationale="T149 以条件句提出'if I was able to more accurately research for things while spending less time at it'，T081 自述会'rerun through all of my options. Make sure I'm not missing something'；准确性诉求由条件意愿与自查行为共同支持，未单独成句。",
        supported_parts=["T149 把更准确地检索列为迁移条件", "T081 说明会重跑以确认没有遗漏选项"],
        unsupported_parts=[],
        assumptions=["'不漏掉真正合适的方案'按 T081 的'not missing something'理解，不扩展为穷尽性保证"],
        reasoning_steps=["合并 T149 的准确性表述与 T081 的自查动作"],
    ),
    "C028": dict(
        label="direct",
        rationale="T053 自述'very privacy conscious. So I avoid logging in, and I try to keep myself as anonymized as possible'，并说明积分票为例外。",
        supported_parts=["T053 明确避免登录并尽量匿名", "T053 明确积分票为必须登录的例外"],
        unsupported_parts=[],
        assumptions=["表述用'保持'而非绝对禁止，与'大多数情况'一致"],
        reasoning_steps=["核对该目标是否被写成绝对禁止"],
    ),
    "C049": dict(
        label="direct",
        rationale="T089 自述'skyscanner is a Chinese company, and I generally don't want my data to be shared. Google already has my data. Why give it to another party as well'。",
        supported_parts=["T089 明确不愿把数据再交给另一家平台", "T089 以已有平台作对比说明理由"],
        unsupported_parts=[],
        assumptions=["受访者对 Skyscanner 归属的判断按自述记录，不核实事实"],
        reasoning_steps=["核对表述主体为数据共享对象数量，而非全面拒绝共享"],
    ),
    "C052": dict(
        label="direct",
        rationale="T093 自述'Even if they did not sell my data at all ... Unless I see the source code myself. I don't believe any company'，与当前表述的条件结构一致。",
        supported_parts=["T093 明确以能否自查源码为信任条件", "T093 说明该判断不因对方声明而改变"],
        unsupported_parts=[],
        assumptions=[],
        reasoning_steps=["核对条件方向：能核查源码才信任"],
    ),
    "C079": dict(
        label="direct",
        rationale="T125 自述'I prefer going to the source of the truth for the lounge access ... instead of like relying on any 3rd party service'，并说明第三方应用更新不及时。",
        supported_parts=["T125 明确偏好以原始出处为准", "T125 明确不依赖第三方汇总", "T125 给出第三方更新不佳的理由"],
        unsupported_parts=[],
        assumptions=["'原始出处'按 T125 上下文指发卡行/卡组织一侧的信息"],
        reasoning_steps=["核对偏好方向与 C078 的整合愿望是否冲突"],
    ),
    "C078": dict(
        label="insufficient",
        rationale="T125 先以'that would be integrated with skyscanner. That would be wonderful'表达愿望，但在同一轮紧接着说'I prefer going to the source of the truth ... instead of relying on any 3rd party service'，且指出平台并不掌握其卡片组合信息；同一情境下方向相反，无法判定该愿望是否为其真实目标。",
        supported_parts=["T125 提出把候机室准入信息整合进检索平台的设想"],
        unsupported_parts=["整合后由平台提供准入判断与其'以原始出处为准'的偏好直接冲突",
                           "T125 说明平台不掌握用户的卡片组合，整合的可行性未被受访者认可",
                           "愿望强度为'would be wonderful'，且随即被自身偏好削弱"],
        assumptions=["不把该愿望提升为要求；保留待人工确认"],
        reasoning_steps=["比较同一轮中两个方向的表述", "判断是否存在可调和的适用条件（如仅作提示、仍以原始出处为准）——原文未给出"],
    ),
}


def main():
    tpl = json.load(open(TPL, encoding="utf-8"))
    ids = list(tpl["judgments"].keys())
    missing = [i for i in ids if i not in J]
    extra = [i for i in J if i not in ids]
    if missing or extra:
        raise SystemExit(f"judgment key mismatch missing={missing} extra={extra}")
    for gid in ids:
        entry = tpl["judgments"][gid]
        j = J[gid]
        entry["label"] = j["label"]
        entry["rationale"] = j["rationale"]
        entry["supported_parts"] = j["supported_parts"]
        entry["unsupported_parts"] = j["unsupported_parts"]
        entry["assumptions"] = j["assumptions"]
        entry["reasoning_steps"] = j["reasoning_steps"]
    with open(OUT, "x", encoding="utf-8", newline="\n") as f:
        json.dump(tpl, f, ensure_ascii=False, indent=2)
        f.write("\n")
    from collections import Counter
    c = Counter(v["label"] for v in J.values())
    print(f"{OUT}: {len(ids)} judgments {dict(c)}")


if __name__ == "__main__":
    main()
