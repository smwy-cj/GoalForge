from pathlib import Path
import json

root = Path("research/runs/codex-v3-20261122/DOC007")

def read(name):
    return json.loads((root/name).read_text(encoding="utf-8"))

def write(name, data):
    with (root/name).open("x",encoding="utf-8",newline="\n") as stream:
        json.dump(data,stream,ensure_ascii=False,indent=2)
        stream.write("\n")

def evidence(turn, quote, role="basis"):
    s = segments[turn]
    assert s["text"].count(quote) == 1, (turn, quote)
    sta = s["original_locator"]["start_char"] + s["text"].index(quote)
    return dict(source_id=s["source_id"], quote=quote, role=role, start_char=sta, end_char=sta+len(quote))

raw = read("work/raw-candidates.json")
source_input = read("prepared/source-input.json")
segments = {int(s["original_locator"]["turn"]):s for s in source_input["segments"]}
windows = read("prepared/source-windows.json")["windows"]
new_rows = json.loads(r"""[
  [
    43,
    [
      13,
      17,
      39
    ],
    26,
    "then I'll have, like my grocery list available for the week",
    "保留在选购前整理出当期要买的杂货清单的用途",
    "日常当前策略，由跨轮回查确认",
    "inferred",
    [
      "有清单时逐项找商品会容易",
      "有时会靠记忆重新整理",
      "周期依当次采购实际需要而变化"
    ],
    [
      [
        34,
        "I feel like that part is more what's difficult, like figuring out exactly what I need for a month or 2 weeks.",
        "basis"
      ],
      [
        34,
        "once I have that list of things, it's a lot simpler",
        "context"
      ],
      [
        78,
        "I'll kind of just go off of memory every time I'm doing this",
        "context"
      ]
    ]
  ],
  [
    44,
    [
      39
    ],
    78,
    "I'll realize like I forgot one item, and then I'll have to like physically. Go into the store for that.",
    "当前发现线上采购漏了商品时，到实体店补购",
    "有条件的当前补救做法",
    "inferred",
    [
      "按记忆采购有时忘记需要的商品",
      "不作为未来首选"
    ]
  ],
  [
    45,
    [
      19
    ],
    38,
    "Sometimes I'll have to look at ingredients because I'm allergic to nuts.",
    "有坚果过敏顾虑时，尽量避免购入含自己会过敏的坚果的食品",
    "由明确过敏原因和查配料行为推断",
    "inferred",
    [
      "新鲜布朗尼为示例",
      "未说明具体坚果或交叉接触标准"
    ],
    [
      [
        38,
        "I'll have to see if they have an ingredient list available which I'm not entirely sure they always do",
        "context"
      ]
    ]
  ]
]""")
for i, n, t, quote, statement, modality, origin, context, *extra in new_rows:
    evs = [evidence(t,quote)]
    evs.extend(evidence(*e) for e in (extra[0] if extra else []))
    raw["candidates"].append(dict(candidate_id=f"C{i:03d}",statement=statement,
        actor=segments[t]["speaker"],modality=modality,origin=origin,context=context,pass_id="P02",
        window_ids=[windows[w-1]["window_id"] for w in n],evidence_candidates=evs))

