# -*- coding: utf-8 -*-
"""Build spec.json for DOC033 with exact-quote verification."""
import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(BASE, "source", "DOC033.json"), encoding="utf-8"))
turns = {t["source_id"]: t for t in src["turns"]}
windows = json.load(open(os.path.join(BASE, "work", "source-windows.json"), encoding="utf-8"))["windows"]

errors = []


def ev(sid, quote, role="basis"):
    if sid not in turns:
        errors.append(("missing turn", sid))
        return {"source_id": sid, "quote": quote, "role": role}
    text = turns[sid]["text"]
    n = text.count(quote)
    if n != 1:
        errors.append((sid, n, quote))
    return {"source_id": sid, "quote": quote, "role": role}


C = []  # candidates


def cand(statement, evid, modality, context=None, origin="explicit", pid="P1"):
    cid = "C%03d" % (len(C) + 1)
    C.append({
        "candidate_id": cid,
        "statement": statement,
        "actor": "Stakeholder",
        "modality": modality,
        "context": context or [],
        "origin": origin,
        "pass_id": pid,
        "evidence": evid,
    })
    return cid


c001 = cand("Uses only YouTube for watching videos and no other platform.",
            [ev("DOC033:T013", "I actually only use Youtube for watching videos, I don't use any other platforms.")],
            "fact, stated plainly", ["platform scope background"])

c002 = cand("Uses YouTube Shorts when bored to be entertained and occupy the mind during filler time.",
            [ev("DOC033:T021", "So Youtube shorts is when I'm bored and I want to be entertained. or when I just want to. you know, think about other things.")],
            "habitual use, asserted", ["filler time"])

c003 = cand("Uses long-form content to dive deeper into a subject.",
            [ev("DOC033:T021", "And long form content is, for when like I said I'd I'd want to dive deeper into a subject. That's when I watch like a full video.")],
            "habitual use, asserted", ["deliberate search for a full video"])

c004 = cand("Keeps long-form content playing in the background while performing other tasks on the laptop.",
            [ev("DOC033:T023", "regarding long form content. I like to keep it playing in the background sometimes when I'm performing like other tasks on my laptop.")],
            "preference ('I like to'), sometimes", ["on the laptop"])

c005 = cand("Listens mainly to the audio rather than watching the video, having little patience for watching.",
            [ev("DOC033:T025", "I listen mainly to the audio. I don't have that much patience for watching the video most of the time.")],
            "stated preference, 'most of the time'", ["most of the time"])

c006 = cand("Uses YouTube to listen to things more than to watch things.",
            [ev("DOC033:T041", "I use it to listen to things more than watching things.")],
            "general self-description", [])

c007 = cand("Unwinds with YouTube Shorts and also plays long-form content in the background as main uses.",
            [ev("DOC033:T045", "one would be like unwinding with Youtube shorts. the other would be playing long form content in the background.")],
            "list of main uses", ["part of the five most important uses"])

c009 = cand("Plays videos or white noise to fall asleep, not frequently but regularly enough to count.",
            [ev("DOC033:T045", "Is playing videos to fall asleep like leaving some sort of white noise on.")],
            "occasional ('not that frequent but does happen')", ["not frequent"])

c010 = cand("Listens to music on YouTube.",
            [ev("DOC033:T045", "and listening to music, probably to be sick.")],
            "listed use, purpose garbled in transcript", ["occasional use"])

c011 = cand("Never searches within Shorts and finds searching in Shorts hard.",
            [ev("DOC033:T049", "I don't think I ever search for anything in shorts. And it's also really hard to search in shorts.")],
            "stated limitation", [])

c012 = cand("Relies on clicking around the personalised YouTube recommendations most of the time.",
            [ev("DOC033:T049", "I can just click around in my Youtube recommendations most of the time.")],
            "habitual behaviour", [])

c013 = cand("Keeps a personalised feed built from viewing history, without following creators.",
            [ev("DOC033:T051", "I think, just based off of my viewing history. It's my feed has been customized.")],
            "stated current setup", [])

c014 = cand("Wants recommendations related to what he wants to watch instead of unrelated recommendations all over the feed, which annoy him when he wants to relax.",
            [ev("DOC033:T053", "seeing recommendations that were not related to what I wanted to watch all over my feed was pretty annoying when all I wanted to do was relax.")],
            "explicit complaint plus desired state", ["when wanting to relax"])

c015 = cand("Turned viewing history on to get the recommendations he wanted.",
            [ev("DOC033:T053", "So I actually switched on viewing history.")],
            "action already taken", [])

c016 = cand("Values the upside of a personalised feed and sees no visible downside to leaving watch history on.",
            [ev("DOC033:T057", "And there are upsides of me having a personalized feed.")],
            "stated belief", [])

