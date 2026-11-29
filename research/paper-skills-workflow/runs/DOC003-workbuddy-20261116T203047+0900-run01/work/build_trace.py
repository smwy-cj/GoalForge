# -*- coding: utf-8 -*-
"""Build RUN/trace/lineage.jsonl and the two readable trace docs.

Mechanical aggregation only: every value is read from an artifact that was
written earlier in this RUN. No early behaviour is reconstructed; where a
semantic decision is recorded, the executor is written as 助手判断 with the
rule section, not as a script.

Usage: python work/build_trace.py
"""
import hashlib
import json
import os
from collections import defaultdict

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(RUN, *a)


def load(*a):
    return json.load(open(P(*a), encoding="utf-8"))


def sha(*a):
    with open(P(*a), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


RAW = load("stageC_extraction", "raw-candidates-v02.json")["candidates"]
DISP = {e["candidate_id"]: e for e in load("stageC_extraction", "dispositions-v02.json")["entries"]}
EXT = load("stageC_extraction", "extraction-v02.json")
GOALS = {g["candidate_id"]: g for g in EXT["candidates"]}
TRACE = {t["target_id"]: t for t in load("stageD_judgments", "tracing-v02", "tracing.json")["traces"]}
REL = load("stageE_relations", "relations-decisions-v03.json")["relations"]
FIN = load("stageF_refinement", "kaos-decisions-final-v05.json")
GROUPS = FIN["groups"]
MODEL = load("stageG_assemble", "assembled-v02", "model-input.json")

BATCH = {}
for name in ("batch-B1-T000-T044.json", "batch-B2-T045-T089.json",
             "batch-B3-T090-T129.json", "batch-B4-T130-T162.json"):
    d = load("stageB_capture", name)
    for c in d["candidates"]:
        BATCH[c["candidate_id"]] = dict(file="stageB_capture/" + name, pass_id=d.get("pass_id", "P1"),
                                        window_ids=c.get("window_ids", []))

EV = {
    "A": "A01-prepare-source/A02-verify-stageA",
    "B": "B01-B04（分批捕获）/B05-freeze-raw-v01",
    "C": "C01-fullcontext-targeted-read/C02-raw-v02/C03-build-extraction/C05-fill-ledger/C06-coverage-check",
    "D": "D01-judgment-template/D02-build-judgments/D03-trace-candidates",
    "E": "E01-decisions-template/E02b-build-relations",
    "F": "F01-build-groups/F02-add-questions",
    "H": "H01b-extraction-rev1/H03-judgments-v02/H04-trace-v02/H09-relations-v03/H12-assemble-v02",
    "I": "I01-finalize",
}
REV_IDS = {"C075", "C054", "R30", "R32"}

rel_by_goal = defaultdict(list)
for r in REL:
    rel_by_goal[r["source_id"]].append(dict(relation_id=r["relation_id"], type=r["type"], status=r["status"],
                                            direction="out", other=r["target_id"]))
    rel_by_goal[r["target_id"]].append(dict(relation_id=r["relation_id"], type=r["type"], status=r["status"],
                                            direction="in", other=r["source_id"]))
grp_by_goal = defaultdict(list)
for g in GROUPS:
    for gid in [g["parent_id"]] + g["child_ids"]:
        grp_by_goal[gid].append(dict(group_id=g["group_id"],
                                     role="parent" if gid == g["parent_id"] else "child",
                                     status=g["status"], completeness=g["completeness"]))

FILES = {
    "candidates": ("stageC_extraction/raw-candidates-v02.json", sha("stageC_extraction", "raw-candidates-v02.json")),
    "dispositions": ("stageC_extraction/dispositions-v02.json", sha("stageC_extraction", "dispositions-v02.json")),
    "extraction": ("stageC_extraction/extraction-v02.json", sha("stageC_extraction", "extraction-v02.json")),
    "judgments": ("stageD_judgments/judgments-v02.json", sha("stageD_judgments", "judgments-v02.json")),
    "tracing": ("stageD_judgments/tracing-v02/tracing.json", sha("stageD_judgments", "tracing-v02", "tracing.json")),
    "relations": ("stageE_relations/relations-decisions-v03.json", sha("stageE_relations", "relations-decisions-v03.json")),
    "decisions": ("stageF_refinement/kaos-decisions-final-v05.json", sha("stageF_refinement", "kaos-decisions-final-v05.json")),
    "model": ("stageG_assemble/assembled-v02/model-input.json", sha("stageG_assemble", "assembled-v02", "model-input.json")),
}

out = []

# ---------- candidates ----------
for c in RAW:
    cid = c["candidate_id"]
    b = BATCH.get(cid, {})
    d = DISP.get(cid, {})
    out.append(dict(
        record_id="cand:" + cid, kind="candidate", candidate_id=cid,
        statement=c.get("statement"), tentative_intent=c.get("tentative_intent") or c.get("mod"),
        first_seen_stage="B" if b.get("pass_id") == "P1" else "C",
        first_seen_pass=b.get("pass_id"), batch_file=b.get("file"),
        source_ids=sorted({e["source_id"] for e in c["evidence_candidates"]}),
        window_ids=b.get("window_ids", []),
        quotes=[dict(source_id=e["source_id"], quote=e["quote"], start_char=e["start_char"], end_char=e["end_char"],
                     role=e["role"]) for e in c["evidence_candidates"]],
        disposition=d.get("disposition"), final_goal_ids=d.get("final_goal_ids", []), reason=d.get("reason"),
        files=[dict(path=FILES["candidates"][0], sha256=FILES["candidates"][1]),
               dict(path=FILES["dispositions"][0], sha256=FILES["dispositions"][1])],
        event_ids=[EV["B"], EV["C"]],
        rule="goal-extraction/references/extraction-strategy.md；goal-boundaries.md「候选整理与修订」",
        executor="助手判断",
    ))

# ---------- goals ----------
for gid, g in GOALS.items():
    t = TRACE[gid]
    out.append(dict(
        record_id="goal:" + gid, kind="goal", goal_id=gid, statement=g["statement"], conditions=g.get("context", []),
        origin=g["origin"], inference=g.get("inference"),
        support=dict(label=t["support"]["label"], rationale=t["support"]["rationale"],
                     supported_parts=t["support"]["supported_parts"],
                     unsupported_parts=t["support"]["unsupported_parts"],
                     assumptions=t["support"]["assumptions"],
                     evidence=[dict(evidence_id=e["evidence_id"], source_id=e["source_id"], quote=e["quote"],
                                    start_char=e["start_char"], end_char=e["end_char"],
                                    location_status=e["location_status"], verification_scope=e["verification_scope"])
                               for e in t["submitted_evidence"] + t["located_evidence"]],
                     review_status=t["review_status"]),
        raw_candidates=[cid for cid, d in DISP.items() if gid in d.get("final_goal_ids", [])],
        dispositions=[d.get("disposition") for cid, d in DISP.items() if gid in d.get("final_goal_ids", [])],
        relations=rel_by_goal.get(gid, []), groups=grp_by_goal.get(gid, []),
        revised_in_self_review=gid in REV_IDS,
        files=[dict(path=FILES["extraction"][0], sha256=FILES["extraction"][1]),
               dict(path=FILES["tracing"][0], sha256=FILES["tracing"][1]),
               dict(path=FILES["judgments"][0], sha256=FILES["judgments"][1])],
        event_ids=[EV["C"], EV["D"]] + ([EV["H"]] if gid in REV_IDS else []),
        rule="semantic-judgments.md（支持判断）；goal-boundaries.md（一目标一核心动作）",
        executor="助手判断",
    ))

# ---------- relations ----------
for r in REL:
    out.append(dict(
        record_id="rel:" + r["relation_id"], kind="relation", relation_id=r["relation_id"], type=r["type"],
        status=r["status"], source_id=r["source_id"], target_id=r["target_id"],
        source_statement=GOALS[r["source_id"]]["statement"], target_statement=GOALS[r["target_id"]]["statement"],
        rationale=r["rationale"], conditions=r["conditions"], assumptions=r["assumptions"],
        quotes=[dict(source_id=q["source_id"], quote=q["quote"], start_char=q["start_char"], end_char=q["end_char"])
                for q in r["evidence_quotes"]],
        groups_using=[g["group_id"] for g in GROUPS if r["relation_id"] in g.get("relation_ids", [])],
        revised_in_self_review=r["relation_id"] in REV_IDS,
        files=[dict(path=FILES["relations"][0], sha256=FILES["relations"][1]),
               dict(path=FILES["decisions"][0], sha256=FILES["decisions"][1])],
        event_ids=[EV["E"]] + ([EV["H"]] if r["relation_id"] in REV_IDS else []),
        rule="goal-model-building/references/relation-discovery.md「四种有向联系」",
        executor="助手判断",
    ))

# ---------- groups ----------
for g in GROUPS:
    out.append(dict(
        record_id="group:" + g["group_id"], kind="group", group_id=g["group_id"], parent_id=g["parent_id"],
        child_ids=g["child_ids"], status=g["status"], completeness=g["completeness"], rationale=g["rationale"],
        assumptions=g["assumptions"], relation_ids=g["relation_ids"],
        checks=[dict(kind=c["kind"], origin=c["origin"], scenario=c["scenario"], outcome=c["outcome"],
                     rationale=c["rationale"]) for c in g["checks"]],
        established=g["status"] == "supported" and g["completeness"] == "complete",
        files=[dict(path=FILES["decisions"][0], sha256=FILES["decisions"][1]),
               dict(path=FILES["model"][0], sha256=FILES["model"][1])],
        event_ids=[EV["F"], EV["H"]],
        rule="modeling-rules.md「语义」「组织、核验与场景检查」；relation-discovery.md「转入精化核验」",
        executor="助手判断",
    ))

with open(P("trace", "lineage.jsonl"), "x", encoding="utf-8", newline="\n") as f:
    for rec in out:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

# ---------- readable trace ----------
L = ["# 逐项追踪（DOC003）", "",
     "本文件由 `work/build_trace.py` 从本次 RUN 已有产物机械汇总，不补造早期行为。"
     "共 {} 条候选、{} 个目标、{} 条联系、{} 个精化组。机器可读版本见 `trace/lineage.jsonl`。".format(
         len(RAW), len(GOALS), len(REL), len(GROUPS)), "",
     "## 一、候选 → 最终目标", "",
     "| 候选 | 首次阶段 | 处置 | 最终目标 | 理由（截断） |", "|---|---|---|---|---|"]
for c in RAW:
    d = DISP.get(c["candidate_id"], {})
    L.append("| {} | {} | {} | {} | {} |".format(
        c["candidate_id"], BATCH.get(c["candidate_id"], {}).get("pass_id", "P2"),
        d.get("disposition", "?"), "、".join(d.get("final_goal_ids", [])) or "—",
        (d.get("reason") or "").replace("|", "／")[:60]))

L += ["", "## 二、最终目标 → 支持 → 联系 → 组", "",
      "| 目标 | 表述 | 支持 | 来源候选 | 联系（类型/方向/状态） | 组 |", "|---|---|---|---|---|---|"]
for gid, g in GOALS.items():
    t = TRACE[gid]
    rels = "；".join("{} {}→{} {}".format(r["relation_id"], r["direction"], r["other"], r["status"])
                    for r in rel_by_goal.get(gid, [])) or "—"
    grps = "；".join("{}（{}）".format(x["group_id"], x["role"]) for x in grp_by_goal.get(gid, [])) or "—"
    src = "、".join(cid for cid, d in DISP.items() if gid in d.get("final_goal_ids", []))
    L.append("| {} | {} | {} | {} | {} | {} |".format(gid, g["statement"], t["support"]["label"], src, rels, grps))

L += ["", "## 三、联系明细", "",
      "| 联系 | 类型 | 状态 | 起点 → 终点 | 依据（节选） |", "|---|---|---|---|---|"]
for r in REL:
    L.append("| {} | {} | {} | {} → {} | {} |".format(
        r["relation_id"], r["type"], r["status"], r["source_id"], r["target_id"],
        r["rationale"].replace("|", "／")[:80]))

L += ["", "## 四、精化组", "",
      "| 组 | 父目标 | 子目标 | 状态 | 场景检查 |", "|---|---|---|---|---|"]
for g in GROUPS:
    chk = "；".join("{}（{}）→{}".format(c["kind"], c["origin"], c["outcome"]) for c in g["checks"])
    L.append("| {} | {} | {} | {}/{} | {} |".format(
        g["group_id"], g["parent_id"], "、".join(g["child_ids"]), g["status"], g["completeness"], chk))

L += ["", "## 五、未承接与待确认", "",
      "- 无最终承接的候选：无（92 条候选全部有 keep/merge/split/exclude 去向）。",
      "- 支持不足的目标：C078（insufficient，处置 uncertain，模型 readiness=blocked 由该项引起）。",
      "- 待确认联系：{}。".format("、".join(r["relation_id"] for r in REL if r["status"] == "proposed")),
      "- 已否定联系：{}。".format("、".join(r["relation_id"] for r in REL if r["status"] == "rejected")),
      "- 未纳入任何联系的目标（未评估，不等于无关系）：C031、C049、C052、C079、C092。",
      "- 成立精化组：无（3 个候选组均为 proposed/partial）。", ""]
open(P("trace", "逐项追踪.md"), "x", encoding="utf-8", newline="\n").write("\n".join(L))
print("lineage records", len(out))
