from pathlib import Path
import json

root=Path("research/runs/codex-v3-20261122/DOC007/work")

def read(name):
    return json.loads((root/name).read_text(encoding="utf-8"))

def goal(n):
    return f"G{n:03d}"

def relation(n):
    return f"R{n:03d}"

def evidence(turn, quote, role="basis"):
    s=segments[turn]
    assert s["text"].count(quote)==1,(turn,quote)
    start=s["original_locator"]["start_char"]+s["text"].index(quote)
    return dict(source_id=s["source_id"],quote=quote,role=role,start_char=start,end_char=start+len(quote))

data=read("kaos-decisions-template.json")
source=read("extraction-v2.json")
segments={int(s["original_locator"]["turn"]):s for s in source["segments"]}
trace={row["target_id"]:row for row in read("tracing/tracing.json")["traces"]}

for i,(a,b,kind,status,conditions,assumptions,rationale,quotes) in enumerate(json.loads(r"""[
  [
    36,
    28,
    "specialization",
    "supported",
    [
      "按拟议周期清单流程，由受访者确认后提交订单。"
    ],
    [],
    "周期订单自提是受访者线上下单后自提在一个较窄流程中的同类取货结果。",
    [
      [
        68,
        "I'm going to place this order, and then you can go pick it up."
      ],
      [
        56,
        "I typically like picking it up."
      ]
    ]
  ],
  [
    26,
    25,
    "specialization",
    "supported",
    [
      "原商品缺货且相近替代品的差异不重要。"
    ],
    [],
    "按商品选择缺货方案在这个具体情境中体现为接受店员挑的最接近商品。",
    [
      [
        52,
        "So it kind of depends on the item for me, like for Pasta. I don't really care that much I'll just like, take whatever the store associate recommends as the closest option."
      ]
    ]
  ],
  [
    27,
    25,
    "specialization",
    "supported",
    [
      "原商品缺货且替代品不合原用途，同时另选又过贵。"
    ],
    [],
    "原料事例中的不替换是按商品选择缺货方案的一个具体情境。",
    [
      [
        52,
        "or just like not get it at all."
      ],
      [
        54,
        "I wouldn't want them to replace the fish sauce with soy sauce, because, like my recipe didn't need that. And it was also like too expensive to like. Get a a different thing. So then, for that, I just chose like don't replace it. If it's out of stock."
      ]
    ]
  ],
  [
    2,
    28,
    "operationalization",
    "supported",
    [
      "在受访者选择 Target 到店自提时。"
    ],
    [],
    "在 Target 手机端选取自提并下单是她采用的门店自提订单途径。取货仍需随后到店。",
    [
      [
        16,
        "And then sometimes I also use target mobile app version of like ordering things to pick up at target."
      ],
      [
        56,
        "I typically like picking it up."
      ]
    ]
  ],
  [
    6,
    7,
    "operationalization",
    "supported",
    [
      "当次想在本地 Whole Foods 买杂货，购物范围可以先选或漏选后补筛。"
    ],
    [],
    "选 Whole Foods 范围是受访者明确采取的做法。她解释不先选时商品可能被加到其他供应方。",
    [
      [
        26,
        "and sometimes I'll forget to select whole foods. and I'll have to like kind of go back and refilter that because an annoying thing that happens, if I don't do whole foods 1st is like I'll add things to my cart that aren't available at my local whole foods"
      ]
    ]
  ],
  [
    4,
    23,
    "operationalization",
    "supported",
    [
      "已经知道要买的杂货。"
    ],
    [],
    "受访者以直接输入特定商品的方式购物，符合她明确表达的目标导向效率和避免随机探索的目的。",
    [
      [
        28,
        "it'll be like a very targeted like I go to the search bar. I type in exactly what I want."
      ],
      [
        50,
        "I'm really there for efficiency. I'm not there to look around."
      ]
    ]
  ],
  [
    13,
    12,
    "operationalization",
    "supported",
    [
      "用历史订单做采购前规划的设想。"
    ],
    [],
    "受访者在说明决定清单不容易后，提出用全部旧订单生成一张清单来直接辅助规划。",
    [
      [
        34,
        "I feel like that part is more what's difficult, like figuring out exactly what I need for a month or 2 weeks."
      ],
      [
        34,
        "it would be cool if they could look at all of my past orders, and like come up with a grocery list for me."
      ]
    ]
  ],
  [
    20,
    39,
    "operationalization",
    "supported",
    [
      "有一张可以复用的清单。"
    ],
    [],
    "受访者直接将打开并读一张现成清单说成避免每次重做、减少逐件打字点击的方式。",
    [
      [
        78,
        "I just like click on one list and read through it rather than like having to reconstruct the list every time."
      ],
      [
        78,
        "So I think it would like reduce the amount of typing and clicking"
      ]
    ]
  ],
  [
    28,
    29,
    "operationalization",
    "supported",
    [
      "受访者住得近并选择自提。"
    ],
    [],
    "受访者为免付配送运费选择自提。Target 通常免自提费来自陈述，Whole Foods 自提费用未知。",
    [
      [
        56,
        "I typically like picking it up. because I think it's like the perfect balance of cost saving, since I don't have to pay for shipping"
      ],
      [
        58,
        "And then typically pickup is free. at least at target. I actually don't know about whole foods."
      ]
    ]
  ],
  [
    28,
    30,
    "operationalization",
    "supported",
    [
      "受访者采用线上订单自提。"
    ],
    [],
    "线上下单和到店自提省去自己在各货架找商品，是受访者所说的节时方式。",
    [
      [
        56,
        "I typically like picking it up."
      ],
      [
        56,
        "it does save a lot of time for me, like wandering through the aisles, and like physically having to go back and forth"
      ]
    ]
  ],
  [
    14,
    13,
    "operationalization",
    "rejected",
    [
      "按访谈中受访者发现的 Buy Again 使用方式。"
    ],
    [],
    "按 Buy Again 自己把商品加回购物车，未让应用依据全部历史订单生成采购清单。受访者明确区分两种结果。",
    [
      [
        34,
        "it would be cool if they could look at all of my past orders, and like come up with a grocery list for me."
      ],
      [
        34,
        "then from there you can like add things that you've already bought before. So I might start using that."
      ]
    ]
  ],
  [
    32,
    35,
    "operationalization",
    "rejected",
    [
      "按受访者报告的单品订阅用法。"
    ],
    [],
    "已用的单品订阅缺少周期清单及本次确认后提交整单的步骤，未实现后者。",
    [
      [
        68,
        "I know that Amazon has like subscriptions which I also use for like individual items."
      ],
      [
        68,
        "a way to every 2 weeks. They show you like, okay, here's your grocery list. I'm about like, if you once you sign off on it. I'm going to place this order"
      ]
    ]
  ],
  [
    8,
    7,
    "contribution",
    "supported",
    [
      "未先将搜索范围限定到 Whole Foods。"
    ],
    [
      "标记可反映候选商品的所需门店可购性，受访者会参考它。"
    ],
    "看得清标记有助于购物者在加车前识别归属，资格仍需正确且用户据此作选择。",
    [
      [
        32,
        "there's like a whole foods icon that appears under the ones that like are actually available in whole foods. But it's not like that visible. So like, it's easy to miss."
      ],
      [
        26,
        "I'll add things to my cart that aren't available at my local whole foods"
      ]
    ]
  ],
  [
    9,
    7,
    "contribution",
    "rejected",
    [
      "同一订单的加购与结账。"
    ],
    [],
    "结账分列帮助识别已经误加的归属，发生在本次加购之后。原话无依据表明此动作能减少此前的入车错误。",
    [
      [
        32,
        "if you add it to your cart, and it's not available at whole foods. Then when you go to check out, there'll be like 2 separate checkout lists."
      ]
    ]
  ],
  [
    20,
    12,
    "contribution",
    "supported",
    [
      "下一次购物与原来清单内容部分重叠。"
    ],
    [],
    "复用清单减轻从头重做的负担，仍需核对这次实际需要的商品。",
    [
      [
        34,
        "figuring out exactly what I need for a month or 2 weeks."
      ],
      [
        78,
        "I just like click on one list and read through it rather than like having to reconstruct the list every time."
      ]
    ]
  ],
  [
    20,
    40,
    "contribution",
    "supported",
    [
      "已有清单记载了下一次可能重复需要的商品。"
    ],
    [],
    "受访者希望通过读已有清单减少仅凭记忆的遗漏，清单仍可能缺当次偶发需求。",
    [
      [
        78,
        "I just like click on one list and read through it rather than like having to reconstruct the list every time."
      ],
      [
        78,
        "and also be more comprehensive, because sometimes I just like, forget things like I'll kind of just go off of memory every time I'm doing this."
      ]
    ]
  ],
  [
    39,
    23,
    "contribution",
    "supported",
    [
      "采用已有清单购物，且可减少逐件输入和点击。"
    ],
    [],
    "减少重复购物操作使该场景的流程更顺畅，效率还受其他采购环节影响。",
    [
      [
        78,
        "So I think it would like reduce the amount of typing and clicking"
      ],
      [
        78,
        "but like more streamlined."
      ],
      [
        50,
        "I'm really there for efficiency."
      ]
    ]
  ],
  [
    40,
    23,
    "contribution",
    "supported",
    [
      "因采购遗漏可能要再去实体店。"
    ],
    [],
    "清单更全有助于少漏买，因而可能减少额外补购并让采购更顺畅。",
    [
      [
        78,
        "I'll realize like I forgot one item, and then I'll have to like physically. Go into the store for that."
      ],
      [
        78,
        "but like more streamlined."
      ]
    ]
  ],
  [
    30,
    23,
    "contribution",
    "supported",
    [
      "已有清楚的采购对象，附近门店可自提。"
    ],
    [],
    "省去店内货架间寻找这一部分耗时，有助于整体目的明确的杂货采购效率。",
    [
      [
        56,
        "it does save a lot of time for me, like wandering through the aisles"
      ],
      [
        50,
        "I'm really there for efficiency."
      ]
    ]
  ],
  [
    17,
    16,
    "contribution",
    "supported",
    [
      "受访者需要核对商品实际包装数量。"
    ],
    [],
    "包装数量更直观有助于查看购物关注的信息，仍需获得品牌及价格。",
    [
      [
        36,
        "I typically, look at brand quantity and price"
      ],
      [
        38,
        "I think quantity is a little bit harder. It's not as intuitive when you're shopping online"
      ]
    ]
  ],
  [
    18,
    43,
    "contribution",
    "supported",
    [
      "选购可能含对受访者有过敏风险的坚果的食品。"
    ],
    [
      "查到的信息包含可用于判断的成分，受访者会据此判断。"
    ],
    "能看配料表可为避免买到含相关坚果的食品提供信息。查阅本身未覆盖完整性和选购决定。",
    [
      [
        38,
        "Sometimes I'll have to look at ingredients because I'm allergic to nuts."
      ],
      [
        38,
        "I'll have to see if they have an ingredient list available which I'm not entirely sure they always do"
      ]
    ]
  ],
  [
    15,
    14,
    "contribution",
    "supported",
    [
      "Buy Again 确有受访者想补购的旧商品。"
    ],
    [],
    "容易找到入口可提高使用机会，受访者在现场发现后才表示可能用。",
    [
      [
        34,
        "I've never looked at this before, and then from there you can like add things that you've already bought before. So I might start using that."
      ],
      [
        34,
        "It wasn't like intuitive to click on. Buy again."
      ]
    ]
  ],
  [
    38,
    37,
    "contribution",
    "proposed",
    [
      "须有类似周期清单功能，且推荐机制识别出这个功能与受访者有关。"
    ],
    [],
    "按使用推荐已有功能可能暴露藏得深的周期功能。访谈没有确认它存在或会被推荐。",
    [
      [
        68,
        "they might have something like this. But again, this is like so buried."
      ],
      [
        72,
        "they should just like somehow find a way to suggest features that might be useful to me, based on how I'm using this platform."
      ]
    ]
  ],
  [
    22,
    21,
    "contribution",
    "proposed",
    [
      "受访者主动浏览一个类别，并且推荐和当次探索相关。"
    ],
    [],
    "流中推荐可能让偶尔的类别探索更有收获。兴趣设想和后台现状尚待确认。",
    [
      [
        46,
        "I know, a category of items I want. Then I just like start. Scrolling"
      ],
      [
        46,
        "But like a Facebook news feed where it's like recommending things."
      ]
    ]
  ],
  [
    6,
    4,
    "precedes",
    "supported",
    [
      "正常记得先选 Whole Foods，再输入产品关键词的流程。"
    ],
    [],
    "受访者正常先选 Whole Foods 再开始输入。漏选后补筛属于另一个触发。",
    [
      [
        26,
        "I scroll all the way down to whole foods. and then I'll start typing"
      ],
      [
        26,
        "and sometimes I'll forget to select whole foods. and I'll have to like kind of go back and refilter that"
      ]
    ]
  ],
  [
    41,
    4,
    "precedes",
    "supported",
    [
      "购物前已备好清单。"
    ],
    [],
    "受访者说事先计划好清单后再找，因而在该流程中先有清单再按项搜索。",
    [
      [
        34,
        "I think it's really easy if I know in advance what I need for the week. Like if I have my grocery list all planned out."
      ],
      [
        26,
        "then I'll have, like my grocery list available for the week, and then I'll type in like pasta"
      ]
    ]
  ],
  [
    4,
    5,
    "precedes",
    "supported",
    [
      "常用定向逐项采购流程。"
    ],
    [],
    "受访者先在搜索栏查具体商品，之后把这件商品加到购物车。",
    [
      [
        28,
        "I go to the search bar. I type in exactly what I want. And then I add that specific thing"
      ]
    ]
  ],
  [
    9,
    10,
    "precedes",
    "supported",
    [
      "结账分列时发现误收进来的 Amazon 商品。"
    ],
    [],
    "先从分列中发现归属问题，受访者再返回搜索重新找。",
    [
      [
        32,
        "One will be the whole foods one and then the other one will be like just all of Amazon."
      ],
      [
        32,
        "all the ones that aren't in whole foods, I'll have to like go back and like research for it."
      ]
    ]
  ],
  [
    19,
    20,
    "precedes",
    "supported",
    [
      "受访者复用自己建立的模板。"
    ],
    [],
    "受访者明说先具备创建模板的能力，然后用这张模板继续购物。",
    [
      [
        68,
        "the ability to create templates of a grocery list. and then just like Reuse, that"
      ]
    ]
  ],
  [
    33,
    34,
    "precedes",
    "supported",
    [
      "按受访者提议的周期清单流程。"
    ],
    [],
    "拟议流程中先展示清单，然后由受访者决定是否确认。",
    [
      [
        68,
        "They show you like, okay, here's your grocery list. I'm about like, if you once you sign off on it."
      ]
    ]
  ],
  [
    34,
    35,
    "precedes",
    "supported",
    [
      "受访者确认同意按显示的清单下单。"
    ],
    [],
    "签准是在应用提交这张清单对应订单之前完成的动作。",
    [
      [
        68,
        "if you once you sign off on it. I'm going to place this order"
      ]
    ]
  ],
  [
    35,
    36,
    "precedes",
    "supported",
    [
      "按受访者确认过的周期清单自提。"
    ],
    [],
    "提议的取货结果在该订单先提交之后发生。",
    [
      [
        68,
        "I'm going to place this order, and then you can go pick it up."
      ]
    ]
  ]
]"""),1):
    data["relations"].append(dict(relation_id=relation(i), source_id=goal(a),target_id=goal(b),
        type=kind,status=status,conditions=conditions,assumptions=assumptions,rationale=rationale,
        evidence_ids=[],evidence_quotes=[evidence(*item) for item in quotes]))