c017 = cand("Revisits videos from memory rather than saving them to a watch-later list, preferring to start afresh by current mood.",
            [ev("DOC033:T061", "I've never had the thought of like safe to watch later, or like any of that. I don't think that works for me.")],
            "personal habit and preference", [])

c018 = cand("Uses mindless Shorts scrolling to transition from sleep to reality in the morning.",
            [ev("DOC033:T063", "as soon as I wake up when I'm trying to transition from whatever headspace I was in while sleeping like if I had a dream or something to like, bring myself back down to reality. mindlessly scrolling on Youtube helps.")],
            "reported benefit", ["morning"])

c019 = cand("Uses YouTube to eat and relax for a bit after coming back, before starting homework again.",
            [ev("DOC033:T063", "when I come back from the cave, and I want to like, eat and relax for a bit before I get started with homework again. That's when it it's also really helpful.")],
            "reported benefit", ["before homework"])

c020 = cand("Uses long-form content to keep one portion of the brain occupied while the other portion works on something else.",
            [ev("DOC033:T065", "Long form content is useful for me to keep one portion of my brain occupied while the other portion is busy doing something else.")],
            "reported benefit, with exception when too absorbed in work", ["while doing other tasks"])

c021 = cand("Distinguishes Shorts from long-form videos by layout, heading and timestamps in the feed.",
            [ev("DOC033:T087", "Shorts are in portrait mode. They are under the heading called Shorts, and they don't have the timestamp on visible on them.")],
            "description of current UI", [])

c022 = cand("Clicks a video, then changes the tab and goes back to work to keep it playing in the background.",
            [ev("DOC033:T095", "So I would click on the video. and then I would just change the tab and go back to what I was working on.")],
            "described procedure", ["on the laptop"])

c023 = cand("Sometimes increases playback speed but never decreases it.",
            [ev("DOC033:T107", "To increase the speed. Usually not. You never usually to decrease it.")],
            "feature-use habit, 'sometimes'", [])

c024 = cand("Expects to use the sleep timer although he has never used it.",
            [ev("DOC033:T107", "Sleep timer. is useful again. I've never used it, but I probably will.")],
            "speculation about future use", [])

c025 = cand("Finds the video-player control bar intuitive and has no complaints about it.",
            [ev("DOC033:T119", "Yeah, I don't think I've ever had like complaints about this bar.")],
            "satisfaction, asserted", [])

c026 = cand("Values YouTube as the largest accessible repository of videos.",
            [ev("DOC033:T121", "It's probably like the largest accessible repository of videos.")],
            "stated like, with reasoning", [])

c027 = cand("Wants enough volume of content to keep looking until he finds something he likes.",
            [ev("DOC033:T123", "But now I can keep looking until I find something I like, just because of, like the sheer volume of content available.")],
            "counterfactual reasoning (would not have liked a smaller set)", [])

c028 = cand("Uses the duration filter (over 20 minutes) when searching for long-form content.",
            [ev("DOC033:T129", "the time filter because when I'm trying to search for long form content"),
             ev("DOC033:T135", "So I would try to look for over 20\u00c2\u00a0min.")],
            "habitual use, 'helps me filter out a video'", ["long-form search"])

c029 = cand("Uses duration and upload-date filters to find in-depth and recent videos when learning a technical concept.",
            [ev("DOC033:T135", "So duration helps me find like the kind of content I'm looking for. and same with the upload date.")],
            "explained purpose", ["technical concepts that evolve over time"])

c030 = cand("Shares YouTube Shorts on WhatsApp to keep in touch with friends and family.",
            [ev("DOC033:T137", "I use the share button to share videos shorts on Whatsapp with. to keep in touch with friends and family.")],
            "habitual use", ["Shorts only"])

c031 = cand("Would not send anything longer than a Short to someone.",
            [ev("DOC033:T139", "No, I would hate to send anything longer than a short to someone.")],
            "strong preference ('would hate')", ["share scope"])

c032 = cand("Finds it hard to find a Short again after watching it because only random details are remembered.",
            [ev("DOC033:T141", "It's like hard to find a short once you watched it because you remember random details about it.")],
            "biggest reported frustration", [])

c033 = cand("Could not find a previously watched Short he wanted to send to his sister, remembering only what happened in it.",
            [ev("DOC033:T143", "I think it was related to like wanting to send something to my sister that I had watched previously. but I could only remember, like maybe like what happened in the short and that wasn't helping me find the actually short again.")],
            "concrete past instance", [])

c034 = cand("Reports that past issues were so easy to fix that he does not remember them.",
            [ev("DOC033:T147", "the fact that I can't remember that process at all means that if I had any issues they were probably super easy to fix")],
            "inference from lack of memory, hedged", [])

c035 = cand("Wants to erase a set of content from the feed immediately when tired of it, but finds no direct way to do so.",
            [ev("DOC033:T151", "sometimes when I'm tired of a set of things, then I want to immediately erase all of that into from my feed but there's like no direct way of doing that.")],
            "explicit want plus obstacle", [])

