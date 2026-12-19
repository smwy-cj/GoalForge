import hashlib
import json
from pathlib import Path

WORK = Path(__file__).resolve().parent
SRC = Path(r"C:/Users/Clausius Fan/Desktop/summer_pro/GoalForge/datasets/processed/goalforge-v1/source/DOC013.txt")
prepared = json.loads((WORK / "prepared/source-input.json").read_text(encoding="utf-8"))
template = json.loads((WORK / "raw-candidates-template.json").read_text(encoding="utf-8"))
segs = {s["source_id"]: s for s in prepared["segments"]}
windows = json.loads((WORK / "prepared/source-windows.json").read_text(encoding="utf-8"))["windows"]
sid_windows = {}
for w in windows:
    for sid in w["source_ids"]:
        sid_windows.setdefault(sid, []).append(w["window_id"])


def ev(sid, quote, role="basis"):
    seg = segs[sid]
    idx = seg["text"].find(quote)
    if idx < 0:
        raise ValueError(f"quote not found in {sid}: {quote!r}")
    start = seg["original_locator"]["start_char"] + idx
    return dict(source_id=sid, quote=quote, role=role,
                start_char=start, end_char=start + len(quote))


def windows_for(evs):
    out = []
    for e in evs:
        for w in sid_windows[e["source_id"]]:
            if w not in out:
                out.append(w)
    return out


ACTOR = "视频平台涉众（受访者 Stakeholder）"

