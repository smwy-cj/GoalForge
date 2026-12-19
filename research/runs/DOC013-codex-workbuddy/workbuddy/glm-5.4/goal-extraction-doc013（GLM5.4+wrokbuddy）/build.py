"""DOC013 goal-extraction builder (assistant-maintained intermediate tooling).

Stages: source | goals | ledger | judgments
Only assembles records authored by the assistant; never calls a model.
"""
import hashlib
import json
import sys
from pathlib import Path

SK = Path(r"C:/Users/Clausius Fan/.workbuddy/skills/goal-extraction/scripts")
sys.path.insert(0, str(SK))
from prepare_source import build_windows, digest, encode  # noqa: E402

BASE = Path(__file__).resolve().parent
W = BASE / "work"
DOC = "DOC013"
SUF = sys.argv[2] if len(sys.argv) > 2 else ""  # "" = r1, "-r2" = revision after modeling feedback


def load(name):
    return json.loads((W / name).read_text(encoding="utf-8"))


def dump(name, data):
    (W / name).write_bytes(encode(data))


def stage_source():
    data = load("source-input.json")
    canonical = (W / "source.txt").read_text(encoding="utf-8")
    for s in data["segments"]:
        head = s["text"].split("] ", 1)[0] + "] "
        role = s["text"][len(head):].split(":", 1)[0]
        assert role in ("Interviewer", "Stakeholder"), s["text"][:40]
        s["speaker"] = role
        s["recognition_status"] = "transcript_unverified"
        s["original_locator"] = dict(turn=head[1:-2], **s["original_locator"])
    data["conversion"]["issues"] = [
        "prepare_source 默认标记为 native_text；助手依据内容（每行自带的 Interviewer/Stakeholder 角色标记、T045 提及停止录音、"
        "转写噪声如“24Â h”与重复词）将识别状态改记为 transcript_unverified，并用每行自带的 [Tnnn] 标记补记 speaker 与 turn 定位；原文未作任何修改。"
    ]
    raw = encode(data)
    windows = build_windows(data, canonical, 4, 2, digest(raw))
    (W / "source-input.json").write_bytes(raw)
    (W / "source-windows.json").write_bytes(encode(windows))
    print("source ok", len(windows["windows"]), windows["parameters"])


SEGS = None
CANON = None
WINDOWS = None


def init():
    global SEGS, CANON, WINDOWS
    if SEGS is None:
        src = load("source-input.json")
        SEGS = {s["original_locator"]["turn"]: s for s in src["segments"]}
        CANON = (W / "source.txt").read_text(encoding="utf-8")
        WINDOWS = load("source-windows.json")["windows"]


def ev(turn, start, end=None, role="basis"):
    """Slice an exact quote from one turn: from `start` through the end of `end`."""
    init()
    s = SEGS[turn]
    text = s["text"]
    a = text.index(start)
    b = a + len(start) if end is None else text.index(end, a) + len(end)
    base = s["original_locator"]["start_char"]
    assert CANON[base + a:base + b] == text[a:b]
    return dict(source_id=s["source_id"], quote=text[a:b], role=role, start_char=base + a, end_char=base + b)


def windows_for(evidence):
    init()
    ids = {e["source_id"] for e in evidence}
    return [w["window_id"] for w in WINDOWS if ids & set(w["source_ids"])]


# ---------------------------------------------------------------- raw candidates
RAW = None


