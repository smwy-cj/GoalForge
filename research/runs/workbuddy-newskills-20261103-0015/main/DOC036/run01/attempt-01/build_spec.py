# -*- coding: utf-8 -*-
"""Build spec.json for DOC036 with exact-substring verified quotes."""
import json, sys, os

BASE = os.path.dirname(os.path.abspath(__file__))
doc = json.load(open(os.path.join(BASE, "source", "DOC036.json"), encoding="utf-8"))
TEXT = {t["source_id"]: t["text"] for t in doc["turns"]}

problems = []


def q(sid, a, b):
    t = TEXT[sid]
    i = t.find(a)
    if i < 0:
        problems.append(("start", sid, a))
        return ""
    j = t.find(b, i)
    if j < 0:
        problems.append(("end", sid, b))
        return ""
    j += len(b)
    quote = t[i:j]
    if t.count(quote) != 1:
        problems.append(("ambiguous", sid, quote))
    return quote


def ev(sid, a, b, role="basis"):
    return {"source_id": sid, "quote": q(sid, a, b), "role": role}


# ---------------------------------------------------------------- raw candidates
C = []


def cand(cid, statement, modality, origin, pass_id, windows, evidence, actor="Stakeholder", context=None):
    C.append({
        "candidate_id": cid, "statement": statement, "actor": actor,
        "modality": modality, "context": context or [], "origin": origin,
        "pass_id": pass_id, "window_ids": windows, "evidence": evidence,
    })


cand("C001",
     "Buys specific gifts for occasions such as Valentine's Day by finding a vendor on Instagram and ordering from that vendor.",
     "habitual practice, positively framed", "explicit", "P1", ["DOC036:W0005", "DOC036:W0006"],
     [ev("DOC036:T010", "So I use Instagram mainly to shop", "Valentine's Day, for example."),
      ev("DOC036:T010", "So I would go on Instagram to get my my girlfriend", "from a really good spot"),
      ev("DOC036:T010", "And and I and I order from there.", "And and I and I order from there.")])

cand("C002",
     "Uses vendor accounts to see designs online and then asks for the same designs at a physical market.",
     "reported practice, part of a second use case", "explicit", "P1", ["DOC036:W0005", "DOC036:W0006"],
     [ev("DOC036:T010", "see the designs they have in store.", "These designs I would have seen like online.")])

cand("C003",
     "Looks for cake vendors because his girlfriend likes cakes.",
     "preference stated as reason", "explicit", "P1", ["DOC036:W0005"],
     [ev("DOC036:T010", "So I try to spot like you know", "eating cakes a lot.")])

cand("C004",
     "Uses the search bar to enter a product name such as cakes so that the app returns vendor accounts in the area he is in.",
     "habitual practice, praised", "explicit", "P1", ["DOC036:W0006", "DOC036:W0007"],
     [ev("DOC036:T012", "there you can now enter the name", "I would be like cakes."),
      ev("DOC036:T012", "it will search for like cake vendors in the area", "the area you are in right.")])

cand("C005",
     "Adds a location term to the search when he does not immediately see what he is looking for.",
     "conditional fallback practice", "explicit", "P1", ["DOC036:W0006", "DOC036:W0007"],
     [ev("DOC036:T012", "and if I don't see immediately", "the name of the location.")])

cand("C006",
     "Finds the area-aware vendor search really useful.",
     "positive appraisal", "explicit", "P1", ["DOC036:W0006"],
     [ev("DOC036:T012", "So I found that really useful.", "So I found that really useful.")])

cand("C007",
     "Has to get in touch with the vendor himself after seeing the product, because ordering through Instagram is not a direct checkout.",
     "obstacle, matter of fact", "explicit", "P1", ["DOC036:W0007", "DOC036:W0008"],
     [ev("DOC036:T014", "you need to still get in touch with the vendor", "the product sent to you.")])

cand("C008",
     "Risks losing money to malicious vendor accounts that ask for payment and never deliver, with no way to trace the owner.",
     "risk account, hedged with a personal experience", "explicit", "P1", ["DOC036:W0007", "DOC036:W0008"],
     [ev("DOC036:T014", "I actually saw some products like Louis flowers and cakes", "was actually a malicious account."),
      ev("DOC036:T014", "they will tell you to send the money.", "you've lost the money")])

cand("C009",
     "Requires the product to be delivered before he pays the vendor when the account looks suspicious.",
     "personal rule, stated firmly", "explicit", "P1", ["DOC036:W0007", "DOC036:W0008"],
     [ev("DOC036:T014", "I didn't lose my money", "you have to deliver before I pay you.")])

cand("C010",
     "Finds the vendor's phone number and contact information in the account bio.",
     "described routine", "explicit", "P1", ["DOC036:W0008", "DOC036:W0009"],
     [ev("DOC036:T016", "in the account, bio", "their contact information.")])

cand("C011",
     "Prefers reaching the vendor on the phone number they specify instead of the in-app chat, because the communication is quicker.",
     "preference with stated reason", "explicit", "P1", ["DOC036:W0008", "DOC036:W0009"],
     [ev("DOC036:T016", "I would always prefer to", "the communication is quicker."),
      ev("DOC036:T016", "Since I I don't expect them to always be online", "Since I I don't expect them to always be online")])

cand("C012",
     "Does not expect the vendor to always be online.",
     "stated expectation", "explicit", "P1", ["DOC036:W0008"],
     [ev("DOC036:T016", "Since I I don't expect them to always be online", "Since I I don't expect them to always be online")])

cand("C013",
     "Sees quick, low-latency replies when the vendor account is very active.",
     "reported observation", "explicit", "P1", ["DOC036:W0008"],
     [ev("DOC036:T016", "If it's a if it's a very active account, is not that", "There is low latency.")])

