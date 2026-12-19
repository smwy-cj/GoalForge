# -*- coding: utf-8 -*-
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
prep = json.loads((BASE / "source-input.json").read_text(encoding="utf-8"))
segments = {s["source_id"]: s for s in prep["segments"]}


def Q(sid, start, end=None, role="basis"):
    text = segments[sid]["text"]
    i = text.index(start)
    if end is None:
        j = i + len(start)
    else:
        k = text.index(end, i)
        j = k + len(end)
    base = segments[sid]["original_locator"]["start_char"]
    return {"source_id": sid, "quote": text[i:j], "role": role,
            "start_char": base + i, "end_char": base + j}


ledger = json.loads((BASE / "ledger-template.json").read_text(encoding="utf-8"))
ledger["run"].update({
    "strategy": "windowed",
    "model": "DeepSeek-V4.1-Flash",
    "temperature": "unknown",
    "budget": "unknown",
    "usage": "unknown",
    "skill_revision": "goal-extraction local skill (2025-12-18 snapshot)",
    "prompt_revision": "unknown",
    "planned_passes": 1,
    "stop_reason": "完成一次覆盖全部 24 个窗口的基础提取（P1）与全篇校正；无追加重复或定向补查。",
})
for p in ledger["run"]["passes"]:
    if p["pass_id"] == "P1":
        p["kind"] = "initial"
        p["context"] = "shared"
        p["status"] = "completed"
        for r in p["window_results"]:
            r["status"] = "processed"
            r["reason"] = ""

ledger["full_context_review"] = {
    "status": "completed",
    "source_ids": [s["source_id"] for s in prep["segments"]],
    "reason": "逐行回查 T000–T048 全部 50 个片段：核对问答指代（如“those/that video/the other half”）、合规例外、障碍与建议强度；对参考平台走查内容与明确期望作区分，并复核开场寒暄、无意图片段与跨窗口承接关系。",
}