raw_by_id = {int(c["candidate_id"][1:]):c for c in raw["candidates"]}
goals = []
for i, statement, origin, raws, context, reason, *opt in json.loads(r"""[
  [
    1,
    "保留在电脑浏览器中通过 Amazon 与 Whole Foods 的线上整合方式购买杂货的用途。",
    "inferred",
    [
      1
    ],
    [
      "受访者通常使用这个渠道。"
    ],
    "受访者主动报告这是最常使用的在线杂货渠道，支持继续可用的个人目标。",
    [
      "常用渠道的陈述支持维持推断，适用范围限于个人用法。"
    ]
  ],
  [
    2,
    "保留用 Target 手机应用订购到店自提杂货的用途。",
    "inferred",
    [
      2
    ],
    [
      "受访者有时采用此方式。"
    ],
    "受访者具体描述从手机应用下单以在 Target 自提的已有选择，符合维持目标。",
    [
      "有时使用支持保留该选项，频率和必选性未作要求。"
    ]
  ],
  [
    3,
    "在一周忙到没有时间到店，或只需补购已熟悉且无需探索的杂货时，继续选择线上采购。",
    "explicit",
    [
      3
    ],
    [
      "补充当月的常备品只是所举情境。"
    ],
    "受访者解释自己为何在两个可选情境中选择网购，并以补常备品举例。"
  ],
  [
    4,
    "通过搜索栏精确查找已经知道想买什么的杂货。",
    "inferred",
    [
      4,
      7,
      8,
      22
    ],
    [
      "若已备好当期采购清单，按清单逐项查找。",
      "知道具体品牌和商品时，直接输入这些信息。以具体口味的番茄酱为例。",
      "这是 Whole Foods 流程中描述的定向搜索，偶尔也会按类别另行浏览。"
    ],
    "反复强调搜索栏及输入所需的具体商品。周清单、品牌与商品关键词提供真实用法，支持维持该能力。",
    [
      "把受访者依赖的常用搜索行为读作个人维持意图。"
    ]
  ],
  [
    5,
    "把查找后选中的特定杂货逐项加入购物车。",
    "inferred",
    [
      7
    ],
    [
      "在通常的定向搜索流程中逐项处理清单。"
    ],
    "受访者把逐件加车描述为找齐清单商品的重复主流程。",
    [
      "明确描述的核心操作支持维持推断。"
    ]
  ],
  [
    6,
    "购物对象为 Whole Foods 时，把 Amazon 搜索限定在 Whole Foods 范围，忘记先选时能回头补筛。",
    "inferred",
    [
      5
    ],
    [
      "补筛是同一筛选方式在漏选情境中的当前补救。",
      "用来降低加入本地 Whole Foods 无法供应商品的风险。"
    ],
    "受访者描述先选 Whole Foods 和忘选后补筛的同一操作，并说明不限定范围时的后果。",
    [
      "重复使用和明确的补救成本支持维持该筛选方式。"
    ],
    [
      [
        26,
        "I scroll all the way down to whole foods.",
        "basis"
      ]
    ]
  ],
  [
    7,
    "为本地 Whole Foods 采购时，避免把该门店不供应的商品加入购物车。",
    "inferred",
    [
      6
    ],
    [
      "未先限定店铺范围时容易发生。",
      "本地门店不可购与暂时缺货的替代选择分别按各自触发条件记录。"
    ],
    "受访者明确觉得加进本地门店不供应的商品让流程变麻烦，支持一个预防目标。",
    [
      "当前烦扰支持避免错入购物车，具体实现仍开放。"
    ]
  ],
  [
    8,
    "在 Amazon 混合搜索结果里，更容易察觉 Whole Foods 有货标记。",
    "inferred",
    [
      9
    ],
    [
      "适用于未先限定到 Whole Foods 时。",
      "图标的存在和位置来自受访者的回忆。"
    ],
    "受访者回忆用结果图标辨认可购项，并反复指出标识不显眼且容易漏看。",
    [
      "把难以察觉理解为可见性改进需求，图标现状仍是受访者报告。"
    ]
  ],
  [
    9,
    "结账时继续能分别看到 Whole Foods 与 Amazon 的商品清单，以识别商品归属。",
    "inferred",
    [
      10
    ],
    [
      "受访者描述的情形是购物车里混有本来想在 Whole Foods 购买但实际归入 Amazon 的商品。",
      "功能与呈现效果来自受访者报告。"
    ],
    "受访者明确评价分列有帮助，并指出它在混合购物车的结账阶段发生。",
    [
      "对已有能力的正面评价支持保留个人用途。"
    ]
  ],
  [
    10,
    "结账发现商品不归 Whole Foods 时，回到搜索为这些商品重新找可在 Whole Foods 购买的选项。",
    "inferred",
    [
      11
    ],
    [
      "这是发现归属不合意后的当前补救。",
      "重复搜索让受访者觉得麻烦。"
    ],
    "受访者明确描述结账发现问题后不得不回头逐项重新搜索，支持保留这一有条件的补救目标。",
    [
      "受访者完成同一采购目的时会采用该补救，但希望减少触发。"
    ]
  ],
  [
    11,
    "只想买 Whole Foods 的杂货时，减少 Amazon 界面信息带来的操作负担。",
    "inferred",
    [
      12
    ],
    [
      "受访者总体认为购物不难，偶尔觉得面对整个 Amazon 的界面压力较大。",
      "当次只需要 Amazon 可提供商品中的一个小部分。"
    ],
    "受访者把界面偶尔令人吃力与只想买 Whole Foods 的范围直接联系起来。",
    [
      "从明确的体验负担推断改善方向，具体界面方案未定。"
    ],
    [
      [
        32,
        "But on the whole, I feel like it's pretty easy.",
        "context"
      ]
    ]
  ],
  [
    12,
    "减轻下单前判断未来一段时间需要买哪些杂货的负担。",
    "inferred",
    [
      13
    ],
    [
      "清单规划比已有清单后的选购更难。",
      "原话举了一个月或两周两个采购时间情境。"
    ],
    "先分辨需要哪些杂货很难的陈述为减轻规划负担提供正面依据。",
    [
      "从规划困难推断改善意图，未增加固定周期或速度阈值。"
    ]
  ],
  [
    13,
    "希望购物应用根据受访者在平台上的全部历史订单生成购物清单。",
    "explicit",
    [
      14
    ],
    [
      "用于购物前规划。",
      "受访者现场发现 Buy Again 可由本人把已购商品加回购物车。"
    ],
    "受访者直述愿望及所选的历史订单生成方式，现有复购能力仅支持另一条当前／潜在途径。",
    [],
    [
      [
        34,
        "then from there you can like add things that you've already bought before.",
        "context"
      ]
    ]
  ],
  [
    14,
    "考虑用现有 Buy Again 将先前买过的商品加入购物车以便复购。",
    "explicit",
    [
      15
    ],
    [
      "受访者在访谈中刚发现这个入口，表示以后可能会用。"
    ],
    "受访者现场描述用途并表示可能开始使用，支持试探性意向。"
  ],
  [
    15,
    "希望 Buy Again 入口在 Amazon 的杂货购物界面中更容易被发现。",
    "inferred",
    [
      16
    ],
    [
      "受访者此前未查看该功能，现场发现可以加入此前购买的商品。",
      "受访者将不易找到与界面繁杂联系起来。"
    ],
    "受访者明确说不容易想到点 Buy Again，且现场才发现其用途。",
    [
      "从无法直观发现推断改善可发现性。"
    ],
    [
      [
        34,
        "I've never looked at this before",
        "context"
      ]
    ]
  ],
  [
    16,
    "选购基本杂货时继续查阅所关心的商品详情，包括品牌、数量和价格。",
    "inferred",
    [
      17,
      21
    ],
    [
      "这些是受访者通常会查看的信息。",
      "配料也会查看，因坚果过敏而需要配料表的情形另有记录。"
    ],
    "受访者列出平时查看的三项主要信息，在随后概括中再次包括这三项，支持保留商品详情查阅用途。",
    [
      "常查的详情体现个人维持需求。"
    ]
  ],
  [
    17,
    "网购时更容易确认商品实际包含的包装数量。",
    "inferred",
    [
      18
    ],
    [
      "当前常需读细字。",
      "一袋或十袋猫砂是例子。"
    ],
    "受访者特别指出数量更难判断，并用得仔细读一包还是多包来说明直接影响。",
    [
      "把确认数量的体验困难读作可辨识性改进。"
    ]
  ],
  [
    18,
    "在有坚果过敏顾虑而需要核对配料时，能够查阅商品的配料表。",
    "inferred",
    [
      19,
      21
    ],
    [
      "受访者不确定买新鲜布朗尼这类商品时配料表总是可见。",
      "新鲜布朗尼是有需要查验时的举例。"
    ],
    "受访者直接说明因过敏有时必须看配料，并质疑所需配料表是否总可查。",
    [
      "实际依赖和可得性不确定共同支持此条件目标，未确定平台现有覆盖。"
    ]
  ],
  [
    19,
    "希望按自己的采购用途创建可定制的购物清单模板。",
    "explicit",
    [
      20,
      34
    ],
    [
      "每周采购和聚会筹备是可定制用途的示例。",
      "模板需能留作后续复用。"
    ],
    "受访者提出自己定制模板，随后再次提出可创建清单模板，支持保留所选方式和场景弹性。"
  ],
  [
    20,
    "希望下一次同类采购时能直接打开并通读一张已有的购物清单，省去每次重建。",
    "explicit",
    [
      20,
      34,
      40
    ],
    [
      "复用对象为可按场景定制的清单模板，例如周常采购或聚会准备。",
      "偏好的操作是打开一张清单并读一遍。"
    ],
    "受访者在早段提出反复使用定制模板，后段具体解释自己会打开并通读一张清单。"
  ],
  [
    21,
    "偶尔想探索某类商品时，继续用宽泛类别词搜索后滚动浏览。",
    "inferred",
    [
      23
    ],
    [
      "零食只是类别示例。",
      "此类浏览一般不另做筛选，不涉及使用独立 Explore 标签。"
    ],
    "受访者描述了用宽泛词进入自己知道的类别再滚动浏览，且说明其实际筛选习惯。",
    [
      "有明确探索意图的偶尔行为可以据原话推断为可保留的选项。"
    ],
    [
      [
        50,
        "for me, it's just like I'm not interested really in that function when I'm shopping for food online.",
        "context"
      ]
    ]
  ],
  [
    22,
    "建议购物应用在滚动浏览商品类别时，以类似动态信息流的方式推荐可能感兴趣的商品。",
    "explicit",
    [
      24
    ],
    [
      "受访者以 Facebook 动态流类比滚动体验。",
      "是否已在后台做商品推荐只是受访者的猜测。"
    ],
    "受访者在描述偶尔滚动浏览时直接提出基于动态流类比的产品推荐建议。",
    [],
    [
      [
        46,
        "I know, a category of items I want. Then I just like start. Scrolling",
        "context"
      ]
    ],
    "购物应用（拟议）"
  ],
  [
    23,
    "高效完成有明确购买目的的线上杂货采购，避免把时间耗在无目的的探索上。",
    "explicit",
    [
      25
    ],
    [
      "通常直接找明确的杂货。",
      "有意探索某个商品类别是另一个情境。"
    ],
    "受访者直接将效率说成网购的主要动机，并说明不想在电脑上随机探索而浪费时间。",
    [],
    [
      [
        46,
        "sometimes there are items like snacks when I want to explore some like other snacks",
        "context"
      ]
    ]
  ],
  [
    24,
    "确有探索杂货的需求时，受访者个人更倾向去实体杂货店浏览。",
    "explicit",
    [
      26
    ],
    [
      "这是个人在需要探索时的可让步偏好。"
    ],
    "受访者说确需探索时更希望到实体店，明确限定为个人偏好。"
  ],
  [
    25,
    "在原商品缺货时，继续能在自选替代、接受店员选最接近的替代和不购买之间按商品选择。",
    "inferred",
    [
      27
    ],
    [
      "受访者记得 Target 提供这些选项，也猜测 Whole Foods 可能提供。",
      "三种方式是可选择的替代方案。"
    ],
    "受访者描述三种可选处置，并说会视商品而选择。",
    [
      "受访者依赖这一可选流程，支持维持个人使用的选项。"
    ]
  ],
  [
    26,
    "原商品缺货且相近替代品的差异不重要时，可选择接受店员挑的最接近替代品。",
    "explicit",
    [
      28
    ],
    [
      "意面只是所举例子。"
    ],
    "受访者明确表示对差异不重要的商品可以接受店员建议的最近似项。"
  ],
  [
    27,
    "原商品缺货且替代品不适用于原用途或价格难以接受时，选择不替换。",
    "explicit",
    [
      29
    ],
    [
      "采购特定食谱原料是示例。受访者记不清这一事例涉及 Target 还是 Whole Foods。",
      "例子提到不合食谱和另选过贵，未给统一价格阈值。"
    ],
    "受访者解释特定原料缺货时不想接受不合用的替代且另选过贵，实际选择了不替换。单一例中的两类理由共同限定偏好。",
    [],
    [
      [
        52,
        "Or maybe it was whole foods like some like fish sauce",
        "context"
      ],
      [
        52,
        "So it kind of depends on the item for me",
        "context"
      ]
    ]
  ],
  [
    28,
    "线上下单后，受访者通常偏好自己去门店取货。",
    "explicit",
    [
      30,
      31
    ],
    [
      "受访者住得离门店近。偏好同时考虑运费和自己到货架间找商品所花的时间。",
      "按受访者说法，至少 Target 通常自提免费。受访者不确定 Whole Foods 的费用。"
    ],
    "受访者直接表达通常选择自提并说明实际距离、成本和节省店内找货时间的原因。"
  ],
  [
    29,
    "在选择线上杂货订单的取货方式时，尽量免付配送运费。",
    "explicit",
    [
      30,
      31
    ],
    [
      "近店自提是受访者采用的方式。",
      "自提通常免费的说法限于至少 Target，Whole Foods 是否免费未知。",
      "这是一项个人取舍，未提出平台全量订单的收费承诺。"
    ],
    "受访者把免配送费明说为选择自提的一个目的，并对门店自提费用的已知范围作了限定。"
  ],
  [
    30,
    "在采购已选好的杂货时，节省自己在店内各货架间寻找商品的时间。",
    "explicit",
    [
      30,
      31
    ],
    [
      "受访者说自己住得近，采用线上下单后自提来实现节省。",
      "时间节省来自受访者个人体验。"
    ],
    "受访者明说自提省去了在货架之间来回找货的时间，和费用是分开的价值。"
  ],
  [
    31,
    "希望了解 Amazon 与 Whole Foods 关联场景中线上和线下采购信息可能如何被使用。",
    "inferred",
    [
      33
    ],
    [
      "受访者对跨渠道数据共享表示猜测及好奇，对点击与购买数据的用途并未核实。",
      "本人表示平时较少打开账户设置。"
    ],
    "受访者在隐私问题下具体询问两种渠道的购买信息如何被用到，只支持了解方式的意图。",
    [
      "把明确的隐私好奇读作透明度诉求，未认定实际数据流向或个人控制要求。"
    ],
    [
      [
        66,
        "I've never really clicked that much into into that in the account settings",
        "context"
      ]
    ]
  ],
  [
    32,
    "保留通过 Amazon 订阅补购单件商品的用途。",
    "inferred",
    [
      35
    ],
    [
      "受访者报告目前使用的是单品订阅。"
    ],
    "受访者主动说明自己使用 Amazon 单品订阅，是周期采购愿望旁经实际使用的现有用途。",
    [
      "经本人确认的重复补购方式支持维持推断。"
    ]
  ],
  [
    33,
    "希望购物应用按提议的两周周期向受访者展示购物清单。",
    "explicit",
    [
      36
    ],
    [
      "这是周期清单下单设想中的呈现步骤。",
      "受访者对当前网购频率的描述是约两周一次且不规律。",
      "功能现状仍待确认。"
    ],
    "受访者直接提出每两周收到一张清单的设想，之前的不固定购物频率是现状。",
    [],
    [
      [
        18,
        "It's not very regular, but maybe, like every 2 weeks or so roughly give or take.",
        "context"
      ]
    ],
    "购物应用（拟议）"
  ],
  [
    34,
    "受访者在周期清单下单前确认是否同意按这张清单下单。",
    "explicit",
    [
      36
    ],
    [
      "在已呈现拟下单清单的设想下使用。",
      "确认负责授权当次提交，原文未规定审批界面或修改流程。"
    ],
    "受访者把本人的签准设成应用下单前要完成的动作，人物和提交方由话语时序确定。"
  ],
  [
    35,
    "希望购物应用在受访者确认周期清单后据此代下单。",
    "explicit",
    [
      36
    ],
    [
      "按提议的两周清单流程使用。",
      "受访者签准是下单前提。"
    ],
    "拟议流程用应用语气说明签准后才提交订单，周期清单和授权条件明确。",
    [],
    [],
    "购物应用（拟议）"
  ],
  [
    36,
    "希望在周期清单确认后提交的订单可以由受访者到店自提。",
    "explicit",
    [
      36
    ],
    [
      "按两周清单提议并在本人确认后下单的情境。",
      "选择的是自提。"
    ],
    "受访者在签准确立订单的愿望之后明确接续了本人可以取货。"
  ],
  [
    37,
    "若应用已有类似周期清单、确认后下单的功能，希望受访者更容易找到它。",
    "inferred",
    [
      37
    ],
    [
      "受访者是在访谈中尝试寻找并猜测，现有功能的准确范围尚待确认。",
      "账户里看到 Your List，但个人从未用过。"
    ],
    "受访者在表示可能已有类似功能时同时指出它藏得深，后续发现的是未用过的列表入口。",
    [
      "以功能确实存在为条件推断改善可发现性的意图。"
    ],
    [
      [
        70,
        "There's a button called your list, which I guess allows you to make lists, but I have never actually done this.",
        "context"
      ]
    ]
  ],
  [
    38,
    "希望购物应用依据受访者的平台使用方式，向其推荐可能有用的功能。",
    "explicit",
    [
      39
    ],
    [
      "推荐的是平台功能。",
      "受访者提出建议时正在谈论此前没有注意到的已有功能。"
    ],
    "应用按使用行为推荐有用功能是受访者直接提出的建议。",
    [],
    [
      [
        70,
        "There's a button called your list, which I guess allows you to make lists, but I have never actually done this.",
        "context"
      ]
    ],
    "购物应用（拟议）"
  ],
  [
    39,
    "希望用已有清单采购时减少逐件输入和点击的操作。",
    "explicit",
    [
      41
    ],
    [
      "当前每件商品需搜索与点击。",
      "预想的手段是打开并读一张已有的清单。"
    ],
    "受访者明确把少输入和少点击当作沿用已有清单的预期效果。",
    [],
    [
      [
        78,
        "I just like click on one list and read through it rather than like having to reconstruct the list every time.",
        "context"
      ]
    ]
  ],
  [
    40,
    "希望采购清单更全面，减少每次靠记忆重建时漏掉要买的杂货。",
    "explicit",
    [
      42
    ],
    [
      "有时忘记商品后需要到实体店补买。",
      "改善全面性是预期，未提出零遗漏保证。"
    ],
    "受访者清楚表达期望采购清单更全面，并给出靠记忆时忘买和另去门店的后果。"
  ],
  [
    41,
    "保留在开始找商品前整理出当期杂货清单的用途，让所需商品有据可循。",
    "inferred",
    [
      43
    ],
    [
      "有时预先列好当周采购清单，找商品时更简单。",
      "原话同时描述有时凭记忆筹备和重建，未限定每单都用现成清单或怎样保存。"
    ],
    "受访者说手边有当期清单而且事先计划好就很容易购买。另一段述及依记忆，因此维持仅限于能在找商品前做好清单。",
    [
      "把正面评价的预先规划方式视为个人的保留用途。"
    ]
  ],
  [
    42,
    "当前发现线上采购漏掉某件物品时，到实体店补购所漏商品。",
    "inferred",
    [
      44
    ],
    [
      "按记忆筹备时有时会忘记商品。",
      "这一措施是漏购后受访者仍要采购该商品的当前补救。"
    ],
    "受访者明确描述发现遗漏后不得不再次到店，支持保留该场景下的当前补救目的。",
    [
      "从有条件的、为补齐遗漏而发生的实际行动推断目标。"
    ]
  ],
  [
    43,
    "有坚果过敏顾虑时，尽量避免购入含自己会过敏的坚果的食品。",
    "inferred",
    [
      45
    ],
    [
      "受访者有时会查看配料，原话以新鲜布朗尼为例。",
      "具体坚果种类和其他风险标准未说明。"
    ],
    "受访者在说要看配料后立刻指出坚果过敏原因，支持避免误购含相关坚果食品的目的。",
    [
      "由过敏原因和实际核对行为推断个人风险规避，未把查看标签等同食品没风险。"
    ]
  ]
]"""):
    assumptions = opt[0] if opt else []
    extra = opt[1] if len(opt)>1 else []
    actor = opt[2] if len(opt)>2 else "Stakeholder"
    evs = []
    for e in [e for cid in raws for e in raw_by_id[cid]["evidence_candidates"]] + [evidence(*e) for e in extra]:
        if not any((prev["source_id"],prev["start_char"],prev["end_char"]) == (e["source_id"],e["start_char"],e["end_char"]) for prev in evs):
            evs.append(e)
    inference = (dict(basis_candidate_ids=[],reason=reason,assumptions=assumptions)
                  if origin=="inferred" else None)
    goals.append(dict(candidate_id=f"G{i:03d}",statement=statement,origin=origin,actor=actor,context=context,
                      evidence_candidates=evs,inference=inference,review_status="pending"))