cand("C014",
     "Browses a vendor's images with an open mind when he has no particular product in mind and ends up picking something he had not imagined.",
     "reported practice, valued", "explicit", "P1", ["DOC036:W0011", "DOC036:W0012"],
     [ev("DOC036:T022", "I think there are some times when I go with a very open mind", "I don't have a particular product in mind."),
      ev("DOC036:T022", "and I might end up picking something", "I'll pick")])

cand("C015",
     "Values seeing a bunch of products of different varieties from a single vendor.",
     "positive appraisal", "explicit", "P1", ["DOC036:W0011", "DOC036:W0012"],
     [ev("DOC036:T022", "The fact that I can see like a bunch of products from one vendor with different varieties.", "It's it's a really good thing.")])

cand("C016",
     "Values the flexibility to choose in the moment rather than planning the purchase in advance.",
     "positive appraisal", "explicit", "P1", ["DOC036:W0011", "DOC036:W0012"],
     [ev("DOC036:T022", "So that gives you some kind of flexibility in your choices.", "something I like about it.")])

cand("C017",
     "Dislikes having to sign in before using the app and would have loved to use it without signing in.",
     "dissatisfaction plus explicit wish", "explicit", "P1", ["DOC036:W0013"],
     [ev("DOC036:T024", "one of the things I do not like with Instagram", "I have to sign in."),
      ev("DOC036:T024", "so I would have loved to use the application without signing in", "without signing in right")])

cand("C018",
     "Signing in every time takes time.",
     "complaint", "explicit", "P1", ["DOC036:W0013"],
     [ev("DOC036:T024", "each time I have to use it I have to sign it.", "and that takes time.")])

cand("C019",
     "Sometimes does not want anyone to know he is online: he wants to search, get what he needs and be out.",
     "preference stated as reason", "explicit", "P1", ["DOC036:W0013", "DOC036:W0014"],
     [ev("DOC036:T024", "Sometimes I don't want someone to know online.", "And I'm and I'm out of it right?")])

cand("C020",
     "Values saved search results in a dropdown so he can pick a vendor he used before instead of searching again.",
     "positive appraisal", "explicit", "P1", ["DOC036:W0013"],
     [ev("DOC036:T024", "It's gonna save my search results right in a dropdown.", "I can just pick one I used in the past.")])

cand("C021",
     "Uses likes and comments on a vendor's gallery as an important signal to spot malicious accounts.",
     "reported practice, valued", "explicit", "P1", ["DOC036:W0013"],
     [ev("DOC036:T024", "That that was, that was, I think, an important feature.", "was a malicious account."),
      ev("DOC036:T024", "when you go to the gallery you have people commenting", "This is a really good feature.")])

cand("C022",
     "Keeps his account private so that only very close friends can see what he posts.",
     "stated practice", "explicit", "P1", ["DOC036:W0014"],
     [ev("DOC036:T026", "then I make sure I have a private account", "So only very close friends of me."),
      ev("DOC036:T026", "So if I post something, if someone in the public will not have access to it", "which is good")])

cand("C023",
     "Expects only very close friends to see that he is online.",
     "stated expectation", "explicit", "P1", ["DOC036:W0014"],
     [ev("DOC036:T026", "if I'm online, I would expect that just my very close friends would see I'm online.", "would see I'm online.")])

cand("C024",
     "Believes posting publicly about his life could come back to hurt him later.",
     "belief with hedge", "explicit", "P1", ["DOC036:W0014"],
     [ev("DOC036:T026", "it could come back, you know, to hurt you or hunt you in the future.", "in the future.")])

cand("C025",
     "Finds the social connection component helpful for keeping in touch with people.",
     "positive appraisal", "explicit", "P1", ["DOC036:W0015", "DOC036:W0016"],
     [ev("DOC036:T030", "I find that component really helpful as well to connect with people here.", "connect with people here.")])

cand("C026",
     "Values being able to reconnect with friends on Instagram after losing their phone number or email address.",
     "positive appraisal of a current benefit", "explicit", "P1", ["DOC036:W0015", "DOC036:W0016"],
     [ev("DOC036:T030", "We are still friends on Instagram, so I could always lodge back there", "get to you.")])

cand("C027",
     "Notices that seeing what others wear influences his purchases consciously or unconsciously, so he stays away from the app when he has no need and uses it only when he needs something.",
     "personal practice with stated reason", "explicit", "P1", ["DOC036:W0016", "DOC036:W0017"],
     [ev("DOC036:T032", "if I see maybe something someone wears", "actually acquiring it"),
      ev("DOC036:T032", "So I try to stay away from it when I'm when I'm not having any use for it", "a need for it.")])

cand("C028",
     "Finds the infinite scroll and trend-catching features addictive and very time consuming.",
     "complaint", "explicit", "P1", ["DOC036:W0017", "DOC036:W0018"],
     [ev("DOC036:T034", "it has an infinity school where it just keeps on updating content as you scroll down", "as you scroll down"),
      ev("DOC036:T034", "those things make it kind of addictive and very time consuming", "very time consuming")])

cand("C029",
     "Finds following star accounts irrelevant because his own content never reaches them.",
     "opinion", "explicit", "P1", ["DOC036:W0019"],
     [ev("DOC036:T036", "You would probably be following them for the advice and lessons about life", "I find to be irrelevant.")])

cand("C030",
     "Has not used Instagram groups; for him hashtags work in a similar way to groups.",
     "fact about own use", "explicit", "P1", ["DOC036:W0023"],
     [ev("DOC036:T044", "actually, I haven't really used groups.", "I haven't really used groups.")])

cand("C031",
     "Cannot view or do anything in the app without logging in, even to view a vendor profile, and wishes he could do things without logging in.",
     "dissatisfaction plus explicit wish", "explicit", "P1", ["DOC036:W0026", "DOC036:W0027"],
     [ev("DOC036:T052", "I have to log in before I can view or do anything with the app.", "I wish it was not the case"),
      ev("DOC036:T052", "I cannot access anything in the app.", "it's a bit disturbing."),
      ev("DOC036:T052", "I would have hoped that.", "without needing to log in")])