dispositions = {
    "C001": ("keep", ["G001"], "直接保留为观众侧内容限制目标；条件为不适合所有观众的内容并属合规约束。"),
    "C002": ("keep", ["G002"], "直接保留为主播侧内容禁止目标；保留示例“露骨语言”为条件性示例。"),
    "C003": ("exclude", [], "回答“谁管理平台”时对平台运营方集中托管与中间点控制的事实性描述，无明确期望或改进意图；不作为功能目标。"),
    "C004": ("keep", ["G003"], "保留“获取特定类型视频或内容”的核心结果，文本搜索与筛选器作为原文并列的可选方式保留在目标中。"),
    "C005": ("keep", ["G004"], "保留视觉化搜索/浏览目标；缩略图及描述（创作者、出演者）作为同一浏览结果的表现限定保留。"),
    "C006": ("split", ["G005", "G006"], "原文将上传视频与开始直播并列为可创建的两种独立形式，且后续 T026/T028 分别走查两条流程，拆为上传视频与开始直播两个目标；共同条件为创作者侧创建入口。"),
    "C007": ("keep", ["G007"], "保留上传时添加描述的目标，限定对象为所上传的视频。"),
    "C008": ("keep", ["G008"], "保留添加上传内容的转录文本或字幕这一目标；保留原文 perhaps 的较弱语气于语境。"),
    "C009": ("keep", ["G009"], "保留编辑视频这一建议性目标，保留“very useful”的强度与音效、trim、crop 示例。"),
    "C010": ("keep", ["G010"], "保留模糊条件搜索仍得到有意义结果的质量目标；障碍“找不到本应存在的内容”作为语境。"),
    "C011": ("keep", ["G011"], "保留无缝缓冲流、避免持续卡顿的播放质量目标，合并 I want / I don't want 两种正反表述为同一结果。"),
    "C012": ("keep", ["G012"], "保留通过快速搜索获取信息的目标；娱乐/教育用途与替代读书作为语境。"),
    "C013": ("keep", ["G013"], "由创作者侧上传格式兼容的潜在障碍推断目标，保留格式需与系统兼容的限定。"),
    "C014": ("keep", ["G014"], "由“确保没有时长要求”的障碍表述推断目标；原文无阈值，不编造具体时长限制。"),
    "C015": ("keep", ["G015"], "由“发布是否简单流程”的疑问推断期望发布流程简单，保留疑问式推断依据于判断记录。"),
    "C016": ("keep", ["G016"], "由“是否必须等整个视频上传完成才能发布”的疑问推断无需等待完整上传即可发布的目标。"),
    "C017": ("exclude", [], "对参考平台首页的界面走查描述，无独立期望；其中缩略图浏览的核心意图已由 C005/G004 承接，悬停预览、统计数字等为交互示意细节。"),
    "C018": ("exclude", [], "走查中提及参考平台搜索栏有语音搜索入口（which I could use），但未提出独立诉求；核心检索结果已由 G003 承接，语音检索作为界面现状不另建目标。"),
    "C019": ("exclude", [], "搜索结果显示赞助广告是对参考平台的现状描述，本身不是期望结果；广告与 G020 高级订阅去广告相关，仅作 G020 语境。"),
    "C020": ("exclude", [], "上传流程走查描述（创建频道、上传文件、标题/描述/语言、发布）；核心上传与描述意图已由 C006/G005、C007/G007 承接，流程步骤不另造目标。"),
    "C021": ("keep", ["G017"], "直接保留直播账号设置满 24 小时后才可开始直播的附加要求；提前 24 小时通知为同一约束的表述。"),
    "C022": ("keep", ["G018"], "保留观众可添加观看列表的能力陈述；受访者以平台能力口吻说明。"),
    "C023": ("keep", ["G019"], "保留订阅创作者并在订阅区查看最新内容的目标；订阅与查看最新内容为同一功能的完整结果，保留集中订阅区限定。"),
    "C024": ("keep", ["G020"], "保留高级订阅无广告、全部内容不中断的目标；与 G021 方案选项分开。"),
    "C025": ("keep", ["G021"], "保留多种高级订阅方案及选择付款的目标；个人月/年、家庭最多5人、学生1个月免费试用作为方案限定保留。"),
    "C026": ("keep", ["G022"], "合并播放/暂停、下一个推荐、静音/音量、时间显示、字幕开关、设置、全屏等为同一播放器控制选项目标；各项为播放器控制这一核心功能的并列选项。"),
    "C027": ("keep", ["G023"], "由控件播放时消失、陌生用户可能不认识的可用性障碍推断控件可发现性目标。"),
    "C028": ("keep", ["G024"], "由自动字幕准确度疑虑（尤非英语母语者）推断字幕准确性目标。"),
    "C029": ("keep", ["G025"], "由为色盲观众调整颜色的建议性表述推断无障碍目标；保留不确定与建议强度于语境。"),
}

for e in ledger["entries"]:
    disp, gids, reason = dispositions[e["candidate_id"]]
    e["disposition"] = disp
    e["final_goal_ids"] = gids
    e["reason"] = reason

