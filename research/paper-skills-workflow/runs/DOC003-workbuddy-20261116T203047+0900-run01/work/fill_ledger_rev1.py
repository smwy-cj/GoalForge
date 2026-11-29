#!/usr/bin/env python3
"""Fill the coverage ledger template (assistant-authored content, mechanical writing).

Reads stageC_extraction/ledger-template.json, fills:
  run metadata (actual values or 'unknown'), pass window results (all windows
  really looked at in P1/P2), full_context_review, entries (from
  dispositions.json), source_checks (reverse checks the assistant actually did),
  limitations. Writes a NEW file; the template is left untouched.
"""
import json
import os
import sys
from collections import Counter

RUN = "D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01"
sys.path.insert(0, os.path.join(RUN, "work"))
import build_candidates as BC  # noqa: E402  (offset resolver only)

T = json.load(open(os.path.join(RUN, "stageC_extraction", "ledger-template-v02.json"), encoding="utf-8"))
DISP = json.load(open(os.path.join(RUN, "stageC_extraction", "dispositions-v02.json"), encoding="utf-8"))
RAW = {c["candidate_id"]: c for c in
       json.load(open(os.path.join(RUN, "stageC_extraction", "raw-candidates.json"), encoding="utf-8"))["candidates"]}
WINS = [w["window_id"] for w in json.load(
    open(os.path.join(RUN, "stageA_source", "source-windows.json"), encoding="utf-8"))["windows"]]
SEG_IDS = [s["source_id"] for s in json.load(
    open(os.path.join(RUN, "stageA_source", "source-input.json"), encoding="utf-8"))["segments"]]

T["run"] = {
    "strategy": "windowed",
    "model": "DeepSeek-V4.1-Flash（会话运行环境声明的底层模型标识；无 API 字段可核，observability=limited）",
    "temperature": "unknown",
    "budget": "1 次完整主轮（A–I 阶段）+ 至多 2 轮局部修复；本次修复为第 1 轮局部修复（自检 SR-01/SR-02），未追加第二遍语义重读",
    "usage": "unknown（平台不提供 token/费用回执）",
    "skill_revision": "goal-extraction（SKILL.md 无显式版本串）；以 versions/manifest.json 记录的文件 SHA-256 为准（SKILL.md=见 manifest）",
    "prompt_revision": "unknown",
    "planned_passes": 2,
    "stop_reason": "P1 完成全部 81 窗基础捕获、P2 完成全篇校正后，无新有据意图；按预算停止，未追加定向补查。语义疑点（C078、好行程维度完整性）无新证据，保留未决，不循环重判。",
    "passes": [
        {"pass_id": "P1", "kind": "initial", "context": "shared", "status": "completed",
         "window_results": [{"window_id": w, "status": "processed", "reason": ""} for w in WINS]},
        {"pass_id": "P2", "kind": "full_context", "context": "shared", "status": "completed",
         "window_results": [{"window_id": w, "status": "processed", "reason": ""} for w in WINS]},
    ],
}

T["full_context_review"] = {
    "status": "completed",
    "source_ids": SEG_IDS,
    "reason": ("对全部 163 段做第二遍结构化复核，重点四类现象并逐段落结论（见 stageC_extraction/full-context-review.md）："
               "1) 指代：T149 'the goals that I mentioned' 回指 T115；T071 'like I said, I'm not logged in' 回指 T053；"
               "T097 'isn't 1 fixed pattern' 回指 T027；2) 条件继承：T053 里程票例外、T008 访谈者设定的题域边界、"
               "T114 'your perspective' 约束三个顶层目标的适用口径；3) 让步：T074 红眼可接受、T081 紧急时无选择、"
               "T083 价差过大时放弃稳妥、T093 'unless I'm forced'；4) 相反证据：T085 'I don't see much scope for improvement' "
               "与 T089 'It does have the same functionality' 推翻'缺少提醒功能'的读法，T125 内部对候机室整合的方向冲突。"
               "复核新增 1 条候选（C092），未删除既有候选。此为同一遍阅读后的结构化复核，不是独立第二遍采样（D06）。"),
}

T["entries"] = [{"candidate_id": e["candidate_id"], "disposition": e["disposition"],
                 "final_goal_ids": e["final_goal_ids"], "reason": e["reason"]}
                for e in DISP["entries"]]

