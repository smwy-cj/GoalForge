#!/usr/bin/env python3
"""跨 run 一致性复算（GoalForge workbuddy-newskills-20261103-0015）。

只用标准库。输入：run-index.jsonl + 102 份 delivery/goal-model.json。
输出：evaluation/analysis/consistency-results.json

口径见同目录 README.md。运行：
    python evaluation/analysis/consistency.py
    python evaluation/analysis/consistency.py --threshold 0.25
"""
import argparse
import collections
import itertools
import json
import re
import statistics
from pathlib import Path

EXP = Path(__file__).resolve().parents[2]
STOP = set(
    "a an the to of in on for with and or be is are as at by from that this it its "
    "their his her our your my we i they he she them us me do does did have has had "
    "can could should would may might will into onto via using use used while when "
    "after before during about over under more less most some any all not no than then "
    "also only both each other such so if but".split()
)


def toks(s):
    w = re.findall(r"[a-z0-9]+", (s or "").lower())
    return set(x[:-1] if len(x) > 4 and x.endswith("s") else x
               for x in w if x not in STOP and len(x) > 1)


def sim(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def greedy(A, B, th):
    pairs = sorted(((sim(a["t"], b["t"]), i, j)
                    for i, a in enumerate(A) for j, b in enumerate(B)
                    if sim(a["t"], b["t"]) >= th), reverse=True)
    ua, ub, out = set(), set(), []
    for s, i, j in pairs:
        if i not in ua and j not in ub:
            ua.add(i)
            ub.add(j)
            out.append((i, j, s))
    return out


def load():
    """返回 {doc: {run: {'goals','rels','model'}}}，按索引里的真实 attempt 读取。"""
    docs = collections.defaultdict(dict)
    for line in (EXP / "run-index.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        p = EXP / "main" / r["document_id"] / r["run_id"] / r["attempt_id"] / "delivery" / "goal-model.json"
        m = json.loads(p.read_text(encoding="utf-8"))
        ev = {e["evidence_id"]: e["source_id"].split(":")[-1] for e in m.get("evidence_index", [])}
        docs[r["document_id"]][r["run_id"]] = {
            "model": m,
            "goals": [{"t": toks(g["statement"]), "s": g["statement"],
                       "l": g["support"]["label"], "id": g["goal_id"],
                       "ev": {ev[e] for e in g.get("evidence_ids", []) if e in ev},
                       "w": len(g["statement"].split())} for g in m["goals"]],
            "rels": [(x["source_id"], x["target_id"], x["type"]) for x in m.get("relations", [])],
        }
    return docs


def cluster(G, ps):
    """三次运行之间按贪心匹配建连通分量，返回 cid 映射与每簇覆盖的 run 数。"""
    off = [0, len(G[0]), len(G[0]) + len(G[1])]
    parent = list(range(sum(len(x) for x in G)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def uni(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for (i, j), prs in ps.items():
        for a, b, _ in prs:
            uni(off[i] + a, off[j] + b)
    cid = {x: find(x) for x in range(len(parent))}
    comp = collections.defaultdict(list)
    for i in range(len(parent)):
        comp[find(i)].append(i)
    lab = {c: len({next(k for k in range(3) if off[k] <= x < off[k] + len(G[k])) for x in mem})
           for c, mem in comp.items()}
    return off, cid, lab


def run(th):
    docs = load()
    per_doc, all_pairs, ev_jac, ev_any, label_dis, label_tot = [], [], [], [], 0, 0
    single_by_label = collections.Counter()
    labels_all = collections.Counter()
    relation_type_combo = collections.Counter()
    shared_endpoint = agree_endpoint = 0
    core_total, union_total, goal_total = 0, 0, 0
    triple_relation_total, relation_run_total = 0, 0

    for d, runs in sorted(docs.items()):
        ks = sorted(runs)
        G = [runs[k]["goals"] for k in ks]
        ps = {(i, j): greedy(G[i], G[j], th) for i, j in itertools.combinations(range(3), 2)}
        off, cid, lab = cluster(G, ps)
        n = [len(x) for x in G]
        gj = statistics.mean(len(p) / (n[i] + n[j] - len(p)) for (i, j), p in ps.items())

        # 证据出处重合（同一匹配目标对引用同一 turn）
        for (i, j), prs in ps.items():
            for a, b, _ in prs:
                ea, eb = G[i][a]["ev"], G[j][b]["ev"]
                if ea and eb:
                    ev_jac.append(len(ea & eb) / len(ea | eb))
                    ev_any.append(bool(ea & eb))
                label_tot += 1
                if G[i][a]["l"] != G[j][b]["l"]:
                    label_dis += 1
                    all_pairs.append((ks[i], ks[j], G[i][a]["l"], G[j][b]["l"]))

        # 标签与单次独有目标
        for k in range(3):
            for idx, g in enumerate(G[k]):
                labels_all[g["l"]] += 1
                if lab[cid[off[k] + idx]] == 1:
                    single_by_label[g["l"]] += 1
        core = sum(1 for v in lab.values() if v == 3)
        core_total += core
        union_total += sum(n)
        goal_total += sum(n)

        # 关系按目标簇对齐后比较（含 type / 不含 type）
        R, Rt, Rnt = [], [], []
        for k in range(3):
            idmap = {g["id"]: cid[off[k] + i] for i, g in enumerate(G[k])}
            S, Snt, T = set(), set(), {}
            for s, t, ty in runs[ks[k]]["rels"]:
                a, b = idmap.get(s), idmap.get(t)
                if a is not None and b is not None:
                    key = (min(a, b), max(a, b))
                    S.add(key + (ty,))
                    Snt.add(key)
                    T[key] = ty
            R.append(S)
            Rnt.append(Snt)
            Rt.append(T)
        rj = statistics.mean(len(R[i] & R[j]) / len(R[i] | R[j]) if (R[i] | R[j]) else 1.0
                             for i, j in itertools.combinations(range(3), 2))
        rj_nt = statistics.mean(len(Rnt[i] & Rnt[j]) / len(Rnt[i] | Rnt[j]) if (Rnt[i] | Rnt[j]) else 1.0
                                for i, j in itertools.combinations(range(3), 2))
        triple_relation_total += len(R[0] & R[1] & R[2])
        relation_run_total += sum(len(x) for x in R)
        for i, j in itertools.combinations(range(3), 2):
            for key in set(Rt[i]) & set(Rt[j]):
                shared_endpoint += 1
                agree_endpoint += Rt[i][key] == Rt[j][key]
                if Rt[i][key] != Rt[j][key]:
                    relation_type_combo[tuple(sorted([Rt[i][key], Rt[j][key]]))] += 1
        per_doc.append({
            "document_id": d, "goals_by_run": n,
            "relations_by_run": [len(x) for x in R],
            "goal_jaccard": round(gj, 4), "relation_jaccard_with_type": round(rj, 4),
            "relation_jaccard_endpoints_only": round(rj_nt, 4),
            "three_run_core_goal_clusters": core,
            "mean_statement_words": [round(statistics.mean(g["w"] for g in x), 1) for x in G],
        })

    result = {
        "threshold": th,
        "inputs": {"documents": len(docs), "runs": sum(len(v) for v in docs.values()),
                   "goals": goal_total, "relations": sum(len(r["rels"]) for v in docs.values() for r in v.values())},
        "goal_set_jaccard_mean": round(statistics.mean(x["goal_jaccard"] for x in per_doc), 4),
        "goal_set_jaccard_median": round(statistics.median(x["goal_jaccard"] for x in per_doc), 4),
        "relation_jaccard_with_type_mean": round(statistics.mean(x["relation_jaccard_with_type"] for x in per_doc), 4),
        "relation_jaccard_endpoints_only_mean": round(statistics.mean(x["relation_jaccard_endpoints_only"] for x in per_doc), 4),
        "three_run_core_clusters": core_total,
        "core_clusters_over_mean_goals_per_run": round(core_total / (union_total / 3), 4),
        "single_run_only_goals": sum(single_by_label.values()),
        "single_run_only_rate": round(sum(single_by_label.values()) / goal_total, 4),
        "single_run_only_by_label": dict(single_by_label),
        "labels_all": dict(labels_all),
        "single_run_only_rate_by_label": {k: round(single_by_label[k] / v, 4) for k, v in labels_all.items()},
        "matched_goal_pairs": label_tot,
        "label_disagreements": label_dis,
        "label_disagreement_rate": round(label_dis / label_tot, 4) if label_tot else None,
        "label_disagreement_pairs": [tuple(map(str, x)) for x in all_pairs[:20]],
        "evidence_turn_overlap_pairs": len(ev_jac),
        "evidence_turn_overlap_jaccard_mean": round(statistics.mean(ev_jac), 4) if ev_jac else None,
        "evidence_turn_overlap_jaccard_median": round(statistics.median(ev_jac), 4) if ev_jac else None,
        "evidence_share_at_least_one_turn": round(sum(ev_any) / len(ev_any), 4) if ev_any else None,
        "shared_endpoint_pairs": shared_endpoint,
        "shared_endpoint_type_agreement_rate": round(agree_endpoint / shared_endpoint, 4) if shared_endpoint else None,
        "shared_endpoint_type_disagreement_top": [[list(k), v] for k, v in relation_type_combo.most_common(6)],
        "three_run_reproduced_relations": triple_relation_total,
        "relations_counted_across_runs": relation_run_total,
        "per_document": per_doc,
    }
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=float, default=0.35)
    ap.add_argument("--out", default=str(EXP / "evaluation" / "analysis" / "consistency-results.json"))
    a = ap.parse_args()
    r = run(a.threshold)
    # 阈值敏感性（固定在同一份数据上换阈值）
    if a.threshold == 0.35:
        r["threshold_sensitivity"] = {str(t): {
            "goal_jaccard_mean": run(t)["goal_set_jaccard_mean"],
            "relation_jaccard_with_type_mean": run(t)["relation_jaccard_with_type_mean"],
        } for t in (0.25, 0.5)}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("written", a.out)
    for k in ("goal_set_jaccard_mean", "relation_jaccard_with_type_mean",
              "relation_jaccard_endpoints_only_mean", "evidence_turn_overlap_jaccard_mean",
              "label_disagreement_rate", "single_run_only_rate", "three_run_reproduced_relations"):
        print(f"  {k:45s} {r[k]}")


if __name__ == "__main__":
    main()
