import json
from pathlib import Path
d=Path("research/runs/codex-v3-20261122/DOC036")
p=d/"prepared"
w=d/"work"
def get(f): return json.loads(f.read_text(encoding="utf-8"))
def put(f,o):
    with f.open("x",encoding="utf-8",newline="\n") as h: json.dump(o,h,ensure_ascii=False,indent=2)
win=get(p/"source-windows.json")["windows"]
turns={s["source_id"][-3:]:s for window in win for s in window["segments"]}
def ev(t,role="basis"):
    s=turns[t]
    return {k:s[k] for k in ("source_id","start_char","end_char")}|{"quote":s["text"],"role":role}
raw=get(w/"raw-candidates-template.json")
for i,line in enumerate((w/"specs-v2.txt").read_text(encoding="utf-8").splitlines(),1):
    t,q,a,c=line.split("|")
    assert q in turns[t]["text"],(t,q)
    ids=[t]+({"071":["072"],"024":[]}.get(t,[]))
    evidence=[ev(j,"basis" if j==t else "context") for j in ids]
    window=next(x["window_id"] for x in win if all(e["source_id"] in x["source_ids"] for e in evidence))
    actor="受访者"
    if i==24: actor="商家"
    if i==29: actor="配送方"
    explicit=i in (11,20,24)
    raw["candidates"].append(dict(candidate_id=f"C{i:03}",statement=a,actor=actor,modality="明确愿望" if explicit else "末尾笼统确认" if i==32 else "使用、偏好或经验",context=[c],origin="explicit" if explicit else "unknown" if i==32 else "inferred",pass_id="P001",window_ids=[window],evidence_candidates=evidence))
put(w/"raw-candidates.json",raw)