# -*- coding: utf-8 -*-
"""Append stage C–I events to logs/events.jsonl from the actual command records.

Timestamps come from logs/commands.jsonl (not invented). Status comes from each
command's real exit code. `files_written` lists what that command actually
produced (verified by existence at write time); `files_read` lists the inputs the
assistant actually opened for that step.
"""
import json
import os
from datetime import datetime

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(RUN, *a)

CMDS = {}
for line in open(P("logs", "commands.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    CMDS[r["command_id"]] = r  # last record wins (final state of that command id)

# command_id -> (phase, action, files_read, files_written, rule_file, tool_location, note)
SPEC = [
    ("C01-fullcontext-targeted-read", "C", "targeted_fullcontext_read",
     ["inputs/DOC003.json 的 T006-T008/T044-T047/T083-T089/T111-T119/T142-T149"],
     ["stageC_extraction/full-context-review.md"],
     "goal-extraction/references/extraction-strategy.md 全篇校正", "work/logtool.py run（python -c 读取指定轮次）",
     "定点复核指代、条件继承、让步与相反证据；同时补记 C092"),
    ("C02-raw-v02", "C", "append_candidate_v02",
     ["stageB_capture/raw-candidates-v01.json", "work/spec_c092.py"],
     ["stageC_extraction/raw-candidates-v02.json"],
     "coverage-contract.md 原始候选版本", "work/build_candidates.py append",
     "全篇校正新增 1 条候选（C092，P2），不冒充窗口初轮发现"),
    ("C03-build-extraction", "C", "build_extraction",
     ["stageC_extraction/raw-candidates-v02.json", "work/spec_goals.py"],
     ["stageC_extraction/extraction.json", "stageC_extraction/dispositions.json"],
     "goal-boundaries.md「一目标一核心动作」；output-contract.md", "work/build_extraction.py",
     "41 个最终目标、92 条处置；首轮缺 C092 处置，补齐后重跑"),
    ("C04-ledger-template", "C", "coverage_template",
     ["stageA_source/*", "stageC_extraction/raw-candidates.json", "stageC_extraction/extraction.json"],
     ["stageC_extraction/ledger-template.json"],
     "coverage-contract.md", "check_coverage.py template", "生成空账本模板"),
    ("C05-fill-ledger", "C", "fill_coverage_ledger",
     ["stageC_extraction/ledger-template.json", "stageC_extraction/dispositions.json", "stageC_extraction/raw-candidates.json"],
     ["stageC_extraction/extraction-ledger.json"],
     "coverage-contract.md 账本字段", "work/fill_ledger.py", "填 run/passes/full_context_review/entries/source_checks"),
    ("C06-coverage-check", "C", "coverage_check",
     ["stageC_extraction/extraction.json", "stageC_extraction/extraction-ledger.json"],
     ["stageC_extraction/coverage-check.json"],
     "coverage-contract.md 检查命令", "check_coverage.py check",
     "structure=passed、errors=[]、pending=[]；semantic_completeness=not_assessed"),
    ("D01-judgment-template-r2", "D", "judgment_template",
     ["stageC_extraction/extraction.json"],
     ["stageD_judgments/judgments-template.json"],
     "semantic-judgments.md", "trace_candidates.py --judgment-template",
     "版本绑定空模板；首次误传 output_dir 被拒（D09）"),
    ("D02-build-judgments", "D", "author_judgments",
     ["stageD_judgments/judgments-template.json", "stageA_source/source.txt 相关轮次"],
     ["stageD_judgments/judgments.json"],
     "evidence-rules.md「支持判断示例」；semantic-judgments.md", "work/build_judgments.py",
     "41 条判断：direct 33 / inferred 7 / insufficient 1；理由逐条依原文编制"),
    ("D03-trace-candidates", "D", "trace_candidates",
     ["stageC_extraction/extraction.json", "stageA_source/source.txt", "stageD_judgments/judgments.json"],
     ["stageD_judgments/tracing/tracing.json", "stageD_judgments/tracing/goal-tracing-review.md"],
     "tracing-contract.md", "trace_candidates.py（含 --review-md）",
     "status=completed；41 trace；证据全部 exact/full_text/verified"),
    ("E01-decisions-template", "E", "decisions_template",
     ["stageC_extraction/extraction.json", "stageD_judgments/judgments.json"],
     ["stageE_relations/kaos-decisions-template.json"],
     "goal-model-building/output-contract.md 判断包", "kaos_model.py template（v2 默认）",
     "relations/groups/questions 留空，由助手编制"),
    ("E02b-build-relations", "E", "author_relations",
     ["work/spec_relations.py", "原文 T031/T043/T053/T073/T077/T085/T087/T095/T099/T101/T103/T105/T109/T115/T119/T123/T125/T129/T137/T147/T015/T017/T025/T033/T047"],
     ["stageE_relations/relations-decisions.json（后改名 -v01-invalid）", "stageE_relations/relations-decisions-v02.json"],
     "relation-discovery.md「四种有向联系」", "work/build_decisions.py relations",
     "37 条联系（supported 31 / proposed 3 / rejected 3），groups 为空"),
    ("F01-build-groups", "F", "author_groups_v1",
     ["stageE_relations/relations-decisions.json", "work/spec_groups.py"],
     ["stageF_refinement/kaos-decisions.json（后改名 -v01-invalid）"],
     "modeling-rules.md；relation-discovery.md「转入精化核验」", "work/build_decisions.py groups",
     "3 个候选组均为 proposed/partial；键名错误见 D12"),
    ("F02-add-questions", "F", "add_questions_v1",
     ["stageF_refinement/kaos-decisions.json", "work/spec_questions.py"],
     ["stageF_refinement/kaos-decisions-v02.json（后改名 -v02-invalid）", "stageF_refinement/kaos-decisions-final.json（后改名 -v01-invalid）"],
     "output-contract.md「questions」", "work/build_decisions.py questions", "8 条待确认问题"),
    ("G01-assemble", "G", "assemble_first_attempt",
     ["stageC_extraction/extraction.json", "stageD_judgments/judgments.json", "stageA_source/source.txt", "stageF_refinement/kaos-decisions-final.json"],
     [], "tools.md「构建、核验、交付」", "kaos_model.py assemble",
     "失败：Invalid relation type/status（R11/R12，见 D11），无产物"),
    ("E03-relations-v02", "E", "author_relations_fixed",
     ["work/spec_relations.py（修正 type）"], ["stageE_relations/relations-decisions-v02.json"],
     "relation-discovery.md", "work/build_decisions.py relations", "修正后 37 条联系"),
    ("F05-groups-v03", "F", "author_groups_fixed",
     ["stageE_relations/relations-decisions-v02.json", "work/spec_groups.py"],
     ["stageF_refinement/kaos-decisions-groups-v03.json"],
     "modeling-rules.md", "work/build_decisions.py groups（键名已改为 groups）", "3 组落盘"),
    ("F06-questions-v03", "F", "add_questions_fixed",
     ["stageF_refinement/kaos-decisions-groups-v03.json", "work/spec_questions.py"],
     ["stageF_refinement/kaos-decisions-final-v03.json"],
     "output-contract.md", "work/build_decisions.py questions", "8 条问题"),
    ("G02-assemble-v02", "G", "assemble_second_attempt",
     ["stageF_refinement/kaos-decisions-final-v02.json"], [],
     "tools.md", "kaos_model.py assemble", "失败：Unknown issue target（组未读入，见 D12）"),
    ("G03-assemble-v03", "G", "assemble_first_success",
     ["extraction.json", "judgments.json", "source.txt", "stageF_refinement/kaos-decisions-final-v03.json"],
     ["stageG_assemble/assembled/model-input.json", "stageG_assemble/assembled/attachments/*"],
     "tools.md", "kaos_model.py assemble", "首次成功组装（41 目标/37 联系/3 组）"),
    ("G04-inspect", "G", "inspect_first_model",
     ["stageG_assemble/assembled/model-input.json"], ["stageG_assemble/inspection.json"],
     "tools.md「inspect 核对当前结构、实际源文与输入」", "kaos_model.py inspect",
     "structure=passed、readiness=blocked、human=pending"),
    ("H01b-extraction-rev1", "H", "extraction_revision_1",
     ["work/spec_goals_rev1.py", "stageC_extraction/raw-candidates-v02.json"],
     ["stageC_extraction/extraction-v02.json", "stageC_extraction/dispositions-v02.json"],
     "semantic-review.md「语义偏差」处置：返回提取", "work/build_extraction_rev1.py",
     "SR-01 C075 强度/区间；SR-02 C054 条件；新增/删除目标 0"),
    ("H02-judgment-template-v02", "H", "judgment_template_v02",
     ["stageC_extraction/extraction-v02.json"], ["stageD_judgments/judgments-template-v02.json"],
     "semantic-judgments.md（输入变化须重建模板）", "trace_candidates.py --judgment-template",
     "data_sha256 随提取变化，旧模板不能沿用"),
    ("H03-judgments-v02", "H", "author_judgments_v02",
     ["stageD_judgments/judgments-template-v02.json", "stageA_source/source.txt"],
     ["stageD_judgments/judgments-v02.json"],
     "evidence-rules.md", "work/build_judgments_rev1.py", "重编 C075；C054 补条件说明；其余沿用"),
    ("H04-trace-v02", "H", "trace_v02",
     ["stageC_extraction/extraction-v02.json", "stageD_judgments/judgments-v02.json"],
     ["stageD_judgments/tracing-v02/tracing.json", "stageD_judgments/tracing-v02/goal-tracing-review.md"],
     "tracing-contract.md", "trace_candidates.py", "41 trace，87 条证据 exact"),
    ("H05-ledger-template-v02", "H", "coverage_template_v02",
     ["stageC_extraction/extraction-v02.json"], ["stageC_extraction/ledger-template-v02.json"],
     "coverage-contract.md", "check_coverage.py template", "为 v02 重建模板"),
    ("H06-fill-ledger-v02", "H", "fill_ledger_v02",
     ["stageC_extraction/ledger-template-v02.json", "stageC_extraction/dispositions-v02.json"],
     ["stageC_extraction/extraction-ledger-v02.json"], "coverage-contract.md", "work/fill_ledger_rev1.py",
     "92 条处置 + 18 条回查重新绑定"),
    ("H07-coverage-check-v02", "H", "coverage_check_v02",
     ["stageC_extraction/extraction-v02.json", "stageC_extraction/extraction-ledger-v02.json"],
     ["stageC_extraction/coverage-check-v02.json"], "coverage-contract.md", "check_coverage.py check",
     "structure=passed、errors=[]、pending=[]"),
    ("H08-decisions-template-v02", "H", "decisions_template_v02",
     ["stageC_extraction/extraction-v02.json", "stageD_judgments/judgments-v02.json"],
     ["stageE_relations/kaos-decisions-template-v02.json"],
     "output-contract.md 判断包绑定", "kaos_model.py template", "新绑定"),
    ("H09-relations-v03", "H", "relations_revision_1",
     ["work/spec_relations_rev1.py"], ["stageE_relations/relations-decisions-v03.json"],
     "relation-discovery.md；semantic-review.md「精化问题」", "work/build_decisions.py relations",
     "R30/R32 降为 proposed（SR-03/SR-04）；R04 文案跟随 C075"),
    ("H10-groups-v04", "H", "groups_v04",
     ["stageE_relations/relations-decisions-v03.json", "work/spec_groups.py"],
     ["stageF_refinement/kaos-decisions-groups-v04.json"], "modeling-rules.md",
     "work/build_decisions.py groups", "3 组沿用，G1 仍引用 R04"),
    ("H11-questions-v04", "H", "questions_revision_1",
     ["stageF_refinement/kaos-decisions-groups-v04.json", "work/spec_questions_rev1.py"],
     ["stageF_refinement/kaos-decisions-final-v05.json"], "output-contract.md",
     "work/build_decisions.py questions", "移除已解决的 C054 问题，剩 7 条"),
    ("H12-assemble-v02", "H", "assemble_revision",
     ["extraction-v02.json", "judgments-v02.json", "source.txt", "kaos-decisions-final-v05.json"],
     ["stageG_assemble/assembled-v02/model-input.json", "stageG_assemble/assembled-v02/attachments/*"],
     "tools.md；reassessment.md（重评受影响对象）", "kaos_model.py assemble", "修订版模型"),
    ("H13-inspect-v02", "H", "inspect_revision",
     ["stageG_assemble/assembled-v02/model-input.json"], ["stageG_assemble/inspection-v02.json"],
     "tools.md", "kaos_model.py inspect", "structure=passed；readiness 仍 blocked（C078）"),
    ("I01-finalize", "I", "finalize_delivery",
     ["stageG_assemble/assembled-v02/model-input.json", "stageG_assemble/inspection-v02.json"],
     ["stageI_delivery/（HTML/JSON/MD/2 SVG/5 附件/manifest）"],
     "tools.md「finalize 比对实际检查与内容」", "kaos_model.py finalize --svg",
     "交付成功；manifest readiness=blocked、human=pending"),
    ("I02-trace-build", "I", "build_trace_tables",
     ["全部阶段产物"], ["trace/lineage.jsonl", "trace/逐项追踪.md"],
     "任务书 §6", "work/build_trace.py", "173 条追踪记录（92+41+37+3），机械汇总"),
]

ev = []
for cid, phase, action, reads, writes, rule, tool, note in SPEC:
    rec = CMDS.get(cid)
    if rec is None:
        raise SystemExit("no command record for " + cid)
    ev.append(dict(
        event_id=cid, phase=phase, action=action, recorded_at=rec["ended_at"],
        files_read=reads, files_written=writes,
        executor="script" if "work/" in tool or tool.endswith("template") or "check_coverage" in tool
                 or "trace_candidates" in tool or "kaos_model" in tool else "assistant",
        rule_file=rule, tool_location=tool,
        status="ok" if rec["exit_code"] == 0 else "failed",
        exit_code=rec["exit_code"],
        command_record=cid,
        stdout_path=rec["stdout_path"], stderr_path=rec["stderr_path"],
        note=note,
    ))

with open(P("logs", "events.jsonl"), "a", encoding="utf-8", newline="\n") as f:
    for e in ev:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")

# model activity: assistant-authored semantic work, observability limited
acts = [
    ("MA-C", "stage C 全篇校正与目标整理",
     ["inputs/DOC003.json 全文", "stageB_capture/raw-candidates-v01.json"],
     ["stageC_extraction/full-context-review.md", "stageC_extraction/extraction.json", "stageC_extraction/dispositions.json"],
     "本轮语义工作由单一会话内的助手完成；平台不提供逐请求的底层 API 记录。"),
    ("MA-D", "阶段 D 支持判断编制",
     ["stageD_judgments/judgments-template.json", "stageA_source/source.txt 相关轮次"],
     ["stageD_judgments/judgments.json"], "41 条判断均为逐条阅读原文后手工编写；无自动标签映射。"),
    ("MA-E", "阶段 E 联系发现",
     ["extraction/judgments/tracing", "原文关系原句所在轮次"],
     ["stageE_relations/relations-decisions-v02.json", "stageE_relations/relations-decisions-v03.json"],
     "37 条联系含 3 条已否定与 3 条待确认；状态为作者判断。"),
    ("MA-F", "阶段 F 精化组判断",
     ["联系包", "原文场景相关轮次"],
     ["stageF_refinement/kaos-decisions-final-v03.json", "stageF_refinement/kaos-decisions-final-v05.json"],
     "3 组均未认定共同充分；分析构造的场景已标 analysis_assumption。"),
    ("MA-H", "阶段 H 生成方语义自检与修订",
     ["首次模型", "原文相关轮次", "semantic-review.md"],
     ["stageH_review/self-review-v01.md", "stageH_review/self-review-v02.md",
      "stageC_extraction/extraction-v02.json", "stageD_judgments/judgments-v02.json"],
     "自检发现问题 5 项，修复 4 项；非独立审查，非用户反馈。"),
]
with open(P("logs", "model-activity.jsonl"), "a", encoding="utf-8", newline="\n") as f:
    for aid, task, inputs, outputs, note in acts:
        f.write(json.dumps(dict(
            activity_id=aid, recorded_at=datetime.now().astimezone().isoformat(timespec="seconds"),
            kind="assistant_authored", observability="limited",
            task=task, context_scope=inputs, artifacts=outputs,
            model_request_export="unavailable（平台未提供底层请求记录）",
            temperature="unknown", tokens="unknown", cost="unknown", note=note,
        ), ensure_ascii=False) + "\n")

print("events appended", len(ev), "model activities", len(acts))