c036 = cand("Finds long advertisements, including two-hour advertisement videos, annoying when a video is left playing to sleep.",
            [ev("DOC033:T151", "But sometimes it goes into advertisements that themselves are 2\u00c2\u00a0h videos. I don't know how. And that's kind of yeah, that that's annoying.")],
            "annoyance, soft ('not deal breakers' later)", ["when leaving a video on to sleep"])

c037 = cand("Says the issues would be better if fixed but are not deal breakers and would not make him switch platforms.",
            [ev("DOC033:T155", "I mean, it would definitely be better if they're fixed, but not to the point where if a different platform has it.")],
            "priority statement", [])

c038 = cand("Ignores new and unfamiliar features, such as live videos, rather than exploring them.",
            [ev("DOC033:T161", "So I'm the kind of person who just ignores new features like I mentioned.")],
            "self-described coping habit", [])

c039 = cand("Wants to be able to search YouTube Shorts more effectively.",
            [ev("DOC033:T163", "I think the biggest thing for me is being able to search Youtube shorts more effectively.")],
            "explicit priority ('biggest thing for me')", [])

c040 = cand("Suggests temporarily refreshing watch history, or pausing a kind of video for a while and then showing new content, instead of a complete reset.",
            [ev("DOC033:T167", "sometimes people just want to refresh their watch history, but not like completely. but just for temporarily, because they just need a temporary refresher.")],
            "suggestion ('maybe'), options not decided", [])

c041 = cand("Says better Shorts search would make sharing videos later easier.",
            [ev("DOC033:T173", "searching Youtube shorts would help me share videos more easily, because sometimes I don't share videos as soon as I see them. But I want to share them later on.")],
            "explained benefit", [])

c042 = cand("Says a fresh start would not help his day-to-day routine and he has not felt that need for a long time.",
            [ev("DOC033:T173", "So the fresh start again would not help me in my day to day routine. It's not something I felt like in a long time.")],
            "hedged, low priority", [])

c043 = cand("Rates the overall experience 9 out of 10 and is pretty satisfied.",
            [ev("DOC033:T177", "Yeah, I would say it's 9. I mean, I'm I'm pretty satisfied.")],
            "satisfaction rating", [])

c044 = cand("Does not want too many things changed because change might make the experience worse.",
            [ev("DOC033:T179", "I kind of don't want them to change too many things, because. like like I said, it's pretty close to how useful it is to me. and I think changing things might just make it worse.")],
            "explicit wish, hedged by 'might'", [])

# ---------------- goals ----------------
GOALS = []
def goal(cid_statement, actor, context, evidence, label, rationale, origin="explicit", inference=None,
         supported=None, unsupported=None, assumptions=None, steps=None):
    gid = "G%03d" % (len(GOALS) + 1)
    GOALS.append({
        "candidate_id": gid,
        "statement": cid_statement,
        "actor": actor,
        "context": context,
        "origin": origin,
        "inference": inference,
        "evidence": evidence,
        "judgment": {
            "label": label,
            "rationale": rationale,
            "supported_parts": supported or [],
            "unsupported_parts": unsupported or [],
            "assumptions": assumptions or [],
            "reasoning_steps": steps or [],
        },
    })
    return gid


G1 = goal("Use YouTube Shorts to unwind and occupy my mind during filler time, including when bored, after waking up, and before starting homework.",
          "Stakeholder", ["filler time only (e.g., bored, morning transition, short break before homework)", "short-form tab on the phone"],
          [ev("DOC033:T021", "So Youtube shorts is when I'm bored and I want to be entertained. or when I just want to. you know, think about other things.")],
          "direct", "T021 明确说明 Shorts 用于无聊时取乐、占住思绪；T063 补充早晨过渡与作业前放松两个具体情境，属于同一放松目的的情境例，合并保留而非另立目标。")

G2 = goal("Watch long-form videos to dive deeper into a subject.",
          "Stakeholder", ["deliberate search for a full video on a subject"],
          [ev("DOC033:T021", "And long form content is, for when like I said I'd I'd want to dive deeper into a subject. That's when I watch like a full video.")],
          "direct", "T021 直接给出长视频的用途（深入某一主题），主体、对象、目的均一致。")

G3 = goal("Keep long-form content playing in the background on the laptop while performing other tasks, so that one part of the mind stays occupied.",
          "Stakeholder", ["on the laptop, not the mobile app", "listened to mainly as audio", "sometimes fails: when too absorbed in work he zones out and does not notice the video changed"],
          [ev("DOC033:T023", "regarding long form content. I like to keep it playing in the background sometimes when I'm performing like other tasks on my laptop."),
           ev("DOC033:T065", "Long form content is useful for me to keep one portion of my brain occupied while the other portion is busy doing something else.")],
          "direct", "T023 明确说喜欢在处理其他任务时后台播放，T065 给出目的（占用一部分注意力），T097 限定不在手机 app 上这样做，T065 同时给出会走神的例外，均保留。")