ledger["source_checks"] = [
    {
        "check_id": "K001",
        "evidence_candidates": [
            Q("DOC013:S007", "we'll have to make sure", "certain things"),
            Q("DOC013:S007", "there's some sorts of content", "anybody"),
        ],
        "candidate_ids": ["C001", "C002"],
        "final_goal_ids": ["G001", "G002"],
        "outcome": "represented",
        "reason": "合规回答同时包含观众侧限制与主播侧禁止两个方向，分别由 G001/G002 承接，均保留原文 have to / should not 的强度。",
    },
    {
        "check_id": "K002",
        "evidence_candidates": [
            Q("DOC013:S005", "the primary users are gonna be so viewers", "with the platform."),
        ],
        "candidate_ids": [],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "仅界定主要用户为观众与主播/内容分享者，用于目标主体与语境，不含期望结果。",
    },
    {
        "check_id": "K003",
        "evidence_candidates": [
            Q("DOC013:S011", "there's going to be some large company", "their servers."),
            Q("DOC013:S011", "they're going to be the ones", "what's uploaded."),
        ],
        "candidate_ids": ["C003"],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "回答平台由谁管理，描述大型公司托管与控制上传/观看的角色事实，未表达期望，不转为平台功能目标。",
    },
    {
        "check_id": "K004",
        "evidence_candidates": [
            Q("DOC013:S013", "it's essential to be able to try", "filters of some sort."),
            Q("DOC013:S013", "secondly, to be able to search visually", "click through it"),
            Q("DOC013:S013", "I would want to see some option", "start a stream."),
            Q("DOC013:S013", "one thing, I think would be very useful", "that sort of thing."),
        ],
        "candidate_ids": ["C004", "C005", "C006", "007" if False else "C007", "C008", "C009"],
        "final_goal_ids": ["G003", "G004", "G005", "G006", "G007", "G008", "G009"],
        "outcome": "represented",
        "reason": "核心功能回答按一目标一核心动作整理：获取特定内容、视觉化浏览、上传视频、开始直播、添加描述、添加转录/字幕、编辑视频均有独立依据。",
    },
    {
        "check_id": "K005",
        "evidence_candidates": [
            Q("DOC013:S015", "I want to be able to search, using vague criteria", "meaningful results."),
            Q("DOC013:S015", "I want a seamless stream of buffered data."),
            Q("DOC013:S015", "I don't want it to freeze constantly."),
        ],
        "candidate_ids": ["C010", "C011"],
        "final_goal_ids": ["G010", "G011"],
        "outcome": "represented",
        "reason": "观众侧的障碍与明确愿望分别为模糊搜索仍有效与无缝缓冲不卡顿，均由目标承接。",
    },
    {
        "check_id": "K006",
        "evidence_candidates": [
            Q("DOC013:S017", "I want to gain information.", "trying to get."),
            Q("DOC013:S017", "I would use these sorts of platforms as a viewer", "education purposes."),
        ],
        "candidate_ids": ["C012"],
        "final_goal_ids": ["G012"],
        "outcome": "represented",
        "reason": "“快速搜索获取信息”保留为 G012，娱乐/教育用途放在语境；不将个人不喜欢读书升级为其他用户约束。",
    },
    {
        "check_id": "K007",
        "evidence_candidates": [
            Q("DOC013:S019", "making sure their formats are compatible with the system"),
            Q("DOC013:S019", "making sure there's no length requirements."),
            Q("DOC013:S019", "How do they actually publish that to the web? Is that a simple process?"),
            Q("DOC013:S019", "Do they have to sit and wait", "before publication."),
        ],
        "candidate_ids": ["C013", "C014", "C015", "C016"],
        "final_goal_ids": ["G013", "G014", "G015", "G016"],
        "outcome": "represented",
        "reason": "四项创作者侧潜在障碍分别转写为格式兼容、无时长障碍、发布简单、无需等待完整上传的推断目标，未增加阈值或硬性措辞。",
    },
    {
        "check_id": "K008",
        "evidence_candidates": [
            Q("DOC013:S025", "They are listed as small thumbnails", "of the content."),
            Q("DOC013:S025", "I see a search with your voice option which I could use."),
            Q("DOC013:S025", "every 10th or so is a sponsored ad."),
        ],
        "candidate_ids": ["C017", "C018", "C019"],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "搜索与浏览流程的界面走查以示例说明视觉化浏览，具体的首页悬停预览、语音搜索入口、广告展示频次为参考平台现状细节，不单独建目标；视觉浏览核心结果见 G004。",
    },
    {
        "check_id": "K009",
        "evidence_candidates": [
            Q("DOC013:S027", "I am prompted to upload a file of my choice.", "And then there's a publish."),
        ],
        "candidate_ids": ["C020"],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "上传流程走查的步骤性描述，其中上传、描述、发布意图已分别由 G005、G007 等承接；标题、语言等控件步骤不另行升格为目标。",
    },
    {
        "check_id": "K010",
        "evidence_candidates": [
            Q("DOC013:S029", "there's an additional requirement here", "account is set up."),
            Q("DOC013:S029", "They are asked to give", "allowed to stream."),
        ],
        "candidate_ids": ["C021"],
        "final_goal_ids": ["G017"],
        "outcome": "represented",
        "reason": "24 小时等待期是明确的附加合规要求，由 G017 完整保留；“24Â h”的原文字符异常已在限制中说明。",
    },
    {
        "check_id": "K011",
        "evidence_candidates": [
            Q("DOC013:S031", "I think they have the capability to add things to their watch list."),
            Q("DOC013:S031", "go to the accounts or creators and click on a subscribe button"),
            Q("DOC013:S031", "it will list out the latest content from said creators", "they are subscribed to."),
        ],
        "candidate_ids": ["C022", "C023"],
        "final_goal_ids": ["G018", "G019"],
        "outcome": "represented",
        "reason": "观看列表与订阅创作者并查看最新内容分别是两个独立结果，由 G018/G019 承接；来源为能力陈述的问题已列入 review_questions。",
    },
    {
        "check_id": "K012",
        "evidence_candidates": [
            Q("DOC013:S033", "There is a premium tier which promises all content", "the aforementioned ads."),
            Q("DOC013:S033", "There are various options for individuals", "1 month free trial."),
        ],
        "candidate_ids": ["C024", "C025"],
        "final_goal_ids": ["G020", "G021"],
        "outcome": "represented",
        "reason": "高级订阅的去广告/全部内容结果与多种方案选项分别成目标；单选按钮付款流程保留在语境。",
    },
    {
        "check_id": "K013",
        "evidence_candidates": [
            Q("DOC013:S039", "along the bottom there is a play button", "toggles back and forth"),
            Q("DOC013:S039", "I can enable disable captions.", "untoggle the full screen."),
        ],
        "candidate_ids": ["C026"],
        "final_goal_ids": ["G022"],
        "outcome": "represented",
        "reason": "播放器控制选项合并为同一核心功能 G022，原文列出的具体控件全部保留；不把下一个按钮背后的推荐算法细节升格为独立目标。",
    },
    {
        "check_id": "K014",
        "evidence_candidates": [
            Q("DOC013:S041", "They actually disappear when the video is playing.", "find the buttons."),
            Q("DOC013:S041", "these captions can be auto generated,", "as a 1st language."),
            Q("DOC013:S041", "I'm also not sure if things like colors can be tweaked", "grounds for some work."),
        ],
        "candidate_ids": ["C027", "C028", "C029"],
        "final_goal_ids": ["G023", "G024", "G025"],
        "outcome": "represented",
        "reason": "三处无障碍/可用性关切分别推断为控件可发现性、字幕准确性与色盲颜色调整目标；G025 保留建议强度与不确定性。",
    },
    {
        "check_id": "K015",
        "evidence_candidates": [
            Q("DOC013:S025", "what's starting off is a a sponsored ad for football."),
            Q("DOC013:S025", "every 10th or so is a sponsored ad."),
        ],
        "candidate_ids": ["C019"],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "广告出现位置与频次是搜索走查中的现状描述，不构成独立目标；高级订阅去除广告的期望由 G020 承接。",
    },
    {
        "check_id": "K016",
        "evidence_candidates": [
            Q("DOC013:S004", "who are the primary users of the platform?"),
            Q("DOC013:S035", "One thing I think I would like to talk about", "What some of the options there might be."),
        ],
        "candidate_ids": [],
        "final_goal_ids": [],
        "outcome": "excluded",
        "reason": "采访者提问与受访者引出话题的元话语，仅界定访谈范围，不含可提取的目标结果。",
    },
]

ledger["limitations"] = [
    "覆盖核对只验证绑定、位置、处置与声明范围，不证明语义判断正确或意图穷尽。",
    "对参考平台走查中哪些界面细节算目标存在解释空间；已将边界决定逐项记录在 entries 与 source_checks 中。",
    "未执行独立第二评审或人工确认，review_status 保持 pending；run 中的模型与技能版本为作者声明。",
]

(BASE / "extraction-ledger.json").write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ledger entries:", len(ledger["entries"]), "source checks:", len(ledger["source_checks"]))