cand("C032",
     "Logs out, deletes the app and clears the history so that he cannot access it easily and only uses it when he needs something.",
     "stated practice", "explicit", "P1", ["DOC036:W0026", "DOC036:W0027"],
     [ev("DOC036:T052", "I just I just kinda lock out myself", "kind of delete the history of it"),
      ev("DOC036:T052", "so that I don't have to, you know, access it easily.", "I only access it when I need something.")])

cand("C033",
     "Plans his use around Valentine's Day and stays logged in for that period so he can get what he wants.",
     "stated practice", "explicit", "P1", ["DOC036:W0026", "DOC036:W0027"],
     [ev("DOC036:T052", "if I plan to use it.", "Not log out myself.")])

cand("C034",
     "Needs to find local vendors, their location, phone number and products quickly when he is new to a place and staying only a short time.",
     "stated need, positively resolved by the app", "explicit", "P1", ["DOC036:W0028", "DOC036:W0029"],
     [ev("DOC036:T056", "when you go to a new place.", "you don't know what they have to offer."),
      ev("DOC036:T056", "an app like Instagram, with these accounts on them.", "which products they have."),
      ev("DOC036:T056", "for someone like me, who is probably in a place for a very short time", "very short time")])

cand("C035",
     "Does not deliberately choose Instagram over alternatives; he uses it out of convenience.",
     "fact about motivation", "explicit", "P1", ["DOC036:W0028", "DOC036:W0029"],
     [ev("DOC036:T056", "It's just out of convenience that I I use it.", "I I use it.")])

cand("C036",
     "Wants business pages to show the price of products, which they currently leave out.",
     "explicit feature request (should)", "explicit", "P2", ["DOC036:W0030"],
     [ev("DOC036:T058", "And that is also something I feel like they should put on the website on.", "the pages, the business."),
      ev("DOC036:T058", "They don't put the price of the products.", "what the products are.")])

cand("C037",
     "Asks the vendor for the price of the product by phone or WhatsApp.",
     "described routine", "explicit", "P1", ["DOC036:W0030"],
     [ev("DOC036:T058", "And I would say, I saw this product and this product can I know the cost of it?", "the cost of it?")])

cand("C038",
     "Completes a purchase by asking for the payment number, paying, confirming the delivery address and waiting for the dispatch call to pick the product up.",
     "described routine", "explicit", "P1", ["DOC036:W0030"],
     [ev("DOC036:T058", "I would go ahead to ask for the phone number I can use for the payment.", "for the payment."),
      ev("DOC036:T058", "And I once I conduct that payment.", "should be delivered to.")])

cand("C039",
     "Expects a call when the product is about to be dispatched or has reached his home so he can pick it up.",
     "stated expectation", "explicit", "P1", ["DOC036:W0030"],
     [ev("DOC036:T058", "They'll give me a phone call.", "I should come pick it up")])

cand("C040",
     "Observes that the ranking feature does not really work and that he reads the engagement pattern himself.",
     "belief", "explicit", "P1", ["DOC036:W0032"],
     [ev("DOC036:T062", "the feature for the ranking.", "It doesn't really run.")])

cand("C041",
     "Treats similar likes and comments across a gallery as a sign of a malicious account, and says this saved him money.",
     "reported practice with anecdote", "explicit", "P1", ["DOC036:W0032"],
     [ev("DOC036:T062", "if I go to your gallery, and I realize that your products more or less have similar likes and similar comments.", "It is fishy."),
      ev("DOC036:T062", "It just helps me to know which accounts are probably good", "I should not buy from."),
      ev("DOC036:T062", "And it saved me some money actually", "saved me some money actually")])

cand("C042",
     "Agrees to a feature request for anonymous browsing or anonymous posting.",
     "assent to an interviewer proposal", "explicit", "P2", ["DOC036:W0035", "DOC036:W0037"],
     [ev("DOC036:T072", "Yeah. Yes.", "Yeah. Yes.")])

cand("C043",
     "Says the interview covered everything.",
     "closing evaluation", "explicit", "P1", ["DOC036:W0038"],
     [ev("DOC036:T074", "I think you did.", "you covered everything.")])

# ---------------------------------------------------------------- goals
G = []


def goal(gid, statement, context, origin, evs, rationale, inference=None):
    G.append({
        "candidate_id": gid, "statement": statement, "actor": "Stakeholder",
        "context": context, "origin": origin, "inference": inference,
        "evidence": evs,
        "judgment": {"label": "direct", "rationale": rationale,
                     "supported_parts": [], "unsupported_parts": [],
                     "assumptions": [], "reasoning_steps": []},
    })


goal("G001",
     "Search by product term, adding a location term when the first results do not show what he wants, so that vendor accounts in his area come up.",
     ["applies when he already knows what product he wants", "location term is a fallback, not a default"],
     "explicit",
     [ev("DOC036:T012", "there you can now enter the name", "I would be like cakes."),
      ev("DOC036:T012", "it will search for like cake vendors in the area", "the area you are in right."),
      ev("DOC036:T012", "and if I don't see immediately", "the name of the location.")],
     "原句明确描述在搜索框输入产品名、系统返回所在区域卖家账号，并在未立即找到时补充地点词；受访者两次以 good/useful 正面评价，故按维持型目标保留。主体、对象、条件与原文一致，无超出部分。")

goal("G002",
     "Browse a vendor's product gallery with an open mind to discover and pick an item when he has no particular product in mind.",
     ["applies when he starts without a specific product in mind"],
     "explicit",
     [ev("DOC036:T022", "I think there are some times when I go with a very open mind", "I don't have a particular product in mind."),
      ev("DOC036:T022", "So I think in that way it's a good way", "choose in the moment of things"),
      ev("DOC036:T022", "The fact that I can see like a bunch of products from one vendor with different varieties.", "It's it's a really good thing.")],
     "原句描述无既定目标商品时逐张浏览卖家图片并当场挑选，并明确称这是 good way、really good thing；浏览与当场选择属同一核心动作及其结果，未额外拆分。")

