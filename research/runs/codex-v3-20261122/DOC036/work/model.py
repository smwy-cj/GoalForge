exec(open("research/runs/codex-v3-20261122/DOC036/work/freeze-v2.py",encoding="utf-8").read().split("raw=get")[0])
o=get(w/"kaos-decisions-template.json")
o["relation_review"]=dict(status="checked_relations_found",checked_scope=["specialization","operationalization","contribution","precedes"],reason="复查定向购礼、旅行中通过搜索找本地商家、匿名浏览、付款配送及防骗。现有对象没有需要新增的同一结果维度特例。")
def gid(i): return f"G{i:03}"
def rel(a,b,t,turn,why,conditions):
    idx=f"R{len(o['relations'])+1:03}"
    o["relations"].append(dict(relation_id=idx,source_id=gid(a),target_id=gid(b),type=t,status="supported",conditions=[conditions],assumptions=[],rationale=why,evidence_ids=[],evidence_quotes=[ev(turn)]))
    return idx
rel(3,1,"operationalization","012","用商品名查询账号是找到特定礼物商家的直接做法。","已明确希望找到的礼物类型")
rel(4,22,"operationalization","012","搜索词附加地名直接用于收窄到目标地区的商家。","初次未立即发现有用结果")
rel(10,9,"contribution","022","同一商家的商品多样性为开放浏览提供选择。","无特定购买对象")
rel(14,1,"contribution","024","评论提供商品是否适合送礼的参考。","在商家图集中筛选礼物")
rel(30,31,"contribution","062","互动异常帮助受访者避开可疑账号，可靠性仍取决于信号。","使用图集互动作为风险线索")
rel(5,31,"contribution","014","先收货再付款可降低预付未收到货的风险。","怀疑商家不可信并能约定先交货")
rel(6,7,"precedes","016","先从简介取得联系信息，再用这些信息联系。","商家公布电话号码")
rel(7,25,"precedes","058","联系商家后询价。","页面没有商品价格")
rel(25,26,"precedes","058","明确价格后询问付款号码。","未标价并决定付款")
rel(26,27,"precedes","058","取得付款号码后付款。","常规订单流程")
rel(27,28,"precedes","058","受访者先付款后确认收货地址。","常规订单流程")
rel(28,29,"precedes","058","确认配送地址后等待来电收货。","商家配送到住所")
o["groups"].append(dict(group_id="A001",parent_id=gid(31),child_ids=[gid(30),gid(5)],kind="and",status="proposed",completeness="partial",rationale="互动异常检查和先交货后付款可降低访谈所述损失，但风险检查可能漏报，且卖家可能不接受先交货，无法证明共同充分。",assumptions=[],evidence_ids=[],evidence_quotes=[ev("014"),ev("062")],relation_ids=["R005","R006"],checks=[dict(kind="normal",origin="analysis_assumption",scenario="买家注意到互动异常，并能坚持收货后付款。",outcome="supports",rationale="不预先转账可避免这个典型未交货损失。"),dict(kind="exception",origin="analysis_assumption",scenario="恶意账号的互动分布看似正常，买家未触发延付做法。",outcome="counterexample",rationale="仍可能按常规预付后收不到货。")]))
o["questions"].append(dict(target_type="goal",target_id="G032",message="匿名发帖是否是独立诉求，匿名面向哪些人？"))
put(w/"kaos-decisions.json",o)