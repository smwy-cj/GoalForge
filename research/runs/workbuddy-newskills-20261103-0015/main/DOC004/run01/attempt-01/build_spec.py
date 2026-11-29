"""Build spec.json for DOC004 with exact source quotes (verified by markers)."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = json.loads((HERE / "source/DOC004.json").read_text(encoding="utf-8"))
TEXT = {t["source_id"]: t["text"] for t in src["turns"]}


def q(sid, start, end):
    text = TEXT[sid]
    if text.count(start) != 1:
        raise SystemExit(f"start marker not unique in {sid}: {start!r} ({text.count(start)})")
    i = text.index(start)
    j = text.find(end, i)
    if j < 0:
        raise SystemExit(f"end marker not found in {sid}: {end!r}")
    j += len(end)
    out = text[i:j]
    if text.count(out) != 1:
        raise SystemExit(f"quote not unique in {sid}: {out[:60]!r}")
    return {"source_id": sid, "quote": out, "role": "basis"}


def qc(sid, start, end):
    item = q(sid, start, end)
    item["role"] = "context"
    return item


# ---- quotes -------------------------------------------------------------
Q = {}
Q["C001"] = [q("DOC004:T005", "the main reason I use the app is to do sell payments",
               "Basically split split costs and all of that.")]
Q["C002"] = [q("DOC004:T005", "So normally, when I have. Let's say a lot of funds in my checking account",
               "so I can get even that little bit of interest I normally get.")]
Q["C003"] = [q("DOC004:T005", "So I use apple pay, and then using that any like target or something.",
               "So any grocery stores, or like any outlets.")]
Q["C004"] = [q("DOC004:T015", "So it's a good thing that I can like. Just look at all of my spends",
               "and don't really have to go to like multiple screens to check all of that")]
Q["C005"] = [q("DOC004:T017", "they also have like this plan and track feature",
               "And then track how you're doing that.")]
Q["C006"] = [q("DOC004:T019", "They had this whole 2 factor thing authentication thing set up",
               "set up like from the get go.")]
Q["C007"] = [q("DOC004:T019", "because, like every time I do a transaction. I get a notification on my phone",
               "and then I can also contest it, which is great.")]
Q["C008"] = [q("DOC004:T021", "But apart from that, I don't really think it gives me like a breakdown",
               "And then I think it would be like a very valuable insight.")]
Q["C009"] = [q("DOC004:T021", "So it lets me set a goal and then tells me how much exactly I'm supposed to be earning",
               "to make sure I hit that goal by a specified timeframe which is good")]
Q["C010"] = [q("DOC004:T023", "But apart from that, it doesn't have any other sort of indicator",
               "spend it on groceries or on fuel, or something like that.")]
Q["C011"] = [q("DOC004:T025", "Lets me basically set different kind of parameters that I want in the card",
               "what's the Max limit per day, and all of that?")]
Q["C012"] = [q("DOC004:T028", "Let's try and restrict your online spend limit to.",
               "a hundred dollars per transaction.")]
Q["C013"] = [q("DOC004:T035", "So I don't think it's letting me set my What do you say? My limit right.",
               "But I don't see, like any other options."),
             q("DOC004:T035", "it's not very intuitive. I would really like it to be a bit more better.",
               "I would really like it to be a bit more better.")]
Q["C014"] = [q("DOC004:T037", "So obviously, that is something I would really like on my that.",
               "That's obviously something I'd really like to have."),
             q("DOC004:T037", "So I would like to see that feature,",
               "considering it's such a huge bank.")]
Q["C015"] = [q("DOC004:T037", "it's honestly upset that they haven't added it to this",
               "considering it's such a huge bank.")]
Q["C016"] = [q("DOC004:T041", "I don't think Zelle is I don't think we can sell on of the web app.",
               "I don't think Zelle is I don't think we can sell on of the web app."),
             q("DOC004:T041", "I have to know the what do you say? The account number",
               "The account number to basically transfer this to someone.")]
Q["C017"] = [q("DOC004:T043", "So then it tells me it asks me if everything looks okay.",
               "So just to confirm which is a great detail.")]
Q["C018"] = [q("DOC004:T045", "I would like to see them implement Zelle on on the web app",
               "Reach my phone every time.")]
Q["C019"] = [q("DOC004:T045", "it's super intuitive, and then it makes sure that you don't send the wrong amount",
               "or like to the wrong person.")]
Q["C020"] = [q("DOC004:T053", "but I don't see like a way to like text or like chat",
               "through text through the website.")]
Q["C021"] = [q("DOC004:T055", "Normally. I am very used to having a chat based interface",
               "It's not really anxiety inducing as much as the call."),
             q("DOC004:T055", "But that obviously, that'd be a great feature like either. Let's say, through an AI bot.",
               "It'd be great to just like text the AI bot. And then, like, get responses and all of that.")]
Q["C022"] = [q("DOC004:T059", "I had to click like 7 or 8 times to even get to locking or unlocking my debit card",
               "which is honestly kind of bad design."),
             q("DOC004:T059", "I think, like some of the more important features should be more accessible.",
               "some of the more important features should be more accessible.")]
Q["C023"] = [q("DOC004:T059", "So I definitely don't feel better of the website.",
               "But I still stand by my statement that it is a very good ui.")]
Q["C024"] = [q("DOC004:T061", "So they let you open and like open a trading account, and then trade directly",
               "which is a really good features.")]

CTX = {}
CTX["G001_ctx"] = qc("DOC004:T041", "I don't think Zelle is I don't think we can sell on of the web app.",
                    "I don't think Zelle is I don't think we can sell on of the web app.")
CTX["G002_ctx"] = qc("DOC004:T023", "But apart from that, it doesn't have any other sort of indicator",
                    "spend it on groceries or on fuel, or something like that.")
CTX["G003_ctx1"] = qc("DOC004:T025", "So I can. I can do that in the in the app, I believe.",
                     "So I can. I can do that in the in the app, I believe.")
CTX["G003_ctx2"] = qc("DOC004:T037", "the only reason I'm I haven't used it yet is because most of my funds are in my savings account",
                     "which is not tied to my debit card anyway.")
CTX["G004_ctx"] = qc("DOC004:T035", "it's not very intuitive. I would really like it to be a bit more better.",
                    "it's not very intuitive. I would really like it to be a bit more better.")
CTX["G005_ctx"] = qc("DOC004:T053", "also have options like schedule, a meeting to send a message.",
                    "find a local branch or call")

# ---- goals --------------------------------------------------------------
goals = [
    {
        "candidate_id": "G001",
        "statement": "Offer Zelle payments on the website so that I can send money to friends without reaching for my phone.",
        "actor": "Stakeholder",
        "context": ["Zelle is the stakeholder's main way to send small payments and split costs with friends"],
        "origin": "explicit",
        "inference": None,
        "evidence": [Q["C018"][0], CTX["G001_ctx"]],
        "judgment": {
            "label": "direct",
            "rationale": "受访者明确说希望在网页版实现 Zelle，并给出理由：更方便、不必每次都拿手机；同一轮还说这是唯一顾虑。主体、对象（网站）和结果（可做 Zelle 支付）一致，无需推断。",
            "supported_parts": ["明确表达在网页版实现 Zelle 的意愿", "给出的预期结果是更方便、不必拿手机"],
            "unsupported_parts": [], "assumptions": [], "reasoning_steps": []},
    },
    {
        "candidate_id": "G002",
        "statement": "Show a breakdown of my spending by expense category, such as groceries or fuel, as a financial insight.",
        "actor": "Stakeholder",
        "context": ["Transactions on the site are currently labeled only by type (card, Zelle, fee, account transfer), not by merchant category"],
        "origin": "explicit",
        "inference": None,
        "evidence": [Q["C008"][0], CTX["G002_ctx"]],
        "judgment": {
            "label": "direct",
            "rationale": "受访者先说不确定是否有按类别拆分支出，接着说“it would be great to see something like that”，并认为按类别整理会是有价值的洞察；T023 进一步确认现有页面只有交易类型标签。目标范围与其表述一致。",
            "supported_parts": ["明确希望看到按消费类别拆分的支出", "说明现有交易只按类型标注，没有商户类别"],
            "unsupported_parts": [], "assumptions": [], "reasoning_steps": []},
    },
    {
        "candidate_id": "G003",
        "statement": "Let me set a spending limit on my debit card from the website.",
        "actor": "Stakeholder",
        "context": ["A per-day maximum can be set in the mobile app, but the website did not offer it during the session",
                    "Most funds are in a savings account not tied to the debit card, so the limit is not pressing now; the stakeholder wants it for later use"],
        "origin": "explicit",
        "inference": None,
        "evidence": [Q["C014"][0], CTX["G003_ctx1"], CTX["G003_ctx2"]],
        "judgment": {
            "label": "direct",
            "rationale": "受访者明确说“something I'd really like to have”“I would like to see that feature”，对象是网站上的借记卡限额；同时说明资金多在储蓄账户、当前影响有限、以后会用。目标保留“可设置限额”而未编造具体阈值，条件与强度已写入 context。",
            "supported_parts": ["明确希望在网站上拥有借记卡限额功能", "说明手机 app 有每日上限，网站找不到该项"],
            "unsupported_parts": [], "assumptions": ["原文未明确网站限额应按每笔还是每日，目标只保留“可设置消费限额”"], "reasoning_steps": []},
    },
    {
        "candidate_id": "G004",
        "statement": "Make important card-management actions, such as locking or unlocking the debit card, reachable in fewer steps.",
        "actor": "Stakeholder",
        "context": ["Locking or unlocking the debit card took about seven or eight clicks from the dashboard"],
        "origin": "explicit",
        "inference": None,
        "evidence": [Q["C022"][0], CTX["G004_ctx"]],
        "judgment": {
            "label": "direct",
            "rationale": "受访者具体描述锁卡要点击约七八次、称其设计不佳，并明确说更重要的功能应当更易访问；T035 也称卡区不直观、希望更好。目标限定在重要卡管理动作的点击可达性，未扩为整体界面重做。",
            "supported_parts": ["锁卡需点击约七到八次并被评价为设计不佳", "明确要求更重要的功能更易访问"],
            "unsupported_parts": [], "assumptions": [], "reasoning_steps": []},
    },
    {
        "candidate_id": "G005",
        "statement": "Provide text-based chat support on the website, through a bank representative or an AI bot.",
        "actor": "Stakeholder",
        "context": ["Help and support currently offers card services, claims, scheduling a meeting, sending a message, finding a branch, or calling, but no text chat"],
        "origin": "explicit",
        "inference": None,
        "evidence": [Q["C021"][1], CTX["G005_ctx"]],
        "judgment": {
            "label": "direct",
            "rationale": "受访者说聊天式支持“would be a great option”“that'd be a great feature”，并明确接受人工代表或 AI bot 两种形式；T053 确认网站没有文字聊天入口。目标是提供文字聊天支持，未把“必须实时人工”写成要求。",
            "supported_parts": ["明确希望网站提供聊天式支持", "同时接受人工代表与 AI bot 两种形式"],
            "unsupported_parts": [], "assumptions": [], "reasoning_steps": []},
    },
]

# ---- raw candidates -----------------------------------------------------
raw = [
    ("C001", "Use Zelle to send small payments to friends and split costs.", Q["C001"][0], "habitual use, no change requested", []),
    ("C002", "Transfer surplus funds from checking to savings to earn interest.", Q["C002"][0], "habitual use, no change requested", []),
    ("C003", "Use Apple Pay at grocery stores and outlets, linked to Chase.", Q["C003"][0], "habitual use, no change requested", []),
    ("C004", "See all accounts, balances, deposits, withdrawals and recent transactions on one dashboard without navigating multiple screens.", Q["C004"][0], "positive evaluation of current state", []),
    ("C005", "Set monetary goals and track progress with the plan-and-track feature.", Q["C005"][0], "positive evaluation of current state", []),
    ("C006", "Require two-factor authentication when signing in from a new device.", Q["C006"][0], "reported current security, satisfied", []),
    ("C007", "Get a notification for every transaction and be able to contest it.", Q["C007"][0], "reported current capability, satisfied", []),
    ("C008", "Show a breakdown of spending by expense category, such as groceries or fuel.", Q["C008"][0], "explicit wish ('would be great to see')", []),
    ("C009", "Set a monthly money goal and see the income and spending needed to meet it by a timeframe.", Q["C009"][0], "positive evaluation of current feature", []),
    ("C010", "Transactions are labeled only by type (card, Zelle, fee, transfer), with no merchant-category indicator.", Q["C010"][0], "observed gap, context for category breakdown", []),
    ("C011", "Set debit-card parameters such as a maximum per day in the mobile app.", Q["C011"][0], "reported current app capability", []),
    ("C012", "Restrict the online spend limit to one hundred dollars per transaction.", Q["C012"][0], "interviewer test instruction", []),
    ("C013", "The card section is not intuitive: no limit option is visible, and it should be better.", Q["C013"], "explicit dissatisfaction ('would really like it to be a bit more better')", []),
    ("C014", "Have the debit-card limit feature available on the website.", Q["C014"], "explicit wish ('I'd really like to have')", []),
    ("C015", "Disappointment that such a large bank has not added the limit feature.", Q["C015"][0], "complaint about the same gap", []),
    ("C016", "Zelle is not available on the web app, so a transfer requires the recipient's account number.", Q["C016"], "observed gap", []),
    ("C017", "Schedule transfers with a date, note and repeat frequency, with a confirmation summary.", Q["C017"][0], "describes and praises existing flow", []),
    ("C018", "Implement Zelle on the web app for convenience, so I don't have to reach for my phone.", Q["C018"][0], "explicit wish ('I would like to see')", []),
    ("C019", "Keep the transfer flow intuitive and safeguarded against the wrong amount or recipient.", Q["C019"][0], "positive evaluation of current flow", []),
    ("C020", "Help and support is reachable from the site menu, but there is no text or chat with bank staff.", Q["C020"][0], "navigation observation and gap", []),
    ("C021", "Provide text-based chat support with a bank representative or an AI bot on the website.", Q["C021"], "explicit wish ('would be a great option')", []),
    ("C022", "Reach locking or unlocking the debit card in fewer clicks; important features should be more accessible.", Q["C022"], "explicit normative statement ('should be more accessible')", []),
    ("C023", "The overall UI remains very good for main daily functions.", Q["C023"][0], "positive evaluation", []),
    ("C024", "Open a trading account and talk to an investment advisor.", Q["C024"][0], "positive evaluation of current feature", []),
]

raw_candidates = [
    {"candidate_id": cid, "statement": st, "actor": "Stakeholder", "modality": mod,
     "context": [], "origin": "explicit", "pass_id": "P1",
     "evidence": ev if isinstance(ev, list) else [ev]}
    for cid, st, ev, mod, _ in raw
]

# ---- ledger -------------------------------------------------------------
windows = json.loads((HERE / "work/source-windows.json").read_text(encoding="utf-8"))["windows"]
window_results = [{"window_id": w["window_id"], "status": "processed", "reason": ""} for w in windows]

entries_spec = {
    "C001": ("exclude", [], "当前使用习惯（用 Zelle 分账），本身未提出改变或新增要求；作为 G001 的用途背景保留。"),
    "C002": ("exclude", [], "当前在账户间转账以获取利息的习惯，未表达对网站的要求，不造目标。"),
    "C003": ("exclude", [], "当前使用 Apple Pay 的消费习惯，未提出网站相关要求。"),
    "C004": ("exclude", [], "对现有单页概览的正面评价（“good thing”“convenient”），未表达维持或改进意图，按规则不自动升级为要求。"),
    "C005": ("exclude", [], "对现有 plan-and-track 功能的赞赏，属于现状评价，未提出改变或维持要求。"),
    "C006": ("exclude", [], "报告首次在新设备登录时已有双重验证，受访者满意，无改进或维持请求。"),
    "C007": ("exclude", [], "报告现有交易通知与申诉能力，属于现状且满意，不升级为目标。"),
    "C008": ("keep", ["G002"], "明确希望看到按消费类别拆分的支出洞察，保留为 G002，条件仅为类别维度。"),
    "C009": ("exclude", [], "描述现有月度目标与收支跟踪功能且称其好，属于现状评价；与 C005 同义，不重复造目标。"),
    "C010": ("exclude", [], "描述现有交易只有类型标签、没有商户类别，是 G002 的障碍/背景证据，不单独成目标。"),
    "C011": ("exclude", [], "描述手机 app 已有借记卡参数（每日上限）设置，是 G003 的现状背景；目标要求的是网站可用性。"),
    "C012": ("exclude", [], "采访者为可用性测试设定的“每笔 100 美元”任务，属访谈指令，不是受访者自身的稳定目标。"),
    "C013": ("split", ["G003", "G004"], "同一段含两个结果：网站找不到卡限额设置（归 G003 的能力缺口）与卡区不直观、希望更好（归 G004 的可达性）；分项保留各自依据。"),
    "C014": ("keep", ["G003"], "明确说很希望在网站上拥有借记卡限额功能；保留“以后会用、当前资金多在储蓄账户”的条件。"),
    "C015": ("exclude", [], "对大银行未提供该功能的不满，评价对象与 C014 相同，不另立目标。"),
    "C016": ("exclude", [], "记录网站没有 Zelle、需知道对方账号才能转账，是 G001 的障碍/背景，不单独成目标。"),
    "C017": ("exclude", [], "描述并赞赏现有计划转账的日期、备注、重复频率与确认摘要，属现状评价，未提出改进。"),
    "C018": ("keep", ["G001"], "明确希望在网页版实现 Zelle，并给出便利性理由；保留网站这一平台条件。"),
    "C019": ("exclude", [], "对现有转账流程的正面评价（直观、可防错），属现状，不升级为维持要求。"),
    "C020": ("exclude", [], "记录帮助入口的位置与缺少文字聊天，是 G005 的背景/障碍证据；未单独表达“帮助入口应更显眼”的要求。"),
    "C021": ("keep", ["G005"], "明确提出聊天式支持会是很好的功能，并接受人工或 AI bot；保留两种形式，不写成必须实时人工。"),
    "C022": ("keep", ["G004"], "明确说锁卡要点击七八次、重要功能应更易访问，保留为减少点击的可达性目标。"),
    "C023": ("exclude", [], "对主要日常功能界面的正面评价，属现状，不造维持目标。"),
    "C024": ("exclude", [], "对现有投资账户与顾问服务的正面评价，未提出改变或维持要求。"),
}

entries = [{"candidate_id": cid, "disposition": d, "final_goal_ids": g, "reason": r}
           for cid, (d, g, r) in entries_spec.items()]

source_checks = [
    {"check_id": "S1", "evidence_candidates": [Q["C001"][0], Q["C002"][0], Q["C003"][0]],
     "candidate_ids": ["C001", "C002", "C003"], "final_goal_ids": [], "outcome": "excluded",
     "reason": "T005 是日常使用概览（Zelle 分账、账户间转存、Apple Pay），未提出对网站的功能要求；仅作为 G001 的背景用途。"},
    {"check_id": "S2", "evidence_candidates": [Q["C004"][0]], "candidate_ids": ["C004"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "受访者称单页查看余额与近期交易是“good thing”“convenient”，是对现有能力的评价，没有维持或改进的明确意图。"},
    {"check_id": "S3", "evidence_candidates": [q("DOC004:T017", "Honestly. It's perfect the way it is.", "I don't think there are any features that are like different."), Q["C005"][0]],
     "candidate_ids": ["C005"], "final_goal_ids": [], "outcome": "excluded",
     "reason": "T017 总体称网站“完美、无缺失功能”，与后续具体操作中提出的分类、限额缺口构成相反证据；以后续具体观察为准，总体评价不单独成目标。"},
    {"check_id": "S4", "evidence_candidates": [Q["C006"][0], Q["C007"][0]], "candidate_ids": ["C006", "C007"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "双重验证、交易通知与申诉均为受访者报告的现状且满意，没有要求新增或维持的表述。"},
    {"check_id": "S5", "evidence_candidates": [Q["C008"][0], CTX["G002_ctx"]], "candidate_ids": ["C008"],
     "final_goal_ids": ["G002"], "outcome": "represented",
     "reason": "明确的类别拆分诉求进入 G002；T023 的交易类型限制作为条件保留。"},
    {"check_id": "S6", "evidence_candidates": [Q["C009"][0]], "candidate_ids": ["C009"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "现有月度目标/收支跟踪功能被称“which is good”，属现状评价，与 C005 同义，不重复成目标。"},
    {"check_id": "S7", "evidence_candidates": [Q["C010"][0]], "candidate_ids": ["C010"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "描述现有交易仅有类型标签，是 G002 的缺口证据，不是独立目标。"},
    {"check_id": "S8", "evidence_candidates": [Q["C011"][0]], "candidate_ids": ["C011"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "手机 app 已有每日上限设置，是 G003 的现状背景；目标仅要求网站也可用。"},
    {"check_id": "S9", "evidence_candidates": [Q["C012"][0]], "candidate_ids": ["C012"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "该句是采访者设定的测试任务（每笔 100 美元），不是受访者自身的需求；具体金额不作为目标阈值。"},
    {"check_id": "S10", "evidence_candidates": [Q["C013"][0], Q["C013"][1]], "candidate_ids": ["C013"],
     "final_goal_ids": ["G003", "G004"], "outcome": "represented",
     "reason": "同一段拆为两个结果：限额功能缺失（G003）与卡区不直观、需减少点击（G004）；分别有原句依据。"},
    {"check_id": "S11", "evidence_candidates": [Q["C014"][0], Q["C014"][1], CTX["G003_ctx2"]],
     "candidate_ids": ["C014", "C015"], "final_goal_ids": ["G003"], "outcome": "represented",
     "reason": "明确的限额功能诉求进入 G003；“资金多在储蓄账户、以后会用”的条件保留；T037 的不满不另立目标。"},
    {"check_id": "S12", "evidence_candidates": [Q["C016"][0], Q["C016"][1]], "candidate_ids": ["C016"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "网站无 Zelle、需对方账号是 G001 的障碍证据；未单独给出改进要求，故不另立目标。"},
    {"check_id": "S13", "evidence_candidates": [Q["C017"][0]], "candidate_ids": ["C017"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "计划转账的日期、备注、重复频率与确认摘要是对现有流程的描述和赞赏，未提出改进。"},
    {"check_id": "S14", "evidence_candidates": [Q["C018"][0], Q["C019"][0]], "candidate_ids": ["C018", "C019"],
     "final_goal_ids": ["G001"], "outcome": "represented",
     "reason": "Zelle 网页版诉求进入 G001；对现有转账流程的正面评价（C019）不升级为维持要求。"},
    {"check_id": "S15", "evidence_candidates": [Q["C020"][0], CTX["G005_ctx"]], "candidate_ids": ["C020"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "记录帮助入口与现有选项、指出没有文字聊天，是 G005 的背景；未单独要求帮助入口更显眼。"},
    {"check_id": "S16", "evidence_candidates": [Q["C021"][0], Q["C021"][1]], "candidate_ids": ["C021"],
     "final_goal_ids": ["G005"], "outcome": "represented",
     "reason": "聊天式支持诉求进入 G005，人工或 AI bot 两种形式与“比电话更放松、可多任务”的理由保留。"},
    {"check_id": "S17", "evidence_candidates": [Q["C022"][0], Q["C022"][1], Q["C023"][0]],
     "candidate_ids": ["C022", "C023"], "final_goal_ids": ["G004"], "outcome": "represented",
     "reason": "七八次点击与“重要功能应更易访问”进入 G004；对整体 UI 的正面评价（C023）不作为目标。"},
    {"check_id": "S18", "evidence_candidates": [Q["C024"][0]], "candidate_ids": ["C024"],
     "final_goal_ids": [], "outcome": "excluded",
     "reason": "投资账户与顾问服务是受访者赞赏的现有功能，没有改变或维持请求。"},
]

# ---- decisions ----------------------------------------------------------
relations = [{
    "relation_id": "R1", "source_id": "G004", "target_id": "G003",
    "type": "contribution", "status": "supported", "conditions": [], "assumptions":
        ["限额设置位于受访者所批评的同一卡管理区域，其入口深度会影响用户能否找到"],
    "rationale": "T035 在同一段里先说找不到卡限额设置，随即说卡区不直观、希望更好；卡管理动作更易到达（G004）会帮助用户找到并使用限额设置（G003）。但可达性改进本身不提供限额功能，故只是贡献关系，不构成精化。",
    "evidence_ids": [],
    "evidence_quotes": [
        {"source_id": "DOC004:T035", "quote": Q["C013"][0]["quote"], "role": "basis"},
        {"source_id": "DOC004:T035", "quote": Q["C013"][1]["quote"], "role": "basis"}]}]

groups = []

questions = [
    {"target_type": "model", "target_id": "DOC004-goal-model",
     "message": "联系检查（已执行，无依据不建边）：G001–G005 两两检查 specialization/operationalization/contribution/precedes。除 G004→G003 外，其余组合均缺可引用的关系原句：G001 与 G002 是不同结果；G002 与 G003 同属账户/卡管理主题但无目的-手段表述；G005 与 G004 只有“不熟悉网站的人可用 AI bot”这一泛化导航语句，端点范围（一般导航 vs 卡管理点击深度）不一致；故不建边。若认为遗漏，请指出具体原句。"},
    {"target_type": "model", "target_id": "DOC004-goal-model",
     "message": "AND 组检查（已执行，不建组）：逐一检查以 G003、G004、G005 等为父目标的候选组合。原文没有任何一组子目标被表述为共同充分实现某上层结果；G004 只是帮助 G003，二者不是缺一不可的共同充分条件；G001/G002/G005 是相互独立的结果。异常场景（如仅改进点击深度但网站仍无限额功能）也说明不足，故不建成立组，不以主题相近硬造层级。"},
]

# ---- assemble spec ------------------------------------------------------
spec = {
    "document_id": "DOC004",
    "raw_candidates": raw_candidates,
    "goals": goals,
    "review_questions": [
        {"candidate_ids": ["G003"],
         "question": "限额功能在手机 app 可用而网站缺失，但受访者又说资金多在储蓄账户、当前影响有限，只表示“以后会用”；是否应把该诉求视为当前需求，还是记为有条件的后续偏好？",
         "reason": "强度与当前相关性不明，影响该目标是否应保留为独立目标。"},
        {"candidate_ids": ["G004"],
         "question": "“七八次点击才能锁卡”是单次操作的经验，是否足以概括“重要功能应更易访问”的范围，还是只应针对锁卡/解锁这一具体动作？",
         "reason": "由单例推广到整类功能存在范围不确定性，当前目标已限定在卡管理动作。"}],
    "limitations": [
        "原文为口语转写，存在重复词、断句和疑似识别错误（如“sell payments”指 Zelle、“pays up”“cell”指代不清）；引文保持原样，未做拼写修正。",
        "单次访谈、单一受访者，未覆盖其他用户、银行实现约束或可用性度量；场景判断仅基于本次原文。"],
    "ledger": {
        "model": "unknown", "temperature": "unknown",
        "budget": "1 initial pass + <=2 repair rounds", "usage": "unknown",
        "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        "prompt_revision": "task-prompt-v1", "planned_passes": 1,
        "stop_reason": "完成一次 33 窗口全量捕获与全篇校正；补查未发现新的有据意图，剩余不确定项已记录并停止。",
        "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                    "window_results": window_results}],
        "full_context_review": {
            "status": "completed",
            "reason": "回查全部 67 轮：核对 T017“无缺失功能”与 T021/T037 具体缺口的相反证据并以后者为准；追踪 T041→T045 的 Zelle 缺失与诉求；T053→T055 的帮助入口与聊天诉求；T035→T059 的卡管理可达性；并逐项检查否定、条件与强度（如“at some point”“most of my funds are in savings”“not really sure”）。"},
        "entries": entries,
        "source_checks": source_checks,
    },
    "decisions": {"relations": relations, "groups": groups, "questions": questions, "reassessments": []},
}

(HERE / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("goals", len(goals), "raw", len(raw_candidates), "checks", len(source_checks),
      "windows", len(window_results))
