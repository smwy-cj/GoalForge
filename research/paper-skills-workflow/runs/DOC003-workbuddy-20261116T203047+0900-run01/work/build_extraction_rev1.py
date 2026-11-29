#!/usr/bin/env python3
"""Stage C builder — revision 1 (self-review SR-01/SR-02). Mechanical assembly only.

  - reads work/spec_goals.py (goals + dispositions authored by the assistant),
  - pulls evidence from the frozen raw candidates (no re-typed quotes),
  - copies the prepared segments verbatim so extraction.segments == source-input.segments,
  - writes extraction.json and dispositions.json (the latter feeds the ledger),
  - never invents a goal, never fills a disposition.
"""
import hashlib
import importlib.util
import json
import os
import sys
from collections import Counter

RUN = "D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01"
A = os.path.join(RUN, "stageA_source")
RAW = os.path.join(RUN, "stageC_extraction", "raw-candidates-v02.json")
IN_JSON = os.path.join(RUN, "inputs", "DOC003.json")

SIN = json.load(open(os.path.join(A, "source-input.json"), encoding="utf-8"))
RAW_DOC = json.load(open(RAW, encoding="utf-8"))
RAW = {c["candidate_id"]: c for c in RAW_DOC["candidates"]}

spec = importlib.util.spec_from_file_location("spec_goals", os.path.join(RUN, "work", "spec_goals_rev1.py"))
SG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SG)


def dedupe(ev):
    seen, out = set(), []
    for e in ev:
        key = (e["source_id"], e["start_char"], e["end_char"], e["role"])
        if key not in seen:
            seen.add(key)
            out.append(dict(source_id=e["source_id"], quote=e["quote"],
                            role=e["role"], start_char=e["start_char"], end_char=e["end_char"]))
    return out


def build_goals():
    goals, problems = [], []
    for g in SG.GOALS:
        ev = []
        for cid in g["ev_from"]:
            if cid not in RAW:
                problems.append(f'{g["gid"]}: unknown evidence source candidate {cid}')
                continue
            ev.extend(RAW[cid]["evidence_candidates"])
        ev = dedupe(ev)
        if not any(e["role"] == "basis" for e in ev):
            problems.append(g["gid"] + ": no basis evidence")
        goals.append({
            "candidate_id": g["gid"],
            "statement": g["stmt"],
            "origin": "explicit",
            "actor": "Stakeholder",
            "context": g["ctx"],
            "evidence_candidates": ev,
            "inference": None,
            "review_status": "pending",
        })
    if problems:
        raise SystemExit("GOAL PROBLEMS:\n" + "\n".join(problems))
    return goals


def build_dispositions(goals):
    gids = {g["candidate_id"] for g in goals}
    out, problems = {}, []
    for cid in RAW:
        if cid not in SG.DISPOSITIONS:
            problems.append("missing disposition for " + cid)
            continue
        disp, targets, reason = SG.DISPOSITIONS[cid]
        for t in targets:
            if t not in gids:
                problems.append(f"{cid}: unknown target {t}")
        out[cid] = dict(candidate_id=cid, disposition=disp, final_goal_ids=list(targets), reason=reason)
    extra = set(SG.DISPOSITIONS) - set(RAW)
    if extra:
        problems.append("disposition for unknown candidate(s): " + ",".join(sorted(extra)))
    counts = Counter(g for d in out.values() for g in d["final_goal_ids"])
    for g in gids:
        if counts[g] == 0:
            problems.append("goal without candidate provenance: " + g)
    if problems:
        raise SystemExit("DISPOSITION PROBLEMS:\n" + "\n".join(problems))
    return out