goal("G003",
     "Screen vendor accounts by whether likes and comments are consistent across the gallery, in order to avoid buying from malicious accounts.",
     ["heuristic, not a verified rating: he says it only tells him which accounts are probably good"],
     "explicit",
     [ev("DOC036:T024", "That that was, that was, I think, an important feature.", "was a malicious account."),
      ev("DOC036:T062", "if I go to your gallery, and I realize that your products more or less have similar likes and similar comments.", "It is fishy."),
      ev("DOC036:T062", "It just helps me to know which accounts are probably good", "I should not buy from.")],
     "原句给出具体判据（同一图集内点赞/评论是否与账号历史一致）、目的（识别恶意账号、决定是否购买）与自述效果（省了钱）；他同时说明排名功能并不真正运行，判据来自他自己的观察，目标未把它写成系统保证。")

goal("G004",
     "Require the product to be delivered before paying when the vendor account looks suspicious, so that he does not lose his money.",
     ["conditional: applied to accounts he distrusts; his normal routine with trusted vendors is payment first"],
     "explicit",
     [ev("DOC036:T014", "I didn't lose my money", "you have to deliver before I pay you."),
      ev("DOC036:T014", "I actually saw some products like Louis flowers and cakes", "was actually a malicious account.")],
     "原句在恶意账号经历后明确说出“you have to deliver before I pay you”，并把它作为未损失钱的原因；T058 描述通常先付款再确认地址，属不同情境，已在目标条件与问题中保留该差异。")

goal("G005",
     "Reach the vendor on the phone number given in the account bio, by call or WhatsApp, rather than through the in-app chat, because that gets a quicker reply.",
     ["phone number is taken from the account bio", "stated as a preference (always prefer), not an absolute rule"],
     "explicit",
     [ev("DOC036:T016", "in the account, bio", "their contact information."),
      ev("DOC036:T016", "I would always prefer to", "the communication is quicker."),
      ev("DOC036:T016", "Since I I don't expect them to always be online", "Since I I don't expect them to always be online")],
     "原句明确联系渠道（bio 中的电话号码、电话或 WhatsApp）、替代方式（应用内聊天）与理由（更快，且不指望卖家一直在线）；保留“prefer”而非强制。")

goal("G006",
     "Show the price of products on business pages, which currently list products without prices.",
     ["stated as a request about the platform pages, not about his own behaviour"],
     "explicit",
     [ev("DOC036:T058", "And that is also something I feel like they should put on the website on.", "the pages, the business."),
      ev("DOC036:T058", "They don't put the price of the products.", "what the products are.")],
     "原句用 should 提出商业账号页面应放上价格，并说明现状是只展示产品不标价；未加入原文没有的因果或阈值。")

goal("G007",
     "Complete the purchase by paying the vendor and confirming the delivery address, so that the product is dispatched and he can collect it when the dispatch call comes.",
     ["payment number is obtained from the vendor", "pickup follows the vendor's call"],
     "explicit",
     [ev("DOC036:T058", "I would go ahead to ask for the phone number I can use for the payment.", "for the payment."),
      ev("DOC036:T058", "And I once I conduct that payment.", "should be delivered to."),
      ev("DOC036:T058", "They'll give me a phone call.", "I should come pick it up")],
     "原句完整叙述其下单方式：取得付款号码、付款、确认收货地址、等待发货电话并自取；属一个“完成下单”动作的步骤与预期结果，故合为一个目标而非按动词拆点。")

goal("G008",
     "Buy a specific occasion gift, such as a cake for his girlfriend on Valentine's Day, from an Instagram vendor.",
     ["occasions such as Valentine's Day", "product chosen to match what the recipient likes"],
     "explicit",
     [ev("DOC036:T010", "So I use Instagram mainly to shop", "Valentine's Day, for example."),
      ev("DOC036:T010", "So I would go on Instagram to get my my girlfriend", "from a really good spot"),
      ev("DOC036:T010", "And and I and I order from there.", "And and I and I order from there.")],
     "原句直接说明用 Instagram 购物、为女友买蛋糕并在该处下单；主体、场合、对象与结果均来自原文。")

goal("G009",
     "Search and view vendor profiles without signing in, so that he can use the app without an account session.",
     ["explicitly includes viewing a vendor profile", "he still signs in when he plans to buy"],
     "explicit",
     [ev("DOC036:T024", "so I would have loved to use the application without signing in", "without signing in right"),
      ev("DOC036:T052", "I cannot access anything in the app.", "it's a bit disturbing."),
      ev("DOC036:T052", "I would have hoped that.", "without needing to log in")],
     "原句用 would have loved / would have hoped 明确提出免登录使用，并把查看卖家主页也列入范围；属明确的改进意愿。")

goal("G010",
     "Keep his online presence visible only to very close friends, so that strangers cannot tell when he is browsing.",
     ["applies to online status while using the app"],
     "explicit",
     [ev("DOC036:T024", "Sometimes I don't want someone to know online.", "And I'm and I'm out of it right?"),
      ev("DOC036:T026", "if I'm online, I would expect that just my very close friends would see I'm online.", "would see I'm online.")],
     "原句同时给出场景（只想搜完就走、不想被知道在线）与期望范围（只有非常亲近的朋友能看到在线状态），两点一致，未扩大为完全隐身。")

goal("G011",
     "Keep his account private so that only very close friends can see what he posts.",
     ["he already runs a private account; goal is to keep that state"],
     "explicit",
     [ev("DOC036:T026", "then I make sure I have a private account", "So only very close friends of me."),
      ev("DOC036:T026", "So if I post something, if someone in the public will not have access to it", "which is good")],
     "原句说明其账号当前为私密、只有非常亲近的朋友能看到发布内容，并称这样 good；这是对现状的正面维持意图，证据为明确的当下实践加评价。")

