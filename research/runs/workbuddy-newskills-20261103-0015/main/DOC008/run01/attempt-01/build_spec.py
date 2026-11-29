# -*- coding: utf-8 -*-
import json, sys

base = "."
doc = json.load(open("source/DOC008.json", encoding="utf-8"))
texts = {t["source_id"]: t["text"] for t in doc["turns"]}

def ev(sid, quote, role="basis"):
    assert quote in texts[sid], (sid, quote)
    assert texts[sid].count(quote) == 1, ("ambiguous", sid, quote)
    return {"source_id": sid, "quote": quote, "role": role}

# ---------- raw candidates ----------
raw = [
 {"candidate_id":"C001","statement":"Prefers group chat, video calls and direct messaging over posting functions.","actor":"Stakeholder","modality":"preference (lean towards)","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T003","and I lean more towards the like, the group chat functions. And like the video calls and the texting, direct, messaging.")]},
 {"candidate_id":"C002","statement":"Talk to friends online as the primary goal of using Discord.","actor":"Stakeholder","modality":"explicit primary goal","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T005","primary goal is just to like talk to my friends online.")]},
 {"candidate_id":"C003","statement":"Use voice calls so that friends can talk with each other while doing other things such as playing games.","actor":"Stakeholder","modality":"explicit","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T005","And also, like voice calls. we can talk to each other, while doing other things like playing games.")]},
 {"candidate_id":"C004","statement":"Use Discord as a secondary platform to host video calls when the platform in use does not support talking with the people involved.","actor":"Stakeholder","modality":"explicit conditional","context":["when the current platform does not support the call"],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T013","but the platform itself doesn't support it. So we use discord as like a secondary platform to host like the video call or whatnot.")]},
 {"candidate_id":"C005","statement":"Join public Discord servers organized around personal interests such as Genshin Impact and machine learning.","actor":"Stakeholder","modality":"explicit","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T021","there are a bunch of like public discords that you're allowed to join."),
              ev("DOC008:T023","I'm in one that's about a game called Genshin impact. And then I'm also in one that's related to machine learning.")]},
 {"candidate_id":"C006","statement":"Read a lot of what other people say in communities while not contributing much.","actor":"Stakeholder","modality":"explicit preference","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T029","I don't really like contribute too much to it. But I like to read a lot of what other people are saying.")]},
 {"candidate_id":"C007","statement":"Be part of smaller, more private communities to play other games such as Valorant.","actor":"Stakeholder","modality":"explicit","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T029","they're also like smaller communities that I'm a part of.")]},
 {"candidate_id":"C008","statement":"Join a Hugging Face Discord channel just to look around.","actor":"Stakeholder","modality":"explicit","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T031","I just joined to like just kind of snoop around.")]},
 {"candidate_id":"C009","statement":"Interact most with gaming content.","actor":"Stakeholder","modality":"descriptive answer","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T033","I'd say, gaming content. The most")]},
 {"candidate_id":"C010","statement":"Discord leans most towards supporting the functionalities gamers look for.","actor":"Stakeholder","modality":"background evaluation","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T035","Discord definitely leans the most towards like supporting the functionalities that gamers would look for.")]},
 {"candidate_id":"C011","statement":"Discord is a bare application with little fluff and has no features that especially make sharing or commenting easier or harder.","actor":"Stakeholder","modality":"background evaluation / denial of difficulty","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T037","Discord overall is a pretty bare application. It doesn't have like too much fluff to it.")]},
 {"candidate_id":"C012","statement":"Bots with specified functionality, such as music bots, add functionality to text channels.","actor":"Stakeholder","modality":"descriptive capability","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T043","That have, like specified functionality to like. add to whatever like text channel you're using."),
              ev("DOC008:T045","like music bots and stuff like that.")]},
 {"candidate_id":"C013","statement":"Notifications overall are a little overwhelming.","actor":"Stakeholder","modality":"mild negative evaluation","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T047","I'd say overall, the notifications are a little overwhelming.")]},
 {"candidate_id":"C014","statement":"Mute bigger channels because they constantly go off as public channels with many active people.","actor":"Stakeholder","modality":"explicit current practice","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T049","A lot of the channels that I'm in especially the bigger ones I have muted because they would just constantly be going off because they're like they're public channels right?")]},
 {"candidate_id":"C015","statement":"Even smaller channels get annoying and the Discord notification sound is not pleasant to listen to.","actor":"Stakeholder","modality":"complaint","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T051","But even like the smaller ones they can get quite annoying."),
              ev("DOC008:T051","I think the the discord notification sound is bomb is is not pleasant to listen to.")]},
 {"candidate_id":"C016","statement":"Keep the app always on Do Not Disturb.","actor":"Stakeholder","modality":"explicit current practice","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T053","So I like I'm always on. Do not disturb")]},
 {"candidate_id":"C017","statement":"Ideally Discord should use a more pleasing sound for notifications.","actor":"Stakeholder","modality":"soft suggestion (ideally)","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T055","ideally, I think this group should find oh, like just a more pleasing sound for the notification.")]},
 {"candidate_id":"C018","statement":"After being away for an extended time, there are many notifications to filter through on return.","actor":"Stakeholder","modality":"complaint","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T057","if if if I like them off discord for a extended amount of time coming back. Sometimes there's just a lot of notifications that you have to filter through and.")]},
 {"candidate_id":"C019","statement":"Dismiss accumulated notifications rather than scrolling to the top.","actor":"Stakeholder","modality":"explicit current practice","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T059","It depends a lot of times. I just dismiss them, though.")]},
 {"candidate_id":"C020","statement":"Random unknown people with no shared Discord channels try to add the user as a friend, which is quite concerning.","actor":"Stakeholder","modality":"concern","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T061","I think I have run into a few times where, like random people that I don't know are trying to add me as friends. And we have like no shared no shared like discord channels or anything."),
              ev("DOC008:T063","Is quite concerning")]},
 {"candidate_id":"C021","statement":"Has heard of a few people getting hacked; calls it unideal although it has not happened personally.","actor":"Stakeholder","modality":"secondhand belief","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T063","I've heard it hasn't happened to me, but I've seen a few of so few people get hacked."),
              ev("DOC008:T065","that is also unideal. I would say.")]},
 {"candidate_id":"C022","statement":"Discord is mostly used for casual purposes but has the functionality to be used professionally and was used during an internship.","actor":"Stakeholder","modality":"reported past use / capability","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T067","I do think that it's It has the functionality to be used professionally. I've definitely have used it professionally before.")]},
 {"candidate_id":"C023","statement":"Role assignment allows more organization that could be used in a professional setting.","actor":"Stakeholder","modality":"speculative capability","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T069","the ability to assign roles and stuff does like allow for a bit more organization which could be used. For, you know, like a professional setting.")]},
 {"candidate_id":"C024","statement":"Discord calls cut out even though the Wi-Fi and the rest of the computer work fine; the user waits for the call to return to normal and notes Discord connectivity issues.","actor":"Stakeholder","modality":"problem report, no improvement request","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T071","But the discord call just kept on like cutting out and everything."),
              ev("DOC008:T073","there's sometimes just like discord has some like connectivity issues.")]},
 {"candidate_id":"C025","statement":"Manage call issues by waiting for the problem to roll over.","actor":"Stakeholder","modality":"explicit current practice","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T077","I kind of just manage it myself a lot of times. I just have to wait for a problem to like. Just roll over.")]},
 {"candidate_id":"C026","statement":"Problems never last long enough to make support resources necessary.","actor":"Stakeholder","modality":"explicit judgement","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T079","Problems never like last long enough for the that to be really necessary.")]},
 {"candidate_id":"C027","statement":"Support or developer communities exist but have never been used.","actor":"Stakeholder","modality":"explicit","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T083","I've never used it.")]},
 {"candidate_id":"C028","statement":"Menus, especially the direct message menu, are harder to navigate and clustered; other apps separate direct messages from adding connections.","actor":"Stakeholder","modality":"complaint with comparison","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T089","I think some some of the menus are a bit more a bit harder to navigate than others. Like the the the direct message, menu. There's a lot going on there."),
              ev("DOC008:T089","have a separation between your dms, and then like adding. adding connections."),
              ev("DOC008:T091","But all of that is like slapped onto the same menu."),
              ev("DOC008:T093","Discord, which is a little. I'd say it's a bit clustered.")]},
 {"candidate_id":"C029","statement":"Sometimes it is hard to navigate to the right thing.","actor":"Stakeholder","modality":"confirmation","context":[],"origin":"explicit","pass_id":"P1",
  "evidence":[ev("DOC008:T095","Yeah, sometimes.")]},
]