def build_raw():
    return [
    dict(id="C001", turn="T004", statement="Primary users are viewers (people who are able to choose various things to watch videos) and streamers (people who are going to share content with the platform).", actor="viewers; streamers", modality="描述性：说明主要用户是谁（“are gonna be”）", context=[], origin="explicit",
         evidence=[ev("T004", "the primary users are gonna be so viewers", "content with the platform.")]),
    dict(id="C002", turn="T006", statement="Some viewers can't see certain things, because there could be types of content that's not suitable for all viewers.", actor=None, modality="“we'll have to make sure that”，但整体以“I would think so / I think there could be”起头，属判断而非既定规则", context=["涉众举例：含露骨语言（explicit language）的内容"], origin="explicit",
         evidence=[ev("T006", "I would think so. I think there could be types of content", "certain things")]),
    dict(id="C003", turn="T006", statement="Streamers should not be allowed to share some sorts of content with anybody.", actor=None, modality="“should not be allowed”；并提醒“you might want to be careful with things like that”", context=["涉众举例：含露骨语言（explicit language）的内容"], origin="explicit",
         evidence=[ev("T006", "there's some sorts of content that streamers should not be allowed", "explicit language, for instance.")]),
    dict(id="C004", turn="T010", statement="The large company hosting the videos on its servers gets to manage and control what's uploaded.", actor="hosting company", modality="“in most cases there's going to be… they're going to be the ones who get to manage and control”", context=["上传指视频从计算机放入其系统"], origin="explicit",
         evidence=[ev("T010", "I think in in most cases", "manage and control what's uploaded.")]),
    dict(id="C005", turn="T010", statement="The hosting company controls what's viewed or downloaded from the platform (the middle point).", actor="hosting company", modality="“they get to control that middle point”", context=["观看/下载指内容从其系统取出并交给观看者"], origin="explicit",
         evidence=[ev("T010", "And then what's viewed or download", "control that middle point.")]),
    dict(id="C006", turn="T012", statement="As a viewer it's essential to be able to get a specific type of video or content by searching via text, or perhaps by filters of some sort.", actor="viewer", modality="“I think it's essential”，筛选方式为“perhaps”", context=[], origin="explicit",
         evidence=[ev("T012", "as a viewer first", "filters of some sort.")]),
    dict(id="C007", turn="T012", statement="As a viewer, be able to search visually: see a large volume of different options and click through them (e.g. all sorts of science fiction or live sports), each as a thumbnail with a description, perhaps the creator or the actors.", actor="viewer", modality="“I would like to be able to”；附带信息以“perhaps”列举", context=["类别示例：science fiction、live sports"], origin="explicit",
         evidence=[ev("T012", "and secondly, to be able to search visually", "or so on, and so forth.")]),
    dict(id="C008", turn="T012", statement="From the streamer side (or somebody uploading for them): an option to create/upload a video or start a stream.", actor="streamer or somebody uploading for them", modality="“I would want to see some option where I could…”", context=[], origin="explicit",
         evidence=[ev("T012", "and then the other half of it would be from the streamer", "or start a stream.")]),
    dict(id="C009", turn="T012", statement="For the uploaded video, be able to put some sort of description in and perhaps add a transcript or captions.", actor="streamer or somebody uploading for them", modality="“I would want to be able to”；字幕/转写为“perhaps”", context=[], origin="explicit",
         evidence=[ev("T012", "And I would want to be able to either.", "captions of the like.")]),
    dict(id="C010", turn="T012", statement="Be able to edit those videos: add sound effects, trim, crop, that sort of thing.", actor="streamer or somebody uploading for them", modality="“I think would be very useful”", context=[], origin="explicit",
         evidence=[ev("T012", "and one thing, I think would be very useful", "that sort of thing.")]),
    dict(id="C011", turn="T014", statement="Be able to search using vague criteria and still get meaningful results, so as not to fail to find what I'm looking for even if it should exist.", actor="viewer", modality="“I want to be able to… but that should still get me meaningful results”", context=["针对的障碍：找不到本应存在的内容"], origin="explicit",
         evidence=[ev("T014", "I think some simple obstacles might be not finding", "meaningful results.")]),
    dict(id="C012", turn="T014", statement="Receive the content on my machine in a reasonable way: no constant freezing, a seamless stream of buffered data.", actor="viewer", modality="“I need to… I don't want it to freeze constantly. I want a seamless stream”", context=["属于技术层面的观看障碍"], origin="explicit",
         evidence=[ev("T014", "I need to receive that content on my machine", "seamless stream of buffered data.")]),
    dict(id="C013", turn="T016", statement="As a viewer, use the platform for entertainment and education; in general, gain information through a quick search rather than reading a book.", actor="viewer", modality="“I want to gain information… I want to have a quick search”", context=["使用目的：娱乐与教育"], origin="explicit",
         evidence=[ev("T016", "I would use these sorts of platforms as a viewer", "what I'm trying to get.")]),
    dict(id="C014", turn="T018", statement="When uploading an already-made video, its format is compatible with the system (avoiding technical complications).", actor="streamer / uploader", modality="以可能的障碍提出：“there might be some technical complications… of making sure their formats are compatible”", context=[], origin="inferred",
         evidence=[ev("T018", "Let's suppose they have a video that's already made", "compatible with the system")]),
    dict(id="C015", turn="T018", statement="Making sure there's no length requirements.", actor="streamer / uploader", modality="含义不明：疑问式列举，方向无法确定", context=[], origin="unknown",
         evidence=[ev("T018", "making sure there's no length requirements")]),
    dict(id="C016", turn="T018", statement="Publishing the uploaded video to the web is a simple process.", actor="streamer / uploader", modality="以疑问提出：“How do they actually publish that to the web? Is that a simple process?”", context=[], origin="inferred",
         evidence=[ev("T018", "How do they actually publish that to the web? Is that a simple process?")]),
    dict(id="C017", turn="T018", statement="Whether the uploader has to sit and wait for the whole video to be published or uploaded before publication.", actor="streamer / uploader", modality="疑问，未表达期望方向", context=[], origin="unknown",
         evidence=[ev("T018", "Do they have to sit and wait", "things of that nature.")]),
    dict(id="C018", turn="T024", statement="Reference app home screen: scroll down seeing the same thumbnails with a longer description.", actor="viewer", modality="参考应用演示（“a generic video streaming service”）", context=[], origin="explicit",
         evidence=[ev("T024", "So now I'm able to start scrolling down", "with a longer description as well")]),
    dict(id="C019", turn="T024", statement="Reference app home screen: thumbnails show a hover snippet of the content, a title to click to play, the creator (click to go to their account), statistics such as views, and creation date.", actor="viewer", modality="参考应用演示，未表达要求或取舍", context=[], origin="explicit",
         evidence=[ev("T024", "They are listed as small thumbnails where", "I see creation date.")]),
    dict(id="C020", turn="T024", statement="Reference app home screen: click through thumbnails using little arrows to go from one to the next until the end, where the arrow disappears.", actor="viewer", modality="参考应用演示", context=[], origin="explicit",
         evidence=[ev("T024", "I can click through using little arrows", "there are no more options.")]),
    dict(id="C021", turn="T024", statement="Reference app top bar: a central search bar with a magnifying glass and a search button, used to search (e.g. basketball videos).", actor="viewer", modality="参考应用演示", context=[], origin="explicit",
         evidence=[ev("T024", "A central search bar with a little magnifying glass. Search button."), ev("T024", "So I'll go to the central search", "basketball videos for reasons unknown.", "context")]),
    dict(id="C022", turn="T024", statement="Reference app: a “search with your voice” option.", actor="viewer", modality="参考应用演示，未表达要求", context=[], origin="explicit",
         evidence=[ev("T024", "I see a search with your voice option which I could use.")]),
    dict(id="C023", turn="T024", statement="Reference app top bar: a creation button (plus sign inside a video camera icon) that could be used for video uploads; the user's account is also shown.", actor="streamer or viewer", modality="参考应用演示", context=["首页按钮与汉堡菜单为同一顶栏的其他元素"], origin="explicit",
         evidence=[ev("T024", "a creation button, a little plus sign", "And I see my account.")]),
    dict(id="C024", turn="T024", statement="Reference app search results: a sponsored ad shown first, result thumbnails taking up half the row width, and every 10th or so result is a sponsored ad.", actor=None, modality="参考应用现状描述，未表达要求或反对", context=[], origin="explicit",
         evidence=[ev("T024", "I now see what's starting off is a a sponsored ad for football.", "within its row."), ev("T024", "And I'm also seeing every 10th or so is a sponsored ad.")]),
    dict(id="C025", turn="T026", statement="Reference app create-video flow: prompted to upload a file, give a title, a description and other information like languages, then publish.", actor="streamer or somebody uploading for them", modality="参考应用演示", context=[], origin="explicit",
         evidence=[ev("T026", "I am prompted to upload a file of my choice.", "And then there's a publish.")]),
    dict(id="C026", turn="T026", statement="Reference app: a user who has never created content is first prompted to create an account/channel before the options load.", actor="streamer or somebody uploading for them", modality="参考应用演示", context=[], origin="explicit",
         evidence=[ev("T026", "since I've never done this before.", "and my options are loading.")]),
    dict(id="C027", turn="T026", statement="From the creation icon, the user clicks “upload video” (a dropdown menu from that icon); there is also the option to go live.", actor="streamer or somebody uploading for them", modality="参考应用演示", context=[], origin="explicit",
         evidence=[ev("T026", "they click upload video", "which it's another option.")]),
    dict(id="C028", turn="T028", statement="To stream, the user clicks go live; they are asked to give 24 h notice in order to be allowed to stream — an additional requirement that streaming can only begin 24 h after a streaming account is set up.", actor=None, modality="“an additional requirement”", context=["涉众将其归入此前所说的安全与合规问题"], origin="explicit",
         evidence=[ev("T028", "They are asked to give 24", "streaming account is set up."), ev("T028", "So this back to your original question of some sorts of security and compliance things.", None, "context")]),
    dict(id="C029", turn="T030", statement="From a viewer's side, they have the capability to add things to their watch list.", actor="viewer", modality="“I think they have the capability to”", context=[], origin="explicit",
         evidence=[ev("T030", "So from a viewer's side.", "add things to their watch list.")]),
    dict(id="C030", turn="T030", statement="Viewers can perhaps follow or subscribe to various types of content by clicking a subscribe button on a creator's account.", actor="viewer", modality="“they can perhaps follow or subscribe”", context=[], origin="explicit",
         evidence=[ev("T030", "or they can perhaps follow or subscribe", "at which point they can access.")]),
    dict(id="C031", turn="T030", statement="Subscribed content is accessible in a central area known as the subscriptions tab (below the hamburger menu), listing the latest content from the creators they are subscribed to.", actor="viewer", modality="描述性", context=[], origin="explicit",
         evidence=[ev("T030", "This in a central area known as the subscriptions tab", "who they are subscribed to.")]),
    dict(id="C032", turn="T032", statement="There is a premium tier which promises all content, no interruptions, with access without the ads.", actor="premium subscriber", modality="描述性：“There is a premium tier which promises…”", context=["通过汉堡菜单进入高级订阅页面"], origin="explicit",
         evidence=[ev("T032", "There is a premium tier which promises all content", "the aforementioned ads.")]),
    dict(id="C033", turn="T032", statement="Premium options: individuals paid monthly or annually; family plans with up to 5 members; a student plan including a 1 month free trial.", actor=None, modality="描述性", context=[], origin="explicit",
         evidence=[ev("T032", "There are various options for individuals", "1 month free trial.")]),
    dict(id="C034", turn="T032", statement="Each premium option is chosen via radio buttons (choose one of these), then the user is prompted for payment.", actor="premium subscriber", modality="描述性；选定方式为单选按钮", context=[], origin="explicit",
         evidence=[ev("T032", "These are each done via radio buttons", "prompted for payment.")]),
    dict(id="C035", turn="T038", statement="Reference video player options: play/pause toggle, next button (suggested next video), mute/unmute toggle, graphical volume slider, current time / total length, enable/disable captions, settings, fullscreen toggle.", actor="viewer", modality="参考应用演示；此前涉众主动提出想谈“what some of the options there might be”", context=[], origin="inferred",
         evidence=[ev("T038", "along the bottom there is a play button", "There's a next button."), ev("T038", "After that I'm given a a mute, unmute button", "not numeric sense."), ev("T038", "I can enable disable captions.", "untoggle the full screen."), ev("T034", "One thing I think I would like to talk about is actually watching a video.", "options there might be.", "context")]),
    dict(id="C036", turn="T038", statement="A non-premium account is given an ad before the video.", actor=None, modality="参考应用现状", context=[], origin="explicit",
         evidence=[ev("T038", "I was given a an ad because I'm not on the premium account.")]),
    dict(id="C037", turn="T040", statement="Obstacle: the player controls are a little confusing for someone unfamiliar — 10 icons that are not well known, disappear while the video plays, and require moving the mouse to the bottom (otherwise the screen is just the video in full-screen mode).", actor="viewer unfamiliar with the interface", modality="“Some obstacles might be that it's a little bit confusing”", context=["访谈者问及改变视频播放方式及无障碍方面的明显障碍"], origin="inferred",
         evidence=[ev("T040", "Some obstacles might be that it's a little bit confusing.", "when in full screen mode")]),
    dict(id="C038", turn="T040", statement="Captions can be auto generated, but their accuracy is uncertain, particularly for people who don't speak English as a first language.", actor=None, modality="顾虑：“I'm not sure how accurate they always are”", context=[], origin="inferred",
         evidence=[ev("T040", "I'm seeing that these captions can be auto generated", "English as a 1st language.")]),
    dict(id="C039", turn="T040", statement="Colors could perhaps be tweaked for colorblind viewers — unclear what capabilities exist, but that could be grounds for some work.", actor=None, modality="建议：“I'm not sure… but that could be grounds for some work”", context=[], origin="inferred",
         evidence=[ev("T040", "I'm also not sure if things like colors can be tweaked", "grounds for some work.")]),
    ]


