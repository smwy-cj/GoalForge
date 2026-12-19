import json
from pathlib import Path

WORK = Path(__file__).resolve().parent
ledger = json.loads((WORK / "extraction-ledger-template.json").read_text(encoding="utf-8"))
prepared = json.loads((WORK / "prepared/source-input.json").read_text(encoding="utf-8"))
windows = json.loads((WORK / "prepared/source-windows.json").read_text(encoding="utf-8"))["windows"]
segs = {s["source_id"]: s for s in prepared["segments"]}


def ev(sid, quote, role="basis"):
    seg = segs[sid]
    idx = seg["text"].find(quote)
    if idx < 0:
        raise ValueError(f"quote not found in {sid}: {quote!r}")
    start = seg["original_locator"]["start_char"] + idx
    return dict(source_id=sid, quote=quote, role=role,
                start_char=start, end_char=start + len(quote))


wids = [w["window_id"] for w in windows]
all_sids = [s["source_id"] for s in prepared["segments"]]

ledger["run"] = dict(
    strategy="windowed", model="current assistant (Claude)", temperature="unknown",
    budget="unknown", usage="unknown", skill_revision="goal-extraction",
    prompt_revision="goal-extraction SKILL.md default", planned_passes=1,
    stop_reason="单次基础逐窗捕获已完成；全篇校正将语音搜索并入搜索目标、创建视频操作细节并入上传目标，并把从障碍/建议推断的目标与直接表达的目标分开，未发现需要定向补查的新意图。",
    passes=[dict(pass_id="P1-initial", kind="initial", context="shared", status="completed",
                 window_results=[dict(window_id=w, status="processed", reason="") for w in wids])],
)

ledger["full_context_review"] = dict(
    status="completed", source_ids=all_sids,
    reason="回到全篇逐轮核对：T006 为合规/内容限制目标；T012 为核心 viewers/streamers 功能目标；T014 的模糊搜索与流畅缓冲、T016 的快速获取信息为观众侧结果意图；T018 的上传格式/发布等待顾虑、T040 的控件可发现性/字幕准确性/色盲颜色适配分别作为推断改善目标保留；T024 语音搜索并入 G003，T026 创建视频操作细节并入 G010；T030 观看列表与订阅、T032 高级订阅方案、T038 播放控制均为独立结果；T004 用户角色与 T010 平台管理者为事实背景予以排除；T028 的 24 小时等待为合规要求保留。问答与演示轮次中的操作步骤作为选定方式或条件随目标保留，不另建目标。",
)

DISPOSITIONS = {
 "C001": ("keep", ["G001"], "限制部分观众查看不适宜内容，是与主播侧禁止分享不同的合规结果，独立保留。"),
 "C002": ("keep", ["G002"], "从主播侧禁止分享特定内容，主体与 G001 不同，独立保留。"),
 "C003": ("keep", ["G003"], "文本/筛选搜索这一核心结果；语音搜索作为同一搜索目标的选定方式并入，见 C013。"),
 "C004": ("keep", ["G004"], "视觉浏览大量缩略图选项并点击，与文本搜索是不同结果，独立保留。"),
 "C005": ("keep", ["G010"], "上传视频/开启直播的核心结果；创建账号与填写信息的细节一并保留在该目标中。"),
 "C006": ("keep", ["G011"], "为视频添加描述与字幕，是区别于上传与编辑的独立结果。"),
 "C007": ("keep", ["G012"], "编辑视频（音效/裁剪/剪切）为独立结果。"),
 "C008": ("keep", ["G005"], "模糊条件仍得有意义结果为明确表达的改善结果，独立保留。"),
 "C009": ("keep", ["G007"], "流畅缓冲、不冻结为避免型质量目标，独立保留。"),
 "C010": ("keep", ["G006"], "快速搜索获取信息用于娱乐/教育，与找特定视频的结果不同，独立保留。"),
 "C011": ("keep", ["G013"], "由上传技术障碍推断的改善目标，保留推断来源并列入待确认问题。"),
 "C012": ("keep", ["G014"], "由发布流程顾虑推断的改善目标，保留推断来源并列入待确认问题。"),
 "C013": ("merge", ["G003"], "语音搜索是与文本/筛选并列的搜索选定方式，非独立结果，并入 G003 作为方式。"),
 "C014": ("merge", ["G010"], "创建账号/填写标题描述语言/发布属于上传视频的操作细节，随 G010 保留，不单独建操作目标。"),
 "C015": ("keep", ["G015"], "直播账号设置后 24 小时等待期是明确陈述的安全合规要求，独立保留。"),
 "C016": ("keep", ["G008"], "加入观看列表为独立的内容管理结果。"),
 "C017": ("keep", ["G009"], "关注/订阅创作者并在订阅标签查看最新内容围绕同一订阅对象，保留为完整目标。"),
 "C018": ("keep", ["G016"], "付费获得无广告无中断内容为独立结果。"),
 "C019": ("keep", ["G017"], "多种订阅方案与支付方式区别于无广告访问本身，独立保留。"),
 "C020": ("keep", ["G018"], "播放器各项控制围绕同一播放对象，保留为完整目标。"),
 "C021": ("keep", ["G019"], "由控件隐藏/图标困惑推断的可用性改善目标，列入待确认。"),
 "C022": ("keep", ["G020"], "由字幕准确性顾虑推断的无障碍改善目标，列入待确认。"),
 "C023": ("keep", ["G021"], "由色盲颜色建议推断的改善目标，保留建议强度并列入待确认。"),
}