goal("G012",
     "Confine his use of the app to occasions when he has a concrete need, logging out, deleting the app and clearing the history so that it is not easy to open.",
     ["reason: social browsing influences purchases and consumes time", "exception: he stays logged in during a planned shopping period such as Valentine's Day"],
     "explicit",
     [ev("DOC036:T032", "So I try to stay away from it when I'm when I'm not having any use for it", "a need for it."),
      ev("DOC036:T052", "I just I just kinda lock out myself", "kind of delete the history of it"),
      ev("DOC036:T052", "so that I don't have to, you know, access it easily.", "I only access it when I need something.")],
     "原句给出限制使用的目的（避免被内容影响、只在使用时打开）与具体做法（登出、删应用、清历史），并给出 Valentine's 期间保持登录的例外，均保留在目标与条件中。")

goal("G013",
     "Keep previously searched vendors in a saved list so that a repeat purchase does not require searching again.",
     ["based on his appraisal of the saved-search dropdown"],
     "explicit",
     [ev("DOC036:T024", "It's gonna save my search results right in a dropdown.", "I can just pick one I used in the past.")],
     "原句说明搜索结果被保存在下拉中、一个月后仍可找到，并称这是 good feature，因为不必每次重新搜索；按维持型目标保留，未升级为强制。")

goal("G014",
     "Quickly find local vendors and their location, phone number and product range when he is new to a place and staying only briefly.",
     ["arises when he has moved to a new place", "he uses Instagram out of convenience, not as a deliberate platform choice"],
     "explicit",
     [ev("DOC036:T056", "when you go to a new place.", "you don't know what they have to offer."),
      ev("DOC036:T056", "an app like Instagram, with these accounts on them.", "which products they have."),
      ev("DOC036:T056", "for someone like me, who is probably in a place for a very short time", "very short time")],
     "原句说明在新地方、停留很短时不知道有哪些卖家，而账号资料中的位置、电话、产品信息很有帮助；目标只保留这一被明确称赞的结果，未外推为平台定位功能需求。")

goal("G015",
     "Preview a vendor's designs on Instagram to identify what to look for at a physical market.",
     ["second shopping use case, beside ordering through the app"],
     "explicit",
     [ev("DOC036:T010", "see the designs they have in store.", "These designs I would have seen like online.")],
     "原句把“先在网上看卖家展示的设计、再去实体市场找同款”列为两个主要使用场景之一；转写中 purchase address / this plot 明显为 dresses 之类识别噪声，目标按可判读的设计/款式表述，识别风险记入 limitations。")

# ---------------------------------------------------------------- assemble
spec = {
    "document_id": "DOC036",
    "raw_candidates": C,
    "goals": G,
    "review_questions": [
        {"candidate_ids": ["G004", "G007"],
         "question": "先交付后付款（T014）与先付款再确认地址（T058）如何并存？是否只对可疑账号采用先交付后付款？",
         "reason": "同一受访者给出两种相反顺序，需确认适用条件，否则两个目标可能被误读为冲突或互相覆盖。"},
        {"candidate_ids": ["G006", "G005"],
         "question": "页面标价是否会削弱他向卖家询价的现有做法？他提到标价后人们可能不再询问产品、卖家也就得不到价格反馈，这一顾虑是否应写入目标条件？",
         "reason": "原句在提出标价后紧接着给出一个方向相反的猜测，语义不完全确定。"},
        {"candidate_ids": ["G009", "G012"],
         "question": "免登录浏览（G009）与把使用限制在有需要的场合（G012）之间如何取舍？更省事的匿名访问是否会增加他原本刻意限制的使用？",
         "reason": "两条目标指向相反方向的使用便利性，原文未处理这一张力。"},
        {"candidate_ids": ["G003"],
         "question": "点赞/评论一致性只是他自己的启发式判断，是否需要保留为“不保证识别准确”的显式条件？",
         "reason": "他说排名功能并不真正运行、只是“probably good”，若写成系统能力会超出原文。"},
    ],
    "limitations": [
        "访谈为单次英文转写，存在明显识别噪声：wonder 疑为 Rwanda、purchase address / this plot 疑为 dresses、T047 出现 30Â min 乱码；相关目标只保留可判读含义并在此登记。",
        "原文未给出任何量化阈值（响应时间、点赞数、价格区间），目标中不补造数值。",
        "受访者对采访者提出的 anonymous posting 只回“Yeah. Yes.”，未展开，故不单独建目标。",
    ],
    "ledger": {
        "model": "deepseek-v4.1-flash",
        "temperature": "unknown",
        "budget": "1 initial pass + <=2 repair rounds",
        "usage": "unknown",
        "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        "prompt_revision": "task-prompt-v1",
        "planned_passes": 2,
        "stop_reason": "38 个窗口全部处理，整篇回查后无新增有据意图，剩余分歧（付款顺序、标价顾虑、匿名与限用的张力）原文无法解决，按未决问题保留。",
        "passes": [
            {"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
             "window_results": [{"window_id": "DOC036:W%04d" % i, "status": "processed", "reason": ""} for i in range(1, 39)]},
            {"pass_id": "P2", "kind": "full_context", "context": "isolated", "status": "completed",
             "window_results": [{"window_id": "DOC036:W%04d" % i, "status": "processed", "reason": ""} for i in range(1, 39)]},
        ],
        "full_context_review": {
            "status": "completed",
            "reason": "读完 77 轮后按 38 个重叠窗口逐窗处理，再通篇回查：核对 T015/T017/T019/T033/T051/T053/T069/T071 等采访者复述是否被误当受访者意图；核对 T052 与 T024 的登录抱怨是否同一诉求；核对 T014 与 T058 的付款顺序差异；核对 T062 对排名功能的更正是否推翻 T024 的互动信号判断；补入 P2 的价格标价请求与匿名发帖回应。",
        },
        "entries": [],
        "source_checks": [],
    },
    "decisions": {"relations": [], "groups": [], "questions": [], "reassessments": []},
}