G4 = goal("Play videos or white noise to fall asleep.",
          "Stakeholder", ["not frequent, but it happens"],
          [ev("DOC033:T045", "Is playing videos to fall asleep like leaving some sort of white noise on.")],
          "direct", "T045 明确把“播放视频帮助入睡、留白噪音”列为一种用途，并说明频率不高；目标保留该低频限定。")

G5 = goal("Listen to music on YouTube.",
          "Stakeholder", ["occasional use, listed among the main uses", "the stated purpose in the transcript is garbled and is not included"],
          [ev("DOC033:T045", "and listening to music, probably to be sick.")],
          "direct", "T045 明确列出“听音乐”这一用途，故目标本身（听音乐）受支持；句尾“probably to be sick”识别不清，无法确定目的，因此目标不写目的，并在限制中说明。")

G6 = goal("Get recommendations that match what I want to watch, instead of unrelated videos filling the feed.",
          "Stakeholder", ["personalised feed derived from viewing history while signed in"],
          [ev("DOC033:T053", "seeing recommendations that were not related to what I wanted to watch all over my feed was pretty annoying when all I wanted to do was relax."),
           ev("DOC033:T057", "And there are upsides of me having a personalized feed.")],
          "direct", "T053 说出不希望首页充斥无关推荐、并因此打开观看历史；T057 明确个性化信息流是优点。相关推荐的诉求是明确表达的，不是分析者臆测。")

G7 = goal("Have access to a large, varied repository of videos so I can keep looking until I find something I like.",
          "Stakeholder", ["reported as a main reason for staying with YouTube"],
          [ev("DOC033:T121", "It's probably like the largest accessible repository of videos."),
           ev("DOC033:T123", "But now I can keep looking until I find something I like, just because of, like the sheer volume of content available.")],
          "direct", "T121 明确说喜欢这个“最大的可访问视频库”，T123 用反事实说明内容量让他能一直找到喜欢的为止，属于对现状的维持型目标。")

G8 = goal("Filter search results by duration (over 20 minutes) and upload date to find in-depth and recent videos on a technical concept.",
          "Stakeholder", ["filters used mainly for long-form search", "upload date used only sometimes"],
          [ev("DOC033:T129", "the time filter because when I'm trying to search for long form content"),
           ev("DOC033:T135", "So I would try to look for over 20\u00c2\u00a0min.")],
          "direct", "T129 说明搜索长内容时用时间/时长过滤，T135 明确“超过 20 分钟”以及上传日期用于找最新版本，阈值与用途均为原话。")

G9 = goal("Share YouTube Shorts with friends and family on WhatsApp to keep in touch.",
          "Stakeholder", ["Shorts only; would not send anything longer than a Short"],
          [ev("DOC033:T137", "I use the share button to share videos shorts on Whatsapp with. to keep in touch with friends and family.")],
          "direct", "T137 直接说明用分享按钮把 Shorts 发到 WhatsApp 以与亲友保持联系；T139 明确不会发比 Short 更长的内容，作为范围限定保留。")

G10 = goal("Search YouTube Shorts effectively to find a Short I watched before, for example to share it later.",
           "Stakeholder", ["titles and remembered details are not searchable; searching is currently hard"],
           [ev("DOC033:T163", "I think the biggest thing for me is being able to search Youtube shorts more effectively."),
            ev("DOC033:T141", "It's like hard to find a short once you watched it because you remember random details about it.")],
           "direct", "T163 明确说“最重要的一件事是能更有效地搜索 Shorts”，T141/T143 给出找不到已看 Short 的障碍与实例，T173 说明目的是之后分享；目标与这些含义一致。")

G11 = goal("Get a temporary fresh start in the feed by pausing or clearing a set of recommended content for a while, without fully clearing watch history.",
           "Stakeholder", ["occasional and low priority: not part of the daily routine and not felt for a long time", "offered as a possible option; current workaround is incognito or logging out"],
           [ev("DOC033:T167", "sometimes people just want to refresh their watch history, but not like completely. but just for temporarily, because they just need a temporary refresher."),
            ev("DOC033:T151", "sometimes when I'm tired of a set of things, then I want to immediately erase all of that into from my feed but there's like no direct way of doing that.")],
           "direct", "T151 明确说厌倦一批内容时想立刻从信息流清掉但无直接办法，T167 进一步提出“暂时刷新、不要完全清空”的方式；T173/T155 说明这是低频、非日常的软需求，保留其强度。")