def raw_all():
    global RAW
    if RAW is None:
        init()
        RAW = build_raw()
    return RAW


def raw_candidate(c):
    return dict(candidate_id=c["id"], statement=c["statement"], actor=c["actor"], modality=c["modality"],
                context=c["context"], origin=c["origin"], pass_id="P1", window_ids=windows_for(c["evidence"]),
                evidence_candidates=c["evidence"])


# ---------------------------------------------------------------- final goals
UP = "主播或代其上传的人"
G = [
    ("G001", "确保某些观看者无法看到不适合他们观看的内容（并非所有类型的内容都适合所有观看者）。", "explicit", None,
     ["责任方未指明：原文为“we'll have to make sure”，整体语气为涉众的判断（“I would think so”）", "涉众举例：含露骨语言（explicit language）的内容"], ["C002"], None),
    ("G002", "确保主播不得向任何人分享某些类型的内容。", "explicit", None,
     ["责任方未指明；原文为“should not be allowed”并提醒需谨慎对待", "涉众举例：含露骨语言（explicit language）的内容"], ["C003"], None),
    ("G003", "托管公司管理并控制上传到平台的内容。", "explicit", "托管公司",
     ["适用限定：“in most cases”，由在服务器上托管所有视频的大公司承担", "上传指视频从计算机放入其系统"], ["C004"], None),
    ("G004", "托管公司控制平台上可被观看或下载的内容。", "explicit", "托管公司",
     ["观看/下载指内容从其系统取出并交给观看者；与上传控制合称“that middle point”"], ["C005"], None),
    ("G005", "观看者能通过文本搜索或筛选器找到特定类型的视频或内容。", "explicit", "观看者",
     ["涉众视其为观看者必不可少的能力（“essential”）", "两种方式为选择关系：文本搜索，或“perhaps”某种筛选器", "参考应用中以顶部中央的搜索栏和搜索按钮进行文本搜索"], ["C006", "C021"], None),
    ("G006", "观看者能以可视化方式浏览内容：看到大量不同的选项并逐一点击浏览，每个选项以缩略图展示并附带描述、创作者、演员等信息。", "explicit", "观看者",
     ["可按类别浏览，示例：science fiction、live sports", "附带信息以“perhaps”列举，非强制清单", "参考应用中可向下滚动查看带更长描述的缩略图，并用箭头逐个翻看，到末尾时箭头消失"], ["C007", "C018", "C020"], None),
    ("G007", "主播（或代其上传的人）能把视频上传到平台。", "explicit", UP,
     ["入口：创建按钮（相机图标内的加号）下拉菜单中的“upload video”", "参考流程：首次使用需先创建账户/频道；随后选择文件、填写标题、描述、语言等信息，再点击发布"], ["C008", "C023", "C025", "C026"], None),
    ("G008", "主播（或代其上传的人）能在平台上开始直播。", "explicit", UP,
     ["入口：创建按钮下拉菜单中的“go live”", "开始直播受 24 小时限制（见相关目标）"], ["C008", "C027"], None),
    ("G009", "上传者能为视频填写描述等文字信息（可能还包括字幕或转写文本）。", "explicit", UP,
     ["描述为核心；“transcript captions”以“perhaps”提出，强度较弱"], ["C009"], None),
    ("G010", "上传者能编辑视频。", "explicit", UP,
     ["编辑示例：添加音效、修剪、裁剪", "语气：“I think would be very useful”"], ["C010"], None),
    ("G011", "观看者使用模糊条件搜索时仍能获得有意义的结果。", "explicit", "观看者",
     ["针对的障碍：找不到自己要找的内容，即使该内容本应存在"], ["C011"], None),
    ("G012", "观看者能在自己的设备上顺畅地接收播放内容，不频繁卡顿（获得连续的缓冲数据流）。", "explicit", "观看者",
     ["属于技术层面的观看障碍；“in a reasonable way”未给出具体指标"], ["C012"], None),
    ("G013", "观看者能通过快速搜索获得自己想了解的信息。", "explicit", "观看者",
     ["使用目的：娱乐与教育", "涉众以“不想读一本书，想快速搜索”说明期望的获取方式"], ["C013"], None),
    ("G014", "上传者已有视频的格式与平台系统兼容。", "inferred", UP,
     ["情境：上传一段已经做好的视频"], ["C014"],
     dict(basis_candidate_ids=[], reason="涉众在回答主播侧障碍时，将“确保格式与系统兼容”列为上传时可能出现的技术问题，据此推断格式兼容是期望达到的结果。",
          assumptions=["涉众列举的可能障碍反映其希望避免的结果"])),
    ("G015", "上传者能通过简单的过程把视频发布到网上。", "inferred", UP,
     ["强度较弱：涉众以“How do they actually publish… Is that a simple process?”的疑问形式提出", "涉众同时询问是否必须等待整个视频上传/发布完成后才能发布，该点是否要求“无需等待”尚待确认"], ["C016"],
     dict(basis_candidate_ids=[], reason="涉众把发布过程是否简单列为上传者可能遇到的困难，据此推断其期望发布过程简单。",
          assumptions=["涉众提出的疑问反映其对发布过程简便性的关注"])),
    ("G016", "确保直播只能在直播账户建立 24 小时后开始（主播须提前 24 小时通知方可获准直播）。", "explicit", None,
     ["涉众称其为“an additional requirement”，并归入安全与合规方面", "原文存在编码异常（“24Â h”），数值按 24 小时读取"], ["C028"], None),
    ("G017", "观看者能把内容加入自己的观看列表（watch list）。", "explicit", "观看者",
     ["语气为描述性：“I think they have the capability to…”"], ["C029"], None),
    ("G018", "观看者能关注或订阅创作者。", "explicit", "观看者",
     ["操作方式：在创作者账户页面点击订阅按钮", "“follow or subscribe”以“perhaps”提出"], ["C030"], None),
    ("G019", "观看者能在统一的“订阅”（subscriptions）标签页查看所订阅创作者的最新内容。", "explicit", "观看者",
     ["入口：左侧汉堡菜单下方的 subscriptions 图标"], ["C031"], None),
    ("G020", "高级订阅用户能观看全部内容且不被打断（不再看到广告）。", "explicit", "高级订阅用户",
     ["非高级账户会看到广告：搜索结果中穿插赞助广告，视频播放前有广告", "通过汉堡菜单进入高级订阅页面"], ["C032", "C036"], None),
    ("G021", "平台提供多种高级订阅方案：个人方案（按月或按年付费）、最多 5 名成员的家庭方案，以及含 1 个月免费试用的学生方案。", "explicit", "平台",
     ["语气为描述性"], ["C033"], None),
    ("G022", "用户能在高级订阅页面通过单选按钮选择其中一种方案，并随后按提示完成付款。", "explicit", "高级订阅用户",
     ["选定方式：单选按钮（radio buttons），一次只能选择一种方案", "语气为描述性"], ["C034"], None),
    ("G023", "观看者能在视频播放器中控制播放：播放/暂停、跳到下一个推荐视频、静音/取消静音、调节音量、开关字幕、设置及全屏切换。", "inferred", "观看者",
     ["播放器底部还显示当前时间/总时长", "“下一个”在非播放列表场景下由内部推荐算法给出建议视频", "依据为参考应用的播放器演示"], ["C035"],
     dict(basis_candidate_ids=[], reason="涉众主动提出要谈“观看视频时可能有哪些选项”，随后逐一演示播放器控制，访谈者也据此追问使用障碍；据此推断这些控制属于平台播放器应具备的观看选项。",
          assumptions=["参考应用中演示的播放器选项被视为平台应具备的能力"])),
    ("G024", "播放器的控制按钮对不熟悉界面的观看者也易于发现和辨认（包括全屏播放时）。", "inferred", None,
     ["依据的障碍：约 10 个图标不为新手所熟知，播放时自动隐藏，需把鼠标移到底部才出现", "责任方与解决方式未说明"], ["C037"],
     dict(basis_candidate_ids=["G023"], reason="涉众把控制按钮“令人困惑、播放时消失、需移动鼠标才能找到”列为不熟悉者的使用障碍；据此推断希望这些按钮对新用户也易于发现和辨认。",
          assumptions=["涉众列举的使用障碍反映其希望改善的结果"])),
    ("G025", "自动生成的字幕保持准确，包括对非英语母语的观看者。", "inferred", None,
     ["依据的顾虑：“I'm not sure how accurate they always are”", "责任方与准确度标准未说明"], ["C038"],
     dict(basis_candidate_ids=["G023"], reason="涉众对自动生成字幕的准确性表示不确定，尤其担心非英语母语者；据此推断其期望字幕准确。",
          assumptions=["涉众表达的不确定反映其对字幕准确性的期望"])),
    ("G026", "播放器的颜色可针对色盲观看者进行调整。", "inferred", None,
     ["建议强度：“that could be grounds for some work”；是否采纳未知", "涉众不确定现有产品是否有此类能力"], ["C039"],
     dict(basis_candidate_ids=["G023"], reason="涉众提出颜色或许可以为色盲观看者调整，并称这可能是可以做一些工作的地方；据此保留为建议强度的推断目标。",
          assumptions=["“could be grounds for some work”表示涉众认为值得考虑"])),
    # r2 (feedback revision after modeling recheck): upper purposes found in T004
    ("G027", "观看者能从各类视频等内容中选择要观看的内容。", "inferred", "观看者",
     ["依据：涉众以“能够选择各种要观看的视频”描述观看者这一主要用户群体", "适用限定：某些观看者不能看到不适合他们的内容"], ["C001"],
     dict(basis_candidate_ids=["G005", "G006"], reason="建模回查发现搜索与可视化浏览缺少共同上层目的；涉众在说明主要用户时把观看者描述为能够选择各种要观看的内容的人，随后在必备功能中给出这两种方式。据此推断“选择要观看的内容”是它们共同服务的上层结果。",
          assumptions=["以能力描述主要用户群体，反映平台需为该群体提供此能力"])),
    ("G028", "主播（或代其上传的人）能向平台分享内容。", "inferred", UP,
     ["依据：涉众把主播描述为将向平台分享内容的人（“perhaps streamers”）"], ["C001"],
     dict(basis_candidate_ids=["G007", "G008"], reason="建模回查发现上传视频与开始直播缺少共同上层目的；涉众把主播描述为将向平台分享内容的人，随后提出希望有上传视频或开始直播的选项。据此推断“向平台分享内容”是它们共同服务的上层结果。",
          assumptions=["以能力描述主要用户群体，反映平台需为该群体提供此能力"])),
]


