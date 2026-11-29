exec(open("research/runs/codex-v3-20261122/DOC036/work/freeze-v2.py",encoding="utf-8").read().split("raw=get")[0])
import hashlib
raw=get(w/"raw-candidates.json")["candidates"]
ex=get(w/"extraction.json")
goals={g["candidate_id"]:g for g in ex["candidates"]}
l=get(w/"extraction-ledger-template.json")
reasons={8:"站内聊天是介绍的可用方案；受访者明确偏好商家公布的电话途径，缺少个人维持站内聊天的意图。",13:"介绍页面布局时提到精选活动，未表示自己依赖或希望保留这一用途。",18:"描述可能出现的无意识购买影响，并据此回避无目的使用；未提出主动维持穿搭推荐。",20:"查看商家资料是免登录购物浏览的明确下限，与临时搜索后浏览同属一个使用结果，保留独立证据与条件。",32:"有访谈末尾捆绑式确认，需单独确认是否真的希望发帖及匿名对象。"}
for i,(entry,c) in enumerate(zip(l["entries"],raw,strict=True),1):
    g=f"G{i:03}"
    out="keep" if g in goals else "exclude"
    if i==20: out,g="merge","G011"
    if i==32: out="uncertain"
    entry.update(disposition=out,final_goal_ids=[g] if out!="exclude" else [],reason=reasons.get(i,"保留行动、结果和适用条件："+c["statement"]))
    l["source_checks"].append(dict(check_id=f"S{i:03}",evidence_candidates=c["evidence_candidates"],candidate_ids=[c["candidate_id"]],final_goal_ids=entry["final_goal_ids"],outcome="uncertain" if out=="uncertain" else "excluded" if out=="exclude" else "represented",reason=entry["reason"]))
for t,reason in [("044","明确未使用群组；标签订阅仅用于解释差别。"),("059","出售用途出自采访者复述，受访者未表达自身出售意图。"),("061","平台排名是采访者概括，随后被纠正为买家自行判断。")]:
    l["source_checks"].append(dict(check_id="T"+t,evidence_candidates=[ev(t)],candidate_ids=[],final_goal_ids=[],outcome="excluded",reason=reason))
h=hashlib.sha256()
for name in ("goal-extraction","goal-model-building","model-review"):
    f=Path(".agents/skills")/name
    for a in sorted([f/"SKILL.md",*(f/"references").glob("*.md")]):
        h.update(a.read_bytes())
run=l["run"]
run.update(capture_order="window_before_full_text",model="gpt-6.2-sol",skill_revision="SKILL.md 和 references/*.md 顺序拼接 SHA-256 "+h.hexdigest(),prompt_revision="父任务 DOC036 盲态执行指令",planned_passes=2,stop_reason="逐窗初冻后通读全文校正，复核支持边界与未决项")
for i,kind in enumerate(("initial","full_context"),1):
    run["passes"][i-1:i]=[dict(pass_id=f"P{i:03}",kind=kind,context="shared",status="completed",window_results=[dict(window_id=x["window_id"],status="processed",reason="局部捕获" if i==1 else "全文复核对应片段") for x in win])]
l["full_context_review"].update(status="completed",existing_usage_checked=True,source_ids=[s["source_id"] for s in ex["segments"]],reason="逐轮复查购物与关联社交用途、搜索方式、匿名使用与临时维持登录、正常付款与欺诈例外、受访者与商家分工；全文阶段仅补证据并调整去向。")
put(w/"extraction-ledger.json",l)
j=get(w/"judgments-template.json")
for gid,row in j["judgments"].items():
    g=goals[gid]
    reason="受访者对个人做法及受益的描述支持维持该用途，限定在："+ "；".join(g["context"])
    lab="inferred"
    if gid in ("G011","G016","G024"):
        lab,reason="direct","受访者直接表达该希望，适用情境为："+ "；".join(g["context"])
    if gid=="G032":
        lab,reason="insufficient","收尾将匿名浏览、匿名发帖和恶意账号合并概括，笼统确认未单独界定匿名发帖愿望。"
    row.update(label=lab,rationale=reason,supported_parts=[g["statement"]] if lab!="insufficient" else ["受访者笼统确认包含匿名发帖提示的概括"],unsupported_parts=[] if lab!="insufficient" else ["匿名发帖是否为独立需求及其匿名范围"],assumptions=[] if lab!="inferred" else g["inference"]["assumptions"],reasoning_steps=[] if lab!="inferred" else [reason])
put(w/"judgments.json",j)