for i,(parent,children,relations,quotes,rationale,scenarios) in enumerate(json.loads(r"""[
  [
    7,
    [
      6,
      8
    ],
    [
      5,
      13
    ],
    [
      [
        26,
        "I'll add things to my cart that aren't available at my local whole foods"
      ],
      [
        32,
        "there's like a whole foods icon that appears under the ones that like are actually available in whole foods. But it's not like that visible. So like, it's easy to miss."
      ]
    ],
    "限定和看清标记分别帮助定位门店范围与辨认候选。两项记录仍缺门店可购状态可靠性及实际阻止误加购的证据。",
    [
      [
        "normal",
        "analysis_assumption",
        "受访者限定了 Whole Foods，标记及时，使用者按可购标记选品。",
        "supports",
        "在该设想中选中的都是正确门店商品，可避免这次误加购。"
      ],
      [
        "exception",
        "analysis_assumption",
        "受访者正确选择范围且能看清标记，标记与本地门店即时库存却不同步。",
        "counterexample",
        "商品仍可能加入本地不能供应的购物车。筛选及标记可见都未保证即时可购。"
      ]
    ]
  ],
  [
    12,
    [
      19,
      20
    ],
    [
      15,
      29
    ],
    [
      [
        34,
        "figuring out exactly what I need for a month or 2 weeks."
      ],
      [
        78,
        "I just like click on one list and read through it rather than like having to reconstruct the list every time."
      ]
    ],
    "按用途定制后复用可缓解常规采购的反复规划。新需求先要识别，未得到共同充分性依据。",
    [
      [
        "normal",
        "analysis_assumption",
        "下一次周常采购与原有模板大体一致，受访者打开后核对。",
        "supports",
        "模板提供现成的采购起点，节省这次整理的负担。"
      ],
      [
        "exception",
        "analysis_assumption",
        "原先模板能建立和复用，当次却要采购模板未包含的新用途商品。",
        "counterexample",
        "原模板不能决定新需要的商品，规划负担仍可能发生。"
      ]
    ]
  ],
  [
    23,
    [
      39,
      40,
      30
    ],
    [
      17,
      18,
      19
    ],
    [
      [
        50,
        "I'm really there for efficiency."
      ],
      [
        78,
        "and also be more comprehensive, because sometimes I just like, forget things like I'll kind of just go off of memory every time I'm doing this."
      ],
      [
        56,
        "it does save a lot of time for me, like wandering through the aisles"
      ]
    ],
    "减少输入、漏购与店内找货时间有共同作用。完成线上采购效率还取决于其他流程。",
    [
      [
        "normal",
        "analysis_assumption",
        "常规补购所需商品可用，沿用的清单减少重复操作和遗漏，自提省去店内找货。",
        "supports",
        "几个环节在本场景均节时，有助于高效完成。"
      ],
      [
        "exception",
        "analysis_assumption",
        "清单更全且少输入，自提也不需店内找货，本次支付确认却反复失败而需重复提交。",
        "counterexample",
        "流程仍可能耗时，三个子目标覆盖不了下单确认。"
      ]
    ]
  ],
  [
    43,
    [
      18
    ],
    [
      21
    ],
    [
      [
        38,
        "Sometimes I'll have to look at ingredients because I'm allergic to nuts."
      ],
      [
        38,
        "I'll have to see if they have an ingredient list available which I'm not entirely sure they always do"
      ]
    ],
    "读取配料表提供信息，仍缺从准确且完整标注到实际避免误购的条件和动作。",
    [
      [
        "normal",
        "analysis_assumption",
        "商品配料表可查，并已清楚标出会引起本人过敏的一种坚果。",
        "unknown",
        "查阅能发现风险提示，原文没有描述随后是否排除该商品。"
      ],
      [
        "exception",
        "analysis_assumption",
        "受访者可以查到配料表，但标签遗漏了有关坚果，或有标注却未据此排除。",
        "counterexample",
        "配料表可阅与以该材料排除商品之间仍有缺口。"
      ]
    ]
  ],
  [
    35,
    [
      33,
      34
    ],
    [
      30,
      31
    ],
    [
      [
        68,
        "a way to every 2 weeks. They show you like, okay, here's your grocery list. I'm about like, if you once you sign off on it. I'm going to place this order"
      ]
    ],
    "展示及确认确立了下单的先后与授权。完成授权仍不能保证应用提交了订单。",
    [
      [
        "normal",
        "analysis_assumption",
        "按期展示了当次清单，受访者查看并确认。",
        "unknown",
        "当次授权已满足。两个目标中没有独立动作来确保按清单提交。"
      ],
      [
        "exception",
        "analysis_assumption",
        "清单如期展示并已确认，订单提交因库存变动失败。",
        "counterexample",
        "清单展示和本人确认都已完成，但订单未提交成功。"
      ]
    ]
  ],
  [
    25,
    [
      26,
      27
    ],
    [
      2,
      3
    ],
    [
      [
        52,
        "an option to select either an alternative that you can pick, or the closest alternative that the store associate will pick, or just like not get it at all."
      ],
      [
        54,
        "for that, I just chose like don't replace it. If it's out of stock."
      ]
    ],
    "已核对受访者描述的两种情境。原话还有自选替代这一并列选项，当前两项子目标不能覆盖。",
    [
      [
        "normal",
        "source",
        "对所举意面缺货，受访者不介意差异，可以接受店员的近似款。",
        "supports",
        "实际叙述覆盖三种选项中的店员挑选处理。",
        26,
        52
      ],
      [
        "exception",
        "analysis_assumption",
        "想买的原商品缺货，受访者既不想放弃，也不想委托店员，而是想亲自选另一款。",
        "counterexample",
        "完成店员挑选与有条件不替换的两种处理，仍不能确保提供自选替代能力。"
      ]
    ]
  ],
  [
    12,
    [
      13
    ],
    [
      7
    ],
    [
      [
        34,
        "I feel like that part is more what's difficult, like figuring out exactly what I need for a month or 2 weeks."
      ],
      [
        34,
        "it would be cool if they could look at all of my past orders, and like come up with a grocery list for me."
      ]
    ],
    "根据旧订单生成清单只是规划的一个有据候选办法。旧订单不涵盖一定要买的当次新增项目。",
    [
      [
        "normal",
        "analysis_assumption",
        "按以往订单补购常备品，旧订单有这批所需商品。",
        "supports",
        "历史清单可以提供现成起点并减轻需要逐件回想的负担。"
      ],
      [
        "exception",
        "analysis_assumption",
        "应用用全部订单生成清单，但这次须备从未购过的食材，且没有另外整理机制。",
        "counterexample",
        "应用完成历史订单生成，受访者仍需要独立确认当次新需求。"
      ]
    ]
  ]
]"""),1):
    checks=[]
    for kind,origin,scenario,outcome,reason,*source_locator in scenarios:
        check=dict(kind=kind,origin=origin,scenario=scenario,outcome=outcome,rationale=reason)
        if source_locator:
            gid,turn=source_locator
            linked=[e["evidence_id"] for e in trace[goal(gid)]["submitted_evidence"]
                    if e["source_id"]==segments[turn]["source_id"]
                    and e["evidence_role"]=="supporting"
                    and e["location_status"]=="exact"]
            assert len(linked)==1,(gid,turn,linked)
            check["evidence_ids"]=linked
        checks.append(check)
    data["groups"].append(dict(group_id=f"RG{i:03d}",parent_id=goal(parent),child_ids=[goal(c) for c in children],
        kind="and",status="proposed",completeness="partial",rationale=rationale,assumptions=[],
        evidence_ids=[],evidence_quotes=[evidence(*item) for item in quotes],
        relation_ids=[relation(n) for n in relations],checks=checks))