def stage_goals():
    init()
    raw = [raw_candidate(c) for c in raw_all()]
    src = load("source-input.json")
    by_id = {c["id"]: c for c in raw_all()}
    goals = []
    for gid, statement, origin, actor, context, srcs, inference in G:
        evidence = []
        for cid in srcs:
            evidence += by_id[cid]["evidence"]
        goals.append(dict(candidate_id=gid, statement=statement, origin=origin, actor=actor, context=context,
                          evidence_candidates=evidence, inference=inference, review_status="pending"))
    dump("raw-candidates.json", dict(schema_version="goalforge-extraction-candidates-1", document_id=DOC,
                                     input_binding=dict(document_hash=src["document_hash"], source_input_sha256=digest((W / "source-input.json").read_bytes()),
                                                        windows_sha256=digest((W / "source-windows.json").read_bytes())),
                                     candidates=raw)) if not SUF else None
    questions = [
        dict(candidate_ids=["G001", "G002"], question="哪些内容属于“不适合某些观看者”或“主播不得分享”的内容？由谁判定和执行？",
             reason="原文仅举例 explicit language，责任方以“we'll have to make sure”带过。"),
        dict(candidate_ids=["G016"], question="“提前 24 小时通知”与“直播只能在直播账户建立 24 小时后开始”是否为同一要求？起算点是通知还是账户建立？",
             reason="两处表述略有差异，且原文该处存在编码异常（24Â h）。"),
        dict(candidate_ids=["G014", "G015"], question="格式兼容与发布过程简便是否应作为平台的明确目标？另外“making sure there's no length requirements”是指平台不设时长限制，还是需确认视频满足时长要求？",
             reason="涉众以上传者可能遇到的技术问题和疑问形式提出，未直接表述为要求。"),
        dict(candidate_ids=[], question="发布是否需要支持在整个视频上传完成之前即可发布（不必等待）？",
             reason="涉众仅询问“Do they have to sit and wait for the whole video to be published or uploaded before publication”，未表达期望方向。"),
        dict(candidate_ids=["G005", "G006", "G007"], question="参考应用中演示、但涉众未明确表态的细节是否属于平台要求：语音搜索；悬停显示内容片段；点击标题播放、点击创作者进入其账户；显示播放量和创建日期？",
             reason="这些内容只出现在对一款通用视频服务的操作演示中。"),
        dict(candidate_ids=["G023", "G024", "G025", "G026"], question="播放器控制及无障碍相关目标来自涉众对参考应用的演示和顾虑，是否采纳？尤其是“颜色可为色盲观看者调整”这一建议。",
             reason="均为根据演示和顾虑推断的目标，其中 G026 仅为建议强度。"),
    ]
    extraction = dict(schema_version="goalforge-extraction-3", document_id=DOC, document_hash=src["document_hash"],
                      status="completed", materials=src["materials"], conversion=src["conversion"], segments=src["segments"],
                      coverage=src["coverage"], candidates=goals, review_questions=questions,
                      limitations=[
                          "原件为访谈录音的转写稿（T045 提及停止录音），未见人工确认记录；存在转写噪声（编码异常、重复词、断句），识别状态按 transcript_unverified 记录，关键表述建议对照录音核对。",
                          "材料为一次访谈记录，处理范围仅为所提供材料，不声称需求穷尽。",
                          "涉众多以一款通用视频服务演示流程；演示细节除已由明确意图承接者外均列为待确认，未作为目标。",
                      ])
    if SUF:
        questions.insert(0, dict(candidate_ids=["G027", "G028"], question="“观看者选择要观看的内容”与“主播向平台分享内容”是否作为上层目标成立？",
                                 reason="r1 曾把 T004 视为角色说明而排除；建模回查时依据同一原句补充为推断目标，需确认。"))
    dump("extraction%s.json" % SUF, extraction)
    print("goals ok", len(raw), len(goals))