G12 = goal("Avoid having long advertisement videos, such as two-hour ads, interrupt videos left playing to fall asleep.",
           "Stakeholder", ["ordinary ads are acceptable; only very long ads are annoying", "soft: would be better if fixed, but not a deal breaker"],
           [ev("DOC033:T151", "But sometimes it goes into advertisements that themselves are 2\u00c2\u00a0h videos. I don't know how. And that's kind of yeah, that that's annoying.")],
           "inferred", "原文没有直接用“希望避免”的句式，但明确说入睡时遇到两小时广告“annoying”，并在 T155 说“fixed 会更好”，有正面依据推断出避免此类长广告的意图；同时保留“普通广告不介意、不是 deal breaker”的限定。",
           origin="inferred",
           inference={"basis_candidate_ids": [G4], "reason": "从对两小时广告的负面评价与“修好会更好”的表述，推断希望入睡播放时不被打断。", "assumptions": ["受访者对造成困扰的长广告有避免意愿，而不只是随口抱怨"]},
           supported=["T151 明确区分普通广告（不介意）与两小时广告（annoying）", "T155 说问题修好会更好，说明存在改善意愿"])

G13 = goal("Keep the current YouTube experience stable by avoiding major changes.",
           "Stakeholder", ["current overall rating 9/10; change is seen as a regression risk"],
           [ev("DOC033:T179", "I kind of don't want them to change too many things, because. like like I said, it's pretty close to how useful it is to me. and I think changing things might just make it worse.")],
           "direct", "T179 明确说不想改太多，担心越改越差；T177 的 9 分满意度作为背景。属于维持型目标，不是分析者补的根。")

# ---------------- ledger ----------------
entries = []

def E(cid, disp, goals, reason):
    entries.append({"candidate_id": cid, "disposition": disp, "final_goal_ids": goals, "reason": reason})

E(c001, "exclude", [], "仅说明只用 YouTube、不用其他平台，是平台范围背景；未表达要达到或维持的状态，不构成目标。")
E(c002, "keep", [G1], "保留无聊时用 Shorts 取乐、占住思绪的核心动作；情境条件写入 context。")
E(c003, "keep", [G2], "保留用长视频深入主题的核心动作。")
E(c004, "keep", [G3], "保留在笔记本上后台播放长内容的动作；设备条件与收听方式写入 context。")
E(c005, "merge", [G3], "说明后台播放时主要听音频、没耐心看画面，是 G003 的收听方式，合并而非另立目标。")
E(c006, "exclude", [], "“听多于看”的总体比例是使用方式背景，已分别由 G003（主要听音频）、G005（听音乐）承接具体用途；不单独造泛化目标。")
E(c007, "split", [G1, G3], "同一句并列两个用途：Shorts 放松（G001）与长内容后台播放（G003），各自有独立结果与情境，按句意拆分。")
E(c009, "keep", [G4], "保留播放视频/白噪音助眠的用途，并保留“不频繁”的限定。")
E(c010, "keep", [G5], "保留听音乐这一用途；句尾目的识别不清，故目标不含目的。")
E(c011, "merge", [G10], "说明 Shorts 内不搜索且搜索困难，是 G010 的障碍依据，合并入该目标。")
E(c012, "merge", [G6], "说明多数时候直接点推荐，是 G006 依赖个性化推荐的背景，合并。")
E(c013, "merge", [G6], "说明信息流由观看历史定制、不关注创作者，是 G006 的现状条件，合并。")
E(c014, "keep", [G6], "保留“要相关推荐、不要无关内容霸屏”的核心诉求；情绪与情境写入理由，不升级为强度要求。")
E(c015, "merge", [G6], "已采取的开启观看历史动作证明 G006 的诉求，不是独立新目标。")
E(c016, "merge", [G6], "个性化信息流的好处与“无可见坏处”的判断支持 G006，合并。")
E(c017, "exclude", [], "描述不使用稍后观看、靠记忆回访、按当下心情重新开始的个人习惯；原文明确“不适合我”，未表达要系统提供或改变的状态，作偏好背景保留，不造目标。")
E(c018, "merge", [G1], "早晨从睡眠过渡到现实时刷 Shorts，是 G001 放松/占住思绪的具体情境，合并。")
E(c019, "merge", [G1], "回来吃饭、写作业前放松，是 G001 的另一情境，合并。")
E(c020, "merge", [G3], "说明后台长内容让一部分大脑被占用、帮助同时做事，是 G003 的目的；走神例外写入 context。")
E(c021, "exclude", [], "描述如何从版式、标题和时间戳区分 Shorts 与长视频，是现有界面事实，无改善或维持意图。")
E(c022, "merge", [G3], "点击视频后切回工作是后台播放的操作步骤，合并入 G003，不单独建操作目标。")
E(c023, "exclude", [], "有时加速、从不减速是播放器使用习惯，未表达对某状态的改善诉求；不因偏好就升级为需求。")
E(c024, "exclude", [], "“从没用过但可能会用”是对未来使用的猜测，采纳未确定；按提议/猜测处理，不造目标。")
E(c025, "exclude", [], "对控制栏“没有抱怨”、觉得直观是满意度事实，无目标意图。")
E(c026, "keep", [G7], "保留对“最大可访问视频库”的看重，作为维持型目标。")
E(c027, "merge", [G7], "用反事实说明内容量让人能一直找到喜欢的为止，是 G007 的理由，合并。")
E(c028, "keep", [G8], "保留用时长过滤（>20 分钟）搜索长内容的动作，阈值来自 T135 原话。")
E(c029, "merge", [G8], "说明时长与上传日期过滤用于找深度与最新内容，是 G008 的目的与方式，合并。")
E(c030, "keep", [G9], "保留把 Shorts 分享到 WhatsApp 以联络亲友的核心动作。")
E(c031, "merge", [G9], "“不愿发比 Short 更长的内容”是 G009 的范围限定，合并入 context。")
E(c032, "merge", [G10], "找不到看过的 Short、标题不利搜索，是 G010 的主要障碍，合并。")
E(c033, "merge", [G10], "想转发给妹妹却找不到的具体实例，支持 G010，合并。")
E(c034, "exclude", [], "由“记不得问题”反推问题很容易解决，是带猜测的现状描述，不构成目标。")
E(c035, "keep", [G11], "保留“厌倦时想立刻清掉一批内容、但无直接办法”的诉求。")
E(c036, "keep", [G12], "保留入睡播放时被两小时广告打扰的负向结果；目标为推断的避免型表述。")
E(c037, "exclude", [], "“修好会更好、但不是 deal breaker、不会换平台”只说明优先级与强度，已写入 G011/G012 的 context，不另立目标。")
E(c038, "exclude", [], "忽略新功能（如直播）是个人应对习惯与现状，未表达要被支持的目标；不把习惯升级为需求。")
E(c039, "keep", [G10], "保留“更有效搜索 Shorts”的明确优先诉求。")
E(c040, "merge", [G11], "提出暂时刷新观看历史、暂停某类视频再看新内容，是 G011 的选定方式之一，合并。")
E(c041, "merge", [G10], "说明搜索 Shorts 能帮助之后分享，是 G010 的收益说明，合并。")
E(c042, "merge", [G11], "说明 fresh start 非日常、很久没需要，是 G011 的强度限定，合并。")
E(c043, "merge", [G13], "9 分满意度是 G013 维持现状的背景依据，合并。")
E(c044, "keep", [G13], "保留“不想改太多、担心越改越差”的维持型目标。")

