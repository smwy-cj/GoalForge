#!/usr/bin/env python3
"""Stage A verification (assistant-authored, deterministic only).

Checks, with no semantic judgement:
  - source.txt sha256 equals document_hash declared in source-input.json
  - every segment text equals source.txt[start_char:end_char] (Unicode code points)
  - every segment speaker/source_id preserved from the input JSON turns
  - every window text equals source.txt[start_char:end_char]
  - window coverage: all segments appear, order preserved, stride as declared,
    last window reaches end of text
Writes stageA_source/stageA-verification.json
"""
import json, hashlib, sys, os

RUN = "D:/Desktop/summer_pro/GoalForge/GoalForge/research1/paper-skills-workflow/runs/DOC003-workbuddy-20261116T203047+0900-run01"
A = os.path.join(RUN, "stageA_source")
inp = os.path.join(RUN, "inputs")

src_bytes = open(os.path.join(A, "source.txt"), "rb").read()
src = src_bytes.decode("utf-8")
sin = json.load(open(os.path.join(A, "source-input.json"), encoding="utf-8"))
win = json.load(open(os.path.join(A, "source-windows.json"), encoding="utf-8"))
orig = json.load(open(os.path.join(inp, "DOC003.json"), encoding="utf-8"))

res = {"checks": [], "ok": True}


def chk(name, ok, detail=""):
    res["checks"].append({"check": name, "ok": bool(ok), "detail": detail})
    if not ok:
        res["ok"] = False


h = hashlib.sha256(src_bytes).hexdigest()
declared = sin.get("document_hash") or sin.get("document", {}).get("document_hash")
chk("source.txt sha256 == declared document_hash", h == declared, f"{h} vs {declared}")
chk("source.txt sha256 == original DOC003.txt sha256",
    h == hashlib.sha256(open(os.path.join(inp, "DOC003.txt"), "rb").read()).hexdigest())
chk("declared hash == DOC003.json document_hash", declared == orig["document_hash"])

segs = sin.get("segments", [])
chk("segment count == 163 turns", len(segs) == 163, str(len(segs)))

bad_off, bad_speaker, bad_id = [], [], []
for s in segs:
    loc = s["original_locator"]
    if src[loc["start_char"]:loc["end_char"]] != s["text"]:
        bad_off.append(s["source_id"])
chk("every segment text == source slice (global offsets from original_locator)",
    not bad_off, ",".join(bad_off[:5]))

for s, t in zip(segs, orig["turns"]):
    if s.get("speaker") != t.get("speaker"):
        bad_speaker.append(s["source_id"])
    if s["source_id"] != t["source_id"]:
        bad_id.append((s["source_id"], t["source_id"]))
chk("speaker preserved vs original turns", not bad_speaker, ",".join(bad_speaker[:5]))
chk("source_id preserved vs original turns", not bad_id, str(bad_id[:3]))

means = set(s.get("recognition_status") for s in segs)
chk("recognition_status value(s)", means <= {"native_text", "ocr_unverified",
                                            "transcript_unverified", "human_verified"}, str(means))

wins = win["windows"]
chk("window params size=4 stride=2 unit=turn",
    win["parameters"]["size"] == 4 and win["parameters"]["stride"] == 2
    and win["parameters"]["unit"] == "turn", json.dumps(win["parameters"]))

bad_w = []
for w in wins:
    if src[w["start_char"]:w["end_char"]] != w["text"]:
        bad_w.append(w["window_id"])
chk("every window text == source slice", not bad_w, ",".join(bad_w[:5]))

# coverage / order / stride
starts = [w["start_char"] for w in wins]
chk("windows sorted and non-overlapping-free stride respected",
    starts == sorted(starts) and all(starts[i + 1] > starts[i] for i in range(len(starts) - 1)))
seen = []
for w in wins:
    seen.extend(w["source_ids"])
chk("all segments covered by windows", set(seen) == set(s["source_id"] for s in segs),
    f"{len(set(seen))} of {len(segs)}")
firsts = [w["source_ids"][0] for w in wins]
chk("first window starts at T000", firsts[0] == segs[0]["source_id"], firsts[0])
tail = src[wins[-1]["end_char"]:]
chk("last window reaches end of text (only trailing whitespace may remain)",
    wins[-1]["end_char"] == len(src) or tail.strip() == "",
    f'last_end={wins[-1]["end_char"]} len={len(src)} tail={tail!r}')
chk("no pure-duplicate trailing window", wins[-1]["source_ids"] != wins[-2]["source_ids"],
    f'{wins[-1]["source_ids"]} / {wins[-2]["source_ids"]}')
chk("window count == expected ceil((163-4)/2)+1 = 81", len(wins) == 81, str(len(wins)))

# segment-level window offsets inside the window
bad_win_off = []
wlen = 0
for w in wins:
    wlen = w["end_char"] - w["start_char"]
    for seg in w["segments"]:
        # window_start_char/window_end_char are window-relative (see source-windows.json)
        if not (0 <= seg["window_start_char"] <= seg["window_end_char"] <= wlen):
            bad_win_off.append((w["window_id"], seg["source_id"], "range"))
        if seg["window_end_char"] - seg["window_start_char"] != seg["end_char"] - seg["start_char"]:
            bad_win_off.append((w["window_id"], seg["source_id"], "len"))
        if w["text"][seg["window_start_char"]:seg["window_end_char"]] != seg["text"]:
            bad_win_off.append((w["window_id"], seg["source_id"], "text"))
chk("segment window offsets inside window and length-consistent", not bad_win_off,
    str(bad_win_off[:5]))

res["summary"] = {
    "document_id": win["document_id"],
    "source_sha256": h,
    "segments": len(segs),
    "windows": len(wins),
    "window_ids": [w["window_id"] for w in wins],
    "window_turn_spans": [(w["source_ids"][0], w["source_ids"][-1]) for w in wins],
    "chars": len(src),
}
res["input_binding_in_windows"] = win.get("input_binding")
res["input_binding_in_source_input"] = sin.get("input_binding")
json.dump(res, open(os.path.join(A, "stageA-verification.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print(json.dumps({"ok": res["ok"],
                  "failed": [c for c in res["checks"] if not c["ok"]],
                  "summary": {k: v for k, v in res["summary"].items() if k != "window_ids"}},
                 ensure_ascii=False, indent=2))
sys.exit(0 if res["ok"] else 1)
