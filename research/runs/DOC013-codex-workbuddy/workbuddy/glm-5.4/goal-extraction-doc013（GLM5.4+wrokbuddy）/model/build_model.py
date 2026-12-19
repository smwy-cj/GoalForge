"""DOC013 KAOS modeling authoring (assistant-maintained; no model calls).

Stages: decisions | presentation
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build  # noqa: E402  (reuse the exact-quote slicer bound to the prepared source)

W = HERE.parent / "work"
ev = build.ev


def rel(rid, src, dst, kind, status, conditions, assumptions, rationale, quotes):
    return dict(relation_id=rid, source_id=src, target_id=dst, type=kind, status=status, conditions=conditions,
                assumptions=assumptions, rationale=rationale, evidence_ids=[], evidence_quotes=quotes)


RELATIONS = [
    rel("R001", "G005", "G013", "operationalization", "supported", ["观看者为娱乐或教育而查找信息时"], [],
        "涉众希望不读整本书，而是通过快速搜索直接得到想了解的信息；文本或筛选搜索是其中被明确提到的查找方式。该联系不表示搜索本身足以获得信息（还需能观看找到的内容）。",
        [ev("T016", "So I don't wanna read a book.", "what I'm trying to get.")]),
    rel("R002", "G011", "G005", "contribution", "supported", ["观看者只能给出模糊条件时"], [],
        "涉众把“找不到要找的内容”列为搜索障碍，并希望模糊条件也能得到有意义结果；这有助于但不足以单独证明能找到特定类型的内容。",
        [ev("T014", "I think some simple obstacles might be not finding", "meaningful results.")]),
    rel("R003", "G014", "G007", "contribution", "supported", ["上传一段已经做好的视频时"], [],
        "涉众把格式是否与系统兼容列为上传已有视频时可能出现的技术问题；格式兼容有助于完成上传，但不保证上传成功。",
        [ev("T018", "so there might be some technical complications there", "compatible with the system")]),
    rel("R004", "G007", "G015", "precedes", "supported", [], [],
        "涉众演示的流程是先选择文件上传、填写信息，之后才出现发布；回答主播侧障碍时也说“Once it actually starts to get uploaded. How do they actually publish”。顺序不表示上传必然导致发布。",
        [ev("T026", "I am prompted to upload a file of my choice."), ev("T026", "And then there's a publish."),
         ev("T018", "Once it actually starts to get uploaded.", "publish that to the web?")]),
    rel("R005", "G018", "G019", "precedes", "supported", [], [],
        "涉众描述先点击订阅按钮，之后才能在订阅标签页查看所订阅创作者的最新内容。",
        [ev("T030", "click on a subscribe button, at which point they can access.", "known as the subscriptions tab")]),
    rel("R006", "G022", "G020", "precedes", "supported", [], ["选定方案并完成付款后才成为高级订阅用户"],
        "涉众描述在高级订阅页面选择方案并按提示付款，高级方案承诺的内容与免广告权益属于订阅后的状态；原文未逐字说明权益生效时点，按订阅流程的先后记录。",
        [ev("T032", "These are each done via radio buttons", "prompted for payment."),
         ev("T032", "There is a premium tier which promises all content", "the aforementioned ads.")]),
    rel("R007", "G021", "G022", "contribution", "supported", [], [],
        "涉众先列出个人、家庭、学生等方案，再说这些方案各由单选按钮选择其一；提供的方案是选择与付款的前提条件，对用户完成选择有帮助。",
        [ev("T032", "There are various options for individuals", "where you can choose one of these.")]),
    rel("R008", "G024", "G023", "contribution", "supported", ["观看者不熟悉播放器界面时"], [],
        "涉众指出不熟悉的人面对约十个图标可能认不出来，按钮还会在播放时消失；按钮易于发现和辨认有助于观看者使用播放控制，但不保证能完成控制。",
        [ev("T040", "But if someone unfamiliar were to arrive and see these 10 icons", "move their mouse down to the bottom to find the buttons.")]),
    rel("R009", "G025", "G023", "contribution", "proposed", [], [],
        "字幕开关是播放器控制之一，字幕准确有助于该控制对观看者有用；原文没有把字幕准确性与播放控制直接相连，待确认。",
        [ev("T040", "I'm seeing that these captions can be auto generated", "English as a 1st language.")]),
    rel("R010", "G026", "G023", "contribution", "proposed", ["观看者为色盲观众时"], [],
        "涉众提出播放器颜色或许可为色盲观看者调整；若可行，有助于这部分观看者使用播放器，但原文未说明与播放控制的关系，且仅为建议。",
        [ev("T040", "I'm also not sure if things like colors can be tweaked", "colorblind viewers,")]),
    rel("R011", "G003", "G002", "operationalization", "proposed", [], [],
        "托管公司对上传内容的管理与控制可以作为阻止主播分享不当内容的手段；原文没有明说两者关联（涉众只在 T028 把 24 小时要求与合规问题相联系），待确认。",
        [ev("T010", "they're going to be the ones who get to manage and control what's uploaded."),
         ev("T006", "there's some sorts of content that streamers should not be allowed", "share with anybody")]),
    rel("R012", "G004", "G001", "operationalization", "proposed", [], [],
        "托管公司对可被观看或下载内容的控制可以作为使某些观看者看不到特定内容的手段；原文没有明说两者关联，待确认。",
        [ev("T010", "So they get to control that middle point."),
         ev("T006", "so we'll have to make sure that a some viewers can't see certain things")]),
]

CHK_SRC = "source"


def chk(kind, origin, scenario, outcome, rationale, evidence=()):
    item = dict(kind=kind, origin=origin, scenario=scenario, outcome=outcome, rationale=rationale)
    if origin == CHK_SRC:
        item["evidence_ids"] = list(evidence)
    return item


GROUPS = [
    dict(group_id="GR001", parent_id="G027", child_ids=["G005", "G006"], kind="and", status="supported", completeness="complete",
         rationale="涉众在回答平台必备功能时，为观看者列出两项能力：按文本或筛选找到特定类型的内容，以及可视化浏览大量选项。两者合在一起覆盖“知道自己想看什么”和“浏览挑选”两种选择方式，共同实现从各类内容中选择要观看的内容；缺任一项时，对应的选择方式无法完成。",
         assumptions=["“选择要观看的内容”指找到并选定内容，不包含随后观看视频本身", "受内容限制影响的观看者在可见范围内选择"],
         evidence_ids=[],
         evidence_quotes=[ev("T004", "the primary users are gonna be so viewers.", "watch videos and the like"),
                          ev("T012", "as a viewer first", "click through it")],
         relation_ids=[],
         checks=[
             chk("normal", CHK_SRC, "观看者想看某一类内容（如科幻、直播体育）：用文本或筛选找到并选定，或可视化浏览该类选项后点击查看。", "supports",
                 "两种路径都能让观看者从各类内容中选定要观看的内容。", ["K0001", "K0002"]),
             chk("normal", "analysis_assumption", "观看者事先没有明确想看的内容：通过可视化浏览大量选项来挑选。", "supports", "由 G006 覆盖，父目标仍可达成。"),
             chk("exception", "analysis_assumption", "移除 G006，仅保留搜索：事先没有明确目标的观看者只能靠猜测关键词，难以完成挑选。", "supports", "说明 G006 是共同满足所必需的成员。"),
             chk("exception", "analysis_assumption", "移除 G005，仅保留浏览：想找特定类型内容的观看者需逐页翻找。", "supports", "说明 G005 是共同满足所必需的成员。"),
             chk("exception", "analysis_assumption", "G005、G006 均满足，但观看者仍无法选定内容：未发现此类情形；选定后能否顺利观看属于其他目标（G012、G023）的范围。", "supports", "父目标范围限于选择内容，未出现子目标全部满足而父目标失败的情形。"),
         ]),
    dict(group_id="GR002", parent_id="G028", child_ids=["G007", "G008"], kind="and", status="supported", completeness="complete",
         rationale="涉众希望主播一侧有上传视频或开始直播的选项，两者分别对应分享已制作好的视频和实时分享内容，合在一起使主播能向平台分享内容。",
         assumptions=["“分享内容”包括上传已制作的视频和直播两种形式", "开始直播需满足直播账户建立 24 小时后的限制"],
         evidence_ids=[],
         evidence_quotes=[ev("T004", "and then perhaps streamers", "content with the platform."),
                          ev("T012", "I would want to see some option where I could go and create", "or start a stream.")],
         relation_ids=[],
         checks=[
             chk("normal", CHK_SRC, "主播已有做好的视频：通过上传视频把内容分享到平台。", "supports", "G007 覆盖该情形。", ["K0003", "K0004"]),
             chk("normal", "analysis_assumption", "主播希望实时分享内容：在满足账户与 24 小时限制后开始直播。", "supports", "G008 覆盖该情形。"),
             chk("exception", "analysis_assumption", "移除 G008：需要实时分享的主播只能事后上传录像，无法按其意图分享。", "supports", "说明 G008 是共同满足所必需的成员。"),
             chk("exception", "analysis_assumption", "G007、G008 均满足，但主播仍无法分享内容：未发现；格式不兼容或发布困难时相应的子目标本身未达成，不构成反例。", "supports", "未出现子目标全部满足而父目标失败的情形。"),
         ]),
    dict(group_id="GR003", parent_id="G001", child_ids=["G004"], kind="and", status="proposed", completeness="partial",
         rationale="托管公司控制可被观看的内容，可能是不适合内容对某些观看者不可见的实现方式；但原文没有说明这一关联，也未说明哪些内容对哪些观看者不适合。",
         assumptions=[],
         evidence_ids=[],
         evidence_quotes=[ev("T006", "so we'll have to make sure that a some viewers can't see certain things")],
         relation_ids=["R012"],
         checks=[
             chk("normal", "analysis_assumption", "某类内容被认定不适合某类观看者，托管公司对其观看加以控制。", "supports", "控制观看可以作为限制手段。"),
             chk("exception", "analysis_assumption", "托管公司具备观看控制能力，但没有任何规则说明哪些内容对哪些观看者不适合。", "counterexample", "仅有控制能力时，某些观看者仍可能看到不适合的内容，父目标不成立。"),
         ]),
    dict(group_id="GR004", parent_id="G002", child_ids=["G003"], kind="and", status="proposed", completeness="partial",
         rationale="托管公司管理并控制上传内容，可能是阻止主播分享不当内容的实现方式；但原文没有说明这一关联，也未说明哪些内容属于不得分享的内容。",
         assumptions=[],
         evidence_ids=[],
         evidence_quotes=[ev("T006", "there's some sorts of content that streamers should not be allowed", "share with anybody")],
         relation_ids=["R011"],
         checks=[
             chk("normal", "analysis_assumption", "某类内容被认定不得分享，托管公司在上传环节加以拦截。", "supports", "控制上传可以作为阻止手段。"),
             chk("exception", "analysis_assumption", "托管公司具备上传控制能力，但没有不得分享内容的判定规则。", "counterexample", "仅有控制能力时，不当内容仍可能被分享，父目标不成立。"),
         ]),
]

QUESTIONS = [
    dict(target_type="model", target_id="DOC013-goal-model", message="G012、G017–G019、G020–G022 等目标在原文中没有可依据的共同上层目的，保留为独立目标。是否补充如“观看者能观看所选视频”“观看者能管理已保存的内容”等上层目标，请结合原文确认。"),
    dict(target_type="group", target_id="GR001", message="本组按“共同满足”建模：涉众同时列出搜索与可视化浏览两种方式。若业务上认为二者可互相替代，应改为两套替代方案，请确认。"),
    dict(target_type="group", target_id="GR002", message="本组按“共同满足”建模：涉众希望同时提供上传视频与开始直播两种选项。若业务上认为任一方式即可实现分享，应改为两套替代方案，请确认。"),
    dict(target_type="relation", target_id="R011", message="托管公司对上传的控制是否用于执行“主播不得分享某些内容”，原文未明说，请确认。"),
    dict(target_type="relation", target_id="R012", message="托管公司对观看/下载的控制是否用于执行“某些观看者看不到某些内容”，原文未明说，请确认。"),
    dict(target_type="goal", target_id="G016", message="24 小时限制是开始直播（G008）的约束条件，不构成对 G008 的精化；原文只以访谈者的“安全与合规”提问类别把它们归在一起，未建立相应上层目标。"),
]

# goal_id: verb, object, audience, role, scene, result, value, criterion
P = {
    "G001": ("确保", "部分观看者看不到不适合内容", "neutral", "", "", "某些观看者无法看到不适合他们观看的内容", "", ""),
    "G002": ("确保", "主播不向任何人分享特定内容", "neutral", "", "", "主播不得向任何人分享某些类型的内容", "", ""),
    "G003": ("保障", "托管公司管控上传内容", "business", "托管公司", "托管平台视频时", "管理并控制上传到平台的内容", "", ""),
    "G004": ("保障", "托管公司管控观看与下载内容", "business", "托管公司", "托管平台视频时", "控制平台上可被观看或下载的内容", "", ""),
    "G005": ("查找", "特定类型的视频或内容", "user", "观看者", "使用文本搜索或筛选器时", "找到特定类型的视频或内容", "", ""),
    "G006": ("查看", "大量内容选项并逐一点击浏览", "user", "观看者", "按类别挑选内容时", "看到大量不同的选项并逐一点击浏览，每个选项以缩略图展示并附带描述、创作者、演员等信息", "", ""),
    "G007": ("完成", "视频上传到平台", "user", "主播或代其上传的人", "分享已制作好的视频时", "把视频上传到平台", "", ""),
    "G008": ("实现", "在平台上开始直播", "user", "主播或代其上传的人", "实时分享内容时", "在平台上开始直播", "", ""),
    "G009": ("记录", "视频描述等文字信息", "user", "上传者", "为已上传的视频补充信息时", "为视频填写描述等文字信息，可能还包括字幕或转写文本", "", ""),
    "G010": ("调整", "视频内容", "user", "上传者", "整理要分享的视频时", "编辑视频，如添加音效、修剪、裁剪", "", ""),
    "G011": ("获得", "模糊条件搜索的有意义结果", "user", "观看者", "只能给出模糊搜索条件时", "仍能获得有意义的搜索结果", "", ""),
    "G012": ("保持", "内容接收顺畅不频繁卡顿", "user", "观看者", "在设备上观看内容时", "顺畅地接收播放内容，不频繁卡顿，获得连续的缓冲数据流", "", ""),
    "G013": ("获得", "想了解的信息", "user", "观看者", "出于娱乐或教育需要快速了解某事时", "通过快速搜索获得自己想了解的信息", "", ""),
    "G014": ("保障", "已有视频格式与系统兼容", "user", "主播或代其上传的人", "上传已做好的视频时", "已有视频的格式与平台系统兼容", "", ""),
    "G015": ("实现", "以简单过程发布视频", "user", "主播或代其上传的人", "把已上传的视频发布到网上时", "通过简单的过程把视频发布到网上", "", ""),
    "G016": ("确保", "直播在账户建立24小时后才开始", "neutral", "", "", "直播只能在直播账户建立 24 小时后开始，主播须提前 24 小时通知方可获准直播", "", ""),
    "G017": ("保存", "内容到观看列表", "user", "观看者", "想稍后观看某内容时", "把内容加入自己的观看列表", "", ""),
    "G018": ("完成", "对创作者的关注或订阅", "user", "观看者", "想持续跟进某位创作者时", "关注或订阅创作者", "", ""),
    "G019": ("查看", "所订阅创作者的最新内容", "user", "观看者", "已订阅创作者后", "在统一的订阅标签页查看所订阅创作者的最新内容", "", ""),
    "G020": ("保障", "高级订阅用户观看无广告打断", "user", "高级订阅用户", "订阅高级方案后", "观看全部内容且不被广告打断", "", ""),
    "G021": ("提供", "个人家庭与学生高级订阅方案", "business", "平台", "提供高级订阅时", "提供个人方案（按月或按年付费）、最多 5 名成员的家庭方案，以及含 1 个月免费试用的学生方案", "", ""),
    "G022": ("选择", "一种高级订阅方案并完成付款", "user", "高级订阅用户", "订阅高级方案时", "通过单选按钮选择其中一种方案，并随后按提示完成付款", "", ""),
    "G023": ("使用", "播放器控制视频播放", "user", "观看者", "观看视频时", "在播放器中播放或暂停、跳到下一个推荐视频、静音、调节音量、开关字幕、打开设置及切换全屏", "", ""),
    "G024": ("保障", "播放器控制按钮易于发现辨认", "neutral", "", "", "播放器的控制按钮对不熟悉界面的观看者也易于发现和辨认，包括全屏播放时", "", ""),
    "G025": ("保障", "自动生成字幕的准确性", "neutral", "", "", "自动生成的字幕保持准确，包括对非英语母语的观看者", "", ""),
    "G026": ("调整", "播放器颜色以适配色盲观看者", "neutral", "", "", "播放器的颜色可针对色盲观看者进行调整", "", ""),
    "G027": ("选择", "各类要观看的视频内容", "user", "观看者", "决定观看什么时", "从各类视频等内容中选择要观看的内容", "", ""),
    "G028": ("实现", "在平台上分享内容", "user", "主播或代其上传的人", "", "向平台分享内容", "", ""),
}


def stage_decisions():
    path = HERE / "kaos-decisions.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    d["relations"] = RELATIONS
    d["groups"] = GROUPS
    d["questions"] = QUESTIONS
    d["reassessments"] = []
    path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("decisions ok", len(RELATIONS), len(GROUPS), len(QUESTIONS))


def stage_presentation():
    path = HERE / "goal-presentation.json"
    spec = json.loads(path.read_text(encoding="utf-8"))
    for gid, (verb, obj, audience, role, scene, result, value, criterion) in P.items():
        spec["goals"][gid].update(verb=verb, object=obj, audience=audience, role=role, scene=scene,
                                  result=result, value=value, criterion=criterion)
    path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("presentation ok", len(P))


if __name__ == "__main__":
    {"decisions": stage_decisions, "presentation": stage_presentation}[sys.argv[1]]()