def main():
    orig = json.load(open(IN_JSON, encoding="utf-8"))
    goals = build_goals()
    disp = build_dispositions(goals)

    extraction = {
        "schema_version": "goalforge-extraction-3",
        "document_id": SIN["document_id"],
        "document_hash": SIN["document_hash"],
        "status": "completed",
        "materials": [{
            "material_id": "M001",
            "file_name": "DOC003.json",
            "media_type": "application/json",
            "original_hash": hashlib.sha256(open(IN_JSON, "rb").read()).hexdigest(),
            "id_origin": "provided",
            "processing_status": "processed",
        }],
        "conversion": {
            "canonical_text_path": "inputs/DOC003.txt",
            "method": "prepare_source.py --canonical-text（原生文本直通，未做规范化与摘要）",
            "issues": [
                "原文件为英文访谈的自动转写稿，含明显识别噪声（如 'site scanner'/'skyscatter'/'book book my trip'/'Â h' 等）；未做人工校对，引用一律按原文逐字保留",
                "source-input.json 的 recognition_status 由工具按原生文本写为 native_text；按证据口径，自动转写稿更宜标 transcript_unverified，此处不改动已冻结的分片字段，仅记为本轮限制",
            ],
        },
        "segments": SIN["segments"],
        "coverage": {
            "scope": "full_document",
            "source_ids": [s["source_id"] for s in SIN["segments"]],
            "omissions": [],
        },
        "candidates": goals,
        "review_questions": [
            {"candidate_ids": ["C078"],
             "question": "候机室准入信息是否应当整合进检索平台？受访者先说'would be wonderful'，随后又称更愿意回发卡行/卡组织源头查询，两个方向在同一轮回答内并存。",
             "reason": "两处表述冲突，原文不足以定案；若采纳整合，须同时给出不依赖第三方汇总的替代条件。"},
            {"candidate_ids": ["C069"],
             "question": "'好行程'是否还存在受访者未列出的维度（如行李、座位、到达日）？",
             "reason": "受访者在被问及分解时自述'quite subjective and situational, so I'm not fully sure how to do it'，现有子目标仅覆盖其当场举出的三类时刻维度。"},
            {"candidate_ids": ["C031", "C023"],
             "question": "积分/里程票是否应并入统一的'完成预订'目标，而不是独立成一个路径目标？",
             "reason": "两者主体相同、结果同为完成预订；分开保留的理由是登录要求与渠道完全不同（航司网站 vs 聚合器转出票方）。"},
            {"candidate_ids": [],
             "question": "本次仅一位受访者、一次访谈，且目标范围被访谈者限定为'在线浏览航班'；该目标集不能当作该应用的完整需求。",
             "reason": "coverage.scope 为 provided_material 性质的单次访谈，非需求穷尽。"},
        ],
        "limitations": [
            "单一受访者、单次半结构化访谈；受访者自述未经事实核验。",
            "全篇阅读先于候选落盘，局部捕获是对整篇阅读的再分段（logs/deviations.md D06），不能据此评估'局部捕获→全篇校正'机制的增益。",
            "语料为自动转写稿，含识别噪声；未执行人工校对，也未做 recognition_status 的重新定级。",
            "已冻结的 91 条窗口候选原样保留；全篇校正仅补记 1 条（C092, pass P2），未删除任何候选。",
            "自检修订 1：C075 强度与区间改为 1.5–2 倍；C054 补入忙碌程度条件（见 stageH_review/self-review-v01.md SR-01/SR-02）。",
            "本文件不表示人工认可：review_status 全部为 pending。",
        ],
    }
    with open(os.path.join(RUN, "stageC_extraction", "extraction-v02.json"), "x", encoding="utf-8", newline="\n") as f:
        json.dump(extraction, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(os.path.join(RUN, "stageC_extraction", "dispositions-v02.json"), "x", encoding="utf-8", newline="\n") as f:
        json.dump({"counts": dict(Counter(d["disposition"] for d in disp.values())),
                   "entries": list(disp.values())}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({"goals": len(goals), "raw_candidates": len(RAW),
                      "dispositions": dict(Counter(d["disposition"] for d in disp.values()))},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
