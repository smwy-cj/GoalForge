import json
from pathlib import Path

WORK = Path(__file__).resolve().parent
dec = json.loads((WORK / "kaos-decisions.json").read_text(encoding="utf-8"))
source = (WORK / "source.txt").read_text(encoding="utf-8")
prepared = json.loads((WORK / "extraction.json").read_text(encoding="utf-8"))
segs = {s["source_id"]: s for s in prepared["segments"]}


def q(sid, quote, role="basis"):
    """Relation evidence quote; verify it exists in the cited segment and full text."""
    seg = segs[sid]
    idx = seg["text"].find(quote)
    if idx < 0:
        raise ValueError(f"quote not in {sid}: {quote!r}")
    start = seg["original_locator"]["start_char"] + idx
    assert source[start:start + len(quote)] == quote, sid
    return dict(source_id=sid, quote=quote, role=role, start_char=start, end_char=start + len(quote))


# Four directed relation types, each grounded in the interview.
relations = [
 dict(relation_id="R1", source_id="G011", target_id="G010", type="precedes",
      status="supported", conditions=["创建视频/上传流程中"],
      assumptions=["先上传视频文件后填写标题、描述、字幕"],
      rationale="受访者演示创建视频时先上传文件，随后才被要求填写标题、描述等信息；添加描述与字幕发生在上传动作之后。",
      evidence_ids=["E0019", "E0020"],
      evidence_quotes=[q("DOC013:T026", "I am prompted to upload a file of my choice. and then I am asked to give a title in a little box. I'm asked to give a description")]),
 dict(relation_id="R2", source_id="G012", target_id="G011", type="precedes",
      status="proposed", conditions=["为已上传视频补充信息时"],
      assumptions=["描述与字幕先于剪辑，剪辑是对内容的进一步加工"],
      rationale="受访者在描述放入描述与字幕之后，另提出编辑视频（音效、裁剪等）作为进一步加工；原文为功能列举，先后依据较弱，保留待确认。",
      evidence_ids=["E0022", "E0023"],
      evidence_quotes=[q("DOC013:T012", "put some sort of description in, add, perhaps a transcript captions of the like. and one thing, I think would be very useful, particularly in a video streaming would be to edit those")]),
 dict(relation_id="R3", source_id="G013", target_id="G010", type="contribution",
      status="proposed", conditions=["上传已有视频文件时"],
      assumptions=["格式兼容与无长度限制有助于上传成功"],
      rationale="受访者指出上传视频可能有技术障碍，需确保格式兼容、无长度要求；这对上传视频有帮助，但原文以顾虑形式表达且该目标为推断，保留待确认。",
      evidence_ids=["E0024", "E0025"],
      evidence_quotes=[q("DOC013:T018", "making sure their formats are compatible with the system, making sure there's no length requirements")]),
 dict(relation_id="R4", source_id="G014", target_id="G010", type="contribution",
      status="proposed", conditions=["视频发布到网络时"],
      assumptions=["发布流程简单、无需等待全片上传有助于完成发布"],
      rationale="受访者以问句担忧发布是否简单、是否要等整个视频上传完；简化发布对上传/发布有帮助，但该目标为推断且采纳未决，保留待确认。",
      evidence_ids=["E0026", "E0027"],
      evidence_quotes=[q("DOC013:T018", "Do they have to sit and wait for the whole video to be published or uploaded before publication")]),
 dict(relation_id="R5", source_id="G017", target_id="G016", type="operationalization",
      status="supported", conditions=["观众选择付费订阅时"],
      assumptions=["选择订阅方案并完成支付是获得无广告访问的实现方式"],
      rationale="受访者说明通过高级订阅页面选择个人/家庭/学生方案并提示支付，以此获得无广告、无中断的全部内容；订阅支付是实现无广告访问的方式。",
      evidence_ids=["E0031", "E0032", "E0033", "E0030"],
      evidence_quotes=[q("DOC013:T032", "you'll be prompted for payment")]),
 dict(relation_id="R6", source_id="G015", target_id="G010", type="precedes",
      status="proposed", conditions=["开通直播账号并开始直播时"],
      assumptions=["账号设置满24小时是允许开播的前提"],
      rationale="受访者说明直播需在流媒体账号设置24小时后才可开始；该等待期在开播之前，原文将其归为安全合规要求。因涉及复合的上传/开播目标，保留待确认。",
      evidence_ids=["E0028", "E0029"],
      evidence_quotes=[q("DOC013:T028", "after a streaming account is set up")]),
 dict(relation_id="R7", source_id="G019", target_id="G018", type="contribution",
      status="proposed", conditions=["不熟悉界面的观众使用播放器时"],
      assumptions=["控件更易被发现有助于播放控制真正可用"],
      rationale="受访者指出播放器图标对陌生用户不直观、播放时控件隐藏需移鼠标查找；可发现性对播放控制有帮助，但该目标为推断，保留待确认。",
      evidence_ids=["E0037", "E0038"],
      evidence_quotes=[q("DOC013:T040", "if someone unfamiliar were to arrive and see these 10 icons, they might not be so well known")]),
 dict(relation_id="R8", source_id="G020", target_id="G018", type="contribution",
      status="proposed", conditions=["开启自动字幕观看时"],
      assumptions=["字幕更准确有助于字幕开关这一播放控制发挥价值"],
      rationale="受访者指出字幕可自动生成但准确性不确定、尤其对非英语母语者；准确性提升对字幕功能有帮助，但该目标为推断且无阈值，保留待确认。",
      evidence_ids=["E0039"],
      evidence_quotes=[q("DOC013:T040", "these captions can be auto generated, but I'm not sure how accurate they always are, particularly for people who don't speak English as a 1st language")]),
 dict(relation_id="R9", source_id="G021", target_id="G018", type="contribution",
      status="proposed", conditions=["色盲观众观看视频时"],
      assumptions=["颜色可调整有助于色盲观众使用播放器"],
      rationale="受访者提出不确定颜色能否为色盲观众调整、可能是可开展的工作方向；这对无障碍播放有帮助，但为建议性推断且采纳未知，保留待确认。",
      evidence_ids=["E0040", "E0041"],
      evidence_quotes=[q("DOC013:T040", "I'm also not sure if things like colors can be tweaked for, say. colorblind viewers")]),
 dict(relation_id="R10", source_id="G005", target_id="G003", type="specialization",
      status="proposed", conditions=["以模糊条件搜索内容时"],
      assumptions=["模糊条件下仍得到有意义结果是搜索目标的一种更具体情形"],
      rationale="受访者希望用模糊条件搜索仍得到有意义结果，是“搜索获取特定内容”在搜索条件精度上的更具体情形；因该愿望同时被标注可能与 G006 合并，保留待确认。",
      evidence_ids=["E0009", "E0005"],
      evidence_quotes=[q("DOC013:T014", "I want to be able to search, using vague criteria, but that should still get me meaningful results")]),
]

dec["relations"] = relations
# No refinement groups: Q&A interview lists parallel results; no joint-sufficiency basis for a parent.
dec["groups"] = []
dec["questions"] = [
 dict(target_type="model", target_id="DOC013-goal-model",
      message="本次目标多为视频平台面向观众/主播/合规的并行结果，原文未给出可由子目标共同充分实现的父目标，故未建立成立的精化层级；普通联系单独列出，请审核是否接受多根与孤立目标。"),
 dict(target_type="relation", target_id="R10",
      message="模糊条件搜索仍得有意义结果作为 G003 的具体化，还是与 G006 一样并入搜索目标，请确认。"),
 dict(target_type="relation", target_id="R5",
      message="多种订阅方案与支付作为获得无广告访问的实现方式成立；若 G016/G017 在提取阶段被合并，需一并重评。"),
]
dec["reassessments"] = []

(WORK / "kaos-decisions-filled.json").write_text(
    json.dumps(dec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("relations:", len(relations), "groups:", len(dec["groups"]), "questions:", len(dec["questions"]))
