#!/usr/bin/env python3
"""耗时与调用数口径复算。

输入：run-index.jsonl + 102 份 attempt-summary.json + repair-log.md + delivery 文件 mtime。
输出：evaluation/analysis/timing-results.json

口径见 README.md 与 logs/timing-and-calls.md。运行：
    python evaluation/analysis/timing.py
"""
import collections
import datetime as dt
import glob
import json
import re
import statistics
from pathlib import Path

EXP = Path(__file__).resolve().parents[2]


def main():
    recs = [json.loads(l) for l in (EXP / "run-index.jsonl").open(encoding="utf-8")]
    cmd_count = 0
    cmd_seconds = 0.0
    wall_seconds = []
    labels = collections.Counter()
    per_task = []
    date_mismatch = []
    for r in recs:
        p = EXP / "main" / r["document_id"] / r["run_id"] / r["attempt_id"] / "attempt-summary.json"
        s = json.loads(p.read_text(encoding="utf-8"))
        c = s["commands"]
        cmd_count += len(c)
        cmd_seconds += sum(x.get("seconds", 0) for x in c)
        labels.update(x["label"] for x in c)
        a = dt.datetime.fromisoformat(s["started_at"])
        b = dt.datetime.fromisoformat(s["finished_at"])
        wall = (b - a).total_seconds()
        wall_seconds.append(wall)
        d = p.parent / "delivery/goal-model.json"
        mtime = dt.datetime.fromtimestamp(d.stat().st_mtime).astimezone()
        if a.date().isoformat() != mtime.date().isoformat():
            date_mismatch.append(r["task_id"])
        per_task.append({"task_id": r["task_id"], "commands": len(c),
                         "command_seconds": round(sum(x.get("seconds", 0) for x in c), 3),
                         "wall_seconds": round(wall, 1),
                         "started_at": s["started_at"], "finished_at": s["finished_at"],
                         "delivery_mtime": mtime.isoformat(timespec="seconds")})

    # 15:01 批量 mtime 窗口
    mt = collections.Counter()
    for p in glob.glob(str(EXP / "main/*/*/attempt-*/delivery/goal-model.json")):
        mt[dt.datetime.fromtimestamp(Path(p).stat().st_mtime).isoformat(timespec="seconds")[:16]] += 1
    batch = sum(v for k, v in mt.items() if k.startswith("2026-11-07T15:01"))

    # repair-log 自述的修复与 harness 调用次数
    logs = list((EXP / "main").glob("*/*/attempt-*/repair-log.md"))
    final_keys = {f"{r['document_id']}/{r['run_id']}/{r['attempt_id']}" for r in recs}
    final_logs, mid_logs = 0, 0
    numbered, total_repairs = 0, 0
    harness_calls_declared = []
    for p in logs:
        q = p.as_posix().split("/main/")[-1].split("/")[:3]
        final_logs += "/".join(q) in final_keys
        mid_logs += "/".join(q) not in final_keys
        t = p.read_text(encoding="utf-8")
        ns = [int(x) for x in re.findall(r"^##\s*修复\s*(\d+)", t, re.M)]
        # 兼容两种日志格式：优先取标题编号的最大值，无标题时退化为正文「修复 N」出现次数
        n = max(ns) if ns else (len(re.findall(r"修复\s*\d+", t)) or None)
        if n:
            numbered += 1
            total_repairs += n
        m = re.search(r"共\s*(\d+)\s*次\s*harness\s*调用[^。]*?其中\s*(\d+)\s*次失败", t)
        if m:
            harness_calls_declared.append({"task_dir": "/".join(q),
                                          "calls": int(m.group(1)), "failed": int(m.group(2))})

    out = {
        "units": {"tasks": len(recs), "attempts_final": len(recs)},
        "script_commands": {"total": cmd_count, "per_task": sorted(set(x["commands"] for x in per_task)),
                            "label_counts": dict(labels)},
        "script_seconds": {"total": round(cmd_seconds, 2),
                           "per_task_min": round(min(x["command_seconds"] for x in per_task), 2),
                           "per_task_max": round(max(x["command_seconds"] for x in per_task), 2),
                           "per_task_mean": round(statistics.mean(x["command_seconds"] for x in per_task), 2)},
        "harness_wall_seconds": {"total": round(sum(wall_seconds), 1),
                                 "per_task_min": round(min(wall_seconds), 1),
                                 "per_task_max": round(max(wall_seconds), 1),
                                 "per_task_mean": round(statistics.mean(wall_seconds), 2)},
        "timestamp_reliability": {
            "started_date_vs_delivery_mtime_date_mismatch": len(date_mismatch),
            "mismatch_task_ids": date_mismatch,
            "delivery_files_in_15_01_batch_window": batch,
            "top_mtime_minutes": [[k, v] for k, v in mt.most_common(6)],
            "note": "order 与 started_at 不单调；文件系统时间不可用于重建执行时序",
        },
        "repair_logs": {"total": len(logs), "in_final_attempt": final_logs,
                        "in_intermediate_attempt": mid_logs,
                        "with_numbered_repair_sections": numbered,
                        "repair_events_in_those_logs": total_repairs,
                        "logs_without_numbered_sections": len(logs) - numbered,
                        "harness_call_counts_declared": harness_calls_declared},
        "unknown": ["模型生成耗时（读原文/逐窗捕获/编制 spec.json/自检）",
                    "逐任务模型调用数、token、温度、费用",
                    "全量 harness 上层调用数与失败数",
                    "39 份无编号 repair-log 的修复次数",
                    "完整任务历时与并行度"],
        "interpretation": "786.5s 左右的脚本时间是 harness 从读取已编制 spec.json 之后开始的 10 条确定性命令耗时，不含任何模型语义生成时间，不能当完整任务成本。",
        "per_task": per_task,
    }
    p = EXP / "evaluation/analysis/timing-results.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("written", p)
    print("  commands", cmd_count, "script seconds", out["script_seconds"]["total"],
          "wall", out["harness_wall_seconds"]["total"])
    print("  timestamp mismatch", len(date_mismatch), "15:01 batch", batch,
          "repair logs", len(logs), "numbered", numbered, "repairs", total_repairs)


if __name__ == "__main__":
    main()
