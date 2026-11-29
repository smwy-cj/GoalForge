#!/usr/bin/env python3
"""人工确认子集（3 篇）计数复算。

输入：evaluation/analysis/human-gold-mapping.json（人工判定表与人工 goal-id 映射，落盘补录）
      datasets/processed/goalforge-v1/development_reference/pairs.jsonl
      102 份 goal-model.json（按 run-index.jsonl 的真实 attempt）
输出：evaluation/analysis/gold-compare-results.json

注意：人工语义判定本身不可复算，本脚本只复算「给定判定表后的计数」与「给定映射后的关系对照」。
运行：python evaluation/analysis/gold_compare.py
"""
import collections
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[2]
ROOT = EXP.parents[2]
HERE = Path(__file__).resolve().parent


def main():
    cfg = json.loads((HERE / "human-gold-mapping.json").read_text(encoding="utf-8"))
    gold = cfg["strict_gold_judgement"]
    mapping = cfg["goal_id_mapping"]
    units = collections.Counter()
    for d, v in gold.items():
        for g, cov in v.items():
            for x in cov:
                units[x] += 1
    strict = {
        "documents": len(gold),
        "explicit_goals": sum(len(v) for v in gold.values()),
        "goal_run_units": sum(units.values()),
        "exact": units[2], "partial": units[1], "missing": units[0],
        "exact_rate": round(units[2] / sum(units.values()), 4),
        "at_least_partial_rate": round((units[2] + units[1]) / sum(units.values()), 4),
    }

    idx = {json.loads(l)["task_id"]: json.loads(l)
           for l in (EXP / "run-index.jsonl").open(encoding="utf-8")}

    def model(d, run):
        r = idx[f"{d}-{run}"]
        return json.loads((EXP / "main" / d / run / r["attempt_id"] / "delivery/goal-model.json").read_text(encoding="utf-8"))

    pairs = [json.loads(l) for l in (ROOT / "datasets/processed/goalforge-v1/development_reference/pairs.jsonl").open(encoding="utf-8")]
    summary = collections.Counter()
    detail = collections.defaultdict(list)
    for d in cfg["documents"]:
        for run in ("run01", "run02", "run03"):
            m = model(d, run)
            E = {(x["source_id"], x["target_id"], x["type"]) for x in m.get("relations", [])}
            mp = mapping[d][run]

            def edge(a, b):
                if not a or not b or a == b:
                    return None
                return next((t for s, t, ty in E if {s, t} == {a, b} for t in [ty]), None)

            for p in pairs:
                if p["document_id"] != d:
                    continue
                a = mp.get(p["a"].split("-")[-1])
                b = mp.get(p["b"].split("-")[-1])
                t = edge(a, b)
                lab = p["label"]
                if a is None or b is None:
                    summary[(lab, "unmapped")] += 1
                elif a == b:
                    summary[(lab, "merged")] += 1
                elif t is None:
                    summary[(lab, "no_edge")] += 1
                else:
                    summary[(lab, "edge_" + t)] += 1
                if lab == "A为父B为子":
                    detail[d].append((run, p["pair_id"], a, b, t))

    flat = {f"{k[0]}|{k[1]}": v for k, v in sorted(summary.items())}
    parent_child = {"cases": sum(v for k, v in flat.items() if k.startswith("A为父B为子|")),
                    "unmapped": flat.get("A为父B为子|unmapped", 0),
                    "merged": flat.get("A为父B为子|merged", 0),
                    "any_edge": sum(v for k, v in flat.items() if k.startswith("A为父B为子|edge_")),
                    "refinement_type_edge": sum(flat.get("A为父B为子|edge_" + t, 0)
                                                for t in ("specialization", "operationalization"))}
    parent_child["no_edge"] = parent_child["cases"] - parent_child["unmapped"] - parent_child["merged"] - parent_child["any_edge"]
    no_rel_keys = [k for k in flat if k.startswith("无关系|")]
    no_relation = {"cases": sum(flat[k] for k in no_rel_keys),
                   "no_edge": flat.get("无关系|no_edge", 0),
                   "false_edge": sum(v for k, v in flat.items() if k.startswith("无关系|edge_")),
                   "unmapped": flat.get("无关系|unmapped", 0),
                   "merged": flat.get("无关系|merged", 0)}
    no_relation["false_positive_rate_on_mappable"] = round(
        no_relation["false_edge"] / max(no_relation["cases"] - no_relation["unmapped"] - no_relation["merged"], 1), 4)

    out = {
        "method": "给定人工判定表后的计数复算；判定本身不可复算",
        "strict_gold": strict,
        "relations_vs_human": {
            "pairs": len(pairs), "runs": 3,
            "pair_run_units": sum(1 for p in pairs for _ in range(3) if p["document_id"] in mapping),
            "parent_child": parent_child, "no_relation": no_relation,
            "full_summary": flat,
            "parent_child_detail": {d: [[str(y) if y is not None else None for y in x] for x in v] for d, v in detail.items()},
        },
        "known_findings": {
            "DOC023-G04": "『让简历被招聘者看到』三次均未成为独立目标",
            "DOC010-G01": "天气辅助规划的上位目标三次未单列",
            "DOC031-run02": "把人工确认的显式目标标成 insufficient",
        },
    }
    p = HERE / "gold-compare-results.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("written", p)
    print("  strict gold", json.dumps(strict, ensure_ascii=False))
    print("  parent_child", parent_child, "no_relation", no_relation)
    print("  full summary keys", len(flat))


if __name__ == "__main__":
    main()