ENTRIES = {
    "C001": ("split", ["G027", "G028"], "r1 作为角色说明排除；建模回查发现 G005/G006、G007/G008 缺少共同上层目的，同一原句以能力定义两类主要用户，r2 据此补充两条推断目标 G027、G028。"),
    "C002": ("keep", ["G001"], "保留“某些观看者不能看到某些内容”的完整含义；判断语气与责任方未定记入 context。"),
    "C003": ("keep", ["G002"], "保留“主播不得分享某些内容”；举例与谨慎提醒记入 context。"),
    "C004": ("keep", ["G003"], "上传控制单独成目标，主体为托管公司，“in most cases”限定保留在 context。"),
    "C005": ("keep", ["G004"], "观看/下载控制可独立于上传控制验收，单独成目标。"),
    "C006": ("keep", ["G005"], "文本搜索与筛选器是同一查找目的的替代方式，保留“或”的选择含义，不拆分。"),
    "C007": ("keep", ["G006"], "可视化浏览为一个核心动作；缩略图及其附带信息作为该结果的限定保留在 statement 与 context。"),
    "C008": ("split", ["G007", "G008"], "上传视频与开始直播是两个可独立满足的结果，且各有独立的流程演示（T026、T028）；共同主体“主播或代其上传的人”随两项保留。"),
    "C009": ("keep", ["G009"], "填写描述为核心动作；转写/字幕为“perhaps”，作为弱强度限定保留在 statement 与 context。"),
    "C010": ("keep", ["G010"], "编辑视频为一个动作；音效、修剪、裁剪是示例，记入 context。"),
    "C011": ("keep", ["G011"], "模糊条件搜索仍有有意义结果，是独立于搜索方式的质量意图，单独保留。"),
    "C012": ("keep", ["G012"], "避免型目标：不频繁卡顿、缓冲流连续；未给出指标，不编造。"),
    "C013": ("keep", ["G013"], "娱乐、教育背景记入 context；核心结果为通过快速搜索获得信息。"),
    "C014": ("keep", ["G014"], "由涉众列举的上传技术障碍推断为期望结果，按推断目标保留并列入待确认。"),
    "C015": ("uncertain", [], "“making sure there's no length requirements”方向不明：可能指平台不应设时长限制，也可能指需确认满足时长要求；原文无法解决，列为问题。"),
    "C016": ("keep", ["G015"], "由涉众对发布过程是否简单的疑问推断为期望结果，按推断目标保留并列入待确认。"),
    "C017": ("uncertain", [], "涉众仅询问是否必须等待整个视频上传完成才能发布，未表达期望；不将疑问直接取反作为目标，列为问题。"),
    "C018": ("merge", ["G006"], "与 T012 的可视化浏览同义：滚动查看带描述的缩略图，作为浏览结果的示例并入 G006 的 context。"),
    "C019": ("uncertain", [], "悬停预览、点击标题播放、创作者账户链接、播放量与创建日期只在参考应用演示中出现，涉众未表达要求；是否属于平台要求待确认。"),
    "C020": ("merge", ["G006"], "箭头逐个翻看对应 T012 的“click through it”，作为浏览方式的示例并入 G006 的 context。"),
    "C021": ("merge", ["G005"], "中央搜索栏与搜索按钮对应 T012 的文本搜索，作为方式示例并入 G005 的 context。"),
    "C022": ("uncertain", [], "语音搜索仅在参考应用演示中出现，T012 的搜索方式为文本或筛选器且未提及语音；待确认。"),
    "C023": ("merge", ["G007"], "创建按钮用于视频上传，对应上传目标的入口，并入 G007 的 context；账户显示与首页、菜单元素不构成独立目标。"),
    "C024": ("exclude", [], "搜索结果中的赞助广告是参考应用现状，涉众既未要求也未反对；广告的存在仅作为高级订阅目标 G020 的上下文保留。"),
    "C025": ("merge", ["G007"], "选择文件、填写标题/描述/语言后发布，是上传视频的流程细节，并入 G007 的 context；描述另由 G009 承接。"),
    "C026": ("merge", ["G007"], "首次使用需创建账户/频道是上传的前提，不单独成目标，记入 G007 与 G008 的 context。"),
    "C027": ("split", ["G007", "G008"], "同一创建入口下的“upload video”与“go live”分别承接上传目标和直播目标的入口方式。"),
    "C028": ("keep", ["G016"], "“an additional requirement”明确表达，整体保留为一条限制型目标；两处表述差异列入问题。"),
    "C029": ("keep", ["G017"], "加入观看列表是独立于订阅的内容管理能力。"),
    "C030": ("keep", ["G018"], "订阅创作者为一个动作；“perhaps”的弱强度保留在 context。"),
    "C031": ("keep", ["G019"], "在订阅标签页查看最新内容是订阅之外可独立验收的结果。"),
    "C032": ("keep", ["G020"], "高级订阅免广告打扰的核心结果；入口与非高级账户有广告的对照记入 context。"),
    "C033": ("keep", ["G021"], "提供的方案种类与成员数、试用期等数量限定完整保留。"),
    "C034": ("keep", ["G022"], "选择方案并付款是独立于方案种类的操作结果；单选按钮为明确选定的方式，写入 statement。"),
    "C035": ("keep", ["G023"], "各控制项是同一“控制播放”动作的方式，合为一个目标；依据为演示与涉众此前的提议，按推断目标保留。"),
    "C036": ("merge", ["G020"], "非高级账户播放前有广告，是高级订阅免广告目标的对照背景，并入 G020 的 context。"),
    "C037": ("keep", ["G024"], "由新手使用播放器的障碍推断的改善目标；未指定补救方案。"),
    "C038": ("keep", ["G025"], "由字幕准确性的顾虑推断的期望结果；准确度标准未知。"),
    "C039": ("keep", ["G026"], "涉众明确提出可能值得做的改进，保留建议强度；是否采纳待确认。"),
}


