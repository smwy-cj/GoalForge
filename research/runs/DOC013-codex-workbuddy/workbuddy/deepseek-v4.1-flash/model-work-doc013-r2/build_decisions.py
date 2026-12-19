# -*- coding: utf-8 -*-
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
tpl = json.loads((BASE / "kaos-decisions-template.json").read_text(encoding="utf-8"))

relations = [
    {
        "relation_id": "R001", "source_id": "G003", "target_id": "G012",
        "type": "operationalization", "status": "supported",
        "conditions": ["观众需要查找特定类型的视频或内容以获取信息时"],
        "assumptions": ["文本搜索或筛选器是快速检索信息的一种途径，但不保证唯一或充分。"],
        "rationale": "文本搜索或筛选器提供了获取特定类型视频/内容的具体方式，服务于“快速搜索获取信息”这一目的；方式本身不声称足以实现目的全部价值。",
        "evidence_ids": ["E0005", "E0018"],
    },
    {
        "relation_id": "R002", "source_id": "G010", "target_id": "G012",
        "type": "contribution", "status": "supported",
        "conditions": ["观众使用模糊条件搜索时"],
        "assumptions": ["模糊条件也能返回有意义结果，有助于提高快速检索的成功率。"],
        "rationale": "模糊条件搜索仍能得到有意义结果，使观众更容易在信息不完整时找到所需内容，对快速搜索获取信息有正向帮助，但不单独保证信息获取。",
        "evidence_ids": ["E0013", "E0018"],
    },
    {
        "relation_id": "R003", "source_id": "G013", "target_id": "G005",
        "type": "contribution", "status": "supported",
        "conditions": ["上传者准备上传已制作的视频时"],
        "assumptions": ["格式兼容是上传成功的有利条件，但不等同于上传能力本身。"],
        "rationale": "上传视频格式与系统兼容可减少上传环节的技术障碍，有助于顺利上传视频；该条件不独立构成上传能力。",
        "evidence_ids": ["E0020", "E0008"],
    },
    {
        "relation_id": "R004", "source_id": "G014", "target_id": "G005",
        "type": "contribution", "status": "supported",
        "conditions": ["上传者准备上传已制作的视频时"],
        "assumptions": ["不存在时长要求障碍有助于上传，但不等于提供上传功能。"],
        "rationale": "上传不受时长要求阻碍可降低上传受阻的可能，对上传视频有正向帮助；它只是条件性贡献而非充分实现。",
        "evidence_ids": ["E0021", "E0008"],
    },
    {
        "relation_id": "R005", "source_id": "G005", "target_id": "G015",
        "type": "precedes", "status": "supported",
        "conditions": ["视频开始上传之后"],
        "assumptions": ["发布到网上发生在上传视频环节之后；两者是否可并行等待由 G016 单独表达。"],
        "rationale": "访谈先问“Once it actually starts to get uploaded. How do they actually publish that to the web?”，上传视频在先、发布到网上在后，属于时间先后而非因果或精化。",
        "evidence_ids": ["E0008", "E0022"],
    },
    {
        "relation_id": "R006", "source_id": "G021", "target_id": "G020",
        "type": "precedes", "status": "supported",
        "conditions": ["用户选择高级订阅方案并完成付款后"],
        "assumptions": ["付款成功后开通高级订阅权益；具体开通机制原文未展开。"],
        "rationale": "用户先选择个人/家庭/学生方案并进入付款，之后才能进入承诺全部内容、无广告的高级订阅层级；是取得高级权益之前的前置环节。",
        "evidence_ids": ["E0030", "E0029"],
    },
    {
        "relation_id": "R007", "source_id": "G017", "target_id": "G006",
        "type": "precedes", "status": "supported",
        "conditions": ["直播账号创建之后"],
        "assumptions": [],
        "rationale": "直播账号设置满 24 小时是开始直播的前置等待条件（streaming can only begin 24 h after a streaming account is set up），G017 的结果先发生，G006 开始直播在后。",
        "evidence_ids": ["E0024", "E0009"],
    },
    {
        "relation_id": "R008", "source_id": "G023", "target_id": "G022",
        "type": "contribution", "status": "supported",
        "conditions": ["不熟悉播放器界面的用户观看视频时"],
        "assumptions": ["控件易于发现有助于使用播放控制，但不保证控制选项齐全或可用。"],
        "rationale": "让播放时隐藏的控制按钮更易被不熟悉用户发现，能帮助观众实际使用播放、音量、字幕等控制选项，属于对 G022 的有益支持而非精化。",
        "evidence_ids": ["E0037", "E0032"],
    },
    {
        "relation_id": "R009", "source_id": "G024", "target_id": "G022",
        "type": "contribution", "status": "supported",
        "conditions": ["观众使用字幕功能观看视频时"],
        "assumptions": ["字幕准确性有助于观众理解内容，但不是播放控制功能成立的前提。"],
        "rationale": "自动生成字幕更准确会提升启用字幕观看的价值，对观看体验与字幕控制的使用有正向帮助，但不构成播放器控制目标本身。",
        "evidence_ids": ["E0039", "E0036"],
    },
    {
        "relation_id": "R010", "source_id": "G025", "target_id": "G022",
        "type": "contribution", "status": "supported",
        "conditions": ["色盲观众观看视频时"],
        "assumptions": ["颜色调整属于可选的无障碍增强，基础播放控制不依赖它。"],
        "rationale": "为色盲观众调整颜色可改善其对播放器与内容的辨识，对观看与使用控制有辅助作用；其本身为建议性方向而非控制功能的必要条件。",
        "evidence_ids": ["E0040", "E0032"],
    },
]