# ---------------- relations & groups ----------------
relations = [
    {"relation_id": "R1", "source_id": G8, "target_id": G2, "type": "operationalization", "status": "supported",
     "conditions": ["when searching for long-form content on a technical concept"],
     "assumptions": [],
     "rationale": "按时长与上传日期过滤是寻找“深度且最新”长视频的具体做法，服务于 G002 深入学习某一主题的目的；原文明确把过滤与“解释得深入”“找最新”连在一起。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC033:T135", "I would also want a video that explains it in depth. So I would try to look for over 20\u00c2\u00a0min.")]},
    {"relation_id": "R2", "source_id": G10, "target_id": G9, "type": "contribution", "status": "supported",
     "conditions": ["when a Short is shared later rather than immediately"],
     "assumptions": [],
     "rationale": "能找回看过的 Short 会让“之后分享”更容易，直接帮助 G009 的分享目的；原文明确说搜索 Shorts 会 help me share videos more easily。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC033:T173", "searching Youtube shorts would help me share videos more easily, because sometimes I don't share videos as soon as I see them. But I want to share them later on.")]},
    {"relation_id": "R3", "source_id": G6, "target_id": G1, "type": "contribution", "status": "supported",
     "conditions": ["when he wants to relax with the feed"],
     "assumptions": [],
     "rationale": "相关推荐让信息流符合当下想看的内容；原文说无关推荐在只想放松时令人烦，反向说明匹配的推荐有助于 G001 的放松目的。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC033:T053", "seeing recommendations that were not related to what I wanted to watch all over my feed was pretty annoying when all I wanted to do was relax.")]},
]

groups = []

