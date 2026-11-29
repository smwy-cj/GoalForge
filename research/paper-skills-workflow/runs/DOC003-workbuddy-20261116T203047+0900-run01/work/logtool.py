#!/usr/bin/env python3
"""RUN-local logging helper (assistant-authored auxiliary script).

Purpose (does NOT make semantic decisions, does NOT modify any skill file):
  - run  : execute one shell command, capture stdout/stderr into logs/cmd/, append a record
           to logs/commands.jsonl (start/end UTC+local, exit code, output paths).
  - ev   : append one record to logs/events.jsonl.
  - ma   : append one record to logs/model-activity.jsonl.
  - sha  : print sha256 of files as JSON.
  - manifest : build versions/manifest.json for copied inputs and frozen skills.

All timestamps come from the real clock at call time. No retro-dating is possible
through this tool: it always uses datetime.now().
"""
import argparse, hashlib, json, os, subprocess, sys
from datetime import datetime

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = "D:/Desktop/summer_pro/GoalForge/GoalForge"


def now():
    d = datetime.now().astimezone()
    return d.isoformat(timespec="seconds")


def append_jsonl(path, rec):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(p):
    try:
        return os.path.relpath(os.path.abspath(p), RUN).replace("\\", "/")
    except Exception:
        return p


def cmd_run(args):
    """Execute argv (no shell) so no extra interpreter is spawned.

    argv is a JSON array. Using argv avoids nested `bash -lc`, which the host
    sandbox blocked (wsl.exe on program blacklist) - see logs/deviations.md D01.
    """
    cid, cwd, note = args.cid, args.cwd, args.note
    argv = json.loads(args.argv)
    outdir = os.path.join(RUN, "logs", "cmd")
    os.makedirs(outdir, exist_ok=True)
    out_p = os.path.join(outdir, cid + ".stdout.txt")
    err_p = os.path.join(outdir, cid + ".stderr.txt")
    t0 = now()
    with open(out_p, "wb") as fo, open(err_p, "wb") as fe:
        proc = subprocess.run(argv, cwd=cwd or PROJECT, stdout=fo, stderr=fe)
    t1 = now()
    rec = {
        "command_id": cid,
        "recorded_at": t1,
        "started_at": t0,
        "ended_at": t1,
        "cwd": cwd or PROJECT,
        "command_argv": argv,
        "command": " ".join(argv),
        "exit_code": proc.returncode,
        "stdout_path": rel(out_p),
        "stderr_path": rel(err_p),
        "note": note,
        "executor": "assistant (python subprocess, no shell)",
    }
    append_jsonl(os.path.join(RUN, "logs", "commands.jsonl"), rec)
    sys.stdout.write(open(out_p, encoding="utf-8", errors="replace").read())
    err = open(err_p, encoding="utf-8", errors="replace").read()
    if err.strip():
        sys.stderr.write("--- STDERR ---\n" + err)
    sys.exit(proc.returncode)


def cmd_ev(args):
    rec = json.loads(args.json)
    rec.setdefault("recorded_at", now())
    append_jsonl(os.path.join(RUN, "logs", "events.jsonl"), rec)
    print("ok")


def cmd_ma(args):
    rec = json.loads(args.json)
    rec.setdefault("recorded_at", now())
    append_jsonl(os.path.join(RUN, "logs", "model-activity.jsonl"), rec)
    print("ok")


def cmd_sha(args):
    print(json.dumps({p: sha256(p) for p in args.paths}, ensure_ascii=False, indent=2))


def cmd_manifest(args):
    entries = []
    pairs = json.loads(args.pairs)
    for orig, cp in pairs:
        entries.append({
            "original_path": orig,
            "copy_path": rel(cp),
            "copy_abspath": os.path.abspath(cp).replace("\\", "/"),
            "sha256": sha256(orig),
            "sha256_copy": sha256(cp),
            "identical": sha256(orig) == sha256(cp),
            "size_bytes": os.path.getsize(orig),
        })
    doc = {
        "generated_at": now(),
        "generator": "work/logtool.py manifest",
        "run": os.path.abspath(RUN).replace("\\", "/"),
        "entries": entries,
    }
    p = os.path.join(RUN, "versions", "manifest.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    print(p, len(entries))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)

    r = sub.add_parser("run"); r.add_argument("--cid", required=True)
    r.add_argument("--argv", required=True, help="JSON array of argv, executed without shell")
    r.add_argument("--cwd", default=PROJECT)
    r.add_argument("--note", default="")
    r.set_defaults(func=cmd_run)

    e = sub.add_parser("ev"); e.add_argument("json"); e.set_defaults(func=cmd_ev)
    m = sub.add_parser("ma"); m.add_argument("json"); m.set_defaults(func=cmd_ma)
    s = sub.add_parser("sha"); s.add_argument("paths", nargs="+"); s.set_defaults(func=cmd_sha)
    f = sub.add_parser("manifest"); f.add_argument("--pairs", required=True); f.set_defaults(func=cmd_manifest)
    a = ap.parse_args()
    a.func(a)
