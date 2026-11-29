# -*- coding: utf-8 -*-
"""Judgments revision 1: re-author only the targets whose input changed.

C075 (statement changed) is re-judged; C054 (condition added) keeps its label
with the new condition noted. All other judgments are carried over unchanged
because their statement, conditions and evidence are byte-identical — the
version binding itself is rebuilt against extraction-v02.
"""
import importlib.util
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)

spec = importlib.util.spec_from_file_location("bj", os.path.join(HERE, "build_judgments.py"))
BJ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BJ)

J = dict(BJ.J)
J["C075"] = dict(
    label="direct",
    rationale="T123 自述衔接时间通常取 MCT 的 1.5 至 2 倍（'I generally tend to at least go for 1.5 x or 2 x of that for a stopover'）；修订后表述保留「通常」的强度与 1.5–2 倍区间，未把上限截断或升级为硬门槛。",
    supported_parts=["T123 给出以 MCT 倍数为衔接标准的通常做法",
                     "T123 同时给出 1.5 倍与 2 倍两个取值",
                     "T123 说明 MCT 为 IATA 定义的最短转机时间"],
    unsupported_parts=[],
    assumptions=["「通常」按倾向性做法处理，个别行程可能低于 1.5 倍"],
    reasoning_steps=["核对强度词 generally tend to 是否被保留", "核对区间上下界是否与原文一致"],
)
J["C054"] = dict(J["C054"])
J["C054"]["rationale"] = J["C054"]["rationale"] + " 修订后 conditions 补入「忙碌程度与学习成本」限定（T151），支持判断不变。"

tpl = json.load(open(os.path.join(RUN, "stageD_judgments", "judgments-template-v02.json"), encoding="utf-8"))
ids = list(tpl["judgments"].keys())
missing = [i for i in ids if i not in J]
if missing:
    raise SystemExit("missing judgments " + str(missing))
for gid in ids:
    e = tpl["judgments"][gid]
    j = J[gid]
    e["label"] = j["label"]
    e["rationale"] = j["rationale"]
    e["supported_parts"] = j["supported_parts"]
    e["unsupported_parts"] = j["unsupported_parts"]
    e["assumptions"] = j["assumptions"]
    e["reasoning_steps"] = j["reasoning_steps"]
out = os.path.join(RUN, "stageD_judgments", "judgments-v02.json")
with open(out, "x", encoding="utf-8", newline="\n") as f:
    json.dump(tpl, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(out, len(ids), dict(Counter(v["label"] for v in J.values())))
