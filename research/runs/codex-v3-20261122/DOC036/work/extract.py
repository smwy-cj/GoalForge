exec(open("research/runs/codex-v3-20261122/DOC036/work/freeze-v2.py",encoding="utf-8").read().split("raw=get")[0])
raw=get(w/"raw-candidates.json")
source=get(p/"source-input.json")
questions=[]
goals=[]
for c in raw["candidates"]:
    i=int(c["candidate_id"][1:])
    if i in (8,13,18,20): continue
    g={k:c[k] for k in ("statement","actor","context","evidence_candidates")}
    g["candidate_id"]=f"G{i:03}"
    g["origin"]="explicit" if i in (11,16,24,32) else "inferred"
    if i==11:
        extra=raw["candidates"][19]
        g["context"]+=extra["context"]
        g["evidence_candidates"]+=extra["evidence_candidates"]
        g["evidence_candidates"]+=[ev("053","context"),ev("054","context")]
    if i==19:
        g["evidence_candidates"]+=[ev("034","context"),ev("052","context"),ev("053","context"),ev("054","context")]
    if i==3: g["evidence_candidates"].append(ev("014","context"))
    g["inference"]=None if g["origin"]=="explicit" else dict(basis_candidate_ids=[],reason="从受访者叙述的实际用途、受益或规避做法抽取个人目标："+g["statement"],assumptions=["以受访者个人的使用范围为限"])
    g["review_status"]="pending"
    goals.append(g)
questions.append(dict(candidate_ids=["G032"],question="匿名发帖是否是独立诉求，匿名面向哪些人？",reason="仅在收尾与匿名浏览及恶意账号一起概括后获笼统确认"))
put(w/"extraction.json",source|dict(schema_version="goalforge-extraction-3",status="completed",candidates=goals,review_questions=questions,limitations=["依据访谈转录；保留口语及识别瑕疵，未比对音频","既有做法按受访者情境解释；匿名发帖须单独确认"]))