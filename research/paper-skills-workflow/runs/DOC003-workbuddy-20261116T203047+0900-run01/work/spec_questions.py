# -*- coding: utf-8 -*-
"""Stage F spec: questions kept open (no fabricated answers)."""

Q = [
    dict(target_type="goal", target_id="C078",
         message="「把候机室准入信息整合进检索平台」与同一轮中「以原始出处为准、不依赖第三方」的取向相反；是否保留该目标、还是仅作为设想记录，需人工确认（当前支持判断为 insufficient）。"),
    dict(target_type="relation", target_id="R11",
         message="C057（跨机场/日期/舱位的整批矩阵检索）与 C085（给出全部参数即得最优）是否为同一诉求的不同表述？若为同一诉求，应回提取合并，而不是以具体化联系承接。当前按具体化提出，待确认。"),
    dict(target_type="relation", target_id="R12",
         message="C025（聚合器在同一界面汇总多家预订网站结果）与 C086（在一处取得全部所需信息）范围不同：后者含中转时长、当地时间等细节，且为愿望而前者为现有能力描述。是否构成具体化关系，需人工判断。"),
    dict(target_type="group", target_id="G1",
         message="好行程的 8 个判断项是否共同充分？T083 显示价格权衡可以否决时刻更合适的方案，本轮因此只作 proposed/partial。若人工认为价格应作为第 9 个子目标，应先回提取新增并重核，而不是直接改组。"),
    dict(target_type="group", target_id="G2",
         message="价格目标的这组做法是否可视为共同充分？T085 明确说出「定价由航司控制、看不到改进空间」，若采信该判断，则任何以检索做法构成的组都无法共同充分实现价格目标；请在人工审核时确认是否应改为仅保留贡献关系。"),
    dict(target_type="group", target_id="G3",
         message="缩短检索时间是否应加入「用户当时忙碌」这一条件？T151 说明不忙时愿意承受更长的检索时间，当前未把该条件写入 C054 或 G3。"),
    dict(target_type="goal", target_id="C054",
         message="T151 表明省时诉求随忙碌程度与学习成本变化，可能在部分情境下并不成立；是否需要把该条件补入 C054 的 conditions，需回提取处理。"),
    dict(target_type="model", target_id="DOC003-goal-model",
         message="C031（积分票直连航司）、C049（不把数据交给额外平台）、C052（不信平台数据承诺）、C079（候机室信息以原始出处为准）、C092（检索更准确不漏）本轮未纳入任何联系。这是「未评估」，不是「已判定无关系」，后续核查不应把它们当作孤立无关项。"),
]