def stage_ledger():
    init()
    ledger = load("extraction-ledger%s.json" % SUF)
    skill_rev = hashlib.sha256((SK.parent / "SKILL.md").read_bytes()).hexdigest()
    ledger["run"] = dict(
        strategy="full_document", model="GLM-5.4 (WorkBuddy session)", temperature="unknown", budget="unknown",
        usage="unknown", skill_revision="sha256:" + skill_rev, prompt_revision="goal-extraction SKILL.md 及 references（无单独提示词）",
        planned_passes=1,
        stop_reason="材料较短（50 轮），一次整篇读取内完成逐窗口清点与全文校正；默认流程未安排重复或定向补查，无新增不表示穷尽。",
        passes=[dict(pass_id="P1", kind="initial", context="shared", status="completed",
                     window_results=[dict(window_id=w["window_id"], status="processed", reason="") for w in WINDOWS])])
    if SUF:
        ledger["run"]["planned_passes"] = 2
        ledger["run"]["stop_reason"] += " 建模回查后有针对性地复核 T004 所在窗口（P2），补充两条上层目标并重核。"
        ledger["run"]["passes"].append(dict(pass_id="P2", kind="focused", context="shared", status="completed",
                                            window_results=[dict(window_id=w["window_id"], status="processed" if "DOC013:S005" in w["source_ids"] else "skipped",
                                                                 reason="" if "DOC013:S005" in w["source_ids"] else "定向复核仅涉及 T004 所在窗口") for w in WINDOWS]))
        ledger["full_context_review"]["reason"] += " r2：复核 T004 与 T012 的对应关系后补充 G027、G028，其余处置未变。"
    ledger["full_context_review"] = dict(status="completed", source_ids=[s["source_id"] for s in load("source-input.json")["segments"]],
                                         reason="同一助手整篇回查：指代（they/it/we）、问答范围、条件继承与相反证据。确认 T006 的合规顾虑与 T028 的 24 小时要求相呼应；T024、T026、T038 为参考应用演示，仅承接与 T012 明确意图对应的部分；T018 的时长与等待两点方向不明，列为待确认。未发现遗漏的总体目的。该回查不是独立评审。")
    ledger["entries"] = [dict(candidate_id=cid, disposition=d, final_goal_ids=g, reason=r) for cid, (d, g, r) in ENTRIES.items()]
    raw_by_id = {c["id"]: c for c in raw_all()}
    def check(cid_prefix, cids, gids, outcome, reason, turns):
        evidence = []
        for cid in cids:
            evidence += raw_by_id[cid]["evidence"]
        return dict(check_id=cid_prefix, evidence_candidates=evidence, candidate_ids=cids, final_goal_ids=gids, outcome=outcome, reason=reason)
    ledger["source_checks"] = [
        check("K01", ["C001"], ["G027", "G028"], "represented" if SUF else "excluded", "r2：以能力定义主要用户的原句补充为两条推断的上层目标。" if SUF else "角色说明，无独立目标。", []),
        check("K02", ["C002", "C003"], ["G001", "G002"], "represented", "内容合规两点均已承接；判定标准与责任方列为问题。", []),
        check("K03", ["C004", "C005"], ["G003", "G004"], "represented", "托管公司的两项控制均已承接。", []),
        check("K04", ["C006", "C007", "C008", "C009", "C010"], ["G005", "G006", "G007", "G008", "G009", "G010"], "represented", "essential functionality 问答中的各项结果均已承接。", []),
        check("K05", ["C011", "C012"], ["G011", "G012"], "represented", "观看者障碍对应的两项质量意图已承接。", []),
        check("K06", ["C013"], ["G013"], "represented", "使用情境与总体目的已承接。", []),
        check("K07", ["C014", "C015", "C016", "C017"], ["G014", "G015"], "uncertain", "格式与发布简便按推断承接；时长要求含义与是否需免等待发布未决。", []),
        check("K08", ["C018", "C019", "C020", "C021", "C022", "C023", "C024"], ["G005", "G006", "G007"], "uncertain", "演示中与明确意图对应的部分已并入相应目标；语音搜索等细节待确认，广告现状排除。", []),
        check("K09", ["C025", "C026", "C027"], ["G007", "G008"], "represented", "上传与直播入口及前提已记入 context。", []),
        check("K10", ["C028"], ["G016"], "represented", "24 小时要求已承接，表述差异列为问题。", []),
        check("K11", ["C029", "C030", "C031"], ["G017", "G018", "G019"], "represented", "观看者内容管理三项能力已承接。", []),
        check("K12", ["C032", "C033", "C034"], ["G020", "G021", "G022"], "represented", "高级订阅的结果、方案与选择付款方式均已承接。", []),
        check("K13", ["C035", "C036"], ["G020", "G023"], "represented", "播放器控制按推断承接；非高级账户广告并入 G020。", []),
        check("K14", ["C037", "C038", "C039"], ["G024", "G025", "G026"], "uncertain", "三项均为由障碍或顾虑推断的目标，是否采纳待确认。", []),
    ]
    ledger["limitations"] = [
        "窗口为定位与逐段清点的索引；资料由同一助手整篇读取，未按窗口分别调用模型，不构成独立采样。",
        "覆盖记录只审计已提交记录的映射与位置，不证明语义完整。",
    ]
    dump("extraction-ledger%s.json" % SUF, ledger)
    print("ledger ok", len(ledger["entries"]))


