# -*- coding: utf-8 -*-
"""Extraction revision 1 (from self-review SR-01, SR-02).

Loads the first authored goal list and applies exactly two edits; nothing else
is re-judged here. The original spec_goals.py and extraction.json are kept.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("spec_goals", os.path.join(HERE, "spec_goals.py"))
_base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(_base)

GOALS = [dict(g) for g in _base.GOALS]
_by_id = {g["gid"]: g for g in GOALS}

# SR-01: strength and range of the connection-time rule.
_by_id["C075"]["stmt"] = "中转衔接时间通常取该机场最短转机时间（MCT）的 1.5 至 2 倍"
_by_id["C075"]["ctx"] = [
    "MCT 为 IATA 定义的最短转机时间",
    "强度为通常做法（T123 'I generally tend to at least go for 1.5 x or 2 x'），非硬性门槛",
    "有时取到 2 倍；1.5 倍为常见下限",
]

# SR-02: the time-saving goal is conditional on how busy the user is.
_by_id["C054"]["ctx"] = list(_by_id["C054"]["ctx"]) + [
    "条件：省时诉求随忙碌程度与学习成本变化（T151 'If I'm not busy, I don't mind taking slightly longer'）；不忙时可接受更长检索时间",
]

# Dispositions are unchanged by this revision; re-exported so the builder can read them.
DISPOSITIONS = _base.DISPOSITIONS