# ---------------------------------------------------------------- ledger entries
DISPO = {
    "C001": ("keep", ["G008"], "主候选：为场合礼物在 Instagram 找卖家并下单，构成 G008 的核心动作与结果。"),
    "C002": ("keep", ["G015"], "第二个购物场景（先看设计再去实体市场找同款）有独立意图与场景，保留为 G015。"),
    "C003": ("merge", ["G008"], "同句解释选品偏好（女友爱吃蛋糕），属 G008 的选品依据，不单独成目标。"),
    "C004": ("keep", ["G001"], "搜索框输入产品名、返回本地区卖家，是 G001 的核心动作。"),
    "C005": ("merge", ["G001"], "补地点词是同一搜索动作的触发条件，并入 G001，避免按步骤机械拆点。"),
    "C006": ("merge", ["G001"], "对搜索有用性的评价，是 G001 作为维持型目标的语气依据。"),
    "C007": ("exclude", [], "障碍描述（无直接结算、须自行联系），已由 G005 的联系方式与 G008 的购买结果承接，不另立目标。"),
    "C008": ("exclude", [], "恶意账号风险背景，支撑 G003 的筛选目的与 G004 的防护做法，本身不是目标。"),
    "C009": ("keep", ["G004"], "明确的先交付后付款规则，保留为条件性避免目标 G004。"),
    "C010": ("merge", ["G005"], "从 bio 取电话号码是联系卖家的前置步骤，并入 G005 的条件。"),
    "C011": ("keep", ["G005"], "电话/WhatsApp 优先于应用内聊天并有理由，构成 G005。"),
    "C012": ("merge", ["G005"], "不指望卖家一直在线的说明是偏好理由，并入 G005 语境。"),
    "C013": ("merge", ["G005"], "活跃账号响应快的观察支持“电话更快”的判断，不另立目标。"),
    "C014": ("keep", ["G002"], "无既定商品时逐图浏览并当场挑选，构成 G002。"),
    "C015": ("merge", ["G002"], "看重单卖家多款式，属 G002 的对象特征，不独立。"),
    "C016": ("merge", ["G002"], "当场选择的灵活性是 G002 的预期结果，非独立动作。"),
    "C017": ("keep", ["G009"], "免登录使用是明确愿望，构成 G009。"),
    "C018": ("merge", ["G009"], "登录耗时的抱怨是 G009 的理由。"),
    "C019": ("keep", ["G010"], "不想被知道在线并希望搜完即走，构成 G010 的场景。"),
    "C020": ("keep", ["G013"], "保存搜索结果的正面评价独立于免登录诉求，保留为 G013。"),
    "C021": ("merge", ["G003"], "点赞/评论作为识别信号，与 T062 的判据合并为 G003。"),
    "C022": ("keep", ["G011"], "私密账号与仅好友可见，构成 G011。"),
    "C023": ("merge", ["G010"], "在线状态只给好友看，与 T024 的匿名诉求合并为 G010。"),
    "C024": ("merge", ["G011"], "对公开分享后果的信念是 G011 的理由，按信念记录不作事实。"),
    "C025": ("exclude", [], "对社交连接功能的正面评价；采访者已明确把范围收窄到购物，且无改进或维持要求。"),
    "C026": ("exclude", [], "重连朋友的好处属社交功能，超出本次购物讨论范围，也无改变意图。"),
    "C027": ("keep", ["G012"], "限制使用并只在有需要时打开，构成 G012 的核心动作；影响购买的理由写入条件。"),
    "C028": ("exclude", [], "对成瘾性与耗时的抱怨作为 G012 的障碍背景记录，本身没有独立补救动作。"),
    "C029": ("exclude", [], "对关注明星账号的个人看法，与购物目标无关。"),
    "C030": ("exclude", [], "groups 使用情况的事实陈述，无意图。"),
    "C031": ("merge", ["G009"], "T052 的登录障碍与 T024 的免登录愿望是同一诉求，合并为 G009。"),
    "C032": ("merge", ["G012"], "登出、删应用、清历史是 G012 的具体做法。"),
    "C033": ("merge", ["G012"], "Valentine's 期间保持登录是 G012 的例外情形，写入条件。"),
    "C034": ("keep", ["G014"], "新地方短住时快速找到本地卖家及其信息，构成 G014。"),
    "C035": ("exclude", [], "选择动机的事实说明（出于便利），已写入 G014 条件，不另立目标。"),
    "C036": ("keep", ["G006"], "用 should 提出页面标价，构成 G006。"),
    "C037": ("merge", ["G006"], "询问价格是标价缺失下的现做法，作为 G006 的背景。"),
    "C038": ("keep", ["G007"], "付款—确认地址—等发货电话—自取，构成一个完成下单目标 G007。"),
    "C039": ("merge", ["G007"], "发货电话与自取是 G007 的预期结果。"),
    "C040": ("merge", ["G003"], "排名功能并不真正运行，用于限定 G003 判据来自本人观察，不另立目标。"),
    "C041": ("merge", ["G003"], "同类账号的点赞/评论分布判据与 T024 合并为 G003。"),
    "C042": ("uncertain", [], "匿名浏览部分已由 G009 承接；匿名发帖仅采访者提出、受访者答 Yeah. Yes. 未展开，不单独建目标，保留待确认。"),
    "C043": ("exclude", [], "收尾礼貌评价，无目标内容。"),
}
for c in C:
    d, gids, reason = DISPO[c["candidate_id"]]
    spec["ledger"]["entries"].append({
        "candidate_id": c["candidate_id"], "disposition": d,
        "final_goal_ids": gids, "reason": reason,
    })

