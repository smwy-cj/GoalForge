# -*- coding: utf-8 -*-
"""Relations revision 1 (self-review SR-03 / SR-04, plus R04 wording follow-up).

Carries over every relation from spec_relations.py and changes only what the
self-review actually found. First version stays untouched.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("spec_rel", os.path.join(HERE, "spec_relations.py"))
_base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_base)

R = [dict(r) for r in _base.R]
_by = {r["rid"]: r for r in R}

# SR-03: the source never pairs "fewer sites" with "less mental load"; keep it as proposed.
_by["R30"]["status"] = "proposed"
_by["R30"]["rationale"] = ("C086（在一处取得全部信息）与 C087（更少操作与心智负担）在原文中分属不同轮次（T137 讲跨站访问，T145/T147 讲界面熟练度与心理负担），"
                          "原文未把两者并列。减少跨站切换可能降低负担属分析性推断，故降为待确认，不作为有依据的联系。")
_by["R30"]["assumps"] = ["该帮助关系为分析推断，原文无直接并列表述", "C087 的「心智负担」对应 T147 的 mental load，但未与站点数量挂钩"]

# SR-04: a wish (C057) and a current practice (C014) are not on the same plane for precedence.
_by["R32"]["status"] = "proposed"
_by["R32"]["rationale"] = ("T031 的叙述顺序为先宽范围扫、再对中意候选细化，可读出先后线索；但 C057 是期望能力、C014 是现行做法，端点不在同一层面，"
                          "先后关系无法直接成立，故降为待确认。")
_by["R32"]["assumps"] = ["顺序线索来自同一轮叙述", "端点层面不同（期望能力 vs 现行做法），需人工确认是否应改为其它关系类型"]

# R04 wording follows the revised C075 statement (SR-01); the relation itself is unchanged.
_by["R04"]["rationale"] = ("访问者问行程是否含经停次数后，T123 以 MCT 倍数为答，属「好行程」在经停维度上的具体判断标准；"
                          "修订后的 C075 保留「通常取 1.5 至 2 倍」的强度，具体化方向不变。")