groups = [
    {
        "group_id": "GR001", "parent_id": "G012", "child_ids": ["G003", "G010"],
        "kind": "and", "status": "proposed", "completeness": "partial",
        "rationale": "G003 提供获取特定类型内容的方式，G010 保证模糊条件搜索也能得到有意义结果，两者共同支撑通过快速搜索获取信息；但原文没有给出检索速度/响应时间或信息内容充分性的条件，故只列为待确认的部分候选，不绘成成立精化。",
        "assumptions": ["假设检索响应速度合理且所需信息可通过检索到的视频/内容获得；原文未明确这两个条件。", "“快速搜索”未给任何定量时限，不编造阈值。"],
        "evidence_ids": ["E0005", "E0013", "E0018"],
        "relation_ids": ["R001", "R002"],
        "checks": [
            {
                "kind": "normal", "origin": "source", "outcome": "supports",
                "scenario": "观众需要查找某一特定类型的视频内容时用文本搜索/筛选器（G003），或在只能给出模糊条件时搜索（G010）",
                "rationale": "T012 把按文本搜索/筛选器获取特定内容列为必要能力，T014 要求模糊条件仍返回有意义结果，T016 以快速搜索获取信息为目的；两种检索情形共同覆盖该目的的主要使用场景。",
                "evidence_ids": ["E0005", "E0013", "E0018"],
            },
            {
                "kind": "exception", "origin": "analysis_assumption", "outcome": "counterexample",
                "scenario": "分析假设：观众正常发起搜索，G003 能返回特定内容、G010 对模糊条件也返回有意义结果，但搜索响应很慢，或检索到的内容并不包含观众所需信息",
                "rationale": "此时子目标均满足而“通过快速搜索获取所需信息”仍可能失败，说明现有组员不充分，组保持 proposed/partial。",
                "evidence_ids": [],
            },
        ],
    },
    {
        "group_id": "GR002", "parent_id": "G005", "child_ids": ["G013", "G014"],
        "kind": "and", "status": "proposed", "completeness": "partial",
        "rationale": "格式兼容与不存在时长要求障碍是上传视频顺利进行的条件，但仅两项不能完成上传：原文只以走查描述选择文件/上传/发布步骤，未形成文件传输、存储等可验收子目标，故仅作为部分候选精化。",
        "assumptions": ["上传能力还依赖文件传输与存储机制，但原文未将其表达为独立目标，因此未纳入组员。", "G013、G014 均为从创作者侧障碍推断的目标，支持强度为 inferred。"],
        "evidence_ids": ["E0008", "E0020", "E0021"],
        "relation_ids": ["R003", "R004"],
        "checks": [
            {
                "kind": "normal", "origin": "source", "outcome": "supports",
                "scenario": "创作者已有制作好的视频并希望上传，关注视频格式与系统兼容、是否存在时长要求（T018）",
                "rationale": "原文把格式兼容与时长要求并列为创作者上传时可能的技术复杂点，说明两者是上传场景的直接条件，对 G005 有支持作用。",
                "evidence_ids": ["E0020", "E0021"],
            },
            {
                "kind": "exception", "origin": "analysis_assumption", "outcome": "counterexample",
                "scenario": "分析假设：视频格式与系统兼容且无时长要求障碍，但平台没有可用的文件上传与存储机制",
                "rationale": "G013、G014 均满足时主播仍无法上传视频，证明当前组员不充分，缺少上传通道/存储等结果，组保持 proposed/partial。",
                "evidence_ids": [],
            },
        ],
    },
]

questions = [
    {
        "target_type": "group", "target_id": "GR001",
        "message": "GR001（G003、G010 → G012）是否充分实现“快速搜索获取信息”？原文未规定检索响应时间，也未说明检索结果内容是否必须包含所需信息；请确认是否缺少速度/内容等条件子目标。",
    },
    {
        "target_type": "group", "target_id": "GR002",
        "message": "GR002（G013、G014 → G005）只覆盖上传的格式与时长条件，缺少文件传输/存储等可验收子结果；是否继续寻找或补充相应目标，或将 G013/G014 仅视为对 G005 的条件与贡献？",
    },
    {
        "target_type": "model", "target_id": "DOC013-goal-model",
        "message": "当前 25 项目标以相互独立的服务能力为主，除 GR001/GR002 两个待确认候选外未发现更多有原文依据的共同充分精化组；未强行构造统一根目标，允许多根与孤立目标。",
    },
]

decisions = dict(tpl)
decisions["relations"] = relations
decisions["groups"] = groups
decisions["questions"] = questions
decisions["reassessments"] = []
(BASE / "kaos-decisions.json").write_text(json.dumps(decisions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("relations", len(relations), "groups", len(groups), "questions", len(questions))