questions = json.loads(r"""[
  {
    "candidate_ids": [
      "G028"
    ],
    "question": "受访者对自提时间的弹性具体有什么要求？",
    "reason": "自提安排由采访者提出，简短赞同未交代营业时间、预约时段或可选时段。"
  },
  {
    "candidate_ids": [
      "G025",
      "G027",
      "G028",
      "G029"
    ],
    "question": "Whole Foods 的缺货处置选项和自提费用实际适用范围是什么？",
    "reason": "受访者对与 Target 的对照及部分事例的平台归属不确定。"
  },
  {
    "candidate_ids": [
      "G018",
      "G043"
    ],
    "question": "需核对的商品类别里，哪些情况可得到完整的配料表？",
    "reason": "受访者不确定个别食品的配料表是否总能查到，未讨论标签覆盖或后续处置。"
  },
  {
    "candidate_ids": [
      "G031"
    ],
    "question": "关联的线上与线下采购数据具体如何收集及使用？",
    "reason": "受访者表达隐私好奇和猜测，资料未核实平台数据做法。"
  },
  {
    "candidate_ids": [
      "G033",
      "G034",
      "G035",
      "G036",
      "G037"
    ],
    "question": "是否已有周期清单、确认和代下单功能？拟议周期及功能细节是否合适？",
    "reason": "受访者找到 Your List 并猜测可能已有类似能力，未核实周期订单。"
  }
]""")
limitations = json.loads(r"""[
  "资料范围为 DOC007 提供的单次访谈文本及其既有轮次定位。产品现状、价格、库存和数据做法按受访者报告保留。",
  "试探性愿望、个人取舍及现有补救按各自触发条件记录。产品验证、真实行为观察和人工采纳均未执行。",
  "提取依据同一上下文中的窗口捕获与全文校正。正式覆盖记录另存，语义覆盖未作穷尽性声明。"
]""")
extraction = dict(schema_version="goalforge-extraction-3",status="completed",**source_input,candidates=goals,review_questions=questions,limitations=limitations)
write("work/raw-candidates-v2.json",raw)
write("work/extraction.json",extraction)
print(f"{len(raw['candidates'])} candidates, {len(goals)} goals")

