# -*- coding: utf-8 -*-
"""Questions revision 1: the C054 condition question is resolved by the revision,
so it is dropped; the G3 question is reworded accordingly. All other open items stay.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("spec_q", os.path.join(HERE, "spec_questions.py"))
_base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_base)

Q = []
for q in _base.Q:
    if q["target_id"] == "C054":
        continue  # resolved: T151 condition now carried in C054.conditions
    if q["target_id"] == "G3":
        q = dict(q, message="缩短检索时间的组（C085/C086/C057）是否共同充分？C054 已补入「忙碌程度与学习成本」条件，"
                                "但组本身仍未覆盖结果到手后的人工复核成本（T081），故保留 proposed/partial。")
    Q.append(q)
