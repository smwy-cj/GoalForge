#!/usr/bin/env python3
"""参考目标匹配 / 语义评估校准复算。

只用标准库。输入：
  datasets/processed/goalforge-v1/upstream_reference/original_annotations.jsonl
  datasets/baselines/paper-study1/study1/data1/sampled-goals.json
  evaluation/eval-input.json（34 篇参考池 + 1901 条生成目标）
  evaluation/semantic-B.json（8 篇独立语义判定，可能为部分完成）
输出：evaluation/analysis/reference-match-results.json

口径见同目录 README.md。运行：python evaluation/analysis/reference_match.py
"""
import collections
import json
import math
import re
import statistics
from pathlib import Path

EXP = Path(__file__).resolve().parents[2]
ROOT = EXP.parents[2]  # 仓库根（extra/runs/<exp> -> 仓库根）
STOP = set(
    "a an the to of in on for with and or be is are as at by from that this it its "
    "their his her our your my we i they he she them us me do does did have has had "
    "can could should would may might will into onto via using use used while when "
    "after before during about over under more less most some any all not no than then "
    "also only both each other such so if but system should user users able make get "
    "provide allow enable ensure".split()
)


def stem(w):
    for suf in ("ing", "edly", "ies", "ed", "es", "s", "ly", "tion", "ment", "ness"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[:-len(suf)]
    return w


def feat(s):
    w = [stem(x) for x in re.findall(r"[a-z0-9]+", s.lower()) if x not in STOP and len(x) > 1]
    c = collections.Counter(w)
    for a, b in zip(w, w[1:]):
        c["B_" + a + "_" + b] += 1
    return c


def build_pool():
    """从两份原始参考重建参考池，并与 eval-input.json 核对。"""
    up = {}
    p = ROOT / "datasets/processed/goalforge-v1/upstream_reference/original_annotations.jsonl"
    for line in p.open(encoding="utf-8"):
        r = json.loads(line)
        head = (r["actions"] or "").split("Actions:")[0]
        up[r["document_id"]] = [x.strip()[1:].strip() for x in head.splitlines() if x.strip().startswith("*")]
    paper = {"DOC" + k.zfill(3): v for k, v in json.loads(
        (ROOT / "datasets/baselines/paper-study1/study1/data1/sampled-goals.json").read_text(encoding="utf-8")
    ).items()}
    pool = collections.defaultdict(list)
    for d, v in up.items():
        pool[d] += [("upstream", x) for x in v]
    for d, v in paper.items():
        pool[d] += [("paper", x) for x in v]
    out = {}
    for d, v in pool.items():
        seen, rows = set(), []
        for src, s in v:
            norm = " ".join(re.findall(r"[a-z0-9]+", s.lower()))
            if norm and norm not in seen:
                seen.add(norm)
                rows.append({"id": "R" + str(len(rows) + 1).zfill(2), "source": src, "statement": s})
        out[d] = rows
    return out


def main():
    inp = json.loads((EXP / "evaluation/eval-input.json").read_text(encoding="utf-8"))
    pool = build_pool()
    mismatch = {d: (len(pool.get(d, [])), len(inp[d]["reference"])) for d in inp
                if len(pool.get(d, [])) != len(inp[d]["reference"])}
    # 以 eval-input.json 为权威（已去重且冻结）
    refs = {d: v["reference"] for d, v in inp.items()}
    runs = {d: v["runs"] for d, v in inp.items()}
    allstr = [x["statement"] for v in refs.values() for x in v] + \
             [g["statement"] for v in runs.values() for r in v.values() for g in r]
    df = collections.Counter()
    for s in set(allstr):
        for k in feat(s):
            df[k] += 1
    N = len(set(allstr))

    def vec(s):
        c = feat(s)
        v = {k: (1 + math.log(n)) * math.log(N / (1 + df[k])) for k, n in c.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        return {k: x / norm for k, x in v.items()}

    def cos(a, b):
        return sum(x * b.get(k, 0) for k, x in a.items())

    RV = {d: [(x["id"], vec(x["statement"])) for x in v] for d, v in refs.items()}
    GV = {d: {k: [(g["id"], vec(g["statement"])) for g in v] for k, v in rs.items()}
          for d, rs in runs.items()}
    TH = 0.2
    auto = {}
    for d in refs:
        auto[d] = [sum(1 for _, rv in RV[d]
                       if max((cos(rv, gv) for _, gv in GV[d][k]), default=0) >= TH) / len(RV[d])
                   for k in ("run01", "run02", "run03")]

    semp = EXP / "evaluation/semantic-B.json"
    sem = json.loads(semp.read_text(encoding="utf-8")) if semp.exists() else {}
    llm_by_run, partial_by_run = [0, 0, 0], [0, 0, 0]
    llm_total = 0
    stable = unstable = never = ref_issue = 0
    extras_kind = collections.Counter()
    extras_by_run = collections.Counter()
    for d, v in sem.items():
        n = len(v["reference"])
        llm_total += n
        for k in range(3):
            llm_by_run[k] += sum(1 for x in v["reference"] if x["coverage"][k] >= 2)
            partial_by_run[k] += sum(1 for x in v["reference"] if x["coverage"][k] == 1)
        for x in v["reference"]:
            stable += all(y == 2 for y in x["coverage"])
            never += all(y == 0 for y in x["coverage"])
            unstable += len(set(x["coverage"])) > 1
            ref_issue += bool(x.get("reference_issue"))
        for k in ("run01", "run02", "run03"):
            extras_by_run[k] += len(v["extras"].get(k, []))
            for x in v["extras"].get(k, []):
                extras_kind[x["kind"]] += 1

    n_sem = llm_total * 3
    a_sem = statistics.mean(statistics.mean(auto[d]) for d in sem) if sem else None
    llm_rate = sum(llm_by_run) / n_sem if n_sem else None
    calib = llm_rate / a_sem if a_sem else None
    all_auto = statistics.mean(statistics.mean(v) for v in auto.values())
    xs = [len(runs[d][k]) for d in sem for k in ("run01", "run02", "run03")]
    ys = [len(v["extras"].get(k, [])) for v in sem.values() for k in ("run01", "run02", "run03")]
    pearson = None
    if xs and ys:
        mx, my = statistics.mean(xs), statistics.mean(ys)
        den = (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** .5
        pearson = round(sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / den, 4) if den else None

    out = {
        "method": {
            "reference_pool": "upstream actions.Goals (30 docs) + paper sampled-goals (34 docs), dedup by normalized words",
            "authority": "evaluation/eval-input.json（冻结）；本脚本从原始文件重建并核对条数",
            "automatic": "TF-IDF over stemmed unigram+bigram, cosine, reference->best generated goal, threshold 0.2",
            "coverage_definition": "每条参考目标在每次 run 中是否存在 cos>=0.2 的生成目标；是内容对应数量，不是 precision/recall",
            "llm_judgement": "semantic-B.json: coverage 2=同一意图 / 1=部分重叠 / 0=无对应；仅 8 篇，会话中断后未补全",
        },
        "counts": {
            "documents": len(refs), "runs": len(refs) * 3,
            "reference_items": sum(len(v) for v in refs.values()),
            "reference_upstream": sum(1 for v in refs.values() for x in v if x["source"] == "upstream"),
            "reference_paper": sum(1 for v in refs.values() for x in v if x["source"] == "paper"),
            "generated_goals": sum(len(g) for v in runs.values() for g in v.values()),
            "llm_judged_documents": len(sem), "llm_judged_reference_items": llm_total,
            "pool_rebuild_mismatch": mismatch,
        },
        "automatic_coverage": {
            "per_run_mean_all_34": [round(statistics.mean(auto[d][k] for d in auto), 4) for k in range(3)],
            "mean_all_34": round(all_auto, 4),
            "mean_8_judged_docs": round(a_sem, 4) if a_sem else None,
            "mean_26_unjudged_docs": round(statistics.mean(statistics.mean(auto[d]) for d in auto if d not in sem), 4) if sem else None,
            "per_document": {d: [round(x, 4) for x in v] for d, v in auto.items()},
        },
        "llm_judgement": {
            "explicit_by_run": [round(x / llm_total, 4) for x in llm_by_run] if llm_total else None,
            "partial_by_run": [round(x / llm_total, 4) for x in partial_by_run] if llm_total else None,
            "explicit_rate_mean": round(llm_rate, 4) if llm_rate else None,
            "stable_all_3": stable, "never_covered": never, "unstable": unstable,
            "reference_issue": ref_issue,
            "extras_total": sum(extras_kind.values()), "extras_by_kind": dict(extras_kind),
            "extras_by_run": dict(extras_by_run),
            "goal_count_vs_extras_pearson": pearson,
        },
        "calibration": {
            "underestimate_factor": round(calib, 4) if calib else None,
            "extrapolated_semantic_coverage_all_34_ROUGH": round(all_auto * calib, 4) if calib else None,
            "caveat": "外推仅作粗估：8 篇已判定文档的自动覆盖率高于其余 26 篇，样本偏乐观",
        },
        "status": "PARTIAL — 26/34 文档无独立语义判定，只有自动词面下界",
    }
    p = EXP / "evaluation/analysis/reference-match-results.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("written", p)
    for k in ("counts", "calibration"):
        print(" ", k, json.dumps(out[k], ensure_ascii=False)[:400])
    print("  automatic mean_all_34", out["automatic_coverage"]["mean_all_34"],
          "llm explicit", out["llm_judgement"]["explicit_rate_mean"])


if __name__ == "__main__":
    main()
