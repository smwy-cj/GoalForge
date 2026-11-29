# -*- coding: utf-8 -*-
"""Stage E/F builder: fill the v2 decision package from an authored spec.

Only mechanical work: resolve each authored quote to a unique position in the
canonical text, assemble contract-shaped objects, refuse duplicate/invalid ids.
Relations are copied as authored; groups come from a second spec (stage F).

Usage (RUN-relative):
  python work/build_decisions.py relations <template.json> <spec_relations.py> <out.json>
  python work/build_decisions.py groups <decisions-with-relations.json> <spec_groups.py> <out.json>
"""
import importlib.util
import json
import os
import sys

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RUN, "work"))
from build_candidates import resolve  # noqa: E402  (deterministic quote -> offsets)


def load_spec(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def locate_quotes(pairs):
    out = []
    for sid, quote in pairs:
        hit = resolve(sid, quote)  # raises on missing/ambiguous
        out.append(dict(source_id=hit["source_id"], quote=hit["quote"],
                        role="basis", start_char=hit["start_char"], end_char=hit["end_char"]))
    return out


TRACING = json.load(open(os.path.join(RUN, "stageD_judgments", "tracing", "tracing.json"), encoding="utf-8"))
EVID = {(e["source_id"], e["start_char"], e["end_char"]): e["evidence_id"]
        for t in TRACING["traces"] for e in t["submitted_evidence"] + t["located_evidence"]}


def locate_evidence_ids(pairs):
    """Scenario checks may only cite already verified goal evidence (E ids)."""
    ids = []
    for sid, quote in pairs:
        hit = resolve(sid, quote)
        key = (hit["source_id"], hit["start_char"], hit["end_char"])
        if key not in EVID:
            raise SystemExit(f"scenario quote not among verified goal evidence: {sid} {quote!r}")
        ids.append(EVID[key])
    return ids


def main():
    mode, src, spec_path, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    base = json.load(open(src, encoding="utf-8"))
    mod = load_spec(spec_path, "spec")

    if mode == "relations":
        entries = mod.R
        seen = set()
        rels = []
        for e in entries:
            if e["rid"] in seen:
                raise SystemExit("duplicate relation id " + e["rid"])
            seen.add(e["rid"])
            if e["src"] == e["tgt"]:
                raise SystemExit("self relation " + e["rid"])
            rels.append(dict(relation_id=e["rid"], source_id=e["src"], target_id=e["tgt"],
                             type=e["type"], status=e["status"], conditions=list(e["conds"]),
                             assumptions=list(e["assumps"]), rationale=e["rationale"],
                             evidence_quotes=locate_quotes(e["quotes"])))
        base["relations"] = rels
    elif mode == "groups":
        entries = mod.G
        seen = set()
        groups = []
        for e in entries:
            if e["gid"] in seen:
                raise SystemExit("duplicate group id " + e["gid"])
            seen.add(e["gid"])
            groups.append(dict(group_id=e["gid"], parent_id=e["parent"], child_ids=list(e["children"]),
                               kind="and", status=e["status"], completeness=e["completeness"],
                               rationale=e["rationale"], assumptions=list(e["assumps"]),
                               evidence_ids=[], relation_ids=list(e["relation_ids"]),
                               checks=[dict(kind=c[0], origin=c[1], scenario=c[2], outcome=c[3],
                                            rationale=c[4], evidence_ids=locate_evidence_ids(c[5]) if len(c) > 5 else [])
                                       for c in e["checks"]],
                               evidence_quotes=locate_quotes(e["quotes"])))
        base["groups"] = groups
    elif mode == "questions":
        base["questions"] = list(mod.Q)
    else:
        raise SystemExit("mode must be relations|groups|questions")

    with open(out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(base, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{out}: relations={len(base.get('relations', []))} groups={len(base.get('groups', []))} "
          f"questions={len(base.get('questions', []))}")


if __name__ == "__main__":
    main()