questions = [
    {"target_type": "model", "target_id": "DOC033-goal-model",
     "message": "关系检查（已检查但无依据）：G007（大内容库/可得性）→ G002（深入学习）与 G007 → G001（放松消遣）。原文 T121/T123 只说大库让人能一直找到喜欢的内容，未把可得性说成服务于某一具体目的的手段，方向不唯一；故未建边，保留为待确认。"},
    {"target_type": "model", "target_id": "DOC033-goal-model",
     "message": "关系检查（已检查但无依据）：G003（后台播放长内容）与 G002（深入学习）已回查 T023/T065。同一批长内容被用于两种不同目的（背景占用注意力 vs 主动深入），原文未说后台播放服务深入学习，故既不建 operationalization 边，也不合并目标。"},
    {"target_type": "model", "target_id": "DOC033-goal-model",
     "message": "精化组检查（已评估未成立）：{G008, G007} → G002。有大量视频且能按时长/日期过滤，仍不足以声称“共同满足”深入学习（还需实际观看、内容质量与理解），且 G007 并非为该父目标专设；故不建 and 组，保留 partial 判断。"},
    {"target_type": "model", "target_id": "DOC033-goal-model",
     "message": "精化组检查（已评估未成立）：{G010} → G009 只有单一子目标，不构成 AND 组；{G001, G004} 属不同情境的替代使用，原文没有“共同放松”这一上层目标，若补建即为造根，故均未建组。"},
    {"target_type": "model", "target_id": "DOC033-goal-model",
     "message": "精化组检查（已评估未成立）：{G003} → “工作时保持专注”。专注是使用 YouTube 的受益结果而非已提取目标，单子目标也不构成组；若要把专注立为目标需回提取新增并核验，本轮不造根。"},
    {"target_type": "goal", "target_id": G5,
     "message": "听音乐在原转写中句尾为“probably to be sick”，语义识别不清。目标只保留“在 YouTube 听音乐”，不含目的；是否应保留为独立目标，还是并入总体“听多于看”的背景？"},
    {"target_type": "goal", "target_id": G11,
     "message": "G011 的建议强度很低（“not something I felt like in a long time”“would not help me in my day to day routine”）。保留为低频软目标是否合适，还是应降为待确认的候选功能？"},
    {"target_type": "goal", "target_id": G12,
     "message": "G012 由“两小时广告很烦”推断而来，且受访者说不是 deal breaker。它是应作为避免型目标保留，还是仅记为 G004 的障碍线索更合适？"},
]

review_questions = [
    {"candidate_ids": [G5], "question": "音乐用途的句尾识别不清，是否保留为独立目标？", "reason": "T045 的“probably to be sick”无法确定目的，目标已不含目的，但独立性仍待人工确认。"},
    {"candidate_ids": [G11, G12], "question": "两个软性、低频的改善诉求是否达到目标资格？", "reason": "二者都来自抱怨/建议，且受访者明确说不是 deal breaker、非日常；按规则保留但强度很低。"},
    {"candidate_ids": [G6, G1], "question": "“相关推荐→有助于放松”的贡献边是否过强？", "reason": "原文从无关推荐的负面影响反推，没有直接说匹配推荐让他放松；按贡献（非充分）保留，待审。"},
]

limitations = [
    "访谈为单一受访者的一次转写，未做跨来源核对；所有目标只代表该受访者自述。",
    "转写存在识别噪声（如“probably to be sick”“come back from the cave”“2 h videos”），相关目标只保留可确证部分并在此说明。",
    "生成方自检与工具结构检查不等于独立语义评审或形式证明。",
]

passes = [{
    "pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
    "window_results": [{"window_id": w["window_id"], "status": "processed", "reason": ""} for w in windows],
}]