# ---------- goals ----------
goals = [
 {"candidate_id":"G001","statement":"Talk with friends online as the primary use of Discord.","actor":"Stakeholder",
  "context":["Prefers group chat, video calls and direct messaging over posting functions"],
  "origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T005","primary goal is just to like talk to my friends online."),
              ev("DOC008:T003","and I lean more towards the like, the group chat functions. And like the video calls and the texting, direct, messaging.")],
  "judgment":{"label":"direct","rationale":"T005 明确自述 primary goal 就是和朋友在线聊天；T003 说明其偏好群聊、视频通话与私信而非发帖，仅作为使用方式的限定并入 context，未改变主体与对象。","supported_parts":["和朋友在线聊天","以群聊/视频/私信为主要方式"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G002","statement":"Use voice calls so that friends can talk with each other while doing other things such as playing games.","actor":"Stakeholder",
  "context":[],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T005","And also, like voice calls. we can talk to each other, while doing other things like playing games.")],
  "judgment":{"label":"direct","rationale":"同一句明确说用语音通话，使双方能在打游戏等其他事情进行时交谈；方式、对象与并行活动条件均保留，无外推。","supported_parts":["使用语音通话","交谈与其他活动并行"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G003","statement":"Use Discord as a secondary platform to host video calls when the platform in use does not support talking with those people.","actor":"Stakeholder",
  "context":["when the current platform does not support the call"],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T013","but the platform itself doesn't support it. So we use discord as like a secondary platform to host like the video call or whatnot.")],
  "judgment":{"label":"direct","rationale":"T013 明确给出条件（所在平台不支持）与方式（把 Discord 当次级平台承载视频通话）；条件与限定来自原句，未扩写为朋友场景。该轮转写有杂音，但条件与动作可辨。","supported_parts":["平台不支持时的次级视频通话平台"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G004","statement":"Join Discord communities around shared interests and games, including large public channels and smaller private groups.","actor":"Stakeholder",
  "context":["topics such as Genshin Impact and machine learning","smaller private groups for games such as Valorant"],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T021","there are a bunch of like public discords that you're allowed to join."),
              ev("DOC008:T023","I'm in one that's about a game called Genshin impact. And then I'm also in one that's related to machine learning."),
              ev("DOC008:T029","they're also like smaller communities that I'm a part of.")],
  "judgment":{"label":"direct","rationale":"T021 说可加入公共 Discord，T023 给出兴趣主题实例，T029 补充较小的私有社区；加入动作与公共/私有范围均有原句依据。","supported_parts":["加入公共兴趣社区","加入较小私有游戏社区"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G005","statement":"Read other members' discussion in joined communities while contributing little.","actor":"Stakeholder",
  "context":[],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T029","I don't really like contribute too much to it. But I like to read a lot of what other people are saying."),
              ev("DOC008:T031","I just joined to like just kind of snoop around.")],
  "judgment":{"label":"direct","rationale":"T029 明确“不太贡献，但喜欢读很多别人说的”，T031 说加入只为浏览；阅读动作与低贡献限定都保留。","supported_parts":["阅读他人讨论","低贡献"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G006","statement":"Keep notifications from feeling overwhelming.","actor":"Stakeholder",
  "context":["described as a little overwhelming; mutes larger channels and keeps the app on Do Not Disturb"],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T047","I'd say overall, the notifications are a little overwhelming."),
              ev("DOC008:T049","A lot of the channels that I'm in especially the bigger ones I have muted because they would just constantly be going off because they're like they're public channels right?"),
              ev("DOC008:T051","But even like the smaller ones they can get quite annoying."),
              ev("DOC008:T053","So I like I'm always on. Do not disturb")],
  "judgment":{"label":"direct","rationale":"T047 明确把通知评为“a little overwhelming”，T049 因频道持续响动而静音大频道，T053 常开勿扰，T051 说小频道也烦；目标是该明确负面状态的改善，未添加阈值、对象或更强语气（“a little”仍保留在 context）。","supported_parts":["通知压倒性的负面评价","静音与勿扰的现行规避处理"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G007","statement":"Use a more pleasing notification sound.","actor":"Stakeholder",
  "context":["soft suggestion, stated as ideally"],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T055","ideally, I think this group should find oh, like just a more pleasing sound for the notification."),
              ev("DOC008:T051","I think the the discord notification sound is bomb is is not pleasant to listen to.")],
  "judgment":{"label":"direct","rationale":"T055 以“ideally”明确提出更悦耳的通知提示音，T051 说明现提示音不悦；建议对象与强度均保留，未升级为必须。","supported_parts":["更悦耳的通知提示音"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G008","statement":"Make the direct-message menu easier to navigate.","actor":"Stakeholder",
  "context":["other apps separate DMs and adding connections; Discord puts both in the same menu"],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T089","I think some some of the menus are a bit more a bit harder to navigate than others. Like the the the direct message, menu. There's a lot going on there."),
              ev("DOC008:T089","have a separation between your dms, and then like adding. adding connections."),
              ev("DOC008:T091","But all of that is like slapped onto the same menu."),
              ev("DOC008:T093","Discord, which is a little. I'd say it's a bit clustered.")],
  "judgment":{"label":"direct","rationale":"T089 说部分菜单（尤其私信菜单）更难导航、内容多，T091 说功能被堆在同一菜单，T095 确认有时难以找到目标项；目标是这些明确困难的改善。原文只是对比其他应用的分离做法，未选定该方式，故把对比放在 context，未写成要求。","supported_parts":["私信菜单难导航、杂乱","“有时”困难的程度"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
 {"candidate_id":"G009","statement":"Keep unknown users with whom no Discord channels are shared from adding the user as a friend.","actor":"Stakeholder",
  "context":[],"origin":"explicit","inference":None,
  "evidence":[ev("DOC008:T061","I think I have run into a few times where, like random people that I don't know are trying to add me as friends. And we have like no shared no shared like discord channels or anything."),
              ev("DOC008:T063","Is quite concerning")],
  "judgment":{"label":"direct","rationale":"T061 描述陌生人且无共同频道却来加好友，T063 评价“quite concerning”；目标即该明确负面情境的排除，对象与条件（不认识、无共同频道）与原文一致。未把 T063 的二手黑客传闻并入。","supported_parts":["陌生且无共同频道的好友请求","明确的负面关切"],"unsupported_parts":[],"assumptions":[],"reasoning_steps":[]}},
]

review_questions = [
 {"candidate_ids":["G005"],"question":"G004 加入社区与 G005 阅读他人讨论之间是否应建立贡献或先后联系，甚至构成精化？","reason":"原文只呈现先加入、后阅读的流程，未说明加入以阅读为目的；本次未建边，需确认。"},
 {"candidate_ids":["G002"],"question":"通话中断（C024）是否应转为“保持通话稳定”的独立目标？","reason":"受访者描述中断并自行等待，但明确说问题持续时间短、无需支持资源，未提出改善要求。"},
 {"candidate_ids":["G006"],"question":"离开一段时间后积累的通知积压（C018/C019）是否应单列为目标？","reason":"受访者只描述负担与 dismiss 处理，没有独立的改善请求，本次作为通知负担背景排除。"},
 {"candidate_ids":["G009"],"question":"隐私目标由“concerning”的负面关切直接读为排除该情境，是否接受这一判定？","reason":"原文没有“我希望不要”的直述，仅有情境描述与关切评价；本次判为 direct，需语义评审确认。"},
]

entries = [
 ("C001","merge",["G001"],"偏好群聊/视频/私信而非发帖，构成 G001 的使用方式限定，并入其 context，不另建偏好目标。"),
 ("C002","keep",["G001"],"原句直述主要目标，保留本意。"),
 ("C003","keep",["G002"],"语音通话与并行活动的独立结果，单独成目标。"),
 ("C004","keep",["G003"],"条件与次级平台方式均保留，单独成目标。"),
 ("C005","keep",["G004"],"加入公共兴趣社区的主要候选。"),
 ("C006","keep",["G005"],"阅读他人讨论与低贡献的限定保留。"),
 ("C007","merge",["G004"],"私有小圈子是同一“加入社区”动作的范围补充，并入 G004 的 context。"),
 ("C008","merge",["G005"],"“snoop around”属浏览他人讨论的同类行为，并入 G005。"),
 ("C009","exclude",[],"回答“最常互动内容”的行为事实，无达到/维持/改善意图。"),
 ("C010","exclude",[],"对平台特性的背景评价，无诉求。"),
 ("C011","exclude",[],"明确否认分享/评论存在困难，不构成目标。"),
 ("C012","exclude",[],"描述已有 bot 能力，无使用或改进意图，不作为要求。"),
 ("C013","keep",["G006"],"通知负担的核心评价，支撑 G006。"),
 ("C014","merge",["G006"],"静音大频道是降低通知打扰的现行策略，并入 G006 的 context。"),
 ("C015","split",["G006","G007"],"一句含两个结果：较小频道也烦人（通知负担）与提示音不悦（声音质量），分别归入 G006/G007。"),
 ("C016","merge",["G006"],"常开勿扰是同一通知规避目标的手段，并入 context。"),
 ("C017","keep",["G007"],"更悦耳提示音的明确建议，保留 ideally 的软强度。"),
 ("C018","exclude",[],"离开后通知积压只是负担的另一表现，仅描述 dismiss 处理，未提出改善请求。"),
 ("C019","exclude",[],"处理方式描述，无独立意图。"),
 ("C020","keep",["G009"],"隐私关切的核心依据，支撑推断的回避目标。"),
 ("C021","exclude",[],"二手听闻的黑客事件，本人未经历且仅评价 unideal，无自身安全目标依据；作为背景留在问题中。"),
 ("C022","exclude",[],"过去职业使用与现有能力，无维持或改进意图。"),
 ("C023","exclude",[],"“could be used”是对能力的推测，非诉求。"),
 ("C024","uncertain",[],"描述通话中断与自行等待，未提出改善或维持要求；是否构成可靠性目标待确认。"),
 ("C025","exclude",[],"问题处理方式，非目标。"),
 ("C026","exclude",[],"说明问题持续时间短、无需支持资源，是对支持需求的反证。"),
 ("C027","exclude",[],"承认存在支持社区但从未使用，无使用意图。"),
 ("C028","keep",["G008"],"菜单难导航与分离对比的主要候选。"),
 ("C029","merge",["G008"],"对“有时难以导航到正确位置”的确认，属 G008 同一困难，并入。"),
]

source_checks = [
 ("S1",[("DOC008:T005","primary goal is just to like talk to my friends online."),("DOC008:T005","And also, like voice calls. we can talk to each other, while doing other things like playing games.")],["C002","C003"],["G001","G002"],"represented","主要目标与语音通话的并列结果均已承接到 G001/G002。"),
 ("S2",[("DOC008:T013","but the platform itself doesn't support it. So we use discord as like a secondary platform to host like the video call or whatnot.")],["C004"],["G003"],"represented","条件与方式完整进入 G003。"),
 ("S3",[("DOC008:T021","there are a bunch of like public discords that you're allowed to join."),("DOC008:T023","I'm in one that's about a game called Genshin impact. And then I'm also in one that's related to machine learning."),("DOC008:T029","they're also like smaller communities that I'm a part of.")],["C005","C007"],["G004"],"represented","公共社区与私有小圈子合并为同一加入动作，主题保留在 context。"),
 ("S4",[("DOC008:T029","I don't really like contribute too much to it. But I like to read a lot of what other people are saying."),("DOC008:T031","I just joined to like just kind of snoop around.")],["C006","C008"],["G005"],"represented","阅读与低贡献限定进入 G005。"),
 ("S5",[("DOC008:T047","I'd say overall, the notifications are a little overwhelming."),("DOC008:T049","A lot of the channels that I'm in especially the bigger ones I have muted because they would just constantly be going off because they're like they're public channels right?"),("DOC008:T051","But even like the smaller ones they can get quite annoying."),("DOC008:T053","So I like I'm always on. Do not disturb")],["C013","C014","C015","C016"],["G006"],"represented","通知负担的评价与静音/勿扰策略均进入 G006 及其 context。"),
 ("S6",[("DOC008:T055","ideally, I think this group should find oh, like just a more pleasing sound for the notification."),("DOC008:T051","I think the the discord notification sound is bomb is is not pleasant to listen to.")],["C015","C017"],["G007"],"represented","提示音建议与现声音不悦均进入 G007，保留 ideally 强度。"),
 ("S7",[("DOC008:T061","I think I have run into a few times where, like random people that I don't know are trying to add me as friends. And we have like no shared no shared like discord channels or anything."),("DOC008:T063","Is quite concerning")],["C020"],["G009"],"represented","陌生请求与关切进入 G009，未混入黑客传闻。"),
 ("S8",[("DOC008:T089","I think some some of the menus are a bit more a bit harder to navigate than others. Like the the the direct message, menu. There's a lot going on there."),("DOC008:T091","But all of that is like slapped onto the same menu."),("DOC008:T095","Yeah, sometimes.")],["C028","C029"],["G008"],"represented","菜单困难、同菜单堆叠与确认均进入 G008。"),
 ("S9",[("DOC008:T063","I've heard it hasn't happened to me, but I've seen a few of so few people get hacked."),("DOC008:T065","that is also unideal. I would say.")],["C021"],[],"excluded","二手传闻且本人未经历，仅评价 unideal，不足以建立自身安全目标。"),
 ("S10",[("DOC008:T067","I do think that it's It has the functionality to be used professionally. I've definitely have used it professionally before."),("DOC008:T069","the ability to assign roles and stuff does like allow for a bit more organization which could be used. For, you know, like a professional setting.")],["C022","C023"],[],"excluded","过去使用与“could be used”的能力推测，均非诉求。"),
 ("S11",[("DOC008:T071","But the discord call just kept on like cutting out and everything."),("DOC008:T073","there's sometimes just like discord has some like connectivity issues."),("DOC008:T077","I kind of just manage it myself a lot of times. I just have to wait for a problem to like. Just roll over."),("DOC008:T079","Problems never like last long enough for the that to be really necessary.")],["C024","C025","C026"],[],"uncertain","描述中断与自行等待，且明确无需支持资源；是否构成可靠性目标未决，暂不设目标。"),
 ("S12",[("DOC008:T057","if if if I like them off discord for a extended amount of time coming back. Sometimes there's just a lot of notifications that you have to filter through and."),("DOC008:T059","It depends a lot of times. I just dismiss them, though.")],["C018","C019"],[],"excluded","仅描述积压与 dismiss 处理，未提出改善请求，作为通知负担背景。"),
 ("S13",[("DOC008:T033","I'd say, gaming content. The most"),("DOC008:T035","Discord definitely leans the most towards like supporting the functionalities that gamers would look for."),("DOC008:T037","Discord overall is a pretty bare application. It doesn't have like too much fluff to it."),("DOC008:T043","That have, like specified functionality to like. add to whatever like text channel you're using.")],["C009","C010","C011","C012"],[],"excluded","行为事实、平台背景评价、明确否认困难与已有 bot 能力，均无目标意图。"),
 ("S14",[("DOC008:T083","I've never used it.")],["C027"],[],"excluded","承认存在支持社区但从未使用，无使用意图。"),
]

windows = [{"window_id": "DOC008:W%04d" % i, "status": "processed", "reason": ""} for i in range(1, 49)]

spec = {
 "document_id": "DOC008",
 "raw_candidates": raw,
 "goals": goals,
 "review_questions": review_questions,
 "limitations": [
   "访谈转写存在识别噪声（如 “Russian presentation”（应为 recommendation）、“Palm think”、“this group should find” 主语不清），按上下文理解，可能影响细微语气。",
   "仅一轮访谈，部分主题（通知积压、通话中断是否需改善、隐私改善方式）未被追问，相关目标只能保守处理。",
   "只有单一受访者视角，没有产品数据或他人交叉证据；T063 的黑客说法为二手传闻。",
   "语义支持与判断由生成方编制，未经独立语义评审或人工确认。"
 ],
 "ledger": {
   "model": "unknown", "temperature": "unknown", "budget": "1 initial pass + <=2 repair rounds",
   "usage": "unknown", "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
   "prompt_revision": "task-prompt-v1", "planned_passes": 1,
   "stop_reason": "完成一次全文读取、48 个窗口逐窗捕获与全篇校正；补查未发现新的有据意图，按预算停止并保留未决问题。",
   "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed", "window_results": windows}],
   "full_context_review": {"status": "completed", "reason": "回读全文核对了 T003→T005 的使用方式继承、T013 的条件与对象、T021/T023/T029 公共与私有社区、T031 浏览行为、T047–T059 通知困扰与处理、T061–T065 隐私与二手传闻、T067–T083 专业使用与通话/支持资源、T089–T095 菜单困难；并核对 T017、T037、T079 的反问回答范围，未把采访者的转述当作受访者目标。"},
   "entries": [{"candidate_id": c, "disposition": dsp, "final_goal_ids": fg, "reason": r} for c, dsp, fg, r in entries],
   "source_checks": [{"check_id": cid, "evidence_candidates": [{"source_id": s, "quote": q} for s, q in qs],
                      "candidate_ids": cands, "final_goal_ids": fgs, "outcome": out, "reason": r}
                     for cid, qs, cands, fgs, out, r in source_checks]
 },
 "decisions": {
   "relations": [
     {"relation_id": "R001", "source_id": "G002", "target_id": "G001", "type": "operationalization",
      "status": "supported", "conditions": [], "assumptions": [],
      "rationale": "语音通话是 T005 中实现“和朋友在线聊天”的具体方式，并额外说明可在打游戏等其他活动时进行；方式目标服务于交谈目的，但原文未声称语音通话是唯一或总是充分的方式。",
      "evidence_ids": [],
      "evidence_quotes": [ev("DOC008:T005","primary goal is just to like talk to my friends online. And also, like voice calls. we can talk to each other, while doing other things like playing games.")]},
     {"relation_id": "R002", "source_id": "G007", "target_id": "G006", "type": "contribution",
      "status": "supported", "conditions": ["仅就提示音引起的烦躁部分；改善声音不减少通知数量"], "assumptions": [],
      "rationale": "T047 说通知整体压倒性，T051 紧接着说连小频道也烦且提示音不悦，T055 提出更悦耳声音；更悦耳的声音有助于减轻通知带来的烦躁，但不降低数量，也不足以单独实现 G006。",
      "evidence_ids": [],
      "evidence_quotes": [ev("DOC008:T051","But even like the smaller ones they can get quite annoying. I think the the discord notification sound is bomb is is not pleasant to listen to."),
                          ev("DOC008:T055","ideally, I think this group should find oh, like just a more pleasing sound for the notification.")]}
   ],
   "groups": [],
   "questions": [
     {"target_type":"model","target_id":"DOC008-goal-model","message":"已检查但无依据：候选 AND 组 {父 G001；子 G002、G003}。G002 与 G003 分别是语音通话和平台不支持时的次级视频通话，属不同情境的替代方式而非共同满足；G003 的对象是“其他平台上的其他人”而非朋友，且两者都未覆盖文字/私信，故不成立，不提交组。"},
     {"target_type":"model","target_id":"DOC008-goal-model","message":"已检查但无依据：候选 AND 组 {父 G006；子 G007 及静音/勿扰策略}。提示音改善只减轻烦躁、不降低通知数量，属贡献关系；静音与勿扰是策略而非已核验目标，无法构成共同充分的子目标组，故不成立。"},
     {"target_type":"model","target_id":"DOC008-goal-model","message":"已检查但无依据：候选 AND 组 {父 G008；子“分离私信与添加联系人”、“减少菜单杂乱”}。后者未独立成目标；“分离”本身是达成易用的一种方式，与父目标重复，不能并列为共同充分子目标，故不成立。"},
     {"target_type":"model","target_id":"DOC008-goal-model","message":"已检查但无依据：G004 与 G005 之间仅有“先加入社区、后阅读讨论”的流程先后，原文未说明加入以阅读为目的，也未给出共同满足父目标的依据，故未建立 precedes/contribution，也未建组。"},
     {"target_type":"goal","target_id":"G003","message":"G003 是否应作为 G001 的具体化（specialization）？其对象是其他平台上的其他人而非朋友，条件也不同；本次未建边，待确认。"},
     {"target_type":"model","target_id":"DOC008-goal-model","message":"R002 的贡献范围限定为“提示音引起的烦躁部分”，是否认可该限定及其对 G006 的帮助程度？"}
   ],
   "reassessments": []
 }
}

# consistency checks
goal_ids = {g["candidate_id"] for g in goals}
raw_ids = {c["candidate_id"] for c in raw}
assert len(goal_ids) == len(goals)
entry_ids = [e[0] for e in entries]
assert sorted(entry_ids) == sorted(raw_ids), (set(raw_ids) ^ set(entry_ids))
for e in spec["ledger"]["entries"]:
    for g in e["final_goal_ids"]:
        assert g in goal_ids, (e, g)
# every goal has candidate source
for g in goals:
    assert any(g["candidate_id"] in e["final_goal_ids"] for e in spec["ledger"]["entries"]), g
# inference basis ids exist in raw candidates
for g in goals:
    if g["inference"]:
        for b in g["inference"]["basis_candidate_ids"]:
            assert b in raw_ids, (g["candidate_id"], b)
# questions target ids
for q in spec["decisions"]["questions"]:
    if q["target_type"] == "goal":
        assert q["target_id"] in goal_ids, q
    if q["target_type"] == "model":
        assert q["target_id"] == "DOC008-goal-model", q
# relations endpoints
for r in spec["decisions"]["relations"]:
    assert r["source_id"] in goal_ids and r["target_id"] in goal_ids, r
    assert r["status"] in ("supported","proposed","rejected")
    assert r["type"] in ("specialization","operationalization","contribution","precedes")

json.dump(spec, open("spec.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print("goals", len(goals), "candidates", len(raw), "relations", len(spec["decisions"]["relations"]), "groups", len(spec["decisions"]["groups"]), "windows", len(windows))