# (id, statement, modality, origin, context, evidence)
RAW = [
 ("C001", "确保部分观众无法看到不适合他们的特定内容（内容分级/限制）", "we'll have to make sure", "explicit",
   ["涉及对所有观众不适宜的内容类型"],
   [ev("DOC013:T006", "we'll have to make sure that a some viewers can't see certain things"),
    ev("DOC013:T006", "there could be types of content that's not suitable for all viewers", "context")]),
 ("C002", "禁止主播向任何人分享某些内容（如含露骨语言的内容）", "should not be allowed to share", "explicit",
   ["从主播侧限制可分享的内容"],
   [ev("DOC013:T006", "there's some sorts of content that streamers should not be allowed to share with anybody"),
    ev("DOC013:T006", "things with explicit language, for instance", "context")]),
 ("C003", "作为观众，通过文本搜索或筛选条件获取特定类型的视频或内容", "it's essential to be able to", "explicit",
   ["搜索特定类型内容"],
   [ev("DOC013:T012", "it's essential to be able to try to get a specific type of video or content by searching via text, or perhaps by filters of some sort")]),
 ("C004", "作为观众，通过视觉方式浏览大量视频选项并逐个点击查看（缩略图附描述、创作者、演员等信息）", "I would like to be able to", "explicit",
   ["以大量选项与缩略图方式浏览"],
   [ev("DOC013:T012", "to be able to search visually, so I would like to be able to see a large volume of different options and click through it"),
    ev("DOC013:T012", "seeing little images of a thumbnail, so to speak, with a description, perhaps, who made it, the Creator, or the actors in it", "context")]),
 ("C005", "作为主播，上传视频或开启直播", "I would want to see some option where I could", "explicit",
   ["从主播/上传者视角"],
   [ev("DOC013:T012", "I would want to see some option where I could go and create to upload a video or start a stream")]),
 ("C006", "作为主播，为上传的视频添加描述与字幕/转录文本", "I would want to be able to", "explicit",
   ["上传时附加描述与字幕"],
   [ev("DOC013:T012", "Take that video, put some sort of description in, add, perhaps a transcript captions of the like")]),
 ("C007", "作为主播，编辑视频（如添加音效、裁剪、剪切等）", "I think would be very useful", "explicit",
   ["视频流媒体场景下尤其有用"],
   [ev("DOC013:T012", "one thing, I think would be very useful, particularly in a video streaming would be to edit those. So I can add sound effects. Trim crop. that sort of thing")]),
 ("C008", "作为观众，即使使用模糊条件搜索也能得到有意义的结果，避免内容存在却找不到", "I want to be able to", "explicit",
   ["障碍：内容应存在却找不到"],
   [ev("DOC013:T014", "I want to be able to search, using vague criteria, but that should still get me meaningful results"),
    ev("DOC013:T014", "not finding what I'm looking for. even if it hypothetically should exist", "context")]),
 ("C009", "作为观众，以合理方式流畅接收并播放内容，不频繁冻结，获得无缝缓冲的数据流", "I don't want it to freeze", "explicit",
   ["避免型质量目标：不卡顿"],
   [ev("DOC013:T014", "I don't want it to freeze constantly. I want a seamless stream of buffered data"),
    ev("DOC013:T014", "I need to receive that content on my machine in a reasonable way", "context")]),
 ("C010", "作为观众，通过快速搜索获取信息以满足娱乐或教育目的（而非阅读书籍）", "I want to have a quick search", "explicit",
   ["使用场景：娱乐与教育", "以快速搜索代替读书获取信息"],
   [ev("DOC013:T016", "I want to have a quick search. Give me some information as to what I'm trying to get"),
    ev("DOC013:T016", "I would use these sorts of platforms as a viewer for entertainment purposes and for education purposes", "context")]),
 ("C011", "作为主播，上传视频时格式兼容系统且不受长度要求限制", "I think there could be some complications", "inferred",
   ["由上传技术障碍推断的改善目标", "受访者以顾虑/推测语气表达"],
   [ev("DOC013:T018", "making sure their formats are compatible with the system, making sure there's no length requirements"),
    ev("DOC013:T018", "there might be some technical complications there", "context")]),
 ("C012", "作为主播，通过简单流程发布视频，无需等待整个视频上传完成", "How do they actually publish that to the web?", "inferred",
   ["由发布流程顾虑推断的改善目标", "以问句形式提出担忧"],
   [ev("DOC013:T018", "Do they have to sit and wait for the whole video to be published or uploaded before publication"),
    ev("DOC013:T018", "How do they actually publish that to the web? Is that a simple process?", "context")]),
 ("C013", "作为观众，可使用语音搜索作为搜索方式", "which I could use", "explicit",
   ["搜索的选定点方式之一"],
   [ev("DOC013:T024", "I see a search with your voice option which I could use")]),
 ("C014", "作为主播，创建视频需先创建账号/频道，填写标题、描述、语言等信息后发布", "workflow demonstration", "explicit",
   ["创建视频的操作细节"],
   [ev("DOC013:T026", "I am prompted to upload a file of my choice"),
    ev("DOC013:T026", "I am asked to give a title in a little box. I'm asked to give a description", "context"),
    ev("DOC013:T026", "There's also the option to go live", "context")]),
 ("C015", "直播账号设置后需经过24小时等待期才可开始直播（安全合规要求）", "there's an additional requirement", "explicit",
   ["与安全/合规相关", "原文含编码异常 24Â h"],
   [ev("DOC013:T028", "after a streaming account is set up"),
    ev("DOC013:T028", "They are asked to give 24", "context")]),
 ("C016", "作为观众，将内容加入观看列表（watch list）", "they have the capability to", "explicit",
   ["观看内容管理"],
   [ev("DOC013:T030", "they have the capability to add things to their watch list")]),
 ("C017", "作为观众，关注或订阅创作者及内容类型，并在订阅标签集中查看所订阅创作者的最新内容", "they can perhaps follow or subscribe", "explicit",
   ["通过订阅按钮订阅创作者", "在订阅标签集中查看最新内容"],
   [ev("DOC013:T030", "they can perhaps follow or subscribe to various types of content"),
    ev("DOC013:T030", "it will list out the latest content from said creators, who they are subscribed to", "context")]),
 ("C018", "通过付费订阅获得无广告、无中断的全部内容访问", "premium tier which promises", "explicit",
   ["高级订阅层级", "解决广告中断"],
   [ev("DOC013:T032", "There is a premium tier which promises all content, no interruptions where you now get access without the aforementioned ads")]),
 ("C019", "提供多种订阅方案（个人月付/年付、最多5人家庭计划、含1个月免费试用的学生计划）及支付方式", "there are various options", "explicit",
   ["通过单选按钮选择方案", "提示支付"],
   [ev("DOC013:T032", "Family plans with up to 5 members and a student plan which includes a 1 month free trial"),
    ev("DOC013:T032", "various options for individuals which can be paid monthly or annually", "context"),
    ev("DOC013:T032", "you'll be prompted for payment", "context")]),
 ("C020", "观看视频时可控制播放（播放/暂停、下一个、静音/音量、字幕开关、设置、全屏切换等）", "workflow demonstration", "explicit",
   ["播放器控制选项", "下一个按内部推荐算法"],
   [ev("DOC013:T038", "there is a play button, which, when clicked, turns into a pause button"),
    ev("DOC013:T038", "I can enable disable captions", "context"),
    ev("DOC013:T038", "I'm able to toggle and untoggle the full screen", "context")]),
 ("C021", "视频播放器控件对不熟悉界面的观众也易于发现和辨认", "Some obstacles might be that it's a little bit confusing", "inferred",
   ["由可用性障碍推断的改善目标", "控件播放时会隐藏"],
   [ev("DOC013:T040", "if someone unfamiliar were to arrive and see these 10 icons, they might not be so well known"),
    ev("DOC013:T040", "They actually disappear when the video is playing. So someone would need to realize they need to move their mouse down to the bottom to find the buttons", "context")]),
 ("C022", "自动生成的字幕准确可靠，尤其对非英语母语观众", "I'm not sure how accurate they always are", "inferred",
   ["由无障碍顾虑推断的改善目标", "对非英语母语者尤为相关"],
   [ev("DOC013:T040", "these captions can be auto generated, but I'm not sure how accurate they always are, particularly for people who don't speak English as a 1st language")]),
 ("C023", "支持调整颜色以适配色盲观众", "that could be grounds for some work", "inferred",
   ["建议型，采纳未知", "受访者不确定现有能力"],
   [ev("DOC013:T040", "I'm also not sure if things like colors can be tweaked for, say. colorblind viewers"),
    ev("DOC013:T040", "that could be grounds for some work", "context")]),
]