CHECKS = [
    ("K01", ["C069", "C070", "C071"], ["C069", "C070", "C071"], "represented",
     "T115 明确给出三条顶层目标并称'those are my only 3 goals'；三条各有独立最终目标承接。"),
    ("K02", ["C044", "C045", "C046"], ["C072", "C016"], "represented",
     "T083 的 Chennai–Kolkata 情形是受访者自述的'potential scenario'式重构，作为衔接与空等两个目标的情境例承接；C046 的价差让步作为条件记录，不立项。"),
    ("K03", ["C047"], ["C048"], "represented",
     "T085 同时含相反证据（'I don't see much scope for improvement here'）：诉求不是缺少提醒功能，而是提醒规则难以准确，故并入 C048 并在 unsupported_parts 记录。"),
    ("K04", ["C047", "C049"], ["C048", "C049"], "represented",
     "T089 'It does have the same functionality' 直接否定'缺少提醒功能'的读法；同段的数据外流顾虑由 C049 承接。"),
    ("K05", ["C028", "C030"], ["C028"], "represented",
     "T053 匿名与不登录为主张，里程票例外由 C030 并入 C028 的条件；T093 加强为'probably never log in'。"),
    ("K06", ["C072", "C073", "C074"], ["C072", "C073", "C074"], "represented",
     "T119 受访者当场给出的三个时刻维度，各自可独立不满足，分别承接。"),
    ("K07", ["C075", "C076", "C077"], ["C075", "C076", "C077"], "represented",
     "T123 的中转倍数、签证与候机室三个条件，分别承接。"),
    ("K08", ["C078", "C079"], ["C078", "C079"], "uncertain",
     "T125 同一轮内既称整合'would be wonderful'，又称更愿回源头查询；两方向冲突未解决，C078 保留 uncertain 与问题 Q-01。"),
    ("K09", ["C085", "C086"], ["C085", "C086"], "represented",
     "T137 自述的两大障碍均以'缺失能力'形式表达，作为两个独立结果承接。"),
    ("K10", ["C057", "C058"], ["C057"], "represented",
     "T099 的 11,760 组合为量级说明，写入 C057 的条件；检索范围本身由 C057 承接。"),
    ("K11", ["C005", "C006"], ["C005", "C006"], "represented",
     "T017 含代订（主体为他人）与处置自有积分/礼品券（主体为本人）两个不同主体，分开承接。"),
    ("K12", ["C031"], ["C031"], "represented",
     "T057 明确积分票'will not be using skyscanner'，构成与现金票不同的预订路径。"),
    ("K13", ["C014", "C015", "C019", "C020", "C021", "C023", "C024"], ["C014", "C072", "C019", "C020", "C023", "C024"],
     "represented", "T031 的长段流程逐项核对：细化检索、衔接、核对费用、物流准确、支付、技巧运用均各有承接；直连询价并入到站核对。"),
    ("K14", ["C001"], ["C069"], "represented",
     "T007 的活动基线（规划行程）与 C069 同一目的，未另立目标；T008 的题域限定写入全部目标的适用范围。"),
    ("K15", ["C053", "C054", "C055"], ["C054", "C057", "C024"], "represented",
     "T095 同时给出规模诉求、耗时抱怨与'穷尽路线/掌握技巧'两项需要，分别承接：C057、C054、C024。"),
    ("K16", ["C092"], ["C092"], "represented",
     "T149 'more accurately research' 为 P2 补记的独立结果；同句的'更快/更多组合'分别由 C054、C057 承接。"),
    ("K17", ["C089", "C090", "C091"], [], "excluded",
     "T149–T155 为更换平台的取舍条件与决策规则，其内容已由 C054/C057/C092 承接，且含'取决于忙闲'的规则性表述，不另立目标。"),
    ("K18", ["C007"], [], "excluded",
     "T019/T023 为个人旅行偏好（享受在途、愿意多停），与对应用的目标无关，仅作为 C037/C076 的反向条件。"),
]


def ev_from(cids, extra=()):
    ev, seen = [], set()
    for cid in cids:
        for e in RAW[cid]["evidence_candidates"]:
            k = (e["source_id"], e["start_char"], e["end_char"])
            if k not in seen:
                seen.add(k)
                ev.append({"source_id": e["source_id"], "quote": e["quote"], "role": e["role"],
                           "start_char": e["start_char"], "end_char": e["end_char"]})
    for sid, quote in extra:
        r = BC.resolve(sid, quote)
        r["role"] = "basis"
        k = (r["source_id"], r["start_char"], r["end_char"])
        if k not in seen:
            seen.add(k)
            ev.append(r)
    return ev


T["source_checks"] = [{"check_id": cid, "evidence_candidates": ev_from(c), "candidate_ids": c,
                       "final_goal_ids": g, "outcome": o, "reason": r} for (cid, c, g, o, r) in CHECKS]

T["limitations"] = [
    "本账本只核对绑定、位置、处置与声明范围，不证明候选语义正确或原文意图穷尽（semantic_completeness 恒为 not_assessed）。",
    "P1 与 P2 同为 shared 上下文、同一助手、同一遍阅读（见 logs/deviations.md D06），不构成独立重复采样。",
    "pass 的 window_results 全为 processed 表示该窗内容被实际读过并纳入判断，不等于每窗单独发起模型调用。",
    "model/temperature/usage 为 unknown 或仅有环境声明的模型标识，无法从平台观察值核实。",
    "语料为自动转写稿，存在识别噪声；未执行人工校对，recognition_status 沿用工具写入的 native_text。",
    "C092 首次发现于 P2，其 pass_id 记为 P2，不冒充窗口初轮已发现。",
]

out = os.path.join(RUN, "stageC_extraction", "extraction-ledger-v02.json")
with open(out, "x", encoding="utf-8", newline="\n") as f:
    json.dump(T, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps({"ledger": out, "entries": len(T["entries"]), "checks": len(T["source_checks"]),
                  "dispositions": dict(Counter(e["disposition"] for e in T["entries"]))}, ensure_ascii=False))
