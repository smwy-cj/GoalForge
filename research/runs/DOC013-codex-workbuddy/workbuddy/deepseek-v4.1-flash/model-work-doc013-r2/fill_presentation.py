# -*- coding: utf-8 -*-
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
path = BASE / "goal-presentation.json"
data = json.loads(path.read_text(encoding="utf-8"))

S = {
    "G001": dict(verb="确保", object="部分观众无法看到不适宜内容", audience="business", role="平台/内容管理方",
                 scene="存在不适合所有观众观看的内容", result="确保部分观众无法看到不适合所有观众观看的内容",
                 value="满足内容合规约束", criterion=""),
    "G002": dict(verb="阻止", object="主播向任何人分享特定类型内容", audience="business", role="平台/内容管理方",
                 scene="主播分享内容", result="禁止主播向任何人分享含露骨语言等特定类型内容",
                 value="满足内容合规约束", criterion=""),
    "G003": dict(verb="获取", object="特定类型内容（文本或筛选）", audience="user", role="观众",
                 scene="查找内容", result="通过文本搜索或筛选器获取特定类型的视频或内容",
                 value="", criterion=""),
    "G004": dict(verb="查看", object="大量带描述的缩略图并切换浏览", audience="user", role="观众",
                 scene="以视觉化方式搜索和浏览内容", result="查看大量带描述的缩略图（如创作者、出演者等信息）并点击切换浏览",
                 value="", criterion=""),
    "G005": dict(verb="支持", object="主播上传视频", audience="user", role="主播/上传者",
                 scene="", result="能够上传视频", value="", criterion=""),
    "G006": dict(verb="支持", object="主播开始直播", audience="user", role="主播",
                 scene="", result="能够开始直播", value="", criterion=""),
    "G007": dict(verb="记录", object="上传视频的描述信息", audience="user", role="主播/上传者",
                 scene="上传视频", result="为视频添加描述", value="", criterion=""),
    "G008": dict(verb="记录", object="上传视频的转录或字幕", audience="user", role="主播/上传者",
                 scene="上传视频", result="为视频添加转录文本或字幕", value="", criterion=""),
    "G009": dict(verb="支持", object="上传视频编辑（音效或裁剪）", audience="user", role="主播/上传者",
                 scene="上传视频", result="对视频进行编辑（例如添加音效、裁剪或裁切）", value="", criterion=""),
    "G010": dict(verb="确保", object="模糊条件搜索返回有意义结果", audience="user", role="观众",
                 scene="使用模糊条件搜索内容", result="仍能获得有意义的结果", value="", criterion=""),
    "G011": dict(verb="保持", object="无缝缓冲传输避免播放卡顿", audience="user", role="观众",
                 scene="观看视频", result="内容以无缝缓冲流方式传输且播放不会持续卡顿或冻结", value="", criterion=""),
    "G012": dict(verb="获取", object="快速搜索所得的所需信息", audience="user", role="观众",
                 scene="使用平台获取娱乐或教育信息", result="通过快速搜索获取所需信息", value="", criterion=""),
    "G013": dict(verb="确保", object="上传视频格式与系统兼容", audience="neutral", role="上传者/创作者",
                 scene="上传视频到平台", result="视频格式与系统兼容", value="", criterion=""),
    "G014": dict(verb="避免", object="视频因时长要求无法上传", audience="neutral", role="上传者/创作者",
                 scene="上传视频", result="上传过程不会因时长要求而受阻", value="", criterion=""),
    "G015": dict(verb="简化", object="视频发布到网上的流程", audience="user", role="上传者/创作者",
                 scene="", result="能够以简单的流程将视频发布到网上", value="", criterion=""),
    "G016": dict(verb="支持", object="上传未完成时发布视频", audience="user", role="上传者/创作者",
                 scene="发布视频", result="无需等整个视频上传完成即可发布", value="", criterion=""),
    "G017": dict(verb="确保", object="直播仅于账号创建满24小时后开始", audience="neutral", role="平台/直播账号",
                 scene="直播账号创建", result="直播只能在账号创建满 24 小时后开始（需提前 24 小时通知）",
                 value="", criterion="直播仅在直播账号创建满24小时后开始，且需提前24小时通知"),
    "G018": dict(verb="保存", object="内容到自己的观看列表", audience="user", role="观众",
                 scene="管理已有内容", result="将内容添加到自己的观看列表", value="", criterion=""),
    "G019": dict(verb="支持", object="订阅创作者并查看最新内容", audience="user", role="观众",
                 scene="管理已有内容", result="订阅创作者并在订阅区查看所订阅创作者发布的最新内容", value="", criterion=""),
    "G020": dict(verb="提供", object="无广告干扰的全部内容访问", audience="neutral", role="平台/高级订阅用户",
                 scene="用户订阅高级层级", result="高级订阅层级提供全部内容且无广告干扰，观看不中断", value="", criterion=""),
    "G021": dict(verb="提供", object="个人家庭及学生订阅方案", audience="neutral", role="平台/订阅用户",
                 scene="用户选择高级订阅", result="平台提供个人（按月或按年）、家庭（最多5名成员）、学生（含1个月免费试用）等方案，用户选择方案后进入付款",
                 value="", criterion="家庭方案最多5名成员；学生方案含1个月免费试用"),
    "G022": dict(verb="提供", object="播放器播放音量与字幕等控制", audience="neutral", role="观众",
                 scene="观看视频", result="播放器提供播放/暂停、播放下一个推荐视频、静音/取消静音、音量调节、查看已播放与总时长、开启/关闭字幕、设置、全屏切换等控制选项",
                 value="", criterion=""),
    "G023": dict(verb="提升", object="播放器控件对陌生用户的易发现性", audience="neutral", role="不熟悉播放器的用户",
                 scene="不熟悉播放器的用户观看视频", result="播放器的控制按钮保持易于发现，控件在播放时隐藏后仍能容易找到",
                 value="", criterion=""),
    "G024": dict(verb="提高", object="自动字幕对非英语母语者的准确性", audience="neutral", role="观众",
                 scene="自动生成字幕", result="字幕保持足够准确，尤其面向非英语母语观众", value="", criterion=""),
    "G025": dict(verb="提供", object="色盲观众颜色调整等无障碍支持", audience="neutral", role="平台/色盲观众",
                 scene="色盲观众观看视频", result="可为色盲观众提供颜色调整等无障碍支持（建议方向）", value="", criterion=""),
}

for gid, vals in S.items():
    entry = data["goals"][gid]
    entry.update(vals)
    entry["basis"] = data["goals"][gid]["basis"]

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
# quick local title length report
for gid, vals in S.items():
    title = vals["verb"] + vals["object"]
    print(gid, len(title), title)