CHECKS = [
    ("S1", [("DOC036:T010", "So I use Instagram mainly to shop", "Valentine's Day, for example.")],
     ["C001", "C003"], ["G008"], "represented", "购物主用途与场合礼物的原句，已由 G008 承接。"),
    ("S2", [("DOC036:T012", "it will search for like cake vendors in the area", "the area you are in right."),
            ("DOC036:T012", "and if I don't see immediately", "the name of the location.")],
     ["C004", "C005"], ["G001"], "represented", "搜索与补地点词的条件已进入 G001 的条件。"),
    ("S3", [("DOC036:T014", "you need to still get in touch with the vendor", "the product sent to you.")],
     ["C007", "C011"], ["G005"], "represented", "须自行联系卖家的障碍由 G005 的联系方式目标承接，未生成为独立目标。"),
    ("S4", [("DOC036:T014", "I didn't lose my money", "you have to deliver before I pay you.")],
     ["C009"], ["G004"], "represented", "先交付后付款的规则原句，保留为条件性目标 G004。"),
    ("S5", [("DOC036:T058", "I would go ahead to ask for the phone number I can use for the payment.", "for the payment."),
            ("DOC036:T058", "And I once I conduct that payment.", "should be delivered to.")],
     ["C038"], ["G007"], "represented", "与 S4 相反顺序的付款描述，作为 G007 保留，差异进入问题。"),
    ("S6", [("DOC036:T024", "so I would have loved to use the application without signing in", "without signing in right")],
     ["C017", "C031"], ["G009"], "represented", "免登录使用的愿望原句，已由 G009 承接。"),
    ("S7", [("DOC036:T026", "if I'm online, I would expect that just my very close friends would see I'm online.", "would see I'm online.")],
     ["C023", "C022"], ["G010", "G011"], "represented", "在线状态与发布内容的可见范围分别进入 G010 与 G011。"),
    ("S8", [("DOC036:T032", "So I try to stay away from it when I'm when I'm not having any use for it", "a need for it.")],
     ["C027", "C028"], ["G012"], "represented", "限制使用的意图进入 G012；同段的成瘾性抱怨按障碍背景排除。"),
    ("S9", [("DOC036:T056", "an app like Instagram, with these accounts on them.", "which products they have.")],
     ["C034", "C035"], ["G014"], "represented", "新地方找卖家及其位置/电话/产品的需要，已由 G014 承接。"),
    ("S10", [("DOC036:T058", "And that is also something I feel like they should put on the website on.", "the pages, the business.")],
     ["C036"], ["G006"], "represented", "页面标价的 should 请求，已由 G006 承接；紧随其后的反向猜测记入问题。"),
    ("S11", [("DOC036:T062", "the feature for the ranking.", "It doesn't really run.")],
     ["C040"], ["G003"], "represented", "排名功能不运行的更正，用于限定 G003 判据来源，未删去 G003。"),
    ("S12", [("DOC036:T072", "Yeah. Yes.", "Yeah. Yes.")],
     ["C042"], [], "uncertain", "对采访者匿名发帖提议的一句同意，无进一步内容，保留 uncertain。"),
    ("S13", [("DOC036:T044", "actually, I haven't really used groups.", "I haven't really used groups.")],
     ["C030"], [], "excluded", "groups 使用事实，无目标。"),
    ("S14", [("DOC036:T030", "I find that component really helpful as well to connect with people here.", "connect with people here.")],
     ["C025", "C026"], [], "excluded", "社交功能正面评价，访谈已收窄范围到购物，按背景排除。"),
]
for cid, evs, cands, gids, outcome, reason in CHECKS:
    spec["ledger"]["source_checks"].append({
        "check_id": cid,
        "evidence_candidates": [ev(s, a, b) for (s, a, b) in evs],
        "candidate_ids": cands, "final_goal_ids": gids,
        "outcome": outcome, "reason": reason,
    })

# ---------------------------------------------------------------- decisions
REL = [
    ("R1", "G001", "G008", "operationalization", ["他在已知道要买什么时先搜索卖家，再从该卖家下单"],
     "搜索返回卖家账号是他在 Instagram 完成购买的第一步；T016 也描述搜索后进入账号 bio 再联系。方向为方式→目的，不声称搜索保证买到。",
     [("DOC036:T016", "Yes, so I would search in the box", "the account would come up."),
      ("DOC036:T010", "And and I and I order from there.", "And and I and I order from there.")]),
    ("R2", "G005", "G008", "operationalization", ["卖家可电话或 WhatsApp 联系"],
     "原句明确必须联系卖家才能让对方把货发出，联系方式目标是完成购买的手段。",
     [("DOC036:T014", "you need to still get in touch with the vendor", "the product sent to you.")]),
    ("R3", "G007", "G008", "operationalization", ["卖家接受先付款后发货"],
     "付款并确认地址是完成下单的实际方式，原句给出该步骤与“发货到我给的地址”的目的。",
     [("DOC036:T058", "And I once I conduct that payment.", "should be delivered to.")]),
    ("R4", "G003", "G008", "contribution", ["他的判据只是启发式"],
     "按互动一致性筛选账号帮助他决定从谁那里买，能降低买到假货的风险，但不保证购买成功。",
     [("DOC036:T062", "It just helps me to know which accounts are probably good", "I should not buy from.")]),
    ("R5", "G004", "G008", "contribution", ["仅对可疑账号采用"],
     "先交付后付款是他避免在购买中损失钱的防护做法，帮助而非保证购买完成。",
     [("DOC036:T014", "I didn't lose my money", "you have to deliver before I pay you.")]),
    ("R6", "G002", "G008", "contribution", ["他一开始没有明确商品"],
     "无既定目标时浏览图集并当场挑选，帮助他决定买什么，属对购买的帮助而非充分实现。",
     [("DOC036:T022", "So I think in that way it's a good way", "choose in the moment of things")]),
    ("R7", "G009", "G010", "contribution", ["他希望搜完即走、不留下在线痕迹"],
     "免登录使用直接减少暴露在线状态的机会，因此帮助实现只让好友看到在线状态；但不等于完全隐身（IP、设备等未讨论）。",
     [("DOC036:T024", "Sometimes I don't want someone to know online.", "And I'm and I'm out of it right?")]),
    ("R8", "G001", "G014", "operationalization", ["他在新地方、停留时间短"],
     "按产品词搜索并返回本地区卖家，是新到一地时快速找到本地卖家的具体方式。",
     [("DOC036:T012", "it will search for like cake vendors in the area", "the area you are in right.")]),
]
for rid, s, t, typ, conds, rationale, quotes in REL:
    spec["decisions"]["relations"].append({
        "relation_id": rid, "source_id": s, "target_id": t, "type": typ,
        "status": "supported", "conditions": conds, "assumptions": [],
        "rationale": rationale, "evidence_ids": [],
        "evidence_quotes": [ev(a, b, c) for (a, b, c) in quotes],
    })

