# -*- coding: utf-8 -*-
"""Stage F spec: authored refinement groups (AND groups = one sufficient alternative).

Only groups the author could actually argue are recorded. All three are kept
proposed/partial: the interview never claims joint sufficiency, and each group
has a recorded counterexample or unknown. No supported+complete group is
asserted, so no established refinement DAG is produced.
"""

G = [
    dict(gid="G1", parent="C069",
         children=["C072", "C073", "C074", "C016", "C037", "C075", "C076", "C077"],
         status="proposed", completeness="partial",
         rationale="受访者把「好行程」逐一分解为时刻衔接、等待时长、空中时长、经停约束等判断项（T119、T123），这些项在同一父目标下可作为一个 AND 候选组；但受访者本人明确说该标准高度情境化、给不出客观判据（T109、T119），且 T083 显示价格权衡可以否决时刻更合适的方案，故共同充分性未被原文支持，保留为待确认组。",
         assumps=["把 T119/T123 的逐项自述视为对同一父目标的分解，而非各自独立的目标",
                  "各子目标均按当前已核验的支持判断（direct/inferred）成立"],
         relation_ids=["R01", "R02", "R03", "R04", "R05", "R06", "R07", "R08"],
         quotes=[("DOC003:T129", "It should give me a good itinerary in terms of times, and it should match my situations.")],
         checks=[
             ("normal", "source", "受访者复述检索目标时，把好行程限定为「时刻合适 + 符合自身处境」，8 项判断项在其中同时被提到",
              "supports", "该复述说明这些判断项确实围绕同一父目标组织；但复述本身不是充分性声明。",
              [("DOC003:T129", "It should give me a good itinerary in terms of times, and it should match my situations.")]),
             ("exception", "analysis_assumption", "分析假设：一次行程的 8 项条件全部满足，但价格差异远高于可接受范围（T083 描述的情形）",
              "counterexample", "T083 自述「价格差异过大时就负担不起」，说明时刻类条件共同满足仍可能被价格否决，故 8 项不足以共同充分实现好行程；该场景由原文权衡陈述构造，未在原文以完整案例出现。", []),
         ]),
    dict(gid="G2", parent="C070",
         children=["C003", "C009", "C010", "C068", "C029", "C048", "C064"],
         status="proposed", completeness="partial",
         rationale="受访者把拿到好价格的实践描述为「提前订 + 跨站核查 + 定期回查 + 基准比较 + 避免被抬价 + 提醒 + 换站」的一组做法，可作为价格目标的 AND 候选组；但 T085 明确说定价由航司控制、给不出准确规则、看不到改进空间，因此这些做法即使全部执行也不足以保证好价格，保留为待确认组。",
         assumps=["这些做法被受访者当作实现价格目标的组合手段，而非彼此独立的偏好",
                  "「好价格」按受访者自述视为情境依赖，不设绝对阈值"],
         relation_ids=["R13", "R14", "R19", "R20", "R21", "R23", "R24"],
         quotes=[("DOC003:T115", "finding a good price that works for me")],
         checks=[
             ("normal", "analysis_assumption", "分析假设：在受访者熟悉的国内航线上，按提前预订、跨 3–4 个聚合器核查、定期回查、与中位价比较、匿名检索、设置提醒、必要时换站的顺序执行",
              "supports", "按 T025/T031/T053/T109 的自述，这套做法确实能收敛到其可接受的价格区间；该场景为分析构造。", []),
             ("exception", "analysis_assumption", "分析假设：全部做法执行完毕，但航司在检索后大幅调价（T085、T087 描述的价格跳变）",
              "counterexample", "T085 自述「pricing is controlled by the airlines」「I don't see much scope for improvement here」，T087 记录一天内 6 倍涨幅，说明该组不足以共同充分实现价格目标。", []),
         ]),
    dict(gid="G3", parent="C054",
         children=["C085", "C086", "C057"],
         status="proposed", completeness="partial",
         rationale="受访者把研究耗时归因于两个障碍：没有一键平台、信息分散在 10–12 个站点（T137），并要求一次发起数百次组合检索（T095/T099）。三者同时实现时研究时间应显著下降，可作为一个 AND 候选组；但 T151 说明省时诉求随忙碌程度变化，T081 显示结果到手后仍需逐项复核，故共同充分性未确立，保留为待确认组。",
         assumps=["C085、C086 为 inferred，其表述来自 T137 的缺失陈述",
                  "把「缩短检索时间」理解为检索阶段耗时，不含后续人工复核与付款"],
         relation_ids=["R25", "R26", "R27"],
         quotes=[("DOC003:T137", "I end up having to visit at least 10 to 12 different sites")],
         checks=[
             ("normal", "source", "受访者描述理想形态：给出全部参数即返回最优选项，且不必在十余个站点之间来回",
              "supports", "T137 把两个障碍并列陈述，二者同时消除即指向耗时下降；但原文未给出耗时下降的量级。",
              [("DOC003:T137", "There's no one click platform where I can just give it all of my parameters, and it will find the best option for me.")]),
             ("exception", "analysis_assumption", "分析假设：三项目标都已满足，但一次性返回 11,760 个组合仍需人工逐项复核（T081 描述的「重跑所有选项」）",
              "unknown", "复核环节未被该组覆盖，耗时是否下降取决于复核成本，原文无据可判，故记为 unknown 而非反例。", []),
         ]),
]
