import hashlib
import json
import re
from pathlib import Path

src_path = Path(r"C:/Users/Clausius Fan/Desktop/summer_pro/GoalForge/datasets/processed/goalforge-v1/source/DOC013.txt")
src = src_path.read_bytes().decode("utf-8-sig")
lines = src.replace("\r\n", "\n").replace("\r", "\n").split("\n")

pat = re.compile(r"^\[(T\d+)\]\s+(Interviewer|Stakeholder):\s?(.*)$")
turns = []
canonical = ""
seen_ids = set()
for ln in lines:
    m = pat.match(ln)
    if not m:
        continue
    tid, speaker, text = m.group(1), m.group(2), m.group(3)
    prefix = f"[{tid}] {speaker}: "
    line_start = len(canonical)
    text_start = line_start + len(prefix)
    canonical += prefix + text + "\n"
    text_end = text_start + len(text)
    sid = f"DOC013:{tid}"
    assert tid not in seen_ids, f"duplicate turn {tid}"
    seen_ids.add(tid)
    turns.append(dict(
        source_id=sid,
        turn=int(tid[1:]),
        speaker=speaker,
        text=text,
        start_char=text_start,
        end_char=text_end,
    ))

record = dict(
    document_id="DOC013",
    document_hash=hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
    turns=turns,
)
out = Path(__file__).resolve().parent / "doc013-turns.json"
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"turns={len(turns)} canonical_chars={len(canonical)}")
print(f"hash={record['document_hash']}")
for t in turns[:2] + turns[-1:]:
    print(t["source_id"], t["start_char"], t["end_char"], repr(canonical[t["start_char"]:t["end_char"]][:60]))