spec["decisions"]["groups"].append({
    "group_id": "GR1", "parent_id": "G008",
    "child_ids": ["G001", "G003", "G005", "G007"],
    "kind": "and", "status": "proposed", "completeness": "partial",
    "rationale": "流程语义上，要在 Instagram 从卖家处买到礼物，至少要找到卖家、判断是否可信、联系上并完成付款与收货地址确认，四者缺一不可；但原文同时显示付款后仍可能收不到货（恶意账号），组内没有交付保障，因此只作为待确认的 AND 候选，不宣称共同充分。",
    "assumptions": ["卖家真实存在且愿意按描述发货", "买家能在搜索与图集中找到目标卖家"],
    "evidence_ids": [],
    "evidence_quotes": [ev("DOC036:T014", "they will tell you to send the money.", "you've lost the money"),
                        ev("DOC036:T016", "Yes, so I would search in the box", "the account would come up."),
                        ev("DOC036:T058", "And I once I conduct that payment.", "should be delivered to.")],
    "relation_ids": ["R1", "R2", "R3", "R4"],
    "checks": [
        {"kind": "normal", "origin": "analysis_assumption",
         "scenario": "买家搜到合适卖家，图集互动正常，电话联系上并谈好价格，付款后给出地址，卖家按约发货并电话通知取货。",
         "outcome": "supports",
         "rationale": "该情形下四个子目标依次满足即可完成一次购买，流程上没有缺项；仅为分析假设，不是原文叙述的成功案例。"},
        {"kind": "exception", "origin": "analysis_assumption",
         "scenario": "账号伪装出正常互动（点赞评论看似合理）仍可能是恶意账号，收款后不发货且无法追踪（依据 T014 的亲身经历构造）。",
         "outcome": "counterexample",
         "rationale": "T014 明确出现过此类账号：筛选（G003）只是启发式，付款（G007）在交付前完成，组内没有交付保障或申诉手段，故不满足共同充分。",
         "evidence_ids": []},
        {"kind": "exception", "origin": "analysis_assumption",
         "scenario": "卖家长期不回复或拒绝电话联系，只在应用内聊天回复。",
         "outcome": "unknown",
         "rationale": "原文只说活跃账号回复快、自己不指望对方总在线，未说明联系不上时如何继续，无法判断该情形是否仍能完成购买。"},
    ],
})

spec["decisions"]["questions"] = [
    {"target_type": "group", "target_id": "GR1",
     "message": "GR1 目前只是 partial：异常场景（伪装互动的账号收款不发货）无法由子目标覆盖，是否应把交付保障/申诉手段作为独立目标补入后再评估成立？"},
    {"target_type": "goal", "target_id": "G004",
     "message": "先交付后付款只适用于可疑账号，还是对所有卖家都适用？T058 描述的是先付款再确认地址。"},
    {"target_type": "goal", "target_id": "G006",
     "message": "页面标价是否应附带“可能减少询价、卖家少获价格反馈”的顾虑？原句紧接着给出这一反向猜测，含义不确定。"},
    {"target_type": "goal", "target_id": "G009",
     "message": "免登录浏览与 G012（把使用限制在有需要的场合）方向相反，是否需要明确优先顺序或限制条件？"},
    {"target_type": "model", "target_id": "DOC036-goal-model",
     "message": "已检查但未成立的组候选：(1) 以 G008 为父、{G001,G002} 为子——搜索与浏览是不同情形下的替代选品方式，属 OR 而非共同必要；(2) 以 G014 为父、{G001,G013} 为子——搜索与保存历史是可互换的召回手段，非缺一不可；(3) 以隐私为父、{G010,G011} 为子——父目标为分析者构造，且未覆盖资料页、关注列表等其他泄露渠道，异常场景有缺口。"},
    {"target_type": "model", "target_id": "DOC036-goal-model",
     "message": "已检查但未建立的联系：G006→G007（标价是否促成付款，原文未述）；G011→G010（私密账号与在线状态是两套独立控制，互不覆盖）；G015→G008（实体市场购买与线上下单是并列渠道，非手段—目的）；G012→G009（方向相反，不构成支持）。"},
    {"target_type": "relation", "target_id": "R5",
     "message": "R5 的帮助关系以“只对可疑账号先交付后付款”为条件；若该条件不成立（他对所有卖家都先付款），R5 应改判为 proposed 或移除。"},
]

json.dump(spec, open(os.path.join(BASE, "spec.json"), "w", encoding="utf-8", newline="\n"),
          ensure_ascii=False, indent=2)

if problems:
    print("PROBLEMS:")
    for p in problems:
        print(p)
    sys.exit(1)
print("ok candidates=%d goals=%d" % (len(C), len(G)))
