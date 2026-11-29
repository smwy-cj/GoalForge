#!/usr/bin/env python3
"""Stage B/C builder (assistant-authored, deterministic mechanics only).

What it does:
  - takes an authored spec module (python dict list) whose each entry names a
    source_id + an exact quote,
  - resolves the quote to a unique position inside that segment and converts it
    to canonical-full-text code-point offsets (no semantic inference),
  - refuses quotes that are absent or ambiguous (never guesses a location),
  - derives window_ids as the windows whose source_ids contain the evidence
    segments (so the coverage tool's "evidence inside declared windows" holds),
  - writes contract-shaped JSON.

What it does NOT do: write statements, choose dispositions, merge/split goals,
or invent evidence. Every statement and quote below comes from the spec file
written by the assistant while reading the transcript.
"""
import json
import os
import sys
import importlib.util

RUN = "D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01"
A = os.path.join(RUN, "stageA_source")

SRC = open(os.path.join(A, "source.txt"), encoding="utf-8").read()
SIN = json.load(open(os.path.join(A, "source-input.json"), encoding="utf-8"))
WIN = json.load(open(os.path.join(A, "source-windows.json"), encoding="utf-8"))
SEG = {s["source_id"]: s for s in SIN["segments"]}
SEG_WINDOWS = {}
for w in WIN["windows"]:
    for sid in w["source_ids"]:
        SEG_WINDOWS.setdefault(sid, []).append(w["window_id"])


def resolve(sid, quote):
    seg = SEG[sid]
    text = seg["text"]
    n = text.count(quote)
    if n == 0:
        raise SystemExit(f"QUOTE NOT FOUND in {sid}: {quote!r}")
    if n > 1:
        raise SystemExit(f"QUOTE AMBIGUOUS ({n}x) in {sid}: {quote!r}")
    idx = text.index(quote)
    base = seg["original_locator"]["start_char"]
    start, end = base + idx, base + idx + len(quote)
    assert SRC[start:end] == quote, (sid, quote)
    return {"source_id": sid, "quote": quote, "start_char": start, "end_char": end}


def load_spec(path):
    spec = importlib.util.spec_from_file_location("spec", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CANDIDATES


def build(entries, pass_id):
    out = []
    for e in entries:
        ev = []
        for (sid, quote, role) in e["ev"]:
            item = resolve(sid, quote)
            item["role"] = role
            ev.append(item)
        if not any(x["role"] == "basis" for x in ev):
            raise SystemExit(f'{e["cid"]} has no basis evidence')
        wins = []
        for x in ev:
            for w in SEG_WINDOWS[x["source_id"]]:
                if w not in wins:
                    wins.append(w)
        out.append({
            "candidate_id": e["cid"],
            "statement": e["stmt"],
            "actor": e.get("actor", "Stakeholder"),
            "modality": e["mod"],
            "context": e.get("ctx", []),
            "origin": e["origin"],
            "pass_id": pass_id,
            "window_ids": wins,
            "evidence_candidates": ev,
        })
    return out


def validate_unique(entries):
    ids = [e.get("candidate_id") or e["cid"] for e in entries]
    assert len(ids) == len(set(ids)), "duplicate ids"


def main():
    mode = sys.argv[1]
    if mode == "batch":
        spec_path, out_path, pass_id = sys.argv[2], sys.argv[3], sys.argv[4]
        entries = load_spec(spec_path)
        validate_unique(entries)
        built = build(entries, pass_id)
        doc = {
            "note": "batch increment: candidates captured from one explicit reading batch",
            "pass_id": pass_id,
            "batch_file": os.path.basename(spec_path),
            "count": len(built),
            "source_ids_read": sorted({x["source_id"] for c in built for x in c["evidence_candidates"]}),
            "window_ids_touched": sorted({w for c in built for w in c["window_ids"]}),
            "candidates": built,
        }
        with open(out_path, "x", encoding="utf-8", newline="\n") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"{out_path}: {len(built)} candidates")
    elif mode == "compose":
        out_path = sys.argv[2]
        parts = sys.argv[3:]
        base = {
            "schema_version": "goalforge-extraction-candidates-1",
            "document_id": SIN["document_id"],
            "input_binding": {
                "document_hash": SIN["document_hash"],
                "source_input_sha256": __import__("hashlib").sha256(
                    open(os.path.join(A, "source-input.json"), "rb").read()).hexdigest(),
                "windows_sha256": __import__("hashlib").sha256(
                    open(os.path.join(A, "source-windows.json"), "rb").read()).hexdigest(),
            },
            "candidates": [],
        }
        for p in parts:
            base["candidates"].extend(json.load(open(p, encoding="utf-8"))["candidates"])
        validate_unique(base["candidates"])
        with open(out_path, "x", encoding="utf-8", newline="\n") as f:
            json.dump(base, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"{out_path}: {len(base['candidates'])} candidates composed")
    elif mode == "append":
        base_path, spec_path, out_path, pass_id = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
        base = json.load(open(base_path, encoding="utf-8"))
        entries = load_spec(spec_path)
        validate_unique(entries)
        built = build(entries, pass_id)
        existing = {c["candidate_id"] for c in base["candidates"]}
        for b in built:
            if b["candidate_id"] in existing:
                raise SystemExit("duplicate candidate id " + b["candidate_id"])
        base["candidates"].extend(built)
        with open(out_path, "x", encoding="utf-8", newline="\n") as f:
            json.dump(base, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"{out_path}: {len(base['candidates'])} candidates (+{len(built)} pass {pass_id})")
    else:
        raise SystemExit("mode must be batch|compose|append")


if __name__ == "__main__":
    main()
