# -*- coding: utf-8 -*-
"""Author-side spec builder: derives character-exact quotes from the assigned source,
then writes spec.json consumed by the frozen harness. No source outside this attempt."""
import json
from pathlib import Path

A = Path(__file__).resolve().parent
SRC = json.loads((A / "source/DOC013.json").read_text(encoding="utf-8"))
T = {t["source_id"]: t["text"] for t in SRC["turns"]}
SID = {k.split(":")[1]: k for k in T}


def q(tid, start, end=None, role="basis"):
    text = T[SID[tid]]
    i = text.find(start)
    assert i >= 0, ("missing start", tid, start)
    assert text.find(start, i + 1) < 0, ("ambiguous start", tid, start)
    if end is None:
        quote = start
    else:
        j = text.find(end, i)
        assert j >= 0, ("missing end", tid, start, end)
        quote = text[i:j + len(end)]
    assert text.count(quote) == 1, ("ambiguous quote", tid, quote)
    return {"source_id": SID[tid], "quote": quote, "role": role}


def ev(*items):
    return list(items)


QUOTES = []


def E(tid, start, end=None, role="basis"):
    item = q(tid, start, end, role)
    QUOTES.append((tid, item["quote"]))
    return item


# ---- exact quotes ----
Q_HIDE = E("T006", "so we'll have to make sure", "can't see certain things")
Q_BOTH = E("T006", "so we'll have to make sure", "share with anybody")
Q_PROHIBIT = E("T006", "there's some sorts of content that streamers", "share with anybody")
Q_OPERATOR = E("T010", "they're going to be the ones who get to manage", "control that middle point")
Q_SEARCH = E("T012", "I think it's essential to be able to try", "filters of some sort")
Q_VISUAL = E("T012", "to be able to search visually", "different options and click through it")
Q_CREATE = E("T012", "I would want to see some option", "upload a video or start a stream")
Q_META = E("T012", "put some sort of description in", "transcript captions of the like")
Q_EDIT = E("T012", "I think would be very useful, particularly in a video streaming", "Trim crop")
Q_VAGUE = E("T014", "I want to be able to search, using vague criteria", "still get me meaningful results")
Q_STREAM = E("T014", "I don't want it to freeze constantly", "seamless stream of buffered data")
Q_NOTFOUND = E("T014", "some simple obstacles might be not finding what I'm looking for", "hypothetically should exist")
Q_INFO = E("T016", "I want to gain information", "quick search")
Q_FORMAT = E("T018", "there might be some technical complications there", "making sure there's no length requirements")
Q_PUBLISH = E("T018", "Is that a simple process?", "before publication")
Q_HOME = E("T024", "I'm looking at a home screen", "may be relevant to me")
Q_FLOW = E("T026", "I am prompted to upload a file of my choice", "there's a publish")
Q_WAIT = E("T028", "They are asked to give", "allowed to stream")
Q_WAIT2 = E("T028", "streaming can only begin", "after a streaming account is set up")
Q_WATCH = E("T030", "I think they have the capability", "things to their watch list")
Q_SUB = E("T030", "they can perhaps follow or subscribe", "types of content")
Q_FEED = E("T030", "it will list out the latest content", "who they are subscribed to")
Q_PREM = E("T032", "There is a premium tier", "without the aforementioned ads")
Q_PLANS = E("T032", "There are various options for individuals", "a 1 month free trial")
Q_PLAY = E("T038", "along the bottom there is a play button", "turns into a pause button")
Q_NEXT = E("T038", "There's a next button", "internal recommendation algorithm")
Q_MORE = E("T038", "I can enable disable captions", "toggle and untoggle the full screen")
Q_CONF = E("T040", "Some obstacles might be that it's a little bit confusing")
Q_HIDE2 = E("T040", "They actually disappear when the video is playing", "to find the buttons")
Q_CAP = E("T040", "these captions can be auto generated", "don't speak English as a 1st language")
Q_COL = E("T040", "I'm also not sure if things like colors can be tweaked", "colorblind viewers")
Q_WORK = E("T040", "that could be grounds for some work")

