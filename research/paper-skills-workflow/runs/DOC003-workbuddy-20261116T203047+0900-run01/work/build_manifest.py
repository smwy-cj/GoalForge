# -*- coding: utf-8 -*-
"""Write run-summary.json and artifact-manifest.json for the RUN (manifest excludes itself)."""
import hashlib
import json
import os
import sys
from collections import Counter

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = "artifact-manifest.json"

PURPOSE = {
    "inputs": "业务输入副本（任务书 §2）",
    "versions": "冻结技能副本与逐文件哈希",
    "stageA_source": "阶段 A 源文、片段索引与窗口",
    "stageB_capture": "阶段 B 分批候选增量与冻结 v01",
    "stageC_extraction": "阶段 C 全篇校正、目标集、处置表、账本与覆盖检查",
    "stageD_judgments": "阶段 D 判断模板、判断与核验结果",
    "stageE_relations": "阶段 E 联系发现（独立阶段记录）",
    "stageF_refinement": "阶段 F 精化组与待确认问题",
    "stageG_assemble": "阶段 G 组装模型与结构检查",
    "stageH_review": "阶段 H 生成方语义自检与处置",
    "stageI_delivery": "阶段 I 最终交付（HTML/JSON/MD/SVG/附件）",
    "trace": "追踪表（lineage、逐项追踪、阶段总表）",
    "logs": "事件、命令、模型活动与偏离记录",
    "work": "本次自编辅助脚本与 spec（生成哪些内容见文件头注释）",
}


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def stage_of(rel):
    top = rel.split(os.sep)[0]
    if top in PURPOSE:
        return top
    return "run-root"


def main():
    files = []
    for root, dirs, names in os.walk(RUN):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for n in sorted(names):
            p = os.path.join(root, n)
            rel = os.path.relpath(p, RUN).replace(os.sep, "/")
            if rel == MANIFEST:
                continue
            files.append(dict(path=rel, stage=stage_of(rel.replace("/", os.sep)),
                              purpose=PURPOSE.get(stage_of(rel.replace("/", os.sep)), "RUN 根目录文件"),
                              bytes=os.path.getsize(p), sha256=digest(p)))
    files.sort(key=lambda x: x["path"])

    model = json.load(open(os.path.join(RUN, "stageG_assemble", "assembled-v02", "model-input.json"), encoding="utf-8"))
    inspection = json.load(open(os.path.join(RUN, "stageG_assemble", "inspection-v02.json"), encoding="utf-8"))
    delivery = json.load(open(os.path.join(RUN, "stageI_delivery", "manifest.json"), encoding="utf-8"))
    cov = json.load(open(os.path.join(RUN, "stageC_extraction", "coverage-check-v02.json"), encoding="utf-8"))
    tracing = json.load(open(os.path.join(RUN, "stageD_judgments", "tracing-v02", "tracing.json"), encoding="utf-8"))
    rels = Counter(r["status"] for r in model["relations"])
    groups = Counter((g["status"], g["completeness"]) for g in model["refinement_groups"])
    labels = Counter(g["support"]["label"] for g in model["goals"])
    events = [json.loads(l) for l in open(os.path.join(RUN, "logs", "events.jsonl"), encoding="utf-8")]
    cmds = [json.loads(l) for l in open(os.path.join(RUN, "logs", "commands.jsonl"), encoding="utf-8")]

    summary = dict(
        run_id=os.path.basename(RUN),
        run_path=RUN.replace("\\", "/"),
        task="DOC003 单篇全过程追踪（goal-extraction → goal-model-building → model-review 自检）",
        status="完成（交付 readiness=blocked，理由：C078 支持不足）",
        document=dict(document_id="DOC003", sha256=model["source_binding"]["sha256"]),
        skills=[dict(name=n, source="skills/" + n, frozen="versions/skills/" + n)
                for n in ("goal-extraction", "goal-model-building", "model-review")],
        counts=dict(segments=163, windows=81, raw_candidates=92, final_goals=len(model["goals"]),
                    relations=len(model["relations"]), relation_status=dict(rels),
                    refinement_groups=len(model["refinement_groups"]),
                    group_status={f"{k[0]}/{k[1]}": v for k, v in groups.items()},
                    established_groups=sum(1 for g in model["refinement_groups"]
                                           if g["status"] == "supported" and g["completeness"] == "complete"),
                    evidence_index=len(model["evidence_index"]),
                    support_labels=dict(labels), issues=len(model["issues"]),
                    blocking_issues=sum(1 for i in model["issues"] if i["blocking"]),
                    questions=len(model["issues"]) and len(json.load(open(
                        os.path.join(RUN, "stageF_refinement", "kaos-decisions-final-v05.json"),
                        encoding="utf-8"))["questions"]),
                    dispositions=cov["counts"]["dispositions"], source_checks=cov["counts"]["source_checks"]),
        checks=dict(coverage=dict(structure=cov["structure"], workflow=cov["workflow"],
                                  semantic_completeness=cov["semantic_completeness"],
                                  errors=cov["errors"], pending=cov["pending"]),
                    tracing=dict(status=tracing["status"], traces=len(tracing["traces"]),
                                 review_questions=len(tracing["review_questions"])),
                    inspect=dict(structure=inspection["structure"], readiness=inspection["readiness"],
                                 independent_semantic=inspection["independent_semantic"],
                                 formal_proof=inspection["formal_proof"], human=inspection["human"]),
                    delivery=dict(schema=delivery["schema_version"], readiness=delivery["readiness"],
                                  human=delivery["human"],
                                  model_sha256=delivery["model"]["sha256"])),
        revisions=dict(repair_rounds_used=1, repairs_allowed=2,
                       self_review_issues=5, fixed=4, unresolved=1,
                       changed_objects=["C075", "C054", "R30", "R32"],
                       note="修复为生成方自检驱动，无真实用户反馈；修订版模型无 parent 绑定（D14）"),
        failures=dict(failed_command_attempts=sum(1 for c in cmds if c["exit_code"] != 0),
                      failed_events=sum(1 for e in events if e["status"] == "failed")),
        contamination="clean（未读取论文产物/对照答案；见 logs/deviations.md）",
        finished_at=__import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
        artifacts=dict(files=len(files), manifest=MANIFEST),
    )
    mode = "w" if "--update" in sys.argv else "x"
    with open(os.path.join(RUN, "run-summary.json"), mode, encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # Recompute after run-summary.json is written, so its own hash is current.
    files = []
    for root, dirs, names in os.walk(RUN):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for n in sorted(names):
            fp = os.path.join(root, n)
            rel = os.path.relpath(fp, RUN).replace(os.sep, "/")
            if rel == MANIFEST:
                continue
            files.append(dict(path=rel, stage=stage_of(rel.replace("/", os.sep)),
                              purpose=PURPOSE.get(stage_of(rel.replace("/", os.sep)), "RUN 根目录文件"),
                              bytes=os.path.getsize(fp), sha256=digest(fp)))
    files.sort(key=lambda x: x["path"])
    with open(os.path.join(RUN, MANIFEST), mode, encoding="utf-8", newline="\n") as f:
        json.dump(dict(schema_version="goalforge-run-artifact-manifest-1", run=summary["run_id"],
                       file_count=len(files), files=files), f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("files", len(files), "summary+manifest written")


if __name__ == "__main__":
    main()