source_checks = [
    {"check_id": "S1", "evidence_candidates": [ev("DOC033:T021", "So Youtube shorts is when I'm bored and I want to be entertained. or when I just want to. you know, think about other things.")],
     "candidate_ids": [c002, c003], "final_goal_ids": [G1, G2], "outcome": "represented",
     "reason": "同一答句里两种用途分开承接：Shorts 放松进 G001，长视频深入进 G002。"},
    {"check_id": "S2", "evidence_candidates": [ev("DOC033:T045", "one would be like unwinding with Youtube shorts. the other would be playing long form content in the background.")],
     "candidate_ids": [c007, c009, c010], "final_goal_ids": [G1, G3, G4, G5], "outcome": "represented",
     "reason": "“五种最重要用途”清单被拆到 G001/G003/G004/G005，复合候选按独立用途拆分。"},
    {"check_id": "S3", "evidence_candidates": [ev("DOC033:T053", "seeing recommendations that were not related to what I wanted to watch all over my feed was pretty annoying when all I wanted to do was relax.")],
     "candidate_ids": [c014, c015], "final_goal_ids": [G6], "outcome": "represented",
     "reason": "无关推荐的抱怨与开启观看历史的动作合并为 G006，未拆成两个目标。"},
    {"check_id": "S4", "evidence_candidates": [ev("DOC033:T063", "as soon as I wake up when I'm trying to transition from whatever headspace I was in while sleeping like if I had a dream or something to like, bring myself back down to reality. mindlessly scrolling on Youtube helps.")],
     "candidate_ids": [c018, c019], "final_goal_ids": [G1], "outcome": "represented",
     "reason": "早晨与作业前两个情境均并回 G001，作为情境例而非新目标，避免把举例固化成固定业务目标。"},
    {"check_id": "S5", "evidence_candidates": [ev("DOC033:T065", "Long form content is useful for me to keep one portion of my brain occupied while the other portion is busy doing something else.")],
     "candidate_ids": [c020], "final_goal_ids": [G3], "outcome": "represented",
     "reason": "目的并入 G003；同段“走神后视频已换”的例外写入 context。"},
    {"check_id": "S6", "evidence_candidates": [ev("DOC033:T135", "So duration helps me find like the kind of content I'm looking for. and same with the upload date.")],
     "candidate_ids": [c028, c029], "final_goal_ids": [G8], "outcome": "represented",
     "reason": "过滤动作进 G008，其“深度/最新”目的同时支持 G002，并据 T135 建立 operationalization 联系。"},
    {"check_id": "S7", "evidence_candidates": [ev("DOC033:T139", "No, I would hate to send anything longer than a short to someone.")],
     "candidate_ids": [c031], "final_goal_ids": [G9], "outcome": "represented",
     "reason": "“只发 Short”作为 G009 的范围限定保留在 context，未另立避免型目标。"},
    {"check_id": "S8", "evidence_candidates": [ev("DOC033:T151", "But sometimes it goes into advertisements that themselves are 2\u00c2\u00a0h videos. I don't know how. And that's kind of yeah, that that's annoying.")],
     "candidate_ids": [c035, c036], "final_goal_ids": [G11, G12], "outcome": "represented",
     "reason": "同一轮的两个不同问题分别承接：清信息流进 G011，长广告打扰入睡进 G012（推断为避免型目标）。"},
    {"check_id": "S9", "evidence_candidates": [ev("DOC033:T173", "searching Youtube shorts would help me share videos more easily, because sometimes I don't share videos as soon as I see them. But I want to share them later on.")],
     "candidate_ids": [c041, c042], "final_goal_ids": [G10, G11], "outcome": "represented",
     "reason": "分享收益并入 G010 并建 contribution 到 G009；fresh start 低频限定并入 G011。"},
    {"check_id": "S10", "evidence_candidates": [ev("DOC033:T179", "I kind of don't want them to change too many things, because. like like I said, it's pretty close to how useful it is to me. and I think changing things might just make it worse.")],
     "candidate_ids": [c043, c044], "final_goal_ids": [G13], "outcome": "represented",
     "reason": "明确的“不想改太多”立为维持型目标 G013，9 分满意度作为背景。"},
    {"check_id": "S11", "evidence_candidates": [ev("DOC033:T061", "I've never had the thought of like safe to watch later, or like any of that. I don't think that works for me.")],
     "candidate_ids": [c017], "final_goal_ids": [], "outcome": "excluded",
     "reason": "个人不使用收藏、按心情重新开始，是习惯/偏好背景，未表达要系统达到的状态。"},
    {"check_id": "S12", "evidence_candidates": [ev("DOC033:T107", "Sleep timer. is useful again. I've never used it, but I probably will.")],
     "candidate_ids": [c023, c024], "final_goal_ids": [], "outcome": "excluded",
     "reason": "播放速度是使用习惯，睡眠定时器是未来猜测；采纳未确定，均不升级为目标。"},
    {"check_id": "S13", "evidence_candidates": [ev("DOC033:T155", "I mean, it would definitely be better if they're fixed, but not to the point where if a different platform has it.")],
     "candidate_ids": [c037], "final_goal_ids": [], "outcome": "excluded",
     "reason": "只说明优先级与不换平台，已作为 G011/G012 的强度限定，不另立目标。"},
]

ledger = {
    "model": "unknown", "temperature": "unknown", "budget": "1 initial pass + <=2 repair rounds",
    "usage": "unknown",
    "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    "prompt_revision": "task-prompt-v1",
    "planned_passes": 1,
    "stop_reason": "已完成 191 轮全文分段阅读、95 个窗口逐窗处置与全篇回查；剩余未决问题属原文语义不清或需人工确认，无新证据可继续。",
    "passes": passes,
    "full_context_review": {"status": "completed", "reason": "逐窗读完 191 轮后，对指代（this/that/thise uses）、问答范围（5 most important things 对应哪几种用途）、条件继承（笔记本 vs 手机、Shorts only）、让步与例外（走神、普通广告不介意、不是 deal breaker）、相反证据（fresh start 非日常、长期满意）做了全篇回查；并把 T045 清单与 T021/T023 重复项合并。"},
    "entries": entries,
    "source_checks": source_checks,
}

spec = {
    "document_id": "DOC033",
    "raw_candidates": C,
    "goals": GOALS,
    "review_questions": review_questions,
    "limitations": limitations,
    "ledger": ledger,
    "decisions": {"relations": relations, "groups": groups, "questions": questions, "reassessments": []},
}

if errors:
    print("QUOTE ERRORS:")
    for e in errors:
        print(e)
    sys.exit(1)

if len(entries) != len(C):
    print("entry count mismatch", len(entries), len(C)); sys.exit(1)

json.dump(spec, open(os.path.join(BASE, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("goals", len(GOALS), "candidates", len(C), "entries", len(entries), "windows", len(windows))