# ---- raw candidates ----
RAW = [
    dict(candidate_id="C001", statement="Ensure that some viewers cannot see content that is not suitable for them.",
         actor="Stakeholder", modality="must ('we'll have to make sure')", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_HIDE]),
    dict(candidate_id="C002", statement="Prevent streamers from sharing certain content, such as explicit language, with anybody.",
         actor="Stakeholder", modality="strong prohibition ('should not be allowed')", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_PROHIBIT]),
    dict(candidate_id="C003", statement="A large company hosts the videos and manages and controls what is uploaded and what is viewed or downloaded.",
         actor="Stakeholder", modality="belief/description ('I think ... in most cases')", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_OPERATOR]),
    dict(candidate_id="C004", statement="Let a viewer get a specific type of video or content by searching via text or by filters.",
         actor="Stakeholder", modality="essential", context=[], origin="explicit", pass_id="P1", evidence=[Q_SEARCH]),
    dict(candidate_id="C005", statement="Let a viewer search visually by seeing a large volume of options and clicking through thumbnails with descriptions, creator and actors.",
         actor="Stakeholder", modality="would like", context=[], origin="explicit", pass_id="P1", evidence=[Q_VISUAL]),
    dict(candidate_id="C006", statement="Give a streamer an option to create, upload a video, or start a stream.",
         actor="Stakeholder", modality="would want", context=[], origin="explicit", pass_id="P1", evidence=[Q_CREATE]),
    dict(candidate_id="C007", statement="Let the uploader put in a description and add a transcript or captions.",
         actor="Stakeholder", modality="would want", context=[], origin="explicit", pass_id="P1", evidence=[Q_META]),
    dict(candidate_id="C008", statement="Let the uploader edit the video, add sound effects, trim and crop.",
         actor="Stakeholder", modality="would be very useful (soft)", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_EDIT]),
    dict(candidate_id="C009", statement="Let a viewer search with vague criteria and still get meaningful results.",
         actor="Stakeholder", modality="want / should", context=[], origin="explicit", pass_id="P1",
         evidence=[Q_VAGUE, Q_NOTFOUND]),
    dict(candidate_id="C010", statement="Deliver content as a seamless stream of buffered data without constant freezing.",
         actor="Stakeholder", modality="need / want / don't want", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_STREAM]),
    dict(candidate_id="C011", statement="Let a viewer gain information quickly through a quick search for entertainment or education.",
         actor="Stakeholder", modality="want", context=[], origin="explicit", pass_id="P1", evidence=[Q_INFO]),
    dict(candidate_id="C012", statement="Avoid technical complications from incompatible formats and length requirements when a creator uploads an existing video.",
         actor="Stakeholder", modality="concern / rhetorical questions", context=[], origin="inferred",
         pass_id="P1", evidence=[Q_FORMAT]),
    dict(candidate_id="C013", statement="Make publishing simple, without waiting for the whole video to be uploaded before publication.",
         actor="Stakeholder", modality="concern / rhetorical questions", context=[], origin="inferred",
         pass_id="P1", evidence=[Q_PUBLISH]),
    dict(candidate_id="C014", statement="A reference streaming service shows relevant videos as thumbnails with hover snippets, creator links, view statistics, and text or voice search.",
         actor="Stakeholder", modality="description of an example service", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_HOME]),
    dict(candidate_id="C015", statement="A reference creation flow runs from channel creation through file upload, title, description, language and publish.",
         actor="Stakeholder", modality="description of an example service", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_FLOW]),
    dict(candidate_id="C016", statement="Live streaming can begin only 24 hours after a streaming account is set up.",
         actor="Stakeholder", modality="additional requirement ('can only')", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_WAIT, Q_WAIT2]),
    dict(candidate_id="C017", statement="Let a viewer add content to a watch list.",
         actor="Stakeholder", modality="capability description ('they have the capability')", context=[],
         origin="explicit", pass_id="P1", evidence=[Q_WATCH]),
    dict(candidate_id="C018", statement="Let a viewer follow or subscribe to creators and see their latest content in a subscriptions area.",
         actor="Stakeholder", modality="capability description", context=[], origin="explicit", pass_id="P1",
         evidence=[Q_SUB, Q_FEED]),
    dict(candidate_id="C019", statement="Provide a premium tier with all content and no ads or interruptions.",
         actor="Stakeholder", modality="affirmed ('Yes, there is')", context=[], origin="explicit", pass_id="P1",
         evidence=[Q_PREM]),
    dict(candidate_id="C020", statement="Sell the premium tier as individual monthly or annual, family (up to five members) and student (one month free trial) plans.",
         actor="Stakeholder", modality="description of an example service", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_PLANS]),
    dict(candidate_id="C021", statement="Provide player controls: play/pause, next, mute, volume slider, elapsed and total time, captions toggle, settings and full screen.",
         actor="Stakeholder", modality="description of player options", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_PLAY, Q_NEXT, Q_MORE]),
    dict(candidate_id="C022", statement="Suggest the next video through an internal recommendation algorithm.",
         actor="Stakeholder", modality="description of an example service", context=[], origin="explicit",
         pass_id="P1", evidence=[Q_NEXT]),
    dict(candidate_id="C023", statement="Make the player controls easy to find although they are confusing and disappear while the video plays.",
         actor="Stakeholder", modality="obstacle ('might be ... confusing')", context=[], origin="inferred",
         pass_id="P1", evidence=[Q_CONF, Q_HIDE2]),
    dict(candidate_id="C024", statement="Ensure auto-generated captions are accurate, particularly for viewers who are not native English speakers.",
         actor="Stakeholder", modality="uncertain ('not sure how accurate')", context=[], origin="inferred",
         pass_id="P1", evidence=[Q_CAP]),
    dict(candidate_id="C025", statement="Allow colours to be adjusted for colour-blind viewers.",
         actor="Stakeholder", modality="weak suggestion ('could be grounds for some work')", context=[],
         origin="inferred", pass_id="P1", evidence=[Q_COL, Q_WORK]),
]