raw_candidates = []
for cid, statement, modality, origin, context, evidence in RAW:
    raw_candidates.append(dict(
        candidate_id=cid, statement=statement, actor=ACTOR, modality=modality,
        context=context, origin=origin, pass_id="P1-initial",
        window_ids=windows_for(evidence), evidence_candidates=evidence,
    ))

raw_doc = dict(template)
raw_doc["candidates"] = raw_candidates
(WORK / "raw-candidates.json").write_text(
    json.dumps(raw_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------- final goals ----------
# (gid, statement, origin, context, inference, evidence)
GOALS = [
 ("G001", "确保部分观众无法看到不适合他们的特定内容（内容分级/限制）", "explicit",
   ["涉及对所有观众不适宜的内容类型"], None,
   RAW[0][5]),
 ("G002", "禁止主播向任何人分享某些内容（如含露骨语言的内容）", "explicit",
   ["从主播侧限制可分享的内容"], None,
   RAW[1][5]),
 ("G003", "作为观众，通过文本搜索、筛选条件或语音搜索获取特定类型的视频或内容", "explicit",
   ["搜索特定类型内容", "语音搜索是选定方式之一"],
   None,
   RAW[2][5] + [RAW[12][5][0]]),
 ("G004", "作为观众，通过视觉方式浏览大量视频选项并逐个点击查看（缩略图附描述、创作者、演员等信息）", "explicit",
   ["以大量选项与缩略图方式浏览"], None,
   RAW[3][5]),
 ("G005", "作为观众，即使使用模糊条件搜索也能得到有意义的结果，避免内容存在却找不到", "explicit",
   ["障碍：内容应存在却找不到"], None,
   RAW[7][5]),
 ("G006", "作为观众，通过快速搜索获取信息以满足娱乐或教育目的（而非阅读书籍）", "explicit",
   ["使用场景：娱乐与教育", "以快速搜索代替读书获取信息"], None,
   RAW[9][5]),
 ("G007", "作为观众，以合理方式流畅接收并播放内容，不频繁冻结，获得无缝缓冲的数据流", "explicit",
   ["避免型质量目标：不卡顿"], None,
   RAW[8][5]),
 ("G008", "作为观众，将内容加入观看列表（watch list）", "explicit",
   ["观看内容管理"], None,
   RAW[15][5]),
 ("G009", "作为观众，关注或订阅创作者及内容类型，并在订阅标签集中查看所订阅创作者的最新内容", "explicit",
   ["通过订阅按钮订阅创作者", "在订阅标签集中查看最新内容"], None,
   RAW[16][5]),
 ("G010", "作为主播，上传视频或开启直播，创建时需先建立账号/频道并填写标题、描述、语言等信息后发布", "explicit",
   ["从主播/上传者视角", "创建视频的操作细节随目标保留"], None,
   RAW[4][5] + RAW[13][5]),
 ("G011", "作为主播，为上传的视频添加描述与字幕/转录文本", "explicit",
   ["上传时附加描述与字幕"], None,
   RAW[5][5]),
 ("G012", "作为主播，编辑视频（如添加音效、裁剪、剪切等）", "explicit",
   ["视频流媒体场景下尤其有用"], None,
   RAW[6][5]),
 ("G013", "作为主播，上传视频时格式兼容系统且不受长度要求限制", "inferred",
   ["由上传技术障碍推断的改善目标", "受访者以顾虑/推测语气表达", "采纳范围待确认"],
   dict(basis_candidate_ids=["G010"],
        reason="受访者指出上传视频可能存在格式不兼容与长度限制等技术障碍；由这些受阻顾虑正向推断出主播希望上传时格式兼容且无长度限制。",
        assumptions=["这些障碍是受访者认为可能出现而非已验证", "主播希望顺利上传不受格式/长度阻断"]),
   RAW[10][5]),
 ("G014", "作为主播，通过简单流程发布视频，无需等待整个视频上传完成", "inferred",
   ["由发布流程顾虑推断的改善目标", "以问句形式提出担忧", "采纳范围待确认"],
   dict(basis_candidate_ids=["G010"],
        reason="受访者以问句形式担忧发布流程是否简单、是否需等待整个视频上传完成；由此推断出主播希望发布流程简单、无需等待全片上传。",
        assumptions=["发布等待确实构成主播顾虑", "主播希望简化发布流程"]),
   RAW[11][5]),
 ("G015", "直播账号设置后需经过24小时等待期才可开始直播（安全合规要求）", "explicit",
   ["与安全/合规相关", "原文含编码异常 24Â h"], None,
   RAW[14][5]),
 ("G016", "通过付费订阅获得无广告、无中断的全部内容访问", "explicit",
   ["高级订阅层级", "解决广告中断"], None,
   RAW[17][5]),
 ("G017", "提供多种订阅方案（个人月付/年付、最多5人家庭计划、含1个月免费试用的学生计划）及支付方式", "explicit",
   ["通过单选按钮选择方案", "提示支付"], None,
   RAW[18][5]),
 ("G018", "观看视频时可控制播放（播放/暂停、下一个、静音/音量、字幕开关、设置、全屏切换等）", "explicit",
   ["播放器控制选项", "下一个按内部推荐算法"], None,
   RAW[19][5]),
 ("G019", "视频播放器控件对不熟悉界面的观众也易于发现和辨认", "inferred",
   ["由可用性障碍推断的改善目标", "控件播放时会隐藏", "采纳范围待确认"],
   dict(basis_candidate_ids=["G018"],
        reason="受访者指出 unfamiliar 用户面对 10 个图标可能困惑，且控件在播放时隐藏、需移鼠标到底部才能找到；由该可用性障碍推断出希望控件易于发现和辨认。",
        assumptions=["新用户确实难以发现隐藏控件", "提升可发现性是期望的改善方向"]),
   RAW[20][5]),
 ("G020", "自动生成的字幕准确可靠，尤其对非英语母语观众", "inferred",
   ["由无障碍顾虑推断的改善目标", "对非英语母语者尤为相关", "采纳范围待确认"],
   dict(basis_candidate_ids=["G018"],
        reason="受访者指出自动字幕准确性不确定，尤其对非英语母语者；由该顾虑推断出希望字幕准确可靠。",
        assumptions=["字幕准确性不足确实构成无障碍顾虑", "提升准确性是期望的改善方向"]),
   RAW[21][5]),
 ("G021", "支持调整颜色以适配色盲观众", "inferred",
   ["建议型，采纳未知", "受访者不确定现有能力", "采纳范围待确认"],
   dict(basis_candidate_ids=["G018"],
        reason="受访者不确定是否可为色盲观众调整颜色，但认为这可能是值得开展工作的方向；以建议强度保留并推断出适配色盲观众的改善目标。",
        assumptions=["色盲适配确有开展价值", "受访者建议强度不等于承诺采纳"]),
   RAW[22][5]),
]

goals = []
for gid, statement, origin, context, inference, evidence in GOALS:
    goals.append(dict(candidate_id=gid, statement=statement, origin=origin, actor=ACTOR,
                      context=context, evidence_candidates=evidence,
                      inference=inference, review_status="pending"))

extraction = dict(
    schema_version="goalforge-extraction-3",
    document_id=prepared["document_id"],
    document_hash=prepared["document_hash"],
    status="completed",
    materials=[dict(material_id="M001", file_name="DOC013.txt", media_type="text/plain",
                    original_hash=hashlib.sha256(SRC.read_bytes()).hexdigest(),
                    id_origin="provided", processing_status="processed")],
    conversion=dict(prepared["conversion"]),
    segments=prepared["segments"],
    coverage=dict(prepared["coverage"]),
    candidates=goals,
    review_questions=[
        dict(candidate_ids=["G013", "G014", "G019", "G020", "G021"],
             question="这些目标由受访者的障碍、顾虑或建议推断而来：应作为独立的改善目标保留，还是仅记为相应功能受阻的障碍/顾虑？",
             reason="原文以障碍/问句/建议强度表达，目标整体依赖推断，采纳与满足标准未在原文给出。"),
        dict(candidate_ids=["G020", "G021"],
             question="字幕准确性与色盲颜色适配的满足标准和优先级未在原文给出，何时可视为满足尚不明确。",
             reason="仅有顾虑与建议方向，无阈值、指标或采纳决定。"),
        dict(candidate_ids=["G003", "G006"],
             question="“通过文本/筛选/语音搜索特定内容”(G003) 与“通过快速搜索获取信息”(G006) 是否应合并为一个搜索目标？",
             reason="主体均为观众且都涉及搜索，但结果分别是找特定视频与快速获取信息，语义粒度需人工确认。"),
    ],
    limitations=[
        "材料为单一访谈转写，仅反映一位视频平台涉众的主观体验，scope=provided_material，不代表需求穷尽。",
        "T028 含识别编码异常“24Â h”，提取如实保留原文，24小时等待期据“24 ... after a streaming account is set up”理解，建议核对原件。",
        "访谈大量为工作流演示（T024/T026/T032/T038）；检索/上传/订阅/播放等操作细节作为选定方式或条件随相应目标保留，不单独建操作目标。",
        "T004（主要用户为观众与主播）与 T010（大公司托管并管理平台）为事实背景，无达到/维持/避免/改善的结果意图，未建目标。",
    ],
)
(WORK / "extraction.json").write_text(
    json.dumps(extraction, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

print("raw candidates:", len(raw_candidates))
print("final goals:", len(goals))
print("extraction sha256:", hashlib.sha256((WORK / "extraction.json").read_bytes()).hexdigest())