data["relation_review"]=dict(status="checked_relations_found",
    checked_scope=["specialization","operationalization","contribution","precedes"],
    reason="按受访者的定向采购与清单、店铺范围与缺货、自提、推荐、配料核查等上下文，检查同一结果的窄情境、明确的方式与目的、可帮助的效果以及流程先后。对比既有 Buy Again 和单品订阅是否实现所提愿望，并复核结账显示的实际方向。")
data["questions"]=[dict(target_type=k,target_id=id_,message=text)
    for k,id_,text in json.loads(r"""[
  [
    "group",
    "RG001",
    "需确认门店可购标记与实际库存如何保持一致，以及误加购如何被拦截。"
  ],
  [
    "group",
    "RG002",
    "当次采购出现模板外需求时，模板创建和复用如何帮助确定这些商品？"
  ],
  [
    "group",
    "RG003",
    "当前已记录的节时措施尚不覆盖下单及支付等环节，整体效率边界待核。"
  ],
  [
    "group",
    "RG004",
    "可阅的标注信息及购物时据此排除商品的条件待核。"
  ],
  [
    "group",
    "RG005",
    "需确认授权后应用代提交订单与失败处理的机制。"
  ],
  [
    "group",
    "RG006",
    "缺货时自选替代如何执行及其适用条件未由受访者的具体用法确认。"
  ],
  [
    "group",
    "RG007",
    "历史订单缺少当次新增项目时，如何确定这类需求仍待核。"
  ],
  [
    "relation",
    "R023",
    "周期功能实际存在及会被个性化推荐的条件待核。"
  ],
  [
    "relation",
    "R024",
    "滚动推荐是否有助于该受访者偶尔的类别探索尚待确认。"
  ]
]""")]
with (root/"kaos-decisions.json").open("x",encoding="utf-8",newline="\n") as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
    f.write("\n")
print(len(data["relations"]),len(data["groups"]))