# ---- final goals ----
def J(label, rationale, sp=None, up=None, asm=None, steps=None):
    return dict(label=label, rationale=rationale, supported_parts=sp or [], unsupported_parts=up or [],
                assumptions=asm or [], reasoning_steps=steps or [])


INF = {}
GOALS = [
    dict(candidate_id="G001",
         statement="Prevent content that is not suitable for some viewers from being seen by those viewers.",
         actor="Stakeholder", context=["The affected viewer group is not specified beyond 'some viewers'."],
         origin="explicit", inference=None, evidence=[Q_HIDE],
         judgment=J("direct", "T006 明确说 'we'll have to make sure that a some viewers can't see certain things'，主体（部分观众）、对象（不适合的内容）与 'have to' 强度一致，未额外编造分级标准。",
                    ["'have to' 的强制语气", "部分观众看不到不适合内容", "未指定内容分级方式"])),
    dict(candidate_id="G002",
         statement="Prohibit streamers from sharing certain content, such as explicit language, with anybody.",
         actor="Stakeholder", context=["The set of prohibited content is exemplified but not enumerated."],
         origin="explicit", inference=None, evidence=[Q_PROHIBIT],
         judgment=J("direct", "T006 说 'there's some sorts of content that streamers should not be allowed to share with anybody'，并以 explicit language 为例；禁止强度与对象一致，未扩大为全部内容。",
                    ["对 streamer 的禁止", "'share with anybody' 的范围", "explicit language 仅为例示"])),
    dict(candidate_id="G003",
         statement="Let viewers find a specific type of video or content through text search or filters.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_SEARCH],
         judgment=J("direct", "T012 称 'essential to be able to try to get a specific type of video or content by searching via text, or perhaps by filters'，检索对象、两种可选方式与 'essential' 强度均保留。",
                    ["按特定类型检索", "文本检索", "过滤器检索（二者其一即可）"])),
    dict(candidate_id="G004",
         statement="Let viewers search visually by browsing a large volume of options as thumbnails with descriptions and creator details.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_VISUAL, E("T012", "seeing little images of a thumbnail", "or so on, and so forth")],
         judgment=J("direct", "T012 说 'to be able to search visually ... see a large volume of different options and click through it'，并说明缩略图带描述、创作者与演员；数量与可点击浏览均保留。",
                    ["可视化浏览", "大量选项", "缩略图与描述/创作者信息"])),
    dict(candidate_id="G005",
         statement="Deliver video as a seamless stream of buffered data so that playback does not freeze.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_STREAM],
         judgment=J("direct", "T014 明确 'I don't want it to freeze constantly. I want a seamless stream of buffered data'；目标保留否定（不冻结）与所需结果（连续缓冲流）。",
                    ["避免频繁冻结", "连续缓冲的流式传输"])),
    dict(candidate_id="G006",
         statement="Let a streamer create content by uploading a video or starting a live stream.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_CREATE],
         judgment=J("direct", "T012 说 'I would want to see some option where I could go and create to upload a video or start a stream'；两种方式为原文并列的可选方式，未写成必须同时具备。",
                    ["上传视频", "开始直播", "两种方式并列可选"])),
    dict(candidate_id="G007",
         statement="Let the uploader attach a description, a transcript and captions to the video.",
         actor="Stakeholder", context=["Description and transcript/captions are qualifiers of the same upload step."],
         origin="explicit", inference=None, evidence=[Q_META],
         judgment=J("direct", "T012 说 'put some sort of description in, add, perhaps a transcript captions of the like'；同一上传步骤的两个限定合为一个目标，未把 'perhaps' 强化为必须。",
                    ["添加描述", "添加 transcript/captions"])),
    dict(candidate_id="G008",
         statement="Let the uploader edit the video, including adding sound effects, trimming and cropping.",
         actor="Stakeholder", context=["Presented as 'very useful', i.e. a soft feature preference rather than a hard requirement."],
         origin="explicit", inference=None, evidence=[Q_EDIT],
         judgment=J("direct", "T012 说编辑 'would be very useful'，并列举 sound effects、trim、crop；语气强度按原文保留为软性偏好。",
                    ["视频编辑", "音效、裁剪、切割为编辑方式示例", "软性强度"])),
    dict(candidate_id="G009",
         statement="Let viewers search with vague criteria and still get meaningful results.",
         actor="Stakeholder", context=[], origin="explicit", inference=None,
         evidence=[Q_VAGUE],
         judgment=J("direct", "T014 明确 'I want to be able to search, using vague criteria, but that should still get me meaningful results'；目标未编造相关度阈值或排序指标。",
                    ["模糊条件检索", "结果仍须有意义"])),
    dict(candidate_id="G010",
         statement="Let viewers gain the information they want quickly, for entertainment or education, rather than by reading a book.",
         actor="Stakeholder", context=[], origin="explicit", inference=None,
         evidence=[Q_INFO, E("T016", "for entertainment purposes and for education purposes")],
         judgment=J("direct", "T016 说使用平台是为娱乐与教育，'I want to gain information ... I want to have a quick search'；目的、快速性与替代方式（不读书）均保留，未给出速度指标。",
                    ["获取信息的目的", "娱乐与教育用途", "快速检索而非读长文"])),
    dict(candidate_id="G011",
         statement="Accept the video formats creators already have and avoid length limits that block uploads.",
         actor="Stakeholder", context=["Raised as a technical complication; no specific formats or length limits are given."],
         origin="inferred",
         inference=dict(basis_candidate_ids=["G006"],
                        reason="T018 将 'formats are compatible with the system' 与 'no length requirements' 列为上传既有视频的技术障碍；由上传/创建内容目标 G006 推断上传应避免这两类阻碍。原文是顾虑式表述，未直接提出要求，故标为推断。",
                        assumptions=["创作者会直接上传已经制作好的视频文件", "格式不兼容或长度限制会导致上传受阻"]),
         evidence=[Q_FORMAT],
         judgment=J("inferred", "依据是 T018 把格式兼容与长度要求描述为上传时的技术麻烦；推断上传应接受既有格式且不被长度限制阻断。推断链见 inference，原文未给具体格式清单或时长上限，故不写入任何数值。",
                    ["格式兼容顾虑", "长度要求顾虑"], asm=["上传的是既有视频文件", "这两项会实际阻碍上传"],
                    steps=["识别 T018 的上传障碍", "由 G006 的上传目的推断应消除该障碍"])),
    dict(candidate_id="G012",
         statement="Make publishing an uploaded video simple, so the creator does not have to wait for the whole video to finish uploading.",
         actor="Stakeholder", context=["Stated as an open concern about the publishing process, not as a confirmed requirement."],
         origin="inferred",
         inference=dict(basis_candidate_ids=["G006"],
                        reason="T018 以反问提出 'Is that a simple process? Do they have to sit and wait for the whole video to be published or uploaded before publication'；结合上传目标 G006，推断发布应简单且不必等待整段上传完成。",
                        assumptions=["发布是上传完成后的必要环节", "等待完整上传会延迟发布"]),
         evidence=[Q_PUBLISH],
         judgment=J("inferred", "唯一依据是受访者对发布流程的连续反问，属于对复杂度的顾虑而非明确要求；据此推断'发布应简单且不必等整段上传'，不加入任何时限或技术方案。",
                    ["发布流程应简单", "不必等待完整上传"], asm=["发布环节存在", "等待完整上传被视为负担"],
                    steps=["识别反问所指向的发布顾虑", "由上传目标推断发布结果"])),
    dict(candidate_id="G013",
         statement="Allow a live stream to begin only 24 hours after the streaming account is set up.",
         actor="Stakeholder", context=["Applies to live streaming; the 24-hour period starts when the streaming account is set up."],
         origin="explicit", inference=None, evidence=[Q_WAIT2, Q_WAIT],
         judgment=J("direct", "T028 说 'there's an additional requirement here where streaming can only begin 24 h after a streaming account is set up'；时间长度、起算条件与 'can only' 的限制一致。",
                    ["24 小时等待期", "起算点为直播账号建立", "仅适用于直播"])),
    dict(candidate_id="G014",
         statement="Let viewers add content to a watch list.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_WATCH],
         judgment=J("direct", "T030 说观众 'have the capability to add things to their watch list'；主体与对象一致，未扩展为提醒或排序功能。",
                    ["观众可添加内容到 watch list"])),
    dict(candidate_id="G015",
         statement="Let viewers follow or subscribe to creators and see those creators' latest content in a subscriptions area.",
         actor="Stakeholder", context=[], origin="explicit", inference=None, evidence=[Q_SUB, Q_FEED],
         judgment=J("direct", "T030 说观众可 follow 或 subscribe 创作者，并在 subscriptions 区域看到所订阅创作者的最新内容；动作与结果同属一个目标。",
                    ["关注/订阅创作者", "订阅区展示最新内容"])),
    dict(candidate_id="G016",
         statement="Offer a paid premium tier that gives access to all content without ads or interruptions.",
         actor="Stakeholder", context=["Described as existing in the reference service; plan variants are recorded separately as an excluded detail."],
         origin="explicit", inference=None, evidence=[Q_PREM],
         judgment=J("direct", "T032 回答 'Yes, there is' 并说明 premium tier 'promises all content, no interruptions ... without the aforementioned ads'；付费属性来自提问中的 'one could pay for'，目标仅保留该层级承诺。",
                    ["付费层级", "全部内容", "无广告/无中断"])),
    dict(candidate_id="G017",
         statement="Let viewers control playback from the player with play/pause, next, mute, volume, elapsed and total time, captions, settings and full screen.",
         actor="Stakeholder", context=["Described while walking through the player of a reference service."],
         origin="explicit", inference=None, evidence=[Q_PLAY, Q_NEXT, Q_MORE],
         judgment=J("direct", "T038 在'观看视频有哪些选项'的问答中逐项说明播放器控件（播放/暂停、下一个、静音、音量、时间、字幕、设置、全屏）；视为对所需播放能力的列举，未加入原文没有的控件。",
                    ["播放/暂停", "下一个与静音/音量", "时间显示、字幕、设置、全屏"])),
    dict(candidate_id="G018",
         statement="Keep the playback controls easy to find, including when they auto-hide while the video is playing.",
         actor="Stakeholder", context=["Controls are described as disappearing during playback."],
         origin="inferred",
         inference=dict(basis_candidate_ids=["G017"],
                        reason="T040 指出播放器图标 'a little bit confusing'、'They actually disappear when the video is playing'，用户须自行发现需要把鼠标移到底部；由播放控制目标 G017 推断控件应易于发现。",
                        assumptions=["控件隐藏后用户不知道需要移动鼠标才能唤出"]),
         evidence=[Q_CONF, Q_HIDE2],
         judgment=J("inferred", "依据是对播放器控件难发现、播放时消失的具体描述；推断'控件应容易找到'，未提出具体交互方案（如常显或提示）。",
                    ["控件不易识别", "播放时控件消失"], asm=["隐藏导致用户找不到控件"],
                    steps=["识别可发现性障碍", "由 G017 推断可用性要求"])),
    dict(candidate_id="G019",
         statement="Make auto-generated captions accurate, particularly for viewers who are not native English speakers.",
         actor="Stakeholder", context=["No accuracy threshold or language coverage is given."],
         origin="inferred",
         inference=dict(basis_candidate_ids=["G007"],
                        reason="T040 在字幕能力之上说 'I'm not sure how accurate they always are, particularly for people who don't speak English as a 1st language'；由 G007 的字幕目标推断准确性要求。",
                        assumptions=["自动生成是字幕的主要来源"]),
         evidence=[Q_CAP],
         judgment=J("inferred", "依据是受访者对自动字幕准确性的怀疑并特别点出非英语母语观众；推断应保证准确性，但因原文明确'不确定'，不设准确率或语言清单。",
                    ["字幕自动生成", "准确性疑虑", "非英语母语者受影响"], asm=["自动字幕是主要字幕来源"],
                    steps=["识别准确性疑虑", "由字幕目标推断质量要求"])),
    dict(candidate_id="G020",
         statement="Provide the ability to adjust colours for colour-blind viewers.",
         actor="Stakeholder", context=["Raised as a possible area for work ('could be grounds for some work'), not a firm requirement."],
         origin="inferred",
         inference=dict(basis_candidate_ids=["G017"],
                        reason="T040 说 'I'm also not sure if things like colors can be tweaked for, say. colorblind viewers ... that could be grounds for some work'；由播放器设置目标 G017 推断应提供配色调整。",
                        assumptions=["配色属于播放器的显示设置"]),
         evidence=[Q_COL, Q_WORK],
         judgment=J("inferred", "依据是一句弱建议（'could be grounds for some work'）加对色盲适配能力的未知；推断应提供配色调整，强度保留为建议，不写成必须。",
                    ["配色可调", "面向色盲观众"], asm=["配色属于播放器设置"],
                    steps=["识别弱建议", "由播放器设置推断可访问性选项"])),
]

