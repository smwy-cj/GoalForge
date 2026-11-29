# -*- coding: utf-8 -*-
"""Build spec.json for DOC028/run03/attempt-01 and validate every quote against the source."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
src = json.loads((BASE / "source/DOC028.json").read_text(encoding="utf-8"))
TEXT = {t["source_id"]: t["text"] for t in src["turns"]}

S = "Stakeholder"


def ev(sid, quote, role="basis"):
    return {"source_id": sid, "quote": quote, "role": role}


# ---------------------------------------------------------------- candidates
C = []


def cand(cid, statement, evidence, modality, origin="explicit", context=None):
    C.append({"candidate_id": cid, "statement": statement, "actor": S, "modality": modality,
              "context": context or [], "origin": origin, "pass_id": "P1", "evidence": evidence,
              "disposition": "keep", "final_goal_ids": [], "reason": ""})


cand("C001", "Learn more about a particular topic by browsing the city's subreddit with a keyword search.",
     [ev("DOC028:T003", "So I browse my city's subreddit with keyword. Halloween, search to get information about that."),
      ev("DOC028:T003", "So if I want to learn more about some particular topic.", "context")],
     "描述常用做法（一般现在时，无强弱词）")

cand("C002", "Log in and follow subreddits just to kill some time.",
     [ev("DOC028:T003", "So I log in just to kill some time following the subredd itself.")],
     "描述习惯")

cand("C003", "Use technical-help and code-query subreddits as an alternative to Stack Overflow when stuck on a problem or needing other input.",
     [ev("DOC028:T003", "I also use Reddit as an alternative for stack overflow."),
      ev("DOC028:T003", "So I use those when I'm stuck on a problem or need like other inputs for a problem.")],
     "描述常用做法（I also use）")

cand("C004", "Have no predefined login time; use Reddit whenever free or needing information.",
     [ev("DOC028:T003", "there's no predefined time where I log in")],
     "描述现状（无强弱词）")

cand("C005", "Get targeted results for the specific problem being faced.",
     [ev("DOC028:T005", "it's to get more targeted results to the problem that I'm facing.")],
     "明确说明主要理由")

cand("C006", "Get personal experiences over facts, because they are mostly legitimate and very contextual.",
     [ev("DOC028:T005", "So the reason for using it is that I get personal experiences over facts, and these personal experiences are mostly legitimate.")],
     "明确说明主要理由（语气肯定）")

cand("C007", "Find out how a practice such as a new workout affected other people and what results they saw.",
     [ev("DOC028:T005", "I really want to know how that workout has impacted other people, and how what kind of what kind of results they've seen from it.")],
     "举例说明（假设情境）")

cand("C008", "Reach the relevant Reddit posts by adding Reddit to a Google search and opening the post directly.",
     [ev("DOC028:T007", "So one is, if I open Reddit and I want to like, search for something specific. Then I open it through Google."),
      ev("DOC028:T007", "So I Google, the question. And then I put Reddit after that. So it gives me all the relevant posts.")],
     "描述两条主要路径之一")

cand("C009", "Avoid the mobile app and use reddit.com in the browser, because the mobile app design is clunky and third-party apps are better.",
     [ev("DOC028:T007", "I don't use the mobile app I think the mobile app design is really clunky")],
     "明确表态（不喜欢，改为浏览器）")

cand("C010", "Scroll through the newsfeed until something interesting appears, then open that post and interact with it.",
     [ev("DOC028:T007", "I just scroll through the newsfeed till I find something that interests me, and I go into that post and interact with the post.")],
     "描述习惯路径")

cand("C011", "Have the problem solved as the outcome of a Reddit search.",
     [ev("DOC028:T009", "The outcome of that usage of Reddit will result in the problem being solved.")],
     "明确描述结果")

cand("C012", "Browse interesting subreddits without a predefined outcome, just to find and read something interesting.",
     [ev("DOC028:T009", "It's just that I just browse them to find and read something interesting."),
      ev("DOC028:T009", "if I'm just browsing Reddit, just to look through my interesting subreddits, then there is no particular outcome", "context")],
     "明确说明无预设目标")

cand("C013", "Research a topic further on Reddit after reading something interesting and having specific questions.",
     [ev("DOC028:T009", "And then I have specific questions about it, and then I research it further on, Reddit.")],
     "描述可能发生的后续行为")

cand("C014", "Interact with posts inside communities rather than with specific users or moderators.",
     [ev("DOC028:T011", "I usually interact with posts, I would say, and communities and post within communities. not specific users or moderators")],
     "明确描述互动对象")

cand("C015", "Take part in a wide variety of communities (grad admissions, study abroad, CS career questions, personal finance, fitness, cars, books).",
     [ev("DOC028:T011", "It's a it's a very wide variety of communities."),
      ev("DOC028:T011", "Personal finance is one more thing that I'm into. Fitness cars books, a lot of different sub communities within these wide genres.", "context")],
     "描述现状（列举）")

cand("C016", "Post only rarely.",
     [ev("DOC028:T011", "So I don't post a lot.")],
     "描述现状")

cand("C017", "Save time on specific queries by getting authentic answers much faster.",
     [ev("DOC028:T015", "It saves me time when I have specific queries, because I can get to authentic answers much faster.")],
     "明确说明收益")

cand("C018", "Keep Reddit out of the daily routine because it does not drastically change life or routine.",
     [ev("DOC028:T015", "It's not part of my daily routine."),
      ev("DOC028:T015", "it's not like not having read it would change my life drastically, or change my routine drastically", "context")],
     "描述现状/评价")

cand("C019", "Engage with LeetCode solutions and different problem-solving approaches, CS career questions and the university subreddit.",
     [ev("DOC028:T019", "I've been interacting with like solutions for lead code and different approaches of solving problems."),
      ev("DOC028:T019", "I've always interacted with like Cs career questions that subreddit lately I've been interacting on the university's subreddit.", "context")],
     "描述近期行为")

cand("C020", "Interact with all posts that appear on a feed tailored to personal specifications.",
     [ev("DOC028:T019", "any post that comes on my feed is pretty tailored to my specifications. So I normally interact with all the posts that come on my feed.")],
     "描述现状（正面评价）")

cand("C021", "Create a post by choosing a community, adding a title and a markdown body with media or polls, then adding tags.",
     [ev("DOC028:T021", "The 1st thing you have to choose is a community that you want to post in."),
      ev("DOC028:T021", "So once you're done with all that, you can add tags to your post, so some subreddits make it mandatory to add tags.", "context")],
     "描述操作流程")

cand("C022", "Comment on a post by creating a new comment or replying within a comment thread.",
     [ev("DOC028:T021", "you can either create a new comment, or you can reply to a thread of comments")],
     "描述操作流程")

cand("C023", "Post questions in communities such as CS career questions and grad school admissions to ask for advice.",
     [ev("DOC028:T021", "I'd say I've asked for a lot of questions in like Cs career questions and grad school admissions where? It's helpful to ask for advice.")],
     "描述过往做法并说明有帮助")

cand("C024", "Classify posts into advice-seeking posts and experience-sharing posts that others draw insights from.",
     [ev("DOC028:T021", "One of them is like posts asking for advice or asking for solutions, and the second is like posts about your experience about something which others can draw insights from.")],
     "分类描述")

cand("C025", "Treat entertainment and news genres as variants of sharing information or seeking interaction.",
     [ev("DOC028:T023", "I think there are different genres, of course. Sure, like there are entertainment, and there's news and all.")],
     "分类描述")

cand("C026", "Have no time preference when searching for something specific; otherwise use Reddit during downtime.",
     [ev("DOC028:T025", "then it's usually when I have like some downtime like maybe when I'm eating lunch, or if I'm on the bus")],
     "描述使用时机")

cand("C027", "Open Reddit and scroll to see something interesting when there is nothing else to do.",
     [ev("DOC028:T025", "I might just open reddit and scroll to see something interesting.")],
     "描述使用时机")

cand("C028", "Keep Reddit use restricted to the ongoing activity when on the bus or eating.",
     [ev("DOC028:T025", "But If I'm just doing it on the bus or while eating, it's normally restricted to that activity.")],
     "描述现状（无要求语气）")

cand("C029", "Have a mobile platform that is not slow, clunky and unintuitive.",
     [ev("DOC028:T027", "The mobile platform is quite slow and clunky, like the Ui. Is not very intuitive.")],
     "抱怨（明确负面评价）")

cand("C030", "Save an in-progress post as a draft on mobile, as is possible on desktop.",
     [ev("DOC028:T027", "you can't save it as a draft which you can do on desktop.")],
     "抱怨（对比桌面端）", origin="inferred")

cand("C031", "Keep track of comment threads intuitively on mobile, as clearly as on desktop.",
     [ev("DOC028:T027", "you cannot keep track of comments intuitively on Mobile, so on desktop. You have like threads where you can easily see")],
     "抱怨（对比桌面端）", origin="inferred")

cand("C032", "Treat strong human and automatic moderation as what makes a community's posts reliable.",
     [ev("DOC028:T029", "if a community has a strong, a strong set of moderators, then the posts themselves are reliable.")],
     "信念/评价")

cand("C034", "Use Reddit to stay updated on trends.",
     [ev("DOC028:T031", "So I do use reddit to stay updated on trends.")],
     "明确表态")

cand("C035", "Keep news out of Reddit and use other apps as the primary news source.",
     [ev("DOC028:T031", "But I just find it more convenient to keep news out of Reddit, because it's more of a it's more to satisfy curiosity, and not for news."),
      ev("DOC028:T031", "But that being said, like Reddit, is not my primary source of news. I have other apps that I use to do that.", "context")],
     "明确偏好（更便利）")

cand("C036", "Use Reddit to satisfy curiosity rather than to follow news.",
     [ev("DOC028:T031", "it's more to satisfy curiosity, and not for news.")],
     "明确偏好")

cand("C037", "Research a product on Reddit before buying to get a balanced view from people of varied backgrounds.",
     [ev("DOC028:T033", "which I researched a lot on Reddit."),
      ev("DOC028:T033", "Reddit is more of a balanced perspective, and you can also find people from varied backgrounds talking about the product.", "context")],
     "明确表态（经常使用）")

cand("C038", "Make purchase decisions based on reviews seen on Reddit.",
     [ev("DOC028:T033", "But yeah, I've made a lot of purchase decisions because of reviews I've seen on Reddit.")],
     "描述已发生的选择")

cand("C039", "Search Reddit for general health information, such as beginner yoga routines.",
     [ev("DOC028:T035", "So I can search for like, what are the best beginner, Yoga routines or something like that.")],
     "举例说明用途")

cand("C040", "Avoid Reddit for specific health problems and not recommend it for them.",
     [ev("DOC028:T035", "But for specifics I've not used it, nor do I suggest anyone to use it.")],
     "明确表态（不建议）")

cand("C041", "Have no personal experience of a sense of community on Reddit.",
     [ev("DOC028:T037", "Not that I can recall."),
      ev("DOC028:T037", "I, personally, don't interact much via comments.", "context")],
     "描述现状（否定）")

cand("C042", "View the saved feed, posts, comments and pictures offline on mobile when the connection is lost.",
     [ev("DOC028:T039", "It'll still allow you to view posts like view comments, view pictures")],
     "描述现有能力")

cand("C043", "Have an offline capability that is more comprehensive than the current saved feed.",
     [ev("DOC028:T039", "So I'd say, yes, there is an offline capability, but it's not very comprehensive.")],
     "评价现状（未提出要求）", origin="inferred")

cand("C044", "Sort and filter posts by new, top, trending or rising and choose a view option.",
     [ev("DOC028:T041", "you can sort posts by new by top by trending, rising.")],
     "描述现有能力")

cand("C045", "Use card view when scrolling passively and compact view when actively searching, so all relevant results are visible before clicking one.",
     [ev("DOC028:T043", "when I said that, I'm just using it as a passive activity, I prefer, like card mode where I can just scroll through posts."),
      ev("DOC028:T043", "If I'm using it actively, searching for something I prefer, like compact mode where I can see all relevant search results. Before I choose to click on one.", "context")],
     "明确偏好（分情境）")

cand("C046", "Prefer an ad-free experience.",
     [ev("DOC028:T045", "it is better to have an ad free experience")],
     "弱偏好（better）")

cand("C047", "Buy the premium tier if ad blocking is not available.",
     [ev("DOC028:T047", "But in some scenario where ad block is not available, I would buy the premium tier.")],
     "条件性意愿（might/would）")

cand("C048", "Customize the appearance with light or dark mode and the legacy layout.",
     [ev("DOC028:T049", "you can do it on light mode, dark mode."),
      ev("DOC028:T049", "You also have, like a legacy Reddit.", "context")],
     "描述现有能力")

cand("C049", "Get accurate search results without spending a lot of time finding something.",
     [ev("DOC028:T051", "the accuracy of the search results are as expected."),
      ev("DOC028:T051", "So I don't end up spending a lot of time when I need to. I need to find something", "context")],
     "评价现有能力（正面）")

cand("C050", "Make it easier to find an existing subreddit, since duplicate subreddits make the search complicated.",
     [ev("DOC028:T051", "So the ability to find a subreddit is quite complicated at this point")],
     "问题陈述（无障碍定性）")

cand("C051", "Have a generative-AI helper that returns the exact subreddit for a topic.",
     [ev("DOC028:T051", "I think a feature that would improve the user experience would be where you just type in like a Gen. AI tool where you want to subreddit about Xyz, and it gives you the exact subreddit that you need.")],
     "建议（would improve）")

cand("C052", "Not be troubled by notifications; they arrive only while Reddit is open.",
     [ev("DOC028:T053", "I don't think the notifications are too troublesome.")],
     "评价现状（无问题）")

cand("C053", "Have privacy and data handling that are well managed.",
     [ev("DOC028:T055", "I haven't faced. Personally, I haven't faced any issues till now")],
     "评价现状（无问题）")

cand("C054", "Keep moderation effective without suggested changes.",
     [ev("DOC028:T057", "No, actually, I think the moderation is very good it does depend on the subreddit.")],
     "评价现状（明确无需改动）")

cand("C055", "Implement a generative-AI tool to find the particular subreddit for a question.",
     [ev("DOC028:T059", "So I would implement, like a geni tool to find a particular subreddit.")],
     "明确建议（I would implement）")

cand("C056", "Post in a specific subreddit rather than a broad one, because that yields more value.",
     [ev("DOC028:T059", "there's much more value in posting in a specific subreddit, and finding that subreddit would be very useful.")],
     "明确判断（much more value）")

cand("C057", "Get better answers because responders in the specific subreddit know the subject matter.",
     [ev("DOC028:T061", "I think the answers I'd get would be better, because when I post in a particular subreddit, people who are responding in that subreddit are expected to know the subject matter")],
     "明确预期")

cand("C058", "Improve the mobile app so that it is much better and the official app is the best option for the platform.",
     [ev("DOC028:T063", "I'd say the mobile app ui again should be much better"),
      ev("DOC028:T063", "I think you should have the best app out there for your system."),
      ev("DOC028:T063", "I think one thing they can improve is their mobile app.", "context")],
     "明确建议（should）")

cand("C059", "Message people directly as an additional option.",
     [ev("DOC028:T067", "You can message people directly on the app.")],
     "补充功能说明")

cand("C060", "Have trophies and login streaks as additional features.",
     [ev("DOC028:T067", "there are like trophies that are announced")],
     "补充功能说明")

cand("C061", "Prefer searching for answers on Reddit over Googling.",
     [ev("DOC028:T015", "It's just that I find more value in searching for answers on reddit than Googling.")],
     "明确比较偏好")

# ---------------------------------------------------------------- goals
GOALS = [
    ("G001",
     "Search Reddit for answers to a specific problem, relying on first-hand personal experiences rather than generic search results, so the problem is solved with targeted, authentic answers faster.",
     ["when a specific problem or query is defined before logging in"],
     ["DOC028:T005", "it's to get more targeted results to the problem that I'm facing."],
     ["DOC028:T009", "there's either a problem that I'm searching for an answer for"],
     ["DOC028:T015", "It saves me time when I have specific queries, because I can get to authentic answers much faster."],
     ),
    ("G002",
     "Use technical-help and code-query subreddits as an alternative to Stack Overflow when stuck on a problem or needing other input.",
     ["when stuck on a problem or needing other input"],
     ["DOC028:T003", "So I use those when I'm stuck on a problem or need like other inputs for a problem."],
     ["DOC028:T003", "I also use Reddit as an alternative for stack overflow."],
     ),
    ("G003",
     "Search a subreddit by keyword to learn more about a particular topic (for example, browsing the city subreddit for Halloween information).",
     [],
     ["DOC028:T003", "So I browse my city's subreddit with keyword. Halloween, search to get information about that."],
     ["DOC028:T003", "So if I want to learn more about some particular topic."],
     ),
    ("G004",
     "Scroll the Reddit newsfeed and open interesting posts during free time or downtime to find something interesting to read.",
     ["no predefined outcome; during free time or downtime such as lunch or the bus"],
     ["DOC028:T007", "I just scroll through the newsfeed till I find something that interests me, and I go into that post and interact with the post."],
     ["DOC028:T009", "It's just that I just browse them to find and read something interesting."],
     ["DOC028:T025", "I might just open reddit and scroll to see something interesting."],
     ),
    ("G005",
     "Engage with posts inside a wide variety of topic communities rather than with specific users or moderators.",
     ["communities include grad admissions, study abroad, CS career questions, personal finance, fitness, cars and books"],
     ["DOC028:T011", "I usually interact with posts, I would say, and communities and post within communities. not specific users or moderators"],
     ["DOC028:T011", "It's a it's a very wide variety of communities."],
     ),
    ("G006",
     "Post questions in topic communities such as CS career questions and grad school admissions to ask for advice.",
     [],
     ["DOC028:T021", "I'd say I've asked for a lot of questions in like Cs career questions and grad school admissions where? It's helpful to ask for advice."],
     ["DOC028:T021", "So most of the posts that I've done are posts asking for advice."],
     ),
    ("G007",
     "Reach the relevant Reddit post by adding Reddit to a Google search and opening the found post directly.",
     ["when the problem to search for is specifically defined"],
     ["DOC028:T007", "So one is, if I open Reddit and I want to like, search for something specific. Then I open it through Google."],
     ["DOC028:T007", "So I Google, the question. And then I put Reddit after that. So it gives me all the relevant posts."],
     ),
    ("G008",
     "Use card view while scrolling passively and compact view while actively searching, so relevant results are visible before opening one.",
     ["card view for passive scrolling; compact view for active search"],
     ["DOC028:T043", "when I said that, I'm just using it as a passive activity, I prefer, like card mode where I can just scroll through posts."],
     ["DOC028:T043", "If I'm using it actively, searching for something I prefer, like compact mode where I can see all relevant search results. Before I choose to click on one."],
     ),
    ("G009",
     "Use Reddit to stay updated on trends.",
     ["trends tied to followed subreddits or worldwide events shown on the popular page"],
     ["DOC028:T031", "So I do use reddit to stay updated on trends."],
     ["DOC028:T031", "Yes, that also is very genre, specific. So if there is a current event that is related to a subreddit that you follow, then you will come across it.", "context"],
     ),
    ("G010",
     "Keep news out of Reddit and use other apps as the primary news source.",
     [],
     ["DOC028:T031", "But I just find it more convenient to keep news out of Reddit, because it's more of a it's more to satisfy curiosity, and not for news."],
     ["DOC028:T031", "But that being said, like Reddit, is not my primary source of news. I have other apps that I use to do that."],
     ),
    ("G011",
     "Research a product on Reddit before buying to get a balanced view from people with varied backgrounds.",
     ["before a purchase decision"],
     ["DOC028:T033", "which I researched a lot on Reddit."],
     ["DOC028:T033", "Reddit is more of a balanced perspective, and you can also find people from varied backgrounds talking about the product."],
     ["DOC028:T033", "But yeah, I've made a lot of purchase decisions because of reviews I've seen on Reddit."],
     ),
    ("G012",
     "Use Reddit for general health questions, and not for specific health problems.",
     [],
     ["DOC028:T035", "So I can search for like, what are the best beginner, Yoga routines or something like that."],
     ["DOC028:T035", "But for specifics I've not used it, nor do I suggest anyone to use it."],
     ),
    ("G013",
     "Identify the specific subreddit appropriate to a question before posting, so answers come from people who know the subject matter.",
     [],
     ["DOC028:T059", "there's much more value in posting in a specific subreddit, and finding that subreddit would be very useful."],
     ["DOC028:T061", "I think the answers I'd get would be better, because when I post in a particular subreddit, people who are responding in that subreddit are expected to know the subject matter"],
     ),
    ("G014",
     "Add a generative-AI tool that returns the exact subreddit for a described topic.",
     [],
     ["DOC028:T059", "So I would implement, like a geni tool to find a particular subreddit."],
     ["DOC028:T051", "I think a feature that would improve the user experience would be where you just type in like a Gen. AI tool where you want to subreddit about Xyz, and it gives you the exact subreddit that you need."],
     ),
    ("G015",
     "Improve the mobile app's UI/UX so that it is much better and the official app is the best option for the platform.",
     [],
     ["DOC028:T063", "I'd say the mobile app ui again should be much better"],
     ["DOC028:T063", "I think you should have the best app out there for your system."],
     ["DOC028:T027", "The mobile platform is quite slow and clunky, like the Ui. Is not very intuitive."],
     ),
    ("G016",
     "Save an in-progress post as a draft on mobile, as is possible on desktop.",
     [],
     ["DOC028:T027", "you can't save it as a draft which you can do on desktop."]),
    ("G017",
     "Follow comment threads as intuitively on mobile as on desktop.",
     [],
     ["DOC028:T027", "you cannot keep track of comments intuitively on Mobile, so on desktop. You have like threads where you can easily see"]),
]

JUDG = {
    "G001": dict(label="direct",
                 rationale="原文明确说明使用 Reddit 的主要理由是获得针对所遇问题的结果、偏好个人经验而非泛化事实，并称节省时间、答案更快更真实；主体、对象与预期结果一致。",
                 supported_parts=["以关键词/问题为起点搜索", "偏好个人经验与情境化答案", "目标是解决具体问题并节省时间"],
                 assumptions=[], reasoning_steps=["T005 说明主要理由", "T009 与 T015 说明结果与收益"]),
    "G002": dict(label="direct",
                 rationale="受访者明确把技术类子版作为 Stack Overflow 的替代，并说明用于卡住或需要额外输入时，情境与用途均直接表述。",
                 supported_parts=["技术/代码子版", "作为 Stack Overflow 替代", "用于卡住或需要输入时"],
                 assumptions=[], reasoning_steps=["T003 两处连续表述互相印证"]),
    "G003": dict(label="direct",
                 rationale="原文以具体例子说明会用关键词检索本市子版获取话题信息，并说明想了解某个话题；保留例子而非扩大为固定业务范围。",
                 supported_parts=["按关键词检索子版", "目的是了解话题信息"],
                 assumptions=[], reasoning_steps=["T003 同一句给出动作与目的"]),
    "G004": dict(label="direct",
                 rationale="多处说明闲时登录、滚动信息流直到发现感兴趣内容再进入帖子互动，并说明此时没有预设结果；条件与状态均保留。",
                 supported_parts=["闲时/无预设目标", "滚动信息流", "找到并阅读有趣内容"],
                 assumptions=[], reasoning_steps=["T003、T007、T009、T025 相互印证"]),
    "G005": dict(label="direct",
                 rationale="受访者明确说主要与社区内的帖子互动而非特定用户或版主，并列举参与的广泛社区；目标保留互动对象与范围。",
                 supported_parts=["与社区内帖子互动", "不针对特定用户/版主", "社区范围广"],
                 assumptions=[], reasoning_steps=["T011 直接回答互动对象与社区范围"]),
    "G006": dict(label="direct",
                 rationale="原文自述在 CS career questions 与 grad school admissions 提过很多问题并称求建议有帮助，支持在主题社区发问求建议；同段另有 never posted 的口语自我更正，冲突列入问题，不改变该具体陈述的直接支持。",
                 supported_parts=["在主题社区发问", "目的是求建议"],
                 assumptions=[], reasoning_steps=["T021 具体陈述比前面的笼统否定更具体"]),
    "G007": dict(label="direct",
                 rationale="原文明确描述针对特定问题的第一条路径：在 Google 查询后加上 Reddit，再打开得到的相关帖子；方式与目的直接可见。",
                 supported_parts=["Google 查询加 Reddit", "直接打开相关帖子"],
                 assumptions=[], reasoning_steps=["T007 以 one is 引出第一条路径"]),
    "G008": dict(label="direct",
                 rationale="原文明确区分被动浏览时偏好 card view、主动搜索时偏好 compact view 以便先看到全部相关结果；分情境偏好完整保留。",
                 supported_parts=["被动浏览用 card", "主动搜索用 compact", "先看结果再点开"],
                 assumptions=[], reasoning_steps=["T043 给出条件与理由"]),
    "G009": dict(label="direct",
                 rationale="受访者直接回答会用 Reddit 了解趋势，并说明趋势需与所关注子版或全球事件相关才会出现；条件按原文保留。",
                 supported_parts=["用 Reddit 获取趋势", "限于相关子版或全球事件"],
                 assumptions=[], reasoning_steps=["T031 正面回答并补充范围"]),
    "G010": dict(label="direct",
                 rationale="原文明确说更愿意把新闻留在 Reddit 之外，Reddit 不是主要新闻来源、另有应用承担；偏好与所选替代方式均直接表述。",
                 supported_parts=["新闻不放在 Reddit", "其他应用作为主要新闻来源"],
                 assumptions=[], reasoning_steps=["T031 前后两句分别说明取舍与替代"]),
    "G011": dict(label="direct",
                 rationale="原文说买笔记本前在 Reddit 大量调研，并称其视角平衡、可听到不同背景的人，且多次因 Reddit 评论做购买决定；主体、对象、时机一致。",
                 supported_parts=["购前在 Reddit 调研产品", "看重平衡与多元背景", "影响购买决定"],
                 assumptions=[], reasoning_steps=["T033 连续说明用途与效果"]),
    "G012": dict(label="direct",
                 rationale="原文明确说适合一般健康问题，具体健康问题不用也不建议别人用；正反两个范围均直接表述。",
                 supported_parts=["用于一般健康问题", "不用于具体健康问题"],
                 assumptions=[], reasoning_steps=["T035 同一段给出适用范围与边界"]),
    "G013": dict(label="direct",
                 rationale="原文明确说在特定子版发帖更有价值、找到该子版很有用，并预期回答者更懂主题；目标动作与预期结果均由原句支持。",
                 supported_parts=["发帖前确定合适子版", "预期回答者懂主题"],
                 assumptions=[], reasoning_steps=["T059 与 T061 共同支持"]),
    "G014": dict(label="direct",
                 rationale="两处明确提出增加生成式 AI 工具来定位应使用的子版，第二次用 I would implement 表述，属于明确请求。",
                 supported_parts=["生成式 AI 工具", "返回对应子版"],
                 assumptions=[], reasoning_steps=["T051 建议，T059 重申并给出实现说法"]),
    "G015": dict(label="direct",
                 rationale="原文明确说移动端 UI 应好得多、平台应有最好的自家应用，并把改进移动应用列为可改进项；总体改进诉求直接。",
                 supported_parts=["改进移动端 UI/UX", "官方应用应领先于第三方套壳"],
                 assumptions=[], reasoning_steps=["T063 直接建议；T027 提供问题背景"]),
    "G016": dict(label="inferred",
                 rationale="原文只陈述移动端不能保存草稿、桌面端可以，并称这令人沮丧；由该抱怨与桌面端对照推断其希望移动端具备保存草稿能力，属推断目标。",
                 supported_parts=["移动端缺少草稿保存", "桌面端具备该能力"],
                 assumptions=["用户希望移动端达到与桌面端同等的草稿保存能力"],
                 reasoning_steps=["T027 先述缺口，再与桌面端对比，并给出 frustrate 评价"]),
    "G017": dict(label="inferred",
                 rationale="原文陈述移动端无法直观追踪评论、桌面端线程更清楚；由对比与负面评价推断其希望移动端达到同等清晰度，原文未直接提出要求。",
                 supported_parts=["移动端评论追踪不直观", "桌面端线程更清楚"],
                 assumptions=["用户希望移动端评论阅读体验与桌面端一致"],
                 reasoning_steps=["T027 对比两端体验并称其为 frustration"]),
}

# ---------------------------------------------------------------- ledger entries
DISP = {
    "C001": ("keep", ["G003"], "核心为按关键词检索子版获取话题信息，独立于问题求解与闲逛，单列 G003。"),
    "C002": ("keep", ["G004"], "闲时刷关注子版消磨时间，作为 G004 被动浏览目标的主候选。"),
    "C003": ("keep", ["G002"], "以技术子版替代 Stack Overflow 求助，独立用途，单列 G002。"),
    "C004": ("exclude", [], "登录时间无固定规律属使用背景，不构成目标；条件已写入 G001/G004。"),
    "C005": ("keep", ["G001"], "主要理由为针对问题的定向结果，作为 G001 主候选。"),
    "C006": ("merge", ["G001"], "同一主要理由的展开（偏好个人经验），核心动作与对象一致，并入 G001。"),
    "C007": ("merge", ["G001"], "健身例证用于说明同一取向（他人真实经历），作为示例并入 G001，不另立固定业务目标。"),
    "C008": ("keep", ["G007"], "Google 加 Reddit 的检索路径是明确选定的方式，单列 G007。"),
    "C009": ("exclude", [], "不使用移动应用属现状性回避行为，未表达维持或改进意图；其动因由 G015 承接。"),
    "C010": ("merge", ["G004"], "信息流滚动后进帖互动，与 G004 同为被动浏览，并入。"),
    "C011": ("merge", ["G001"], "问题被解决是 G001 搜索行为的预期结果，并入。"),
    "C012": ("merge", ["G004"], "无预设结果地浏览有趣子版，与 G004 同一浏览目标，并入。"),
    "C013": ("merge", ["G001"], "读到有趣内容后继续在 Reddit 查证，仍是同一搜索求答动作，并入 G001。"),
    "C014": ("keep", ["G005"], "互动对象为社区内帖子而非用户/版主，作为 G005 主候选。"),
    "C015": ("merge", ["G005"], "社区范围广是同一互动目标的范围限定，并入 G005 的 context。"),
    "C016": ("exclude", [], "发帖频率低属现状描述，未构成目标；与 G006 的冲突另列问题。"),
    "C017": ("merge", ["G001"], "省时与更快获得真实答案是 G001 的收益，并入。"),
    "C018": ("exclude", [], "说明 Reddit 不属日常routine，属现状定位，不构成目标。"),
    "C019": ("merge", ["G005"], "近期互动的具体社区与内容，属 G005 社区范围的例证，并入。"),
    "C020": ("merge", ["G004"], "信息流贴合个人偏好并逐条互动，支持 G004 浏览行为，并入。"),
    "C021": ("exclude", [], "发帖操作步骤（选社区、标题、正文、标签）属流程描述，无独立结果意图，不造目标。"),
    "C022": ("exclude", [], "评论与楼中楼回复属平台操作能力描述，未表达待达成状态。"),
    "C023": ("keep", ["G006"], "在主题社区发问求建议有直接自述与价值判断，单列 G006。"),
    "C024": ("exclude", [], "帖子两分类是受访者的分类框架，不构成目标或约束。"),
    "C025": ("exclude", [], "娱乐/新闻归入两类帖子属分类说明，无意图。"),
    "C026": ("merge", ["G004"], "使用时机（闲时）是 G004 的条件，并入；搜索时无时间偏好已体现在 G001 条件。"),
    "C027": ("merge", ["G004"], "无事可做时打开并滚动，与 G004 同一动作，并入。"),
    "C028": ("exclude", [], "称在车上/吃饭时使用受限，属对现状的描述，未表达控制意图。"),
    "C029": ("keep", ["G015"], "移动端慢、笨重、不直观的负面评价，作为 G015 主候选。"),
    "C030": ("keep", ["G016"], "移动端缺草稿保存并与桌面端对比，推断为 G016。"),
    "C031": ("keep", ["G017"], "移动端评论线索不直观并与桌面端对比，推断为 G017。"),
    "C032": ("exclude", [], "关于版主强度与帖子可靠性的信念，未表达自身选择或要求，不造目标。"),
    "C034": ("keep", ["G009"], "明确回答用 Reddit 了解趋势，单列 G009。"),
    "C035": ("keep", ["G010"], "明确偏好把新闻排除在 Reddit 并用其他应用，作为 G010 主候选。"),
    "C036": ("merge", ["G010"], "满足好奇心而非看新闻，是同一取舍的理由，并入 G010。"),
    "C037": ("keep", ["G011"], "购前在 Reddit 调研产品并看重平衡视角，作为 G011 主候选。"),
    "C038": ("merge", ["G011"], "因 Reddit 评论做购买决定是 G011 已发生的结果，并入。"),
    "C039": ("keep", ["G012"], "用 Reddit 查一般健康信息（如瑜伽），作为 G012 主候选。"),
    "C040": ("merge", ["G012"], "具体健康问题不用也不建议，是同一范围边界，并入 G012。"),
    "C041": ("exclude", [], "未体验社区感属现状否定陈述，无待达成意图。"),
    "C042": ("exclude", [], "离线可看已存信息流属现有能力描述，未提出维持或改进要求。"),
    "C043": ("exclude", [], "称离线能力不全面属评价，未形成明确改进要求；避免由评价直接造需求。"),
    "C044": ("exclude", [], "排序筛选属现有能力说明，无目标资格。"),
    "C045": ("keep", ["G008"], "按活动类型选择视图的明确偏好，单列 G008。"),
    "C046": ("exclude", [], "仅泛化偏好无广告，且已用广告拦截满足，未形成行动意图。"),
    "C047": ("exclude", [], "以广告拦截不可用为前提的假设性购买意愿，未确定且自述目前不需要，不作目标。"),
    "C048": ("exclude", [], "深浅色与旧版界面属定制能力描述，无待达成状态。"),
    "C049": ("exclude", [], "对现有搜索准确性的正面评价，未表达维持或提升要求。"),
    "C050": ("exclude", [], "找子版困难是障碍陈述，未直接成目标；补救意愿由 G013/G014 承接。"),
    "C051": ("merge", ["G014"], "与 C055 同一 AI 找子版建议，并入 G014。"),
    "C052": ("exclude", [], "认为通知不烦且仅浏览器内出现，属现状评价，无目标。"),
    "C053": ("exclude", [], "认为隐私处理良好且未遇问题，属现状评价，无目标。"),
    "C054": ("exclude", [], "明确表示审核很好、无需改动，属现状评价。"),
    "C055": ("keep", ["G014"], "以 I would implement 明确请求 AI 找子版工具，作为 G014 主候选。"),
    "C056": ("keep", ["G013"], "在特定子版发帖更有价值、找到它很有用，作为 G013 主候选。"),
    "C057": ("merge", ["G013"], "回答更好是因回答者懂主题，属 G013 的预期结果，并入。"),
    "C058": ("merge", ["G015"], "移动应用应更好、应为平台最佳，与 G015 同一改进诉求，并入。"),
    "C059": ("exclude", [], "私信只是补充功能说明，未表达使用目标。"),
    "C060": ("exclude", [], "奖杯与连续登录属附加功能说明，未表达目标。"),
    "C061": ("merge", ["G001"], "相对 Google 更愿意在 Reddit 找答案，是 G001 的同一取向，并入。"),
}

for c in C:
    d, goals, reason = DISP[c["candidate_id"]]
    c["disposition"], c["final_goal_ids"], c["reason"] = d, goals, reason

# ---------------------------------------------------------------- source checks
CHECKS = [
    ("S1", ["DOC028:T005"], ["C005", "C006"], ["G001"], "represented",
     "主要理由原句，含 personal experiences over facts 与 targeted results，已进入 G001。"),
    ("S2", ["DOC028:T003"], ["C003"], ["G002"], "represented",
     "Stack Overflow 替代与卡住时的用途均已保留在 G002。"),
    ("S3", ["DOC028:T021"], ["C023"], ["G006"], "represented",
     "求建议类发帖的具体自述，已进入 G006；同段 never posted 的口语冲突另列问题。"),
    ("S4", ["DOC028:T027"], ["C030", "C031"], ["G016", "G017"], "represented",
     "草稿保存与评论线索两处桌面端对比，分别由 G016、G017 承接（推断）。"),
    ("S5", ["DOC028:T031"], ["C035"], ["G010"], "represented",
     "把新闻排除在 Reddit、另用应用，已进入 G010；趋势目标由 G009 单独承接。"),
    ("S6", ["DOC028:T035"], ["C040"], ["G012"], "represented",
     "具体健康问题不用也不建议，作为 G012 的边界保留。"),
    ("S7", ["DOC028:T043"], ["C045"], ["G008"], "represented",
     "被动用 card、主动用 compact 的条件偏好完整保留在 G008。"),
    ("S8", ["DOC028:T047"], ["C047"], [], "excluded",
     "条件性购买 premium 的假设意愿，原文自述已有拦截器而不需要，排除且不升级为需求。"),
    ("S9", ["DOC028:T051"], ["C050"], [], "excluded",
     "找子版困难为障碍陈述，未直接成为目标；修复方向由 G013/G014 承接，避免问题取反即造需求。"),
    ("S10", ["DOC028:T063"], ["C058"], ["G015"], "represented",
     "移动应用应更好的直接建议，已进入 G015。"),
    ("S11", ["DOC028:T039"], ["C042", "C043"], [], "excluded",
     "离线能力与不全面评价属现状说明，回查后未发现维持或改进要求。"),
    ("S12", ["DOC028:T057"], ["C054"], [], "excluded",
     "明确表示审核良好且无需改动，回查确认无目标。"),
    ("S13", ["DOC028:T033"], ["C037"], ["G011"], "represented",
     "购前调研与平衡视角，已进入 G011。"),
    ("S14", ["DOC028:T059"], ["C055", "C056"], ["G014", "G013"], "represented",
     "AI 找子版的两处请求与特定子版价值判断，分别进入 G014 与 G013。"),
]

# ---------------------------------------------------------------- spec assembly
def goal_evidence(pairs):
    return [ev(pair[0], pair[1]) for pair in pairs]


spec = {
    "document_id": "DOC028",
    "raw_candidates": [{k: v for k, v in c.items() if k not in {"disposition", "final_goal_ids", "reason"}}
                       for c in C],
    "goals": [],
    "review_questions": [
        {"candidate_ids": ["G006"],
         "question": "受访者先说 never posted something on reddit，随后又说 most of the posts that I've done are posts asking for advice；其发帖频率与求建议类发帖是否确为持续行为需确认。",
         "reason": "两处自述冲突，影响 G006 的强度与是否为长期目标。"},
        {"candidate_ids": ["G010"],
         "question": "把新闻留在 Reddit 之外是个人使用习惯，还是希望产品改变（如不推送新闻）？原文只给出便利性理由。",
         "reason": "决定该偏好是否应作为产品需求而非个人习惯保留。"},
        {"candidate_ids": ["G015"],
         "question": "移动端草稿保存与评论线索清晰度是由抱怨推断的改进点，原文未直接提出要求；是否纳入移动端改进范围？",
         "reason": "两项为 inferred 目标，需确认是否由产品承担。"},
    ],
    "limitations": [
        "原文为口语访谈转写，存在重复、自我更正与识别噪声（如 lead code / credit posts、2Â h），未做录音核对。",
        "全部目标基于受访者自述，未用使用日志或行为数据交叉验证。",
        "窗口 4/2 仅证明处理范围，不证明原文意图已穷尽。",
    ],
    "ledger": {
        "model": "unknown", "temperature": "unknown", "budget": "1 initial pass + <=2 repair rounds",
        "usage": "unknown", "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        "prompt_revision": "task-prompt-v1", "planned_passes": 1,
        "stop_reason": "完成一次全篇窗口捕获与逐轮全篇校正；剩余未决为原文自身冲突与推断强度，无新证据可解，停止补查。",
        "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                    "window_results": []}],
        "full_context_review": {
            "status": "completed",
            "reason": "逐轮回查 70 轮：核对指代（it/that usage）、问答范围（T009 是否有结果、T031 趋势与新闻、T035 一般与具体）、条件继承（T025 闲时与搜索时、T043 被动与主动）、让步与例外（T027 桌面无障碍/移动有障碍、T031 全球事件例外、T047 ad block 例外）以及相反证据（T021 never posted 与求建议发帖、T045 广告不扰与无广告偏好）。"},
        "entries": [{"candidate_id": c["candidate_id"], "disposition": c["disposition"],
                     "final_goal_ids": c["final_goal_ids"], "reason": c["reason"]} for c in C],
        "source_checks": [{"check_id": cid, "evidence_candidates": [ev(s, q) for s, q in [(x, TEXT[x]) for x in []]] or
                           [ev(sid, None) for sid in []], "candidate_ids": cands, "final_goal_ids": goals,
                           "outcome": outcome, "reason": reason} for cid, sids, cands, goals, outcome, reason in CHECKS],
    },
    "decisions": {
        "relations": [],
        "groups": [],
        "questions": [],
        "reassessments": [],
    },
}

# fill goals
for gid, statement, context, *pairs in GOALS:
    j = JUDG[gid]
    inf = None
    if gid in {"G016", "G017"}:
        inf = {"basis_candidate_ids": ["G015"],
               "reason": "移动端 UI/UX 总体改进诉求（G015）包含消除具体操作缺口；结合与桌面端的直接对比，推断出该具体能力目标。",
               "assumptions": ["受访者希望移动端达到桌面端同等能力"]}
    spec["goals"].append({"candidate_id": gid, "statement": statement, "actor": S, "context": context,
                          "origin": "explicit" if inf is None else "inferred", "inference": inf,
                          "evidence": goal_evidence(pairs),
                          "judgment": {"label": j["label"], "rationale": j["rationale"],
                                       "supported_parts": j["supported_parts"],
                                       "unsupported_parts": [], "assumptions": j["assumptions"],
                                       "reasoning_steps": j["reasoning_steps"]}})

# source check evidence needs real quotes; rebuild from CHECKS with quote table
CHECK_QUOTES = {
    "S1": [("DOC028:T005", "So the reason for using it is that I get personal experiences over facts, and these personal experiences are mostly legitimate."),
           ("DOC028:T005", "it's to get more targeted results to the problem that I'm facing.")],
    "S2": [("DOC028:T003", "I also use Reddit as an alternative for stack overflow.")],
    "S3": [("DOC028:T021", "I'd say I've asked for a lot of questions in like Cs career questions and grad school admissions where? It's helpful to ask for advice.")],
    "S4": [("DOC028:T027", "you can't save it as a draft which you can do on desktop."),
           ("DOC028:T027", "you cannot keep track of comments intuitively on Mobile, so on desktop. You have like threads where you can easily see")],
    "S5": [("DOC028:T031", "But I just find it more convenient to keep news out of Reddit, because it's more of a it's more to satisfy curiosity, and not for news.")],
    "S6": [("DOC028:T035", "But for specifics I've not used it, nor do I suggest anyone to use it.")],
    "S7": [("DOC028:T043", "when I said that, I'm just using it as a passive activity, I prefer, like card mode where I can just scroll through posts.")],
    "S8": [("DOC028:T047", "But in some scenario where ad block is not available, I would buy the premium tier.")],
    "S9": [("DOC028:T051", "So the ability to find a subreddit is quite complicated at this point")],
    "S10": [("DOC028:T063", "I'd say the mobile app ui again should be much better")],
    "S11": [("DOC028:T039", "So I'd say, yes, there is an offline capability, but it's not very comprehensive.")],
    "S12": [("DOC028:T057", "No, actually, I think the moderation is very good it does depend on the subreddit.")],
    "S13": [("DOC028:T033", "which I researched a lot on Reddit.")],
    "S14": [("DOC028:T059", "So I would implement, like a geni tool to find a particular subreddit.")],
}
spec["ledger"]["source_checks"] = [
    {"check_id": cid, "evidence_candidates": [ev(s, q) for s, q in CHECK_QUOTES[cid]],
     "candidate_ids": cands, "final_goal_ids": goals, "outcome": outcome, "reason": reason}
    for cid, _sids, cands, goals, outcome, reason in CHECKS]

# windows: all 34 processed
WINDOWS = ["DOC028:W%04d" % i for i in range(1, 35)]
spec["ledger"]["passes"][0]["window_results"] = [
    {"window_id": w, "status": "processed", "reason": ""} for w in WINDOWS]

# ---------------------------------------------------------------- relations / groups / questions
REL = [
    {"relation_id": "R1", "source_id": "G002", "target_id": "G001", "type": "specialization",
     "status": "supported",
     "conditions": ["仅当受访者卡在某个问题或需要额外输入时"],
     "assumptions": ["使用技术子版求助属于「为解决具体问题在 Reddit 找答案」这一一般目标的具体情境"],
     "rationale": "G002 是 G001 在技术求助情境下的具体化：同为由具体问题驱动的求助，只是限定在代码/技术子版并替代 Stack Overflow；原文未称其覆盖一般目标的全部范围。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC028:T003", "So I use those when I'm stuck on a problem or need like other inputs for a problem.")]},
    {"relation_id": "R2", "source_id": "G007", "target_id": "G001", "type": "operationalization",
     "status": "supported",
     "conditions": ["针对已明确定义的问题"],
     "assumptions": ["Google 加 Reddit 得到的帖子就是用于回答该问题的材料"],
     "rationale": "G007 是 G001 明确选定的检索路径（在 Google 查询后追加 Reddit 再打开帖子），服务于同一问题求解目的，而非独立结果。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC028:T007", "So one is, if I open Reddit and I want to like, search for something specific. Then I open it through Google.")]},
    {"relation_id": "R3", "source_id": "G014", "target_id": "G013", "type": "operationalization",
     "status": "supported",
     "conditions": [],
     "assumptions": ["工具能由主题描述返回对应子版，从而替代人工查找"],
     "rationale": "G014 是 G013 的实现方式：用生成式 AI 工具找出应发布问题的特定子版；原文以 I would implement 直接说明该手段服务于找子版。",
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC028:T059", "So I would implement, like a geni tool to find a particular subreddit.")]},
]

Q = [
    {"target_type": "model", "target_id": "DOC028-goal-model",
     "message": "精化组判断（问题求解线）：G002 与 G007 分别作为具体情境与检索路径已在 R1/R2 登记，二者可单独成立也可并用，不构成「子目标整组共同充分实现 G001」；G001 还依赖未建模的阅读与判断行为，故不建组，检查结论为无成立组。"},
    {"target_type": "model", "target_id": "DOC028-goal-model",
     "message": "精化组判断（移动端线）：G016、G017 只是 G015 提到的两个具体缺口，即使都满足仍不覆盖速度、直观性与整体设计，异常场景（草稿可存但应用仍卡顿、评论清晰但仍笨重）即构成反例，故不建 AND 组。"},
]

spec["decisions"]["relations"] = REL
spec["decisions"]["groups"] = []
spec["decisions"]["questions"] = Q

# ---------------------------------------------------------------- validation
problems = []
for c in C:
    for e in c["evidence"]:
        txt = TEXT[e["source_id"]]
        n = txt.count(e["quote"])
        if n == 0:
            problems.append("MISSING %s %s :: %r" % (c["candidate_id"], e["source_id"], e["quote"]))
        elif n > 1:
            problems.append("AMBIG %s %s (%d) :: %r" % (c["candidate_id"], e["source_id"], n, e["quote"]))
for gid, statement, context, *pairs in GOALS:
    for pair in pairs:
        sid, q = pair[0], pair[1]
        n = TEXT[sid].count(q)
        if n == 0:
            problems.append("MISSING %s %s :: %r" % (gid, sid, q))
        elif n > 1:
            problems.append("AMBIG %s %s (%d) :: %r" % (gid, sid, n, q))
for cid, pairs in CHECK_QUOTES.items():
    for sid, q in pairs:
        n = TEXT[sid].count(q)
        if n == 0:
            problems.append("MISSING %s %s :: %r" % (cid, sid, q))
        elif n > 1:
            problems.append("AMBIG %s %s (%d) :: %r" % (cid, sid, n, q))
for r in REL:
    for e in r["evidence_quotes"]:
        n = TEXT[e["source_id"]].count(e["quote"])
        if n == 0:
            problems.append("MISSING %s %s :: %r" % (r["relation_id"], e["source_id"], e["quote"]))
        elif n > 1:
            problems.append("AMBIG %s %s (%d) :: %r" % (r["relation_id"], e["source_id"], n, e["quote"]))

if problems:
    print("\n".join(problems))
    raise SystemExit(1)

# consistency: dispositions cover all candidates, goals all have provenance
cand_ids = {c["candidate_id"] for c in C}
goal_ids = {g[0] for g in GOALS}
mapped = {g for c in C for g in c["final_goal_ids"]}
assert cand_ids == {e["candidate_id"] for e in spec["ledger"]["entries"]}
assert mapped <= goal_ids, mapped - goal_ids
missing = goal_ids - mapped
if missing:
    raise SystemExit("goals without provenance: %s" % missing)
counts = {}
for c in C:
    counts[c["disposition"]] = counts.get(c["disposition"], 0) + 1
print("candidates", len(C), counts, "goals", len(GOALS), "relations", len(REL))
(BASE / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("spec written")
