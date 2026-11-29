# -*- coding: utf-8 -*-
"""Batch B4 candidate capture: turns T130-T162 (windows W0066-W0081)."""

CANDIDATES = [
    dict(cid="C083", stmt="按一条固定流程从打开网站走到完成支付",
         mod="复述动作序列（'So I would start off by navigating to the website'）",
         ctx=["回答'为达成目标执行了哪些动作'，属流程复述"], origin="explicit",
         ev=[("DOC003:T131", "So I would start off by navigating to the website.", "basis")]),

    dict(cid="C084", stmt="由聚合器跳到所选伙伴的行程页，并预先填好航班细节",
         mod="直接陈述（'the flight details will already be filled in'）", ctx=[], origin="explicit",
         ev=[("DOC003:T135", "It will take me to the itinerary page of whichever partner I've selected. so the flight details will already be filled in", "basis")]),

    dict(cid="C085", stmt="在一个平台一次给全部参数，就直接得到最优选项",
         mod="以缺失形式陈述的愿望（'There's no one click platform where I can just give it all of my parameters'）",
         ctx=["被列为两大障碍之一"], origin="explicit",
         ev=[("DOC003:T137", "There's no one click platform where I can just give it all of my parameters, and it will find the best option for me.", "basis")]),

    dict(cid="C086", stmt="在一处取得全部所需信息，不必逐个访问十几家网站",
         mod="以缺失形式陈述的愿望（'I don't get to have all of my information at one pace'）",
         ctx=["自述最少要访问 10 到 12 个站点"], origin="explicit",
         ev=[("DOC003:T137", "I don't get to have all of my information at one pace I end up having to visit at least 10 to 12 different sites", "basis")]),

    dict(cid="C087", stmt="凭借对界面的熟悉，用更少的操作与心智负担更快完成检索",
         mod="直接陈述（'being able to quickly key in things and search for things just saves you time'）",
         ctx=["熟悉度来自长期使用同一平台"], origin="explicit",
         ev=[("DOC003:T143", "I'm generally aware of how to do that in a quick manner", "basis"),
             ("DOC003:T147", "being familiar with the user interface and being able to quickly key in things and search for things just saves you time", "basis")]),

    dict(cid="C088", stmt="换用其它聚合器需要额外的学习与适应时间",
         mod="现状描述（'it might take me... 30 seconds or a minute more'）",
         ctx=["自述差异不大但确实存在"], origin="explicit",
         ev=[("DOC003:T145", "it might take me, let's say, 30 seconds or a minute more than it would take me at Skyscanner", "basis")]),

    dict(cid="C089", stmt="以检索更快、可组合更多、结果更准作为更换平台的条件",
         mod="条件性意愿（'If I was able to do research at a much quicker pace... I would definitely take the time'）",
         ctx=["三条并列：速度、组合数量、准确度"], origin="explicit",
         ev=[("DOC003:T149", "If I was able to do research at a much quicker pace. look for much, much more combinations.", "basis"),
             ("DOC003:T149", "if I was able to more accurately research for things while spending less time at it", "basis")]),

    dict(cid="C090", stmt="节省的时间必须抵得过学习新平台的成本，否则不切换",
         mod="条件性判断（'If I'm not busy, I don't mind taking slightly longer'）",
         ctx=["取决于当时忙闲程度"], origin="explicit",
         ev=[("DOC003:T151", "If I'm not busy, I don't mind taking slightly longer instead of having to go through the learning curve of learning the new system.", "basis")]),

    dict(cid="C091", stmt="长期使用场景下，即使每次只省几分钟也值得迁移",
         mod="条件性判断（'If I'm doing it long term I would definitely do it'）",
         ctx=["与一次性场景的判断不同"], origin="explicit",
         ev=[("DOC003:T155", "If I'm doing it long term I would definitely do it, even if it's saving me just a couple of minutes, because they add up.", "basis")]),
]