# ---- ledger ----
WINDOWS = [f"DOC013:W{i:04d}" for i in range(1, 25)]
ENTRIES = []
DISP = {
    "C001": ("keep", ["G001"], "直接对应'某些观众看不到不适合内容'的强制要求。"),
    "C002": ("keep", ["G002"], "直接对应禁止 streamer 分享特定内容，与 C001 是内容限制的两侧，故分开保留。"),
    "C003": ("exclude", [], "对企业托管与管控上传/下载的角色描述，是受访者的架构猜测（'I think ... in most cases'），没有表达希望达到的状态，也不据此分配实现责任。"),
    "C004": ("keep", ["G003"], "对应观众按特定类型以文本或过滤器检索的必要能力。"),
    "C005": ("keep", ["G004"], "对应可视化浏览大量选项与缩略图元数据，与文本检索是两种并列发现方式，未合并。"),
    "C006": ("keep", ["G006"], "对应 streamer 创建内容：上传视频或开播，保留二者并列可选。"),
    "C007": ("keep", ["G007"], "对应上传时填写描述与字幕/文稿，属同一上传步骤的两个限定。"),
    "C008": ("keep", ["G008"], "对应编辑（音效/裁剪/切割），原文为软性偏好，单独成目标。"),
    "C009": ("keep", ["G009"], "对应模糊条件检索仍需有意义结果，是对检索质量提出的独立意图。"),
    "C010": ("keep", ["G005"], "对应不冻结、连续缓冲的流式播放，保留'不想要'的否定表述。"),
    "C011": ("keep", ["G010"], "对应为娱乐/教育快速获取信息，是检索与观看之上的目的性结果。"),
    "C012": ("keep", ["G011"], "格式兼容与长度要求是上传障碍，推断为上传应避免的限制，单独成目标。"),
    "C013": ("keep", ["G012"], "发布是否简单、是否须等待完整上传，推断为发布流程要求，单独成目标。"),
    "C014": ("exclude", [], "对参考服务首页/搜索界面的现状描述（缩略图、悬浮片段、创作者链接、统计、语音搜索、广告位），没有表达对本平台的独立意图；所需浏览与检索能力已由 C004、C005 承接。"),
    "C015": ("exclude", [], "对参考服务创建流程的复述，未增加新的独立意图；创建/上传与元数据需求已由 C006、C007 承接。"),
    "C016": ("keep", ["G013"], "直播须在账号建立 24 小时后开始，是明确的附加要求。"),
    "C017": ("keep", ["G014"], "对应观众可加入 watch list。"),
    "C018": ("keep", ["G015"], "对应关注/订阅创作者并在订阅区看最新内容，动作与结果同一目标。"),
    "C019": ("keep", ["G016"], "对应付费 premium 层级的全部内容、无广告无中断承诺。"),
    "C020": ("exclude", [], "套餐与计费结构（个人月/年付、家庭 5 人、学生 1 个月试用、单选按钮与支付提示）是对参考服务订阅页的描述，原文未表明这些组合是本平台必须提供的独立要求；premium 承诺已由 C019 承接，故不拆出新目标。"),
    "C021": ("keep", ["G017"], "对应播放器控件清单，作为一个播放控制目标。"),
    "C022": ("exclude", [], "'下一个'由内部推荐算法给出，仅一句实现细节描述，没有独立的期望结果或验收维度；不为此另造推荐目标。"),
    "C023": ("keep", ["G018"], "控件令人困惑且播放时消失，推断为可发现性要求，与控件清单分开。"),
    "C024": ("keep", ["G019"], "对自动字幕准确性的怀疑（尤其非英语母语者），推断为字幕质量要求。"),
    "C025": ("keep", ["G020"], "色盲配色可调是弱建议，推断为可访问性目标并保留建议强度。"),
}
for c in RAW:
    d, gids, reason = DISP[c["candidate_id"]]
    ENTRIES.append(dict(candidate_id=c["candidate_id"], disposition=d, final_goal_ids=gids, reason=reason))

