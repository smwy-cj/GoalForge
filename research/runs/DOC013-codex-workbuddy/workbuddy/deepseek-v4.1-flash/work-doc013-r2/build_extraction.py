# -*- coding: utf-8 -*-
"""Build raw candidates and final extraction for DOC013 from the faithful source only."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
prep = json.loads((BASE / "source-input.json").read_text(encoding="utf-8"))
capture_tpl = json.loads((BASE / "capture-template.json").read_text(encoding="utf-8"))
segments = {s["source_id"]: s for s in prep["segments"]}


def Q(sid, start, end=None, role="basis"):
    """Locate a quote by exact start/end markers inside one source segment."""
    text = segments[sid]["text"]
    i = text.index(start)
    if end is None:
        j = i + len(start)
    else:
        k = text.index(end, i)
        j = k + len(end)
    base = segments[sid]["original_locator"]["start_char"]
    return {
        "source_id": sid,
        "quote": text[i:j],
        "role": role,
        "start_char": base + i,
        "end_char": base + j,
    }


def raw(cid, statement, actor, modality, context, origin, windows, evidence):
    return {
        "candidate_id": cid,
        "statement": statement,
        "actor": actor,
        "modality": modality,
        "context": context,
        "origin": origin,
        "pass_id": "P1",
        "window_ids": windows,
        "evidence_candidates": evidence,
    }


W = lambda n: f"DOC013:W{n:04d}"

raw_candidates = []

raw_candidates.append(raw(
    "C001",
    "确保部分观众无法看到不适合所有观众观看的内容",
    "平台/内容管理方",
    "必须（have to make sure）",
    ["针对不适合所有观众的内容类型", "属于监管与合规约束"],
    "explicit", [W(3), W(4)],
    [
        Q("DOC013:S007", "we'll have to make sure", "certain things"),
        Q("DOC013:S007", "I think there could be types of content", "all viewers.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C002",
    "禁止主播向任何人分享特定类型的内容（如含露骨语言的内容）",
    "平台/内容管理方",
    "不应被允许（should not be allowed）",
    ["内容示例：含露骨语言（explicit language）的内容", "属于监管与合规约束"],
    "explicit", [W(3), W(4)],
    [
        Q("DOC013:S007", "there's some sorts of content", "anybody"),
        Q("DOC013:S007", "things with explicit language, for instance.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C003",
    "由大型公司集中托管全部视频，并统一管理和控制内容的上传、观看或下载",
    "平台运营公司",
    "描述性（going to be / get to）",
    ["回答“谁管理平台”：运营方控制内容流转的中间点"],
    "explicit", [W(5), W(6)],
    [
        Q("DOC013:S011", "there's going to be some large company", "their servers."),
        Q("DOC013:S011", "they're going to be the ones", "what's uploaded."),
        Q("DOC013:S011", "they get to control that middle point.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C004",
    "观众能够通过文本搜索或筛选器获取特定类型的视频或内容",
    "观众",
    "必要（essential）；筛选器为可选方式（perhaps）",
    ["用于查找某一特定类型的视频或内容", "文本搜索与筛选器为两种可选方式"],
    "explicit", [W(6), W(7)],
    [Q("DOC013:S013", "it's essential to be able to try", "filters of some sort.")],
))

raw_candidates.append(raw(
    "C005",
    "观众能够以视觉化方式搜索并浏览大量内容选项，查看缩略图及描述（如创作者、出演者）并点击切换",
    "观众",
    "想要（would like）；列为第二项必要能力",
    ["缩略图附有描述信息，可能包括创作者（Creator）、出演者（actors）等"],
    "explicit", [W(6), W(7)],
    [
        Q("DOC013:S013", "secondly, to be able to search visually", "click through it"),
        Q("DOC013:S013", "seeing little images of a thumbnail", "and so forth."),
    ],
))

raw_candidates.append(raw(
    "C006",
    "主播/上传者拥有上传视频或开始直播的创建入口",
    "主播/上传者",
    "想要（would want）",
    ["上传视频与开始直播为两种并列的创作形式"],
    "explicit", [W(6), W(7)],
    [Q("DOC013:S013", "I would want to see some option", "start a stream.")],
))

raw_candidates.append(raw(
    "C007",
    "上传视频时可填写某种描述",
    "主播/上传者",
    "想要（would want / put ... in）",
    ["针对准备上传的视频（that video）"],
    "explicit", [W(6), W(7)],
    [Q("DOC013:S013", "Take that video, put some sort of description in")],
))

raw_candidates.append(raw(
    "C008",
    "上传视频时可添加转录文本或字幕",
    "主播/上传者",
    "想要，语气较弱（perhaps）",
    ["“transcript captions”未严格区分转录文本与字幕"],
    "explicit", [W(6), W(7)],
    [Q("DOC013:S013", "add, perhaps a transcript captions of the like.")],
))

raw_candidates.append(raw(
    "C009",
    "上传视频时可编辑视频，例如添加音效、裁剪/裁切画面等",
    "主播/上传者",
    "建议性价值判断（would be very useful）",
    ["特别适用于视频流媒体场景", "示例包括添加音效（sound effects）、trim、crop"],
    "explicit", [W(6), W(7)],
    [Q("DOC013:S013", "one thing, I think would be very useful", "that sort of thing.")],
))

raw_candidates.append(raw(
    "C010",
    "观众即使使用模糊条件搜索，也能得到有意义的结果",
    "观众",
    "想要（I want）",
    ["对应障碍：找不到本应存在的内容"],
    "explicit", [W(7), W(8)],
    [
        Q("DOC013:S015", "I want to be able to search, using vague criteria", "meaningful results."),
        Q("DOC013:S015", "I think some simple obstacles", "should exist.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C011",
    "视频内容以无缝缓冲流方式传输，播放不会持续卡顿/冻结",
    "观众",
    "想要/不想要（I want / I don't want）",
    ["属于观看内容时的技术性障碍", "需要在用户设备上以合理方式接收内容"],
    "explicit", [W(7), W(8)],
    [
        Q("DOC013:S015", "I want a seamless stream of buffered data."),
        Q("DOC013:S015", "I don't want it to freeze constantly."),
        Q("DOC013:S015", "I need to receive that content on my machine in a reasonable way.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C012",
    "观众能够通过快速搜索获取所需信息（用于娱乐或教育目的）",
    "观众",
    "想要（I want）",
    ["使用场景：娱乐与教育", "希望以快速搜索替代阅读书籍"],
    "explicit", [W(8), W(9)],
    [
        Q("DOC013:S017", "I want to gain information.", "trying to get."),
        Q("DOC013:S017", "I would use these sorts of platforms as a viewer", "education purposes.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C013",
    "上传的视频格式与系统兼容",
    "上传者/创作者",
    "担忧/待确认问题（there might be technical complications）",
    ["创作者侧上传前可能遇到的技术障碍"],
    "inferred", [W(9), W(10)],
    [Q("DOC013:S019", "making sure their formats are compatible with the system")],
))

raw_candidates.append(raw(
    "C014",
    "上传视频不存在时长要求方面的障碍",
    "上传者/创作者",
    "担忧/待确认问题（making sure）",
    ["原文为需确认没有时长要求（no length requirements）；未提及任何时长阈值"],
    "inferred", [W(9), W(10)],
    [Q("DOC013:S019", "making sure there's no length requirements.")],
))

raw_candidates.append(raw(
    "C015",
    "上传者能够以简单流程将视频发布到网上",
    "上传者/创作者",
    "疑问式期望（Is that a simple process?）",
    ["创作者侧发布环节的潜在障碍"],
    "inferred", [W(9), W(10)],
    [Q("DOC013:S019", "How do they actually publish that to the web? Is that a simple process?")],
))

raw_candidates.append(raw(
    "C016",
    "上传者无需等整个视频上传完成即可发布",
    "上传者/创作者",
    "疑问式期望（Do they have to sit and wait...）",
    ["发布与上传是否必须串行等待的潜在障碍"],
    "inferred", [W(9), W(10)],
    [Q("DOC013:S019", "Do they have to sit and wait", "before publication.")],
))

raw_candidates.append(raw(
    "C017",
    "首页以小缩略图展示可能与用户相关的视频，悬停可预览片段，并显示标题、创作者、观看量、创建日期，可滚动查看更长描述并用箭头逐个浏览",
    "观众",
    "描述性（walkthrough）",
    ["对通用视频流媒体服务首页的走查描述"],
    "unknown", [W(12), W(13)],
    [
        Q("DOC013:S025", "They are listed as small thumbnails", "of the content."),
        Q("DOC013:S025", "They come with the Creator", "I see creation date."),
    ],
))

raw_candidates.append(raw(
    "C018",
    "搜索栏提供语音搜索选项",
    "观众",
    "描述性；'which I could use'",
    ["对参考平台顶部搜索栏的走查描述"],
    "unknown", [W(12), W(13)],
    [Q("DOC013:S025", "I see a search with your voice option which I could use.")],
))

raw_candidates.append(raw(
    "C019",
    "搜索结果中首先及每隔约十条展示赞助广告",
    "参考平台",
    "描述性（walkthrough）",
    ["搜索结果走查；非高级账户会遇到广告"],
    "unknown", [W(12), W(13)],
    [
        Q("DOC013:S025", "what's starting off is a a sponsored ad for football."),
        Q("DOC013:S025", "every 10th or so is a sponsored ad."),
    ],
))

raw_candidates.append(raw(
    "C020",
    "创作者上传视频的流程：创建频道后在创建页选择上传文件、填写标题、描述、语言等信息，再发布",
    "主播/上传者",
    "流程描述（walkthrough）",
    ["对通用视频流媒体服务上传流程的走查"],
    "unknown", [W(13), W(14)],
    [
        Q("DOC013:S027", "I get to a account creation or a Channel creation page", "I should say."),
        Q("DOC013:S027", "I am prompted to upload a file of my choice.", "And then there's a publish."),
    ],
))

raw_candidates.append(raw(
    "C021",
    "直播只能在直播账号设置完成 24 小时后开始（需提前 24 小时通知）",
    "平台/直播账号",
    "附加要求（additional requirement）",
    ["安全与合规约束"],
    "explicit", [W(14), W(15)],
    [
        Q("DOC013:S029", "there's an additional requirement here", "account is set up."),
        Q("DOC013:S029", "They are asked to give", "allowed to stream.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C022",
    "观众可以将内容加入自己的观看列表",
    "观众",
    "报告的能力（have the capability）",
    ["回答用户如何管理已有内容"],
    "explicit", [W(15), W(16)],
    [Q("DOC013:S031", "I think they have the capability to add things to their watch list.")],
))

raw_candidates.append(raw(
    "C023",
    "观众可以订阅创作者，并在订阅区查看已订阅创作者的最新内容",
    "观众",
    "报告的能力（can / subscribe button）",
    ["订阅入口在创作者账号，订阅区位于汉堡菜单下"],
    "explicit", [W(15), W(16)],
    [
        Q("DOC013:S031", "go to the accounts or creators and click on a subscribe button"),
        Q("DOC013:S031", "it will list out the latest content from said creators", "they are subscribed to."),
    ],
))

raw_candidates.append(raw(
    "C024",
    "高级订阅层级提供全部内容且无广告干扰",
    "平台/高级订阅用户",
    "陈述（promises）",
    ["非高级账户观看或搜索时会遇到广告"],
    "explicit", [W(16), W(17)],
    [Q("DOC013:S033", "There is a premium tier which promises all content", "the aforementioned ads.")],
))

raw_candidates.append(raw(
    "C025",
    "高级订阅提供多种方案：个人按月或按年付费、家庭最多 5 名成员、学生方案含 1 个月免费试用；选择方案后进入付款",
    "平台/订阅用户",
    "陈述（There are various options）",
    ["通过单选按钮选择方案后提示付款"],
    "explicit", [W(16), W(17)],
    [
        Q("DOC013:S033", "There are various options for individuals", "1 month free trial."),
        Q("DOC013:S033", "These are each done via radio buttons", "prompted for payment.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C026",
    "视频播放器提供播放/暂停、下一个推荐视频、静音/取消静音、音量滑块、已播放与总时长显示、字幕开关、设置、全屏切换等控制选项",
    "观众",
    "描述性选项介绍",
    ["受访者主动提出谈论观看视频时的选项", "下一个按钮在没有播放列表时依据内部推荐算法给出建议视频"],
    "explicit", [W(19), W(20)],
    [
        Q("DOC013:S039", "along the bottom there is a play button", "toggles back and forth"),
        Q("DOC013:S039", "There's a next button.", "the next video it suggests."),
        Q("DOC013:S039", "I'm given a a mute, unmute button", "control the volume manually"),
        Q("DOC013:S039", "how much time has gone through the video.", "current time. Slash total time length."),
        Q("DOC013:S039", "I can enable disable captions.", "untoggle the full screen."),
    ],
))

raw_candidates.append(raw(
    "C027",
    "不熟悉播放器的用户也能容易地发现播放器的隐藏控制按钮",
    "不熟悉界面的用户",
    "障碍/改进空间（might not be so well known）",
    ["播放时控件会消失，需移动鼠标到底部才会出现"],
    "inferred", [W(20), W(21)],
    [
        Q("DOC013:S041", "They actually disappear when the video is playing.", "find the buttons."),
        Q("DOC013:S041", "if someone unfamiliar were to arrive", "so well known.", role="context"),
    ],
))

raw_candidates.append(raw(
    "C028",
    "自动生成的字幕应准确，尤其面向非英语母语观众",
    "观众（尤其非英语母语者）",
    "疑虑（not sure how accurate）",
    ["字幕可自动生成，但准确度存疑", "无障碍/语言可及性角度"],
    "inferred", [W(20), W(21)],
    [Q("DOC013:S041", "these captions can be auto generated,", "as a 1st language.")],
))

raw_candidates.append(raw(
    "C029",
    "可为色盲观众提供颜色调整等无障碍支持",
    "平台/色盲观众",
    "不确定的建议（could be grounds for some work）",
    ["受访者不确定现有能力及颜色可调整范围"],
    "inferred", [W(20), W(21)],
    [Q("DOC013:S041", "I'm also not sure if things like colors can be tweaked", "grounds for some work.")],
))

raw_doc = dict(capture_tpl)
raw_doc["candidates"] = raw_candidates
(BASE / "raw-candidates.json").write_text(json.dumps(raw_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------------- final goals ----------------
raw_by_id = {c["candidate_id"]: c for c in raw_candidates}


def ev(cid, role="basis"):
    return [dict(e, role=role) for e in raw_by_id[cid]["evidence_candidates"]]


def goal(gid, statement, origin, actor, context, evidence, inference=None):
    return {
        "candidate_id": gid,
        "statement": statement,
        "origin": origin,
        "actor": actor,
        "context": context,
        "evidence_candidates": evidence,
        "inference": inference,
        "review_status": "pending",
    }


def inf(basis, reason, assumptions):
    return {"basis_candidate_ids": basis, "reason": reason, "assumptions": assumptions}


goals = []
goals.append(goal(
    "G001",
    "平台确保部分观众无法看到不适合所有观众观看的内容。",
    "explicit", "平台/内容管理方",
    ["适用于不适合所有观众观看的内容类型", "属于监管与合规约束（regulatory or compliance constraints）"],
    ev("C001"),
))
goals.append(goal(
    "G002",
    "平台禁止主播向任何人分享特定类型的内容（例如含露骨语言的内容）。",
    "explicit", "平台/内容管理方",
    ["内容示例：含露骨语言（explicit language）的内容", "属于监管与合规约束（regulatory or compliance constraints）"],
    ev("C002"),
))
goals.append(goal(
    "G003",
    "观众能够通过文本搜索或筛选器获取特定类型的视频或内容。",
    "explicit", "观众",
    ["文本搜索与筛选器是两种可选方式（原文以 or 并列，筛选器语气为 perhaps）"],
    ev("C004"),
))
goals.append(goal(
    "G004",
    "观众能够以视觉化方式搜索和浏览大量内容选项：查看带描述的缩略图（如创作者、出演者等信息）并点击切换浏览。",
    "explicit", "观众",
    ["缩略图可显示描述、创作者（Creator）、出演者（actors）等信息", "对应原文第二项必要能力“search visually”"],
    ev("C005"),
))
goals.append(goal(
    "G005",
    "主播/上传者能够上传视频。",
    "explicit", "主播/上传者",
    ["原文与开始直播并列为可创建的两种内容形式"],
    ev("C006"),
))
goals.append(goal(
    "G006",
    "主播能够开始直播。",
    "explicit", "主播",
    ["原文与上传视频并列为可创建的两种内容形式", "直播另受“账号设置满 24 小时后才可开始”的附加要求约束"],
    ev("C006"),
))
goals.append(goal(
    "G007",
    "上传视频时，上传者可以为视频添加描述。",
    "explicit", "主播/上传者",
    ["针对上传的视频（Take that video）"],
    ev("C007"),
))
goals.append(goal(
    "G008",
    "上传视频时，上传者可以为视频添加转录文本或字幕。",
    "explicit", "主播/上传者",
    ["原文用 perhaps 表达；'transcript captions' 未严格区分转录文本与字幕"],
    ev("C008"),
))
goals.append(goal(
    "G009",
    "上传视频时，上传者可以编辑视频（例如添加音效、裁剪/裁切等）。",
    "explicit", "主播/上传者",
    ["受访者评价“would be very useful”，属建议性价值判断而非硬性必须"],
    ev("C009"),
))
goals.append(goal(
    "G010",
    "观众即使使用模糊条件搜索，也能得到有意义的结果。",
    "explicit", "观众",
    ["对应障碍：找不到本应存在的内容"],
    ev("C010"),
))
goals.append(goal(
    "G011",
    "观看视频时，内容以无缝缓冲流的方式传输，视频播放不会持续卡顿或冻结。",
    "explicit", "观众",
    ["属于技术性的观看障碍", "需要在用户设备上以合理方式接收内容"],
    ev("C011"),
))
goals.append(goal(
    "G012",
    "观众能够通过快速搜索获取所需信息（用于娱乐或教育目的）。",
    "explicit", "观众",
    ["使用场景：娱乐与教育", "希望以快速搜索替代阅读书籍来获取信息"],
    ev("C012"),
))
goals.append(goal(
    "G013",
    "上传到平台的视频格式与系统兼容。",
    "inferred", "上传者/创作者",
    ["受访者以创作者侧潜在技术障碍提出；兼容性是上传与发布顺畅的前提"],
    [Q("DOC013:S019", "making sure their formats are compatible with the system")],
    inf(["G005"],
        "受访者在上传视频情境下提出需确保格式与系统兼容，推断平台应支持兼容格式的视频上传。",
        ["格式兼容指上传者的视频与平台系统之间的兼容，不涉及其他外部系统。"]),
))
goals.append(goal(
    "G014",
    "上传视频不会因时长要求而受阻。",
    "inferred", "上传者/创作者",
    ["原文为“making sure there's no length requirements”，照字面理解为不存在时长要求障碍；原文未提及任何时长阈值"],
    [Q("DOC013:S019", "making sure there's no length requirements.")],
    inf(["G005"],
        "受访者把时长要求列为上传时的潜在障碍，推断期望上传不受时长要求限制。",
        ["“no length requirements”被理解为期望不存在时长限制障碍，而非平台明确规定时长上限。"]),
))
goals.append(goal(
    "G015",
    "上传者能够以简单的流程将视频发布到网上。",
    "inferred", "上传者/创作者",
    ["受访者以疑问句提出“Is that a simple process?”，推断其期望发布流程简单"],
    [Q("DOC013:S019", "How do they actually publish that to the web? Is that a simple process?")],
    inf(["G005"],
        "受访者询问发布到网上是否简单，显示对发布复杂度的关切，推断期望发布流程简单。",
        ["疑问句被理解为对发布流程易用性的期望，而非单纯询问现状。"]),
))
goals.append(goal(
    "G016",
    "上传者无需等整个视频上传完成即可发布。",
    "inferred", "上传者/创作者",
    ["受访者质疑是否必须等整个视频上传或发布完成才能发布，推断期望发布不必等待完整上传"],
    [Q("DOC013:S019", "Do they have to sit and wait", "before publication.")],
    inf(["G005"],
        "受访者质疑发布是否必须等待整个视频上传完成，推断其期望不必等待即可发布。",
        ["该疑问句被理解为对发布等待延迟障碍的排除期望。"]),
))
goals.append(goal(
    "G017",
    "直播只能在直播账号创建满 24 小时后开始（需提前 24 小时通知）。",
    "explicit", "平台/直播账号",
    ["附加的安全与合规要求（additional requirement）", "原文写作“24Â h”，系转写字符异常，含义为 24 小时"],
    ev("C021"),
))
goals.append(goal(
    "G018",
    "观众可以将内容添加到自己的观看列表。",
    "explicit", "观众",
    ["受访者以平台能力口吻描述（they have the capability）；属于用户管理已有内容的方式"],
    ev("C022"),
))
goals.append(goal(
    "G019",
    "观众可以订阅创作者，并在订阅区查看所订阅创作者发布的最新内容。",
    "explicit", "观众",
    ["订阅入口位于创作者账号，订阅区可集中查看最新内容"],
    ev("C023"),
))
goals.append(goal(
    "G020",
    "高级订阅层级提供全部内容且无广告干扰（观看不中断）。",
    "explicit", "平台/高级订阅用户",
    ["非高级账户观看或搜索时会遇到广告；高级订阅去除广告"],
    ev("C024"),
))
goals.append(goal(
    "G021",
    "平台提供多种高级订阅方案：个人可按月或按年付费、家庭方案最多 5 名成员、学生方案含 1 个月免费试用；用户选择方案后进入付款。",
    "explicit", "平台/订阅用户",
    ["方案通过单选按钮选择，随后提示付款"],
    ev("C025"),
))
ev26 = [dict(e, role="basis") for e in raw_by_id["C026"]["evidence_candidates"]]
goals.append(goal(
    "G022",
    "观看视频时，播放器提供控制选项：播放/暂停、播放下一个推荐视频、静音/取消静音、音量调节、查看已播放与总时长、开启/关闭字幕、设置、全屏切换。",
    "explicit", "观众",
    ["来源于受访者对观看视频时可用选项的介绍", "“下一个”按钮在没有播放列表时依据推荐算法给出建议视频"],
    ev26,
))
goals.append(goal(
    "G023",
    "播放器的控制按钮对不熟悉的用户保持易于发现（播放时控件隐藏后仍能容易找到）。",
    "inferred", "不熟悉播放器的用户",
    ["障碍：播放时控制图标消失，需将鼠标移动到底部才出现"],
    ev("C027"),
    inf(["G022"],
        "受访者指出不熟悉界面的用户可能找不到播放时消失的控制按钮，推断需要提升控件可发现性。",
        ["该障碍描述被理解为对播放器可用性的改进期望。"]),
))
goals.append(goal(
    "G024",
    "自动生成的字幕应保持足够准确，尤其面向非英语母语观众。",
    "inferred", "观众",
    ["受访者对自动字幕准确度表示不确定，特别针对非英语母语者", "无障碍/语言可及性角度"],
    ev("C028"),
    inf(["G008"],
        "受访者担忧自动生成字幕的准确度，尤其对非英语母语者，推断期望字幕质量可靠。",
        ["疑虑被理解为对字幕准确性的要求，而非否定字幕功能。"]),
))
goals.append(goal(
    "G025",
    "可为色盲观众提供颜色调整等无障碍支持。",
    "inferred", "平台/色盲观众",
    ["建议强度：could be grounds for some work；受访者不确定现有能力与颜色可调整范围"],
    ev("C029"),
    inf(["G022"],
        "受访者提出颜色可调对色盲观众可能有帮助并可据此开展工作，推断为建议性的无障碍目标。",
        ["属于方向性建议，不构成硬性要求。"]),
))

extraction = {
    "schema_version": "goalforge-extraction-3",
    "document_id": prep["document_id"],
    "document_hash": prep["document_hash"],
    "status": "completed",
    "materials": prep["materials"],
    "conversion": prep["conversion"],
    "segments": prep["segments"],
    "coverage": prep["coverage"],
    "candidates": goals,
    "review_questions": [
        {
            "candidate_ids": ["G018", "G019", "G020", "G021", "G022"],
            "question": "观看列表、订阅、高级订阅方案及播放器控制选项来自受访者对参考平台能力或播放器选项的陈述；这些是否作为平台必须实现的目标，需业务确认。",
            "reason": "原文以能力描述或选项介绍口吻陈述，而非个人意愿表达；本次按需求访谈语境作为明确目标保留。",
        },
        {
            "candidate_ids": ["G013", "G014", "G015", "G016"],
            "question": "创作者侧的格式兼容、时长要求、发布简单及无需等待完整上传均源于潜在障碍或疑问句，是否列为正式目标及优先级如何？",
            "reason": "原文未以要求句式表达，仅作为障碍被提出；本次按推断目标保留并在表述中避免添加原文没有的阈值。",
        },
        {
            "candidate_ids": ["G023", "G024", "G025"],
            "question": "播放器控件可发现性、自动字幕准确性及色盲颜色调整属于改进方向（其中颜色调整仅为建议）；是否纳入当前范围？",
            "reason": "原文以困难、疑虑或建议形式表达，尤其 G025 仅为“could be grounds for some work”。",
        },
    ],
    "limitations": [
        "源文件为单文件访谈转写文本，每行带 [Txxx] 与说话者标签；按行切分为 50 个片段，未提供独立说话人元数据。",
        "转写稿保留口语重复、断句与字符异常（如“24Â h”），引文按原文字符逐字保留，未静默润色。",
        "对参考平台的界面走查（首页、搜索结果、上传流程、播放器选项）多为现状描述；仅将明确期望、要求及有正面依据的障碍/疑问推断为最终目标，其余作为上下文或排除项记录在覆盖账本。",
        "未执行录音核对或人工确认，识别状态为 native_text。",
    ],
}

(BASE / "extraction.json").write_text(json.dumps(extraction, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("raw candidates:", len(raw_candidates), "final goals:", len(goals))