ledger["entries"] = [dict(candidate_id=cid, disposition=d, final_goal_ids=g, reason=r)
                     for cid, (d, g, r) in DISPOSITIONS.items()]

ledger["source_checks"] = [
 dict(check_id="SC001",
      evidence_candidates=[ev("DOC013:T012", "it's essential to be able to try to get a specific type of video or content by searching via text, or perhaps by filters of some sort")],
      candidate_ids=["C003", "C004", "C005"], final_goal_ids=["G003", "G004", "G010"],
      outcome="represented",
      reason="T012 同段分别表达文本/筛选搜索、视觉浏览、上传/开播三项独立结果，已由 G003、G004、G010 分别承接，未按一句话压成单目标。"),
 dict(check_id="SC002",
      evidence_candidates=[ev("DOC013:T014", "I want to be able to search, using vague criteria, but that should still get me meaningful results"),
                           ev("DOC013:T014", "I don't want it to freeze constantly. I want a seamless stream of buffered data")],
      candidate_ids=["C008", "C009"], final_goal_ids=["G005", "G007"], outcome="represented",
      reason="T014 的搜索相关障碍与播放流畅性障碍是两种不同结果，分别由 G005 与 G007 承接，未合并为单一搜索目标。"),
 dict(check_id="SC003",
      evidence_candidates=[ev("DOC013:T018", "Do they have to sit and wait for the whole video to be published or uploaded before publication")],
      candidate_ids=["C012"], final_goal_ids=["G014"], outcome="represented",
      reason="以问句形式提出的发布等待顾虑在 G014 中以推断目标保留，并标记采纳待确认，未当作已证明的功能要求。"),
 dict(check_id="SC004",
      evidence_candidates=[ev("DOC013:T040", "if someone unfamiliar were to arrive and see these 10 icons, they might not be so well known"),
                           ev("DOC013:T040", "these captions can be auto generated, but I'm not sure how accurate they always are, particularly for people who don't speak English as a 1st language"),
                           ev("DOC013:T040", "I'm also not sure if things like colors can be tweaked for, say. colorblind viewers")],
      candidate_ids=["C021", "C022", "C023"], final_goal_ids=["G019", "G020", "G021"], outcome="represented",
      reason="T040 依次提出控件可发现性、字幕准确性、色盲颜色适配三项无障碍/可用性顾虑，分别由 G019、G020、G021 承接，保留建议强度与推断来源。"),
 dict(check_id="SC005",
      evidence_candidates=[ev("DOC013:T004", "the primary users are gonna be so viewers"),
                           ev("DOC013:T010", "there's going to be some large company that's going to host all of these videos on their servers")],
      candidate_ids=[], final_goal_ids=[], outcome="excluded",
      reason="T004 的主要用户角色与 T010 的平台托管管理者均为事实背景陈述，无结果意图，未建原始候选，也未映射到最终目标。"),
]

ledger["limitations"] = [
 "原始候选冻结保留，合并与排除均在本账本记录；覆盖检查仅验证结构、绑定与处置声明，不证明语义完整。",
 "G013、G014、G019、G020、G021 为推断目标，已列入 review_questions，需人工确认后才可作为成立精化的前提。",
]

(WORK / "extraction-ledger.json").write_text(
    json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("entries:", len(ledger["entries"]), "source_checks:", len(ledger["source_checks"]))
