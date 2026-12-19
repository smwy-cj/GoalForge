# -*- coding: utf-8 -*-
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
tpl = json.loads((BASE / "judgments-template.json").read_text(encoding="utf-8"))
ext = json.loads((BASE / "extraction.json").read_text(encoding="utf-8"))
goals = {g["candidate_id"]: g for g in ext["candidates"]}

J = {
    "G001": dict(
        label="direct",
        rationale="原句直接要求“we'll have to make sure that a some viewers can't see certain things”，上文指明这类内容是不适合所有观众观看的内容，且属于监管/合规约束；目标与原文主体、对象、强度一致。",
        supported_parts=["必须确保部分观众看不到某些内容", "对象为不适合所有观众观看的内容（上文限定）", "属于合规约束"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S007 原句：we'll have to make sure... certain things", "回查上文：types of content that's not suitable for all viewers"],
    ),
    "G002": dict(
        label="direct",
        rationale="原句“there's some sorts of content that streamers should not be allowed to share with anybody”直接要求禁止主播分享特定内容，并以 explicit language 为例；目标保留禁止主体、禁止对象与示例。",
        supported_parts=["禁止主播向任何人分享特定类型的内容", "示例为含露骨语言的内容"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S007 原句：streamers should not be allowed to share with anybody", "核对后续示例：things with explicit language, for instance"],
    ),
    "G003": dict(
        label="direct",
        rationale="原句称“it's essential to be able to try to get a specific type of video or content by searching via text, or perhaps by filters of some sort”，直接支持观众通过文本搜索或筛选器获取特定内容；or/perhaps 的可选与弱化语气保留在语境中。",
        supported_parts=["获取特定类型的视频或内容", "方式为文本搜索或筛选器", "被评价为 essential"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，核对主体为 viewer、方式为 text search 或 filters"],
    ),
    "G004": dict(
        label="direct",
        rationale="原文提出“secondly, to be able to search visually... see a large volume of different options and click through it”，并说明以缩略图加描述（Creator、actors 等）呈现；目标完整承接视觉化搜索/浏览与信息限定。",
        supported_parts=["视觉化搜索与浏览大量选项", "点击切换查看", "缩略图带描述（创作者、出演者等）"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，核对 search visually、large volume、click through、thumbnail、description(Creator, actors)"],
    ),
    "G005": dict(
        label="direct",
        rationale="原句“I would want to see some option where I could go and create to upload a video or start a stream”直接表达上传视频的愿望；or 连接两项独立创建形式，本目标承接上传视频一项。",
        supported_parts=["上传者为 streamer/uploading person", "可上传视频"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，按并列结构拆出 upload a video"],
    ),
    "G006": dict(
        label="direct",
        rationale="同一原句“upload a video or start a stream”直接表达开始直播的愿望；与上传视频并列且后续 T028 单独走查 go live 流程。",
        supported_parts=["主播可开始直播"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，按并列结构拆出 start a stream", "对照 S029：go live 为独立流程"],
    ),
    "G007": dict(
        label="direct",
        rationale="原句“Take that video, put some sort of description in”直接表达为所上传视频添加描述；目标保留“上传视频时”的对象限定。",
        supported_parts=["对象为上传的视频", "可添加描述"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，核对 that video 指已选择上传的视频"],
    ),
    "G008": dict(
        label="direct",
        rationale="原句“add, perhaps a transcript captions of the like”表达可添加转录文本或字幕；perhaps 为弱化语气而非否定，目标以“可以”保留非强制强度并注明未严格区分二者。",
        supported_parts=["上传视频时可添加转录文本或字幕"],
        unsupported_parts=[], assumptions=["transcript captions 合并理解为转录文本/字幕类补充信息"],
        reasoning_steps=["定位 S013 原句，核对 perhaps 的语气强度", "回查同一列举中的 put some sort of description in"],
    ),
    "G009": dict(
        label="direct",
        rationale="原句“I think would be very useful... would be to edit those. So I can add sound effects. Trim crop”直接提出编辑视频及示例；目标保留示例与“very useful”的建议强度（见语境）。",
        supported_parts=["上传后可编辑视频", "示例包括添加音效、trim、crop"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S013 原句，核对编辑对象 those 指向视频", "保留示例与非强制强度"],
    ),
    "G010": dict(
        label="direct",
        rationale="原句“I want to be able to search, using vague criteria, but that should still get me meaningful results”直接表达模糊条件搜索仍应得到有意义结果；目标与原文一致。",
        supported_parts=["使用模糊条件搜索", "仍得到有意义的结果"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S015 原句，核对 vague criteria 与 meaningful results"],
    ),
    "G011": dict(
        label="direct",
        rationale="原句“I want a seamless stream of buffered data”与“I don't want it to freeze constantly”正反两面说明无缝缓冲传输、避免持续卡顿的播放质量要求；目标合并同一结果的正反表述。",
        supported_parts=["以无缝缓冲流方式传输", "播放不持续卡顿或冻结"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S015 原句，核对 seamless stream of buffered data 与 freeze constantly", "回查 I need to receive that content... in a reasonable way"],
    ),
    "G012": dict(
        label="direct",
        rationale="原句“I want to gain information... I want to have a quick search. Give me some information as to what I'm trying to get”，上下文说明使用场景为娱乐与教育；目标保留快速搜索获取信息及用途。",
        supported_parts=["通过快速搜索获取所需信息", "用途限定为娱乐或教育"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S017 原句，回查上文 entertainment purposes and for education purposes"],
    ),
    "G013": dict(
        label="inferred",
        rationale="原文以创作者上传时的潜在技术障碍提出“making sure their formats are compatible with the system”，没有直接要求句，但正面支持“上传格式需与系统兼容”这一期望；故标 inferred。",
        supported_parts=["上传情境下需要关注视频格式与系统兼容"],
        unsupported_parts=[], assumptions=["该潜在障碍被理解为平台应支持兼容格式上传"],
        reasoning_steps=["定位 S019 原句上下文：创作者已有视频想上传，可能有技术障碍", "由障碍排除推出兼容性目标"],
    ),
    "G014": dict(
        label="inferred",
        rationale="原文把“making sure there's no length requirements”列为上传潜在障碍之一，推断期望上传不受时长要求阻碍；原文无任何阈值，目标未编造数值，仅保守保留“不因时长要求受阻”。",
        supported_parts=["上传时需确认不存在时长要求方面的障碍"],
        unsupported_parts=[], assumptions=["no length requirements 按字面理解为不存在时长限制障碍"],
        reasoning_steps=["定位 S019 原句", "保留障碍语义，避免添加阈值或明确上限"],
    ),
    "G015": dict(
        label="inferred",
        rationale="原文“How do they actually publish that to the web? Is that a simple process?”是疑问句，未直接陈述要求，但表达对发布复杂度的正面关切，可推断期望发布流程简单；故标 inferred。",
        supported_parts=["发布环节被关注是否简单"],
        unsupported_parts=[], assumptions=["疑问句反映对简洁发布流程的期望"],
        reasoning_steps=["定位 S019 原句", "结合问题主题为单位创作者侧障碍", "推断期望发布流程简单"],
    ),
    "G016": dict(
        label="inferred",
        rationale="原文“Do they have to sit and wait for the whole video to be published or uploaded before publication”质疑发布是否必须等待完整上传，推断期望无需等待；疑问形式故标 inferred。",
        supported_parts=["发布不应要求等待整个视频上传完成"],
        unsupported_parts=[], assumptions=["疑问句被理解为排除等待障碍的期望"],
        reasoning_steps=["定位 S019 原句", "对照上文 publication 与 upload 的先后关系", "推断无需等待完整上传即可发布"],
    ),
    "G017": dict(
        label="direct",
        rationale="原句“there's an additional requirement here where streaming can only begin 24 h after a streaming account is set up”直接给出附加要求；前句“asked to give 24 h notice”与之互证。保留“24Â h”转写字符异常说明，含义为 24 小时。",
        supported_parts=["直播开始前需等待直播账号设置满 24 小时", "属于附加要求"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S029 原句，核对 24 h、account is set up、streaming can only begin", "核对前句 24 h notice 一致性"],
    ),
    "G018": dict(
        label="direct",
        rationale="原句“I think they have the capability to add things to their watch list”直接陈述观众可将内容加入观看列表；目标与能力陈述一致。该句是报告的能力而非个人愿望，已在 review_questions 提示业务确认。",
        supported_parts=["观众可添加内容到观看列表"],
        unsupported_parts=[], assumptions=["需求访谈语境下将报告的平台能力视为期望功能"],
        reasoning_steps=["定位 S031 原句，核对 capability、add things、watch list"],
    ),
    "G019": dict(
        label="direct",
        rationale="原句说明观众可到创作者账号点击 subscribe，并在 subscriptions tab 查看已订阅创作者的最新内容；目标保留订阅对象与集中查看最新内容的限定。",
        supported_parts=["订阅创作者", "在订阅区集中查看已订阅创作者的最新内容"],
        unsupported_parts=[], assumptions=["能力陈述在需求访谈语境下视为平台目标"],
        reasoning_steps=["定位 S031 原句：subscribe button、subscriptions tab、latest content from said creators"],
    ),
    "G020": dict(
        label="direct",
        rationale="原句“There is a premium tier which promises all content, no interruptions where you now get access without the aforementioned ads”直接说明高级订阅提供全部内容、无广告、不中断；目标与原文一致。",
        supported_parts=["存在高级订阅层级", "提供全部内容", "无广告干扰/观看不中断"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S033 原句，核对 premium tier、all content、no interruptions、without ads"],
    ),
    "G021": dict(
        label="direct",
        rationale="原句逐一列出个人月/年、家庭最多5人、学生1个月免费试用等方案，后句说明单选按钮选择后进入付款；目标保留所有方案限定与付款环节。",
        supported_parts=["个人可按月或按年付费", "家庭方案最多 5 名成员", "学生方案含 1 个月免费试用", "选择后进入付款"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S033 原句，核对各方案数量限定", "核对 radio buttons 选择与 payment prompt"],
    ),
    "G022": dict(
        label="direct",
        rationale="原文逐项描述播放器底部控件：播放/暂停、下一个推荐视频、静音/取消静音、音量滑块、时间显示、字幕开关、设置、全屏切换；目标汇总同一播放器的并列控制选项，未增删控件。",
        supported_parts=["播放/暂停", "下一个推荐视频", "静音/取消静音与音量调节", "已播放时间与总时长显示", "字幕开关", "设置", "全屏切换"],
        unsupported_parts=[], assumptions=[],
        reasoning_steps=["定位 S039 逐项核对控件描述", "将同一播放器的并列控件合并为一个控制选项目标"],
    ),
    "G023": dict(
        label="inferred",
        rationale="原文指出“these 10 icons... might not be so well known. They actually disappear when the video is playing. So someone would need to realize they need to move their mouse down to the bottom to find the buttons”，是可用性障碍描述，正面推断期望控件易于发现；未直接提出要求，故标 inferred。",
        supported_parts=["播放时控件消失", "不熟悉的用户可能不认识图标，需知道将鼠标移到下方才能找到按钮"],
        unsupported_parts=[], assumptions=["障碍描述被理解为对可发现性的改进期望"],
        reasoning_steps=["定位 S041 原句", "由障碍反推期望：控件易被不熟悉用户发现"],
    ),
    "G024": dict(
        label="inferred",
        rationale="原文称字幕可自动生成，但“not sure how accurate they always are, particularly for people who don't speak English as a 1st language”，是对字幕准确性的正面关切，推断期望字幕准确；未明确要求，故标 inferred。",
        supported_parts=["字幕可自动生成但准确度存疑", "尤其关注非英语母语者"],
        unsupported_parts=[], assumptions=["疑虑被理解为对字幕准确性的质量期望"],
        reasoning_steps=["定位 S041 原句", "由准确度疑虑推断字幕质量目标"],
    ),
    "G025": dict(
        label="inferred",
        rationale="原文“not sure if things like colors can be tweaked... colorblind viewers... but that could be grounds for some work”以不确定语气提出可能的工作方向，正面支持建议性的颜色调整无障碍目标；强度弱，目标已注“可”与建议语境。",
        supported_parts=["为色盲观众调整颜色属可能的工作方向"],
        unsupported_parts=[], assumptions=["could be grounds for some work 是建议而非承诺"],
        reasoning_steps=["定位 S041 原句", "保留不确定性与建议强度，不升格为硬性要求"],
    ),
}

judgments = tpl
for gid, v in J.items():
    v["target_statement"] = goals[gid]["statement"]
    judgments["judgments"][gid] = v

(BASE / "judgments.json").write_text(json.dumps(judgments, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("judgments:", len(judgments["judgments"]))