CHECKS = [
    dict(check_id="S1", evidence_candidates=[Q_HIDE, Q_PROHIBIT], candidate_ids=["C001", "C002"],
         final_goal_ids=["G001", "G002"], outcome="represented",
         reason="回查 T006 两侧限制：观众侧不可见与 streamer 侧禁止分享分别由 G001、G002 承接，'from the other side' 表明是两个方向而非一个动作。"),
    dict(check_id="S2", evidence_candidates=[Q_OPERATOR], candidate_ids=["C003"], final_goal_ids=[],
         outcome="excluded", reason="T010 是对由谁托管与管控的推测性描述，无期望状态，不构成目标；也不据此把实现责任分配给软件或公司。"),
    dict(check_id="S3", evidence_candidates=[Q_SEARCH, Q_VISUAL, Q_CREATE, Q_META, Q_EDIT],
         candidate_ids=["C004", "C005", "C006", "C007", "C008"],
         final_goal_ids=["G003", "G004", "G006", "G007", "G008"], outcome="represented",
         reason="T012 的五个独立能力分别承接；文本检索与过滤器是同一目标的两种方式，描述/字幕与编辑分属不同动作。"),
    dict(check_id="S4", evidence_candidates=[Q_VAGUE, Q_STREAM], candidate_ids=["C009", "C010"],
         final_goal_ids=["G009", "G005"], outcome="represented",
         reason="T014 中'模糊条件仍要有意义结果'与'连续缓冲不冻结'是两个不同质量维度，分别承接，未合并为'搜索快'。"),
    dict(check_id="S5", evidence_candidates=[Q_FORMAT, Q_PUBLISH], candidate_ids=["C012", "C013"],
         final_goal_ids=["G011", "G012"], outcome="uncertain",
         reason="T018 全部为反问与顾虑，未明确要求；已按推断保留为两个目标，但要求强度与是否必须仍待确认。"),
    dict(check_id="S6", evidence_candidates=[Q_HOME, Q_FLOW], candidate_ids=["C014", "C015"],
         final_goal_ids=[], outcome="excluded",
         reason="T024/T026 是演示参考服务的界面与创建流程，属现状描述；只保留其中与已识别目标一致的语义（检索/浏览/上传/元数据），不逐项造目标。"),
    dict(check_id="S7", evidence_candidates=[Q_PLANS], candidate_ids=["C020"], final_goal_ids=[],
         outcome="excluded", reason="套餐组合与支付交互是参考服务订阅页细节，无独立意图依据；premium 承诺本身已在 G016 保留。"),
    dict(check_id="S8", evidence_candidates=[Q_PLAY, Q_NEXT, Q_MORE], candidate_ids=["C021", "C022"],
         final_goal_ids=["G017"], outcome="represented",
         reason="T038 的控件清单整体承接为 G017；'下一个'的推荐算法仅作实现细节，未单列目标。"),
    dict(check_id="S9", evidence_candidates=[Q_CONF, Q_HIDE2, Q_CAP, Q_COL, Q_WORK],
         candidate_ids=["C023", "C024", "C025"], final_goal_ids=["G018", "G019", "G020"],
         outcome="represented",
         reason="T040 的可发现性、字幕准确性、色盲配色三项分别承接；强度按原文保留（障碍描述/不确定/弱建议）。"),
    dict(check_id="S10", evidence_candidates=[Q_WAIT, Q_WAIT2], candidate_ids=["C016"], final_goal_ids=["G013"],
         outcome="represented", reason="回查 T028：24 小时为直播账号建立后的等待期，与'security and compliance'问题相连，按明确附加要求保留为 G013。"),
]