J = {
    "G001": ("direct", "涉众明确表示需确保某些观看者看不到某些内容，原因与对象一致；“we'll have to make sure”前的判断语气和未定责任方已记入 context，statement 未加强为既定规则。",
             ["某些观看者不能看到某些内容", "原因：存在并非适合所有观看者的内容类型"], [], ["责任方未在 statement 中分配"]),
    "G002": ("direct", "涉众明确表示有些内容主播不应被允许向任何人分享；目标保留“不得分享”，举例仅作 context。", ["主播不得分享某些类型的内容"], [], []),
    "G003": ("direct", "涉众明确说明托管视频的大公司将管理与控制上传内容；“in most cases”限定保留在 context。", ["托管公司管理与控制上传内容"], [], []),
    "G004": ("direct", "涉众明确说明该公司控制被观看或下载的内容；与上传控制分别表述，未增加原文没有的范围。", ["托管公司控制可被观看或下载的内容"], [], []),
    "G005": ("direct", "涉众称通过文本搜索或筛选器找到特定类型内容是观看者必不可少的能力；目标保留两种方式的“或”关系，未加入语音等方式。", ["通过文本或筛选器查找特定类型内容", "语气：essential"], [], []),
    "G006": ("direct", "涉众明确希望可视化浏览大量选项并点击查看，附带缩略图、描述、创作者、演员等信息；目标保留“大量选项”“点击浏览”，并把“perhaps”列举的信息保持在 statement 与 context 中，未固化为强制清单。", ["可视化浏览大量不同选项并点击查看", "缩略图及描述、创作者、演员等信息"], [], []),
    "G007": ("direct", "涉众表示希望有上传视频的选项；入口与流程细节来自同一涉众的流程演示，仅作 context。", ["主播或代其上传的人能上传视频"], [], []),
    "G008": ("direct", "涉众表示希望有开始直播的选项，并在流程演示中说明 go live 入口；24 小时限制另立目标。", ["主播或代其上传的人能开始直播"], [], []),
    "G009": ("direct", "涉众明确希望可为视频填写描述，并“perhaps”添加转写/字幕；目标保留二者的强度差异。", ["为视频填写描述", "可能添加字幕/转写文本（perhaps）"], [], []),
    "G010": ("direct", "涉众明确认为能够编辑视频很有用，并列举音效、修剪、裁剪；目标只保留编辑动作，示例记入 context。", ["上传者能编辑视频"], [], []),
    "G011": ("direct", "涉众明确表示希望用模糊条件搜索仍能得到有意义的结果。", ["模糊条件搜索仍得到有意义结果"], [], []),
    "G012": ("direct", "涉众明确表示需要合理地接收内容、不希望频繁卡顿、希望缓冲数据流连续；目标未添加具体性能指标。", ["顺畅接收内容、不频繁卡顿"], [], []),
    "G013": ("direct", "涉众明确表示想通过快速搜索获得信息，并以娱乐与教育为目的；目标保留核心结果，情境记入 context。", ["通过快速搜索获得想了解的信息"], [], []),
    "G014": ("inferred", "涉众未直接提出“格式兼容”为要求，而是将其列为上传已有视频时可能出现的技术问题；目标由该障碍正向推断而来，假设已记录。", ["上传时需确保格式与系统兼容"], [], ["涉众列举的可能障碍反映其希望避免的结果"]),
    "G015": ("inferred", "涉众以疑问方式关注发布到网页的过程是否简单，未直接表述为要求；目标据此推断，强度较弱并已列入待确认。", ["关注发布过程是否简单"], [], ["涉众提出的疑问反映其对发布过程简便性的期望"]),
    "G016": ("direct", "涉众明确称之为“an additional requirement”：直播只能在直播账户建立 24 小时后开始；statement 同时保留“提前 24 小时通知”的原表述，差异列入问题，数值按原文读取。", ["直播只能在账户建立 24 小时后开始", "需提前 24 小时通知"], [], ["“24Â h”按 24 小时读取"]),
    "G017": ("direct", "涉众在回答用户如何管理内容时明确表示观看者可以把内容加入观看列表；描述性语气记入 context。", ["观看者能把内容加入观看列表"], [], []),
    "G018": ("direct", "涉众明确表示观看者可以关注或订阅创作者，并说明通过创作者账户页面的订阅按钮完成；“perhaps”的强度记入 context。", ["观看者能关注或订阅创作者"], [], []),
    "G019": ("direct", "涉众明确描述订阅内容集中在 subscriptions 标签页，并列出所订阅创作者的最新内容；入口记入 context。", ["在订阅标签页查看所订阅创作者的最新内容"], [], []),
    "G020": ("direct", "涉众明确说明高级方案承诺全部内容、不被打断且不再有广告；非高级账户有广告来自同一涉众的演示，仅作 context。", ["高级订阅用户观看全部内容且不被打断、无广告"], [], []),
    "G021": ("direct", "涉众明确列出个人（按月或按年）、最多 5 名成员的家庭方案和含 1 个月免费试用的学生方案；数量限定完整保留。", ["个人方案按月或按年付费", "家庭方案最多 5 名成员", "学生方案含 1 个月免费试用"], [], []),
    "G022": ("direct", "涉众明确说明各方案通过单选按钮选择其一，随后提示付款；目标保留选定的单选方式。", ["通过单选按钮选择一种方案", "随后付款"], [], []),
    "G023": ("inferred", "目标内容来自涉众对参考应用播放器选项的逐一演示，以及其此前主动提出想讨论观看视频时的选项；并非直接的要求陈述，按演示内容推断为平台播放器应具备的控制。", ["播放/暂停、下一个、静音、音量、字幕开关、设置、全屏等控制项"], [], ["参考应用中演示的播放器选项被视为平台应具备的能力"]),
    "G024": ("inferred", "涉众把控制按钮对新手的困惑、播放时隐藏、需移动鼠标找按钮列为障碍，未提出补救方案；目标表述为希望达到的结果（易于发现和辨认），属由障碍推断，责任方未分配。", ["障碍：按钮对新用户不易辨认、播放时消失"], [], ["涉众列举的使用障碍反映其希望改善的结果"]),
    "G025": ("inferred", "涉众仅表示不确定自动生成字幕的准确性，尤其对非英语母语者；目标为由该顾虑推断的期望结果，准确度标准未知。", ["顾虑：自动生成字幕的准确性"], [], ["涉众表达的不确定反映其对字幕准确性的期望"]),
    "G026": ("inferred", "涉众提出颜色或许可为色盲观看者调整，并称这可能是可以做些工作的地方；目标保留为建议强度，采纳未知。", ["颜色可为色盲观看者调整（建议）"], [], ["“could be grounds for some work”表示涉众认为值得考虑"]),
    "G027": ("inferred", "涉众未直接提出平台目标，而是以“能够选择各种要观看的视频”描述观看者；目标由该能力定义推断而来，假设已记录。", ["观看者能够选择各种要观看的视频等内容"], [], ["以能力描述主要用户群体，反映平台需为该群体提供此能力"]),
    "G028": ("inferred", "涉众未直接提出平台目标，而是把主播描述为将向平台分享内容的人；目标由该描述推断而来，假设已记录。", ["主播向平台分享内容"], [], ["以能力描述主要用户群体，反映平台需为该群体提供此能力"]),
}


def stage_judgments():
    path = W / ("judgments%s.json" % SUF)
    bundle = json.loads(path.read_text(encoding="utf-8"))
    for gid, (label, rationale, supported, unsupported, assumptions) in J.items():
        j = bundle["judgments"][gid]
        j.update(label=label, rationale=rationale, supported_parts=supported, unsupported_parts=unsupported,
                 assumptions=assumptions, reasoning_steps=[])
    path.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("judgments ok", len(J))


if __name__ == "__main__":
    {"source": stage_source, "goals": stage_goals, "ledger": stage_ledger, "judgments": stage_judgments}[sys.argv[1]]()