SPEC = dict(
    document_id="DOC013",
    raw_candidates=RAW,
    goals=GOALS,
    review_questions=[
        dict(candidate_ids=["G011", "G012"], question="T018 的格式兼容、长度要求与发布等待均以反问/顾虑提出，是否应作为要求保留？",
             reason="若是顾虑而非要求，应保留为 uncertain 或降低强度；当前按推断成目标。"),
        dict(candidate_ids=["G017"], question="T038 描述的是通用参考服务的播放器，是否应把全部控件视为本平台要求？",
             reason="该段为演示式描述，控件清单可能只是参考实现而非需求清单。"),
        dict(candidate_ids=["G020"], question="色盲配色仅为 'could be grounds for some work' 的弱建议，是否纳入正式范围？",
             reason="强度很低，若不纳入应作为待办而非目标。"),
    ],
    limitations=[
        "访谈为语音转写，存在识别噪声（如 T028 的 '24Â h'）与断句错误；引用按原文逐字符保留，未做规范化。",
        "原文大量篇幅是对通用视频服务的演示性描述，无法区分哪些界面细节是本平台要求，故只保留有意图依据的部分。",
        "访谈者的问题不视为涉众目标；'streamer 侧如何管理已有内容'的提问未获回答，该范围缺失。",
        "未进行独立语义评审、形式证明或人工采纳；所有目标与联系仍为待审状态。",
    ],
    ledger=dict(
        model="unknown", temperature="unknown", budget="1 initial pass + <=2 repair rounds",
        usage="unknown", skill_revision="a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        prompt_revision="task-prompt-v1", planned_passes=1,
        stop_reason="一次逐窗捕获加一次全篇校正后，新增候选只来自既有窗口，无新的有据意图；按预算停止，未决项保留在 questions。",
        passes=[dict(pass_id="P1", kind="initial", context="isolated", status="completed",
                     window_results=[dict(window_id=w, status="processed", reason="") for w in WINDOWS])],
        full_context_review=dict(status="completed",
                                 reason="回读全部 50 轮：核对指代（'from the other side'、'that middle point'、'these'、'they'）、问答范围（谁管理/何时使用/障碍）、条件继承（24 小时等待、premium 的付费前提）、让步与例外（'perhaps'、'would be very useful'、'could be grounds'）及相反证据（'not sure' 的准确性怀疑）；未新增候选，排除项理由见 entries。"),
        entries=ENTRIES,
        source_checks=CHECKS,
    ),
    decisions=dict(
        relations=[
            dict(relation_id="R1", source_id="G003", target_id="G010", type="operationalization",
                 status="supported", conditions=[], assumptions=["观众需要先检索到内容才能获得信息"],
                 rationale="T016 把 'quick search' 直接作为获取信息的手段（'I want to have a quick search. Give me some information'），检索目标服务于快速获取信息这一目的，方向为方式→目的。",
                 evidence_ids=[], evidence_quotes=[Q_INFO]),
            dict(relation_id="R2", source_id="G009", target_id="G003", type="contribution",
                 status="supported", conditions=[], assumptions=["检索条件的模糊程度不改变内容是否在库"],
                 rationale="T014 把'用模糊条件检索仍要有意义结果'与检索能力写在同一句；有意义的模糊检索提高检索目标的可达成度，但不是其充分条件，故用 contribution。",
                 evidence_ids=[], evidence_quotes=[Q_VAGUE]),
            dict(relation_id="R3", source_id="G011", target_id="G006", type="contribution",
                 status="supported", conditions=[], assumptions=["格式不兼容或长度限制会导致上传失败或复杂化"],
                 rationale="T018 把格式兼容与长度要求列为上传既有视频时的技术麻烦；消除这两类阻碍有助于'上传视频'目标，但不等于创建内容的全部条件。",
                 evidence_ids=[], evidence_quotes=[Q_FORMAT]),
            dict(relation_id="R4", source_id="G002", target_id="G001", type="contribution",
                 status="proposed", conditions=[], assumptions=["被禁止分享的内容正是部分观众不应看到的内容"],
                 rationale="T006 以 'from the other side' 并列两侧限制：禁止 streamer 分享可减少不当内容进入平台，从而有助于观众看不到；但原文未把前者说成后者的手段，故标 proposed。",
                 evidence_ids=[], evidence_quotes=[Q_BOTH]),
            dict(relation_id="R5", source_id="G018", target_id="G017", type="contribution",
                 status="supported", conditions=[], assumptions=["控件在播放时自动隐藏"],
                 rationale="T040 指出控件令人困惑且在播放时消失，用户须自行发现鼠标位置；控件难以发现会削弱播放控制目标的实际可用性，故可发现性有助于该目标。",
                 evidence_ids=[], evidence_quotes=[Q_HIDE2]),
        ],
        groups=[
            dict(group_id="GR1", parent_id="G010", child_ids=["G003", "G004", "G005"], kind="and",
                 status="proposed", completeness="partial",
                 rationale="若观众能文本检索、可视化浏览且播放不卡顿，在内容已在库的前提下可较快获得所需信息；但组内没有'能够播放视频'这一可独立满足的目标，G005 只保证流式质量，且异常情境（内容不在库、已知直链）下不成立，因此不能声称共同充分实现父目标，保持 proposed/partial。",
                 assumptions=["所需内容已在平台目录中且可播放", "观众通常需要先发现内容才能获取信息", "检索、浏览与播放三项目标互不排斥"],
                 evidence_ids=[], evidence_quotes=[Q_INFO, Q_NOTFOUND],
                 relation_ids=["R1"],
                 checks=[
                     dict(kind="normal", origin="analysis_assumption",
                          scenario="观众只记得主题而不知片名：先用文本检索或可视化浏览定位内容，再在连续缓冲的播放中获得所需信息。",
                          outcome="supports", rationale="三种能力覆盖'发现—观看'的常见路径，正常情境下父目标可达成。"),
                     dict(kind="exception", origin="analysis_assumption",
                          scenario="所需内容不在平台目录内，或观众已持有直链无需检索/浏览。",
                          outcome="counterexample",
                          rationale="该组无法覆盖这两种情境，说明它并非在所有适用条件下充分；且缺少'能够播放'目标，播放环节只有质量约束，故不能标为 complete。"),
                 ]),
        ],
        questions=[
            dict(target_type="model", target_id="DOC013-goal-model",
                 message="联系阶段逐项检查后，以下组合未找到可支撑的联系原句，故不建边：① G004 可视化浏览与 G003 文本检索是并列的发现方式，原文未分主次或手段-目的；② G005 流畅播放与 G010 快速获取信息分处 T014/T016，无一句把前者作为后者手段；③ G007 描述/字幕与 G003 检索之间未说明检索会用到这些元数据；④ G014/G015 与 G010 只有主题相近；⑤ G016 无广告与 G005 不冻结是两类不同中断；⑥ G007/G008 编辑与 G006 上传之间只说明编辑在上传后可选，未说明帮助关系；⑦ G013 的 24 小时等待是 G006 直播方式的附加条件，已在目标条件中保留而不另建联系。上述均为'已检查但无依据'，不表示这些目标互不相关。"),
            dict(target_type="group", target_id="GR1",
                 message="GR1 缺'能够播放视频'的子目标，且异常情境（内容不在库/已知直链）显示不充分；是否应改为更窄的'帮助观众找到内容'父目标，或补充播放能力目标后重评？"),
            dict(target_type="goal", target_id="G016",
                 message="premium 的套餐结构（个人月/年付、家庭 5 人、学生 1 个月试用）未纳入目标，仅作为被排除的参考服务细节；若这些组合是本平台要求，应回提取拆为目标。"),
            dict(target_type="goal", target_id="G019",
                 message="字幕准确性没有阈值与语言范围，目标只保留'尤其对非英语母语者准确'；是否需明确可接受准确率或语言清单？"),
        ],
        reassessments=[],
    ),
)

(A / "spec.json").write_text(json.dumps(SPEC, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("goals", len(GOALS), "raw", len(RAW), "relations", len(SPEC["decisions"]["relations"]),
      "groups", len(SPEC["decisions"]["groups"]))
for tid, quote in QUOTES:
    print(tid, "|", quote)
