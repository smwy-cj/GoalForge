"""Build spec.json for DOC020 run03 attempt-01 and verify every quote is an exact,
unique substring of its declared turn."""
import json
from pathlib import Path

A = Path(__file__).resolve().parent
src = json.loads((A / "source/DOC020.json").read_text(encoding="utf-8"))
TURNS = {t["source_id"]: t["text"] for t in src["turns"]}


def q(sid, text):
    return {"source_id": sid, "quote": text, "role": "basis"}


C = []


def cand(cid, statement, modality, evidence, origin="explicit", context=None, pass_id="P1"):
    C.append({"candidate_id": cid, "statement": statement, "actor": "Stakeholder",
              "modality": modality, "context": context or [], "origin": origin,
              "pass_id": pass_id, "evidence": evidence})


cand("C001", "Hopes her experience helps the interviewer understand how users want to use the product.", "hope",
     [q("DOC020:T003", "I hope my experience would help you get a deeper view of how user want to use this product")])
cand("C002", "Uses email to get messages from recruiters and checks it every day so as not to lose any new information.", "declarative, current use",
     [q("DOC020:T009", "one of the goals that I would use email currently is to get the email from recruiters"),
      q("DOC020:T009", "I would check my email every day to make sure that I I didn't lose any new information on that")],
     context=["applying for jobs"])
cand("C003", "Second goal is to check news and notifications broadcast by school.", "declarative, current use",
     [q("DOC020:T009", "my second goal would be to check about the news that broadcasted by school")])
cand("C004", "Uses email for personal booking of dentist or clinic appointments.", "declarative, current use",
     [q("DOC020:T011", "for personal purpose, I use it. For booking. I let's say, dentist or clinic or booking the appointment.")])
cand("C005", "Uses email to get merchandise sales and discount information.", "declarative, current use",
     [q("DOC020:T011", "I use email to get the information from merchandise, like, if they have sales or discounts, I'll get it from an email")])
cand("C006", "Also (rarely) uses email to contact friends.", "declarative, with frequency qualifier",
     [q("DOC020:T011", "and also rare. But I also use email to contact with my friends.")])
cand("C007", "During a session, quickly scans unread mail and first marks the mails that look important before reading them.", "declarative, habitual workflow",
     [q("DOC020:T015", "if that's something I think is important. I will 1st market")])
cand("C008", "Deletes trash or spam mail during the daily workflow.", "declarative, habitual workflow",
     [q("DOC020:T015", "if those are like trash or spam, I will just delete it")])
cand("C009", "Tags emails that need a follow-up task and leaves them until there is time to come back and finish the task.", "declarative, habitual workflow",
     [q("DOC020:T015", "if there's some task I have to, I have to do after reply or something. But I couldn't do it now. I would just like tag it and then leave it there. and when I'm available I will check in and finish the task.")])
cand("C010", "Keeps the inbox manageable by deleting unimportant mail, including important mails whose conversation has ended.", "declarative, self-described tip",
     [q("DOC020:T017", "the tips I follow myself to make sure that my inbox is manageable"),
      q("DOC020:T017", "I would delete those mails that are not that important to make it more clear")])
cand("C011", "Keeps separate email accounts for recruiting, school notifications and special deals as a second organizing strategy.", "declarative, self-described strategy",
     [q("DOC020:T017", "I do this by have separate emails")])
cand("C012", "Usually lists the main points in two or three sentences and asks an AI assistant tool to compose the email, then adjusts it a little.", "usually",
     [q("DOC020:T019", "I would 1st list my main point. For example, I would I would list like my purpose. and then it like in 2 or 3 sentence. And then I would ask the AI Assistant tool to compose an email for me. and I would adjust it a little bit")])
cand("C013", "Also adjusts font size and marks important sentences as bold before sending.", "usually",
     [q("DOC020:T021", "Also adjust the font size and mark the marks. The sentence. mark the important sentence as bold, and then send it.")])
cand("C014", "When sending multimedia, would probably upload it to the cloud and send a link so recipients can view it on any platform.", "would probably (personal practice)",
     [q("DOC020:T023", "If I am sending multi media, I would probably upload it to the cloud and then send the link")])
cand("C015", "Challenges that automatic categorization sometimes puts important emails into the spam folder.", "complaint / annoyance",
     [q("DOC020:T025", "sometimes there are some important emails that will like end up in the spans folder")])
cand("C016", "Would rather receive some spam than ignore important messages.", "preference (would rather)",
     [q("DOC020:T027", "because I would rather receive some spans instead of ignoring some important messages")])
cand("C017", "Would prefer editing an already-sent email instead of sending a new one, with the recipient seeing the new version and being able to view the editing history.", "would probably be better (preference)",
     [q("DOC020:T029", "It would probably be better if there's an function of editing the email instead of sending a new one"),
      q("DOC020:T029", "They could see the new email and old email, but they will see the new one. And if they want, they could see the editing history.")])
cand("C018", "Sometimes does not receive emails that were sent to the inbox, e.g. website registration mails are simply not there; calls it an obstacle.", "complaint, reliability issue",
     [q("DOC020:T033", "sometimes I would not receive some emails"),
      q("DOC020:T033", "when you register some website and then send email to your inbox, and for some reason they're just not there."),
      q("DOC020:T035", "I think that's something that is quite an obstacle for me.")])
cand("C019", "Security is not a personal concern because confidential messages are not sent through email.", "declarative, negated need",
     [q("DOC020:T033", "because I don't send confidential messages through email")])
cand("C020", "Wants built-in AI assistance in the email client; ideal scenario is typing a rough request and getting a well-organized email composed.", "definitely want",
     [q("DOC020:T037", "the feature I want is the AI assistance that is in bills in the email"),
      q("DOC020:T037", "if I just type. Dear Professor, what does the requirement for homework? One. Do we have to do? A or B, and it will just like compose and more like, well organized email for me.")])
cand("C021", "Values a warning before sending when the text says an attachment is attached but no file is attached.", "thinks it is really good",
     [q("DOC020:T037", "It will warn me before I send it.")])
cand("C022", "Wants the AI assistant to get the main point of a received email (summarization).", "would be good",
     [q("DOC020:T041", "If AI assistant could help me. Get the main point of that email.")])
cand("C023", "Wants keywords highlighted in received emails.", "suggestion",
     [q("DOC020:T045", "And this highlights the keywords something like the")])
cand("C024", "Wants not to miss keywords; example: missed a small line saying the assessment should not be taken twice and wasted time.", "wants to avoid missing",
     [q("DOC020:T047", "Yeah, and then I won't miss missed out some keywords."),
      q("DOC020:T047", "So I just missed that night, and and I was like wasting some time.")])
cand("C025", "Checks email at least five times a day (10 to 20) because she does not want to miss any message from the recruiting team.", "declarative, current frequency",
     [q("DOC020:T049", "cause I don't want to miss any message recruiting team. So I used at least 5 times a day")])
cand("C026", "Says the routine task of reading all the emails could be simplified by an AI assistant, because reading every email takes a lot of time.", "would be very helpful",
     [q("DOC020:T053", "the routing test, I think, could be simplified is by reading all the emails"),
      q("DOC020:T053", "if we have, I assistant for that, that would be very helpful, because I spend a lot of time just reading every email")])
cand("C027", "Accepts the interviewer's proposal of a periodic digest in which three emails summarize thirty.", "weak acceptance (could be one solution)",
     [q("DOC020:T054", "maybe you just get 3 emails instead of 30 emails"),
      q("DOC020:T055", "that that could be one solution")])
cand("C028", "Thinks it would be good to receive notifications for some important messages.", "would be good",
     [q("DOC020:T059", "I think it would be good to receive notification for some important messages.")])
cand("C029", "Would not fully rely on automatic importance detection unless it is really reliable, because AI can miss important messages.", "conditional, cautious",
     [q("DOC020:T059", "for me it would probably be better to not fully rely on it")])
cand("C030", "Crashing or lagging happens very rarely and she is satisfied with current reliability.", "declarative, current state",
     [q("DOC020:T061", "Crashing or lagging. Very, very few.")])
cand("C031", "Names forwarding emails as an existing feature that is important under a tight deadline.", "important (existing feature)",
     [q("DOC020:T071", "the function of forwarding the email"),
      q("DOC020:T073", "That would be very important when it comes to working on deadlines.")])
cand("C032", "Names BCC sending to all people in her group or team as an important existing feature.", "important (existing feature)",
     [q("DOC020:T071", "And BBC, like, sent to all the people in my group.")])
cand("C033", "Both forwarding and BCC are critical when working on a tight deadline.", "important",
     [q("DOC020:T073", "That would be very important when it comes to working on deadlines.")])
cand("C034", "Searching is the most important feature, used every day.", "definitely (strong ranking)",
     [q("DOC020:T087", "the most important would definitely be searching. That's really important. I use it every day")])
cand("C035", "Filtering by tags ranks below search because it could be done by searching.", "ranking with rationale",
     [q("DOC020:T087", "and filtering by tags, or like I would say it's it could be done by searching")])
cand("C036", "Scheduling is the second most important of the three features.", "probably (ranking)",
     [q("DOC020:T087", "I would say the second one will probably be scheduling")])
cand("C037", "Future feature: embed an AI assistant to help read and write emails.", "suggestion for the future",
     [q("DOC020:T091", "we could embed, embed some AI assistant to help us read and write emails")])
cand("C038", "Future idea: different category or protocol emails, where a self-identified category ID lets sender and recipient communicate; calls it possibly not practical.", "hedged idea (probably not practical)",
     [q("DOC020:T093", "we could have different category or protocol emails"),
      q("DOC020:T093", "if I self identify a category that say, given an id for 8,000, and if my friend also set up this like 8,000 in his app, then we could communicate")])
cand("C039", "Expects future email use to be mostly at work, connected with people professionally.", "expectation about future use",
     [q("DOC020:T095", "I would say, mostly at work.")])


GOALS = []


def goal(gid, statement, evidence, context, judge, origin="explicit", inference=None):
    GOALS.append({"candidate_id": gid, "statement": statement, "actor": "Stakeholder",
                  "context": context, "origin": origin, "inference": inference,
                  "evidence": evidence, "judgment": judge})


goal("G001", "Check email daily to receive messages from recruiters without losing any new information.",
     [q("DOC020:T009", "one of the goals that I would use email currently is to get the email from recruiters"),
      q("DOC020:T009", "I would check my email every day to make sure that I I didn't lose any new information on that"),
      q("DOC020:T049", "cause I don't want to miss any message recruiting team. So I used at least 5 times a day")],
     ["applying for jobs", "checked at least 5 times a day (10 to 20)"],
     {"label": "direct", "rationale": "原句明确以招聘邮件为使用目的，并说明每天检查是为了不丢新信息；检查频率另由 T049 佐证。",
      "supported_parts": ["以接收招聘方邮件为目的", "每天检查以避免漏掉新信息", "高频检查（每天 5 次以上，后又说 10 到 20 次）"], "unsupported_parts": []})

goal("G002", "Check school-broadcast news and notifications received by email.",
     [q("DOC020:T009", "my second goal would be to check about the news that broadcasted by school")],
     ["second stated goal of using email"],
     {"label": "direct", "rationale": "受访者把查看学校广播的新闻与通知列为第二个使用目标，范围与主体一致。",
      "supported_parts": ["查看学校广播的新闻/通知"], "unsupported_parts": []})

goal("G003", "Use email to book dentist or clinic appointments.",
     [q("DOC020:T011", "for personal purpose, I use it. For booking. I let's say, dentist or clinic or booking the appointment.")],
     ["personal use"],
     {"label": "direct", "rationale": "原句直接说明个人用途之一是通过邮件预约牙医或诊所，未加条件或强度限制。",
      "supported_parts": ["以邮件预约牙医/诊所"], "unsupported_parts": []})

goal("G004", "Receive merchandise sales and discount information by email.",
     [q("DOC020:T011", "I use email to get the information from merchandise, like, if they have sales or discounts, I'll get it from an email")],
     ["personal use"],
     {"label": "direct", "rationale": "原句明确把获取商品促销与折扣信息列为邮件的个人用途。",
      "supported_parts": ["接收商品促销/折扣信息"], "unsupported_parts": []})

goal("G005", "Occasionally contact friends by email.",
     [q("DOC020:T011", "and also rare. But I also use email to contact with my friends.")],
     ["rare / occasional use"],
     {"label": "direct", "rationale": "原句明确提到也用邮件联系朋友，并自带“rare”频率限定，目标表述保留该限定。",
      "supported_parts": ["用邮件联系朋友", "频率很低"], "unsupported_parts": []})

goal("G006", "Keep the inbox manageable by deleting unimportant or ended-conversation mail and by keeping separate accounts for recruiting, school and deals.",
     [q("DOC020:T017", "the tips I follow myself to make sure that my inbox is manageable"),
      q("DOC020:T017", "I would delete those mails that are not that important to make it more clear"),
      q("DOC020:T017", "I do this by have separate emails")],
     ["two strategies the stakeholder applies: deletion and separate accounts", "separate accounts cover recruiting, school notifications and special deals"],
     {"label": "direct", "rationale": "受访者明确自述目的是让收件箱“可管理”，并说出两种做法（删除与分账号）；目标保留结果状态并把选定方式写入正文与 context。",
      "supported_parts": ["以收件箱可管理为目标", "删除不重要或对话已结束的邮件", "按用途分设多个邮箱账号"], "unsupported_parts": []})

goal("G007", "Tag emails that need a follow-up task and come back to finish them when available.",
     [q("DOC020:T015", "if there's some task I have to, I have to do after reply or something. But I couldn't do it now. I would just like tag it and then leave it there. and when I'm available I will check in and finish the task.")],
     ["task must be done after replying but cannot be done at once"],
     {"label": "direct", "rationale": "原句直接说明对需要后续处理的邮件先加标记、留到有空时回来完成，动作与结果都明确；未提出具体界面方式，目标不添加实现细节。",
      "supported_parts": ["对需要后续处理的邮件加标记", "有空时回头完成该任务"],
      "unsupported_parts": []})

goal("G008", "Have a built-in AI assistant compose a well-organized email from rough main points, then adjust the draft before sending.",
     [q("DOC020:T019", "I would 1st list my main point. For example, I would I would list like my purpose. and then it like in 2 or 3 sentence. And then I would ask the AI Assistant tool to compose an email for me. and I would adjust it a little bit"),
      q("DOC020:T037", "the feature I want is the AI assistance that is in bills in the email")],
     ["input is a two or three sentence statement of purpose/main points", "assistant should be built into the client", "draft is adjusted by the user before sending"],
     {"label": "direct", "rationale": "T019 说明以要点让 AI 代写并自行调整，T037 明确希望该能力内建于邮件客户端并能生成组织良好的邮件；主体、方式与结果一致。",
      "supported_parts": ["内建（而非外部）AI 助手", "由粗略要点生成组织良好的邮件", "发送前由用户调整"], "unsupported_parts": []})

goal("G009", "Format outgoing email by adjusting font size and bolding important sentences before sending.",
     [q("DOC020:T021", "Also adjust the font size and mark the marks. The sentence. mark the important sentence as bold, and then send it.")],
     ["part of the usual compose-and-send routine"],
     {"label": "direct", "rationale": "原句描述发送前调整字号并把重要句子加粗，属于发信前的格式处理；强度为“usually”，未被表述为强制。",
      "supported_parts": ["调整字号", "把重要句子加粗", "在发送前完成"], "unsupported_parts": []})

goal("G010", "Edit an email after it has been sent so the recipient sees the corrected version while the earlier version and the edit history remain viewable.",
     [q("DOC020:T029", "It would probably be better if there's an function of editing the email instead of sending a new one"),
      q("DOC020:T029", "They could see the new email and old email, but they will see the new one. And if they want, they could see the editing history.")],
     ["after the three-second undo window has passed", "no new email is sent instead"],
     {"label": "direct", "rationale": "原句明确提出用“编辑已发邮件”取代再发一封，并说明收件人看到新版本、可查看编辑历史；三秒撤销窗口是其对照现状。",
      "supported_parts": ["发送后编辑原邮件", "以新版本呈现在收件人处", "保留并可按需查看编辑历史"], "unsupported_parts": []})

goal("G011", "Warn before sending when the email refers to an attachment that is not actually attached.",
     [q("DOC020:T037", "It will warn me before I send it."),
      q("DOC020:T037", "But I didn't attach the resume")],
     ["example: the text says to attach the resume but no file is attached"],
     {"label": "direct", "rationale": "原句以“说要附简历但没附”为例，明确希望在发送前得到警告；触发条件与时机清楚。",
      "supported_parts": ["检测提及附件但未附文件", "在发送前警告"], "unsupported_parts": []})

goal("G012", "Use an AI assistant to summarize a received email and get its main points.",
     [q("DOC020:T041", "If AI assistant could help me. Get the main point of that email."),
      q("DOC020:T043", "Yes.")],
     ["applies to received email"],
     {"label": "direct", "rationale": "受访者提出希望 AI 助手帮助抓取来信要点，采访者复述为 summarization 时回答 Yes，语义明确。",
      "supported_parts": ["对收到的邮件做摘要/提取要点"], "unsupported_parts": []})

goal("G013", "Highlight keywords and important lines in received emails so they can be scanned faster and not missed.",
     [q("DOC020:T045", "And this highlights the keywords something like the"),
      q("DOC020:T047", "Yeah, and then I won't miss missed out some keywords."),
      q("DOC020:T047", "So I just missed that night, and and I was like wasting some time.")],
     ["example: a small line said the assessment should not be taken a second time and was missed"],
     {"label": "direct", "rationale": "原句提出高亮关键词，并给出漏看一行导致浪费时间的实例；目标是让关键行不被漏看。",
      "supported_parts": ["在来信中高亮关键词", "避免漏看关键行"], "unsupported_parts": []})

goal("G014", "Reduce the time spent reading every incoming email by using an AI assistant.",
     [q("DOC020:T053", "if we have, I assistant for that, that would be very helpful, because I spend a lot of time just reading every email")],
     ["reading all emails is the routine task named as most worth simplifying"],
     {"label": "direct", "rationale": "受访者点明最想简化的例行任务是逐封读信，并说 AI 助手会有帮助，理由是耗时多；结果（减少读信时间）与手段（AI 助手）都在句中。",
      "supported_parts": ["简化逐封阅读的例行工作", "借助 AI 助手减少耗时"], "unsupported_parts": []})

goal("G015", "Prevent important emails from being classified into the spam folder, accepting extra spam rather than missing important messages.",
     [q("DOC020:T025", "sometimes there are some important emails that will like end up in the spans folder"),
      q("DOC020:T027", "because I would rather receive some spans instead of ignoring some important messages")],
     ["current automatic categorization can misplace important mail", "explicit trade-off: more spam is acceptable"],
     {"label": "direct", "rationale": "原句把重要邮件落入垃圾箱列为问题，并明确宁可多收垃圾邮件也不漏重要邮件；方向与取舍均被保留。",
      "supported_parts": ["避免重要邮件被归入垃圾箱", "接受更多垃圾邮件作为代价"], "unsupported_parts": []})

goal("G016", "Ensure inbound emails are actually delivered to the inbox instead of silently never arriving.",
     [q("DOC020:T033", "sometimes I would not receive some emails"),
      q("DOC020:T033", "when you register some website and then send email to your inbox, and for some reason they're just not there."),
      q("DOC020:T035", "I think that's something that is quite an obstacle for me.")],
     ["example: website registration or verification mail never arrives"],
     {"label": "direct", "rationale": "受访者把“有时收不到邮件”作为可靠性障碍，并给出注册邮件消失的例子；目标保留“到达收件箱”的结果。",
      "supported_parts": ["来信应实际到达收件箱", "以注册类邮件未到达为例"], "unsupported_parts": []})

goal("G017", "Notify about important incoming messages, without fully relying on automatic importance detection unless it is reliable.",
     [q("DOC020:T059", "I think it would be good to receive notification for some important messages."),
      q("DOC020:T059", "for me it would probably be better to not fully rely on it")],
     ["current clients have no good way to identify important messages", "AI importance detection may miss important mail"],
     {"label": "direct", "rationale": "原句一方面希望重要邮件有通知，另一方面明确在识别不可靠时不应完全依赖；目标把条件与保留态度一并写入。",
      "supported_parts": ["对重要邮件给出通知", "以识别可靠为前提，不完全依赖自动判断"], "unsupported_parts": []})

goal("G018", "Search emails quickly and reliably, including filtering by tags, as the highest-priority feature used every day.",
     [q("DOC020:T087", "the most important would definitely be searching. That's really important. I use it every day"),
      q("DOC020:T087", "and filtering by tags, or like I would say it's it could be done by searching")],
     ["ranking question among searching, filtering and scheduling", "highest rank, used daily"],
     {"label": "direct", "rationale": "受访者把搜索列为最重要且每天使用，并说按标签筛选可由搜索完成；排序与筛选从属关系都被保留。",
      "supported_parts": ["搜索为最高优先级、每天使用", "按标签筛选视为可由搜索完成"], "unsupported_parts": []})

goal("G019", "Schedule emails to be sent at a chosen later time, as the second-priority feature.",
     [q("DOC020:T087", "I would say the second one will probably be scheduling")],
     ["ranking: second after search"],
     {"label": "direct", "rationale": "在排序问题中，排期发送被列为第二重要；原句未给出具体时间粒度，目标不添加数量。",
      "supported_parts": ["排期发送排在第二位"], "unsupported_parts": []})

goal("G020", "Forward received emails, a feature the stakeholder calls important when working under a tight deadline.",
     [q("DOC020:T071", "the function of forwarding the email"),
      q("DOC020:T073", "That would be very important when it comes to working on deadlines.")],
     ["existing feature", "tight-deadline scenario"],
     {"label": "direct", "rationale": "原句把转发列为现有重要功能，并说明在赶截止期时很重要；主体、情境与强度一致。",
      "supported_parts": ["转发邮件", "在截止期情境下重要"], "unsupported_parts": []})

goal("G021", "Send BCC emails to all members of a group or team, a feature the stakeholder calls important under a tight deadline.",
     [q("DOC020:T071", "And BBC, like, sent to all the people in my group."),
      q("DOC020:T073", "That would be very important when it comes to working on deadlines.")],
     ["'BBC' in the transcript is BCC", "used to reach the whole group quickly under a deadline"],
     {"label": "direct", "rationale": "原句明确以 BCC 方式发给组内所有人，并确认用于短时间触达多人、在截止期情境下重要；转写中的 BBC 按原拼写引用但语义为 BCC。",
      "supported_parts": ["以 BCC 发给组内所有人", "用于截止期下快速触达多人"], "unsupported_parts": []})

goal("G022", "Support category-based addressing so that a sender and a recipient who share a self-defined category ID can communicate.",
     [q("DOC020:T093", "we could have different category or protocol emails"),
      q("DOC020:T093", "if I self identify a category that say, given an id for 8,000, and if my friend also set up this like 8,000 in his app, then we could communicate"),
      q("DOC020:T093", "I could set a tag categories for recruiting notifications for Hr. They could also set up that, so we could communicate")],
     ["stakeholder herself says it is probably not that practical", "category ID shared between two users, example 8000", "recruiting/HR tag categories as a second example"],
     {"label": "direct", "rationale": "原句设想了按自定类别/协议寻址、双方共享同一类别 ID 即可通信，并给出招聘/HR 例子；同时自带“可能不实用”的限定，已写入 context。",
      "supported_parts": ["按类别/协议寻址", "双方共享同一类别 ID 才可互通", "招聘/HR 类别示例", "自评为可能不实用"], "unsupported_parts": []})

goal("G023", "Embed an AI assistant in the email client to help read and write emails.",
     [q("DOC020:T091", "we could embed, embed some AI assistant to help us read and write emails")],
     ["stated as a future feature"],
     {"label": "direct", "rationale": "原句明确把“嵌入 AI 助手帮助读写邮件”作为未来要加入的能力；未限定实现细节。",
      "supported_parts": ["内嵌 AI 助手", "帮助读与写邮件"], "unsupported_parts": []})

# ---------------- relations ----------------
REL = [
    {"relation_id": "R1", "source_id": "G008", "target_id": "G023", "type": "operationalization",
     "status": "supported", "conditions": [], "assumptions": [],
     "rationale": "内建 AI 助手按要点代写邮件，是“AI 助手帮助写邮件”的具体实现方式；T091 把嵌入助手与读写帮助直接并述。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC020:T091", "quote": "we could embed, embed some AI assistant to help us read and write emails", "role": "basis"}]},
    {"relation_id": "R2", "source_id": "G012", "target_id": "G023", "type": "operationalization",
     "status": "supported", "conditions": [], "assumptions": [],
     "rationale": "AI 摘要来信要点是“AI 助手帮助读邮件”的具体方式，T041 直接以 AI 助手作为该能力的主体。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC020:T041", "quote": "If AI assistant could help me. Get the main point of that email.", "role": "basis"}]},
    {"relation_id": "R3", "source_id": "G012", "target_id": "G014", "type": "contribution",
     "status": "supported", "conditions": ["邮件内容可被摘要"], "assumptions": [],
     "rationale": "摘要减少逐封通读所需时间，直接帮助“减少读信时间”的目标；T053 说明读信耗时是待简化的问题，AI 辅助被认为有帮助。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC020:T053", "quote": "if we have, I assistant for that, that would be very helpful, because I spend a lot of time just reading every email", "role": "basis"}]},
    {"relation_id": "R4", "source_id": "G013", "target_id": "G014", "type": "contribution",
     "status": "supported", "conditions": ["关键词高亮识别正确"], "assumptions": [],
     "rationale": "高亮关键词让扫读更快并减少漏看后的返工，从而帮助减少读信时间；T047 的漏看实例说明漏看会造成时间浪费。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC020:T047", "quote": "So I just missed that night, and and I was like wasting some time.", "role": "basis"}]},
    {"relation_id": "R5", "source_id": "G015", "target_id": "G001", "type": "contribution",
     "status": "proposed", "conditions": ["落入垃圾箱的邮件属于招聘类重要邮件"], "assumptions": ["招聘邮件是受访者最不愿漏掉的一类重要邮件"],
     "rationale": "避免重要邮件被归入垃圾箱可减少漏掉招聘信息的风险，但原文没有把垃圾误判具体指向招聘邮件，仅能作为待确认联系。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC020:T027", "quote": "because I would rather receive some spans instead of ignoring some important messages", "role": "basis"}]},
]

GROUPS = [
    {"group_id": "GR1", "parent_id": "G023", "child_ids": ["G008", "G012"], "kind": "and",
     "status": "proposed", "completeness": "partial",
     "rationale": "撰写与阅读两侧各有一个 AI 功能，可作为“AI 助手帮助读写邮件”的展开候选；但“read”的范围未界定，写侧也还有改已发邮件与附件检查，不能声称整组已充分。",
     "assumptions": ["AI 助手能力可按撰写与阅读两类划分", "父目标中的读写指日常收发邮件的内容处理"],
     "evidence_ids": [], "relation_ids": ["R1", "R2"],
     "evidence_quotes": [{"source_id": "DOC020:T091", "quote": "we could embed, embed some AI assistant to help us read and write emails", "role": "basis"}],
     "checks": [
         {"kind": "normal", "origin": "analysis_assumption",
          "scenario": "用户在客户端内需要起草邮件并快速读懂来信：AI 代写覆盖“写”，AI 摘要覆盖“读”。",
          "outcome": "supports",
          "rationale": "两个子目标分别对应“写”和“读”，方向一致，可视为父目标的展开。"},
         {"kind": "exception", "origin": "analysis_assumption",
          "scenario": "阅读侧还需要关键词高亮（G013）与重要邮件提醒（G017），写作侧还需要附件检查（G011）与已发邮件修正（G010）；若“帮助读写”包含这些，本组不充分。",
          "outcome": "unknown",
          "rationale": "原文未界定“read and write”的边界，无法确认这两个子目标足以覆盖父目标。"}]},
    {"group_id": "GR2", "parent_id": "G014", "child_ids": ["G012", "G013"], "kind": "and",
     "status": "proposed", "completeness": "partial",
     "rationale": "摘要与关键词高亮都直接缓解逐封通读的负担，可作为“减少读信时间”的展开候选；但原文未声称两者合起来足以消除逐封阅读。",
     "assumptions": ["收件箱邮件以文字内容为主"],
     "evidence_ids": [], "relation_ids": ["R3", "R4"],
     "evidence_quotes": [{"source_id": "DOC020:T053", "quote": "because I spend a lot of time just reading every email", "role": "basis"}],
     "checks": [
         {"kind": "normal", "origin": "analysis_assumption",
          "scenario": "收件箱积压大量邮件时，先读摘要、再靠关键词定位重点，可少读全文。",
          "outcome": "supports",
          "rationale": "两个子目标都减少逐封通读，联合作用于同一目标。"},
         {"kind": "exception", "origin": "analysis_assumption",
          "scenario": "邮件需要据以执行任务、回复或查看附件/链接时，仍必须读全文或打开邮件，摘要与高亮不足以覆盖。",
          "outcome": "unknown",
          "rationale": "该异常场景未在原文讨论，完整性无法确认。"}]},
]

QUESTIONS = [
    {"target_type": "goal", "target_id": "G015",
     "message": "垃圾邮件误判与“不想漏招聘信息”是否属于同一情境？若重要邮件包含招聘邮件，R5 可升为有依据联系；原文未明示。"},
    {"target_type": "goal", "target_id": "G023",
     "message": "“help us read and write emails”是否包括关键词高亮、分类、提醒与附件检查？这决定 GR1 能否声称完整。"},
    {"target_type": "goal", "target_id": "G014",
     "message": "采访者提出的周期性汇总（三封代替三十封）是否应作为独立的减负方式？受访者只回答 could be one solution，未采纳，故未建目标。"},
    {"target_type": "group", "target_id": "GR2",
     "message": "需要按邮件执行任务（回复、打开附件或链接）时，摘要加高亮是否仍能减少通读时间？该异常场景未解决。"},
    {"target_type": "relation", "target_id": "R5",
     "message": "是否应把“重要邮件”限定为招聘类邮件，从而确认 G015 对 G001 的贡献？"},
    {"target_type": "model", "target_id": "DOC020-goal-model",
     "message": "关系检查记录（已检查但无依据，故未建边）：G002/G003/G004/G005 仅并列列举使用目的，彼此无目的-手段或先后原句；G020 与 G021 同属截止期情境下的并列功能，无相互支撑句；G016（投递可靠性）与 G001 之间，原文例子是注册验证邮件而非招聘邮件；G018（搜索）与 G001 之间，原文只说每天使用但未说搜索招聘邮件；G017（重要邮件通知）与 G001 之间同样缺原句；G010（改已发邮件）与 G008（AI 代写）分属不同环节，无先后结果依据；G022（类别寻址）无任何其他目标与之构成目的或手段关系。以上均为逐对核对后的结论，未评估的对不写成 rejected。"},
]

REVIEW_Q = [
    {"candidate_ids": ["G022"], "question": "类别/协议寻址被受访者自己称为“可能不实用”，是否保留为正式目标？",
     "reason": "语气是设想并自我限定，采纳程度未知。"},
    {"candidate_ids": ["G017"], "question": "重要邮件提醒是否必须等识别可靠后才提供，还是可以先以较低可靠性上线？",
     "reason": "条件强度直接影响目标表述。"},
]

LIMITS = [
    "访谈为口语转写，个别词按原拼写引用并据上下文理解：'market'（疑为 mark）、'BBC'（BCC）、'routing test'（疑为 routine task）、'spans'（spam）。未改写原文。",
    "受访者对安全/隐私明确表示无个人需求，未据此生成目标。",
    "仅有访谈材料，未核对产品现状或既有实现；目标均为受访者表达的期望或对现状做法的推断。",
]

# ---------------- ledger ----------------
WIN = [f"DOC020:W{n:04d}" for n in range(1, 52)]

ENTRIES = [
    ("C001", "exclude", [], "访谈元话语，希望自己的经验帮助研究者理解用户，不是产品目标。"),
    ("C002", "keep", ["G001"], "保留招聘邮件用途与“每天检查以免漏新信息”的结果。"),
    ("C003", "keep", ["G002"], "保留学校新闻/通知的查看目标。"),
    ("C004", "keep", ["G003"], "保留个人预约用途。"),
    ("C005", "keep", ["G004"], "保留商品促销信息用途。"),
    ("C006", "keep", ["G005"], "保留联系朋友的用途，并保留“rare”频率限定。"),
    ("C007", "exclude", [], "既有工作流中的分诊动作（先标记看起来重要的邮件），未提出改进或新要求；其质量诉求由不遗漏重要邮件的目标承接。"),
    ("C008", "merge", ["G006"], "删除垃圾/无用邮件与 G006 的清理策略同义，并入同一目标。"),
    ("C009", "keep", ["G007"], "标记待办邮件并回访构成一个独立目标，由 G007 承接。"),
    ("C010", "keep", ["G006"], "主候选：以删除保持收件箱可管理，含已结束对话的邮件。"),
    ("C011", "merge", ["G006"], "分账号是同一“收件箱可管理”目的下的第二种策略，并入 G006 的 context。"),
    ("C012", "keep", ["G008"], "保留以要点让 AI 代写并自行调整的撰写方式。"),
    ("C013", "keep", ["G009"], "字号与加粗是发送前的独立格式动作，单独成目标。"),
    ("C014", "exclude", [], "受访者描述自己的多媒体发送习惯（上传云端发链接），未表达对客户端的要求；“更易跨平台查看”是解释性理由。"),
    ("C015", "keep", ["G015"], "重要邮件落入垃圾箱是明确问题，保留避免该结果的目标。"),
    ("C016", "merge", ["G015"], "“宁可多收垃圾邮件也不漏重要邮件”是同一目标的取舍，并入。"),
    ("C017", "keep", ["G010"], "编辑已发邮件及其版本/历史呈现构成一个目标。"),
    ("C018", "keep", ["G016"], "来信未到达是可靠性障碍，保留目标。"),
    ("C019", "exclude", [], "受访者明确表示个人不使用保密邮件、安全不是问题；否定性陈述不构成目标。"),
    ("C020", "merge", ["G008"], "内建 AI 助手与理想撰写场景和 C012 同义，并入 G008。"),
    ("C021", "keep", ["G011"], "发送前附件缺失警告是独立目标。"),
    ("C022", "keep", ["G012"], "摘要/抓取要点单独成目标。"),
    ("C023", "keep", ["G013"], "关键词高亮单独成目标。"),
    ("C024", "merge", ["G013"], "不漏看关键词是同一高亮目标的结果与实例。"),
    ("C025", "merge", ["G001"], "每日多次检查是 G001“每天检查以免漏信息”的频率佐证，并入。"),
    ("C026", "keep", ["G014"], "以 AI 助手减少逐封读信耗时单独成目标。"),
    ("C027", "exclude", [], "采访者提出的定期汇总方案，受访者只答“could be one solution”，属弱接受，不构成独立目标。"),
    ("C028", "keep", ["G017"], "重要邮件通知单独成目标。"),
    ("C029", "merge", ["G017"], "对自动识别的保留态度是同一通知目标的可靠性条件，并入 context。"),
    ("C030", "exclude", [], "当前几乎不崩溃/卡顿且对可靠性满意，是现状陈述，无维持或改善意图。"),
    ("C031", "keep", ["G020"], "转发功能单独成目标。"),
    ("C032", "keep", ["G021"], "BCC 群发单独成目标（转写为 BBC）。"),
    ("C033", "split", ["G020", "G021"], "截止期限定同时修饰转发与 BCC 两项功能，分别并入两个目标的 context。"),
    ("C034", "keep", ["G018"], "搜索为最高优先级且每天使用，保留。"),
    ("C035", "merge", ["G018"], "按标签筛选被视为可由搜索完成，并入 G018 的 context。"),
    ("C036", "keep", ["G019"], "排期发送单独成目标，保留第二位排序。"),
    ("C037", "keep", ["G023"], "内嵌 AI 助手帮助读写是明确的未来功能目标。"),
    ("C038", "keep", ["G022"], "类别/协议寻址自成目标，保留受访者的自我限定。"),
    ("C039", "exclude", [], "对未来使用场景的预期（主要在工作、职业性联系），是背景而非要求。"),
]

CHECKS = [
    ("S1", [q("DOC020:T009", "one of the goals that I would use email currently is to get the email from recruiters"),
            q("DOC020:T009", "my second goal would be to check about the news that broadcasted by school")],
     ["C002", "C003"], ["G001", "G002"], "represented", "两个并列使用目的分别落到 G001、G002，未合并。"),
    ("S2", [q("DOC020:T011", "for personal purpose, I use it. For booking. I let's say, dentist or clinic or booking the appointment.")],
     ["C004"], ["G003"], "represented", "预约用途单独承接。"),
    ("S3", [q("DOC020:T015", "if that's something I think is important. I will 1st market")],
     ["C007"], [], "excluded", "分诊时先标记重要邮件的动作属既有用法描述，无独立要求依据。"),
    ("S4", [q("DOC020:T015", "I would just like tag it and then leave it there. and when I'm available I will check in and finish the task.")],
     ["C009"], ["G007"], "represented", "待办标记与回访由 G007 承接，判断为 inferred。"),
    ("S5", [q("DOC020:T017", "the tips I follow myself to make sure that my inbox is manageable"),
            q("DOC020:T017", "I do this by have separate emails")],
     ["C010", "C011"], ["G006"], "represented", "目的与两种策略都保留在 G006 的正文与 context。"),
    ("S6", [q("DOC020:T029", "It would probably be better if there's an function of editing the email instead of sending a new one")],
     ["C017"], ["G010"], "represented", "改已发邮件的核心动作与历史呈现由 G010 承接。"),
    ("S7", [q("DOC020:T037", "the feature I want is the AI assistance that is in bills in the email"),
            q("DOC020:T037", "It will warn me before I send it.")],
     ["C020", "C021"], ["G008", "G011"], "represented", "内建代写与附件警告拆为两个目标。"),
    ("S8", [q("DOC020:T047", "Yeah, and then I won't miss missed out some keywords.")],
     ["C024"], ["G013"], "represented", "不漏关键词并入高亮目标的结果。"),
    ("S9", [q("DOC020:T053", "if we have, I assistant for that, that would be very helpful, because I spend a lot of time just reading every email")],
     ["C026"], ["G014"], "represented", "读信耗时与 AI 辅助由 G014 承接。"),
    ("S10", [q("DOC020:T059", "I think it would be good to receive notification for some important messages."),
             q("DOC020:T059", "for me it would probably be better to not fully rely on it")],
     ["C028", "C029"], ["G017"], "represented", "通知与可靠性条件合并为一个带条件的目标。"),
    ("S11", [q("DOC020:T054", "maybe you just get 3 emails instead of 30 emails"),
             q("DOC020:T055", "that that could be one solution")],
     ["C027"], [], "excluded", "采访者方案加弱接受，未形成明确要求；保留为问题。"),
    ("S12", [q("DOC020:T061", "Crashing or lagging. Very, very few.")],
     ["C030"], [], "excluded", "现状良好且无维持意图，不造目标。"),
    ("S13", [q("DOC020:T087", "the most important would definitely be searching. That's really important. I use it every day"),
             q("DOC020:T087", "I would say the second one will probably be scheduling")],
     ["C034", "C035", "C036"], ["G018", "G019"], "represented", "排序保留：搜索第一、排期第二，筛选并入搜索。"),
    ("S14", [q("DOC020:T091", "we could embed, embed some AI assistant to help us read and write emails")],
     ["C037"], ["G023"], "represented", "内嵌 AI 助手目标由 G023 承接，并作为 GR1 的父目标候选。"),
    ("S15", [q("DOC020:T093", "we could have different category or protocol emails"),
             q("DOC020:T093", "if I self identify a category that say, given an id for 8,000, and if my friend also set up this like 8,000 in his app, then we could communicate")],
     ["C038"], ["G022"], "represented", "类别寻址与共享 ID 条件保留在 G022。"),
    ("S16", [q("DOC020:T033", "because I don't send confidential messages through email")],
     ["C019"], [], "excluded", "明确否定安全需求，不生成目标。"),
    ("S17", [q("DOC020:T023", "I would probably upload it to the cloud and then send the link")],
     ["C014"], [], "excluded", "属个人发送习惯，未对客户端提出要求。"),
]

ledger = {
    "model": "DeepSeek-V4.1-Flash", "temperature": "unknown",
    "budget": "1 initial pass + <=2 repair rounds", "usage": "unknown",
    "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    "prompt_revision": "task-prompt-v1", "planned_passes": 1,
    "stop_reason": "完成一次全量窗口提取与全篇回查；精化判断未找到可支撑成立的组，按预算停止并保留待确认问题。",
    "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                "window_results": [{"window_id": w, "status": "processed", "reason": ""} for w in WIN]}],
    "full_context_review": {"status": "completed",
                            "reason": "回看 104 轮全部片段：核对 T009/T011 用途列举的并列关系、T015/T017 流程与两种策略的指代、T029 改发邮件的新旧版本、T045-T047 'this' 的指代、T053-T055 采访者提议与弱接受、T059 通知的可靠性条件、T071-T075 'BBC' 实为 BCC、T087 三功能排序、T091-T093 未来功能与自我限定；未发现与已提取目标相反的明确证据。"},
    "entries": [{"candidate_id": cid, "disposition": d, "final_goal_ids": g, "reason": r} for cid, d, g, r in ENTRIES],
    "source_checks": [{"check_id": sid, "evidence_candidates": ev, "candidate_ids": cids,
                       "final_goal_ids": gids, "outcome": oc, "reason": r} for sid, ev, cids, gids, oc, r in CHECKS],
}

spec = {
    "document_id": "DOC020",
    "raw_candidates": C,
    "goals": GOALS,
    "review_questions": REVIEW_Q,
    "limitations": LIMITS,
    "ledger": ledger,
    "decisions": {"relations": REL, "groups": GROUPS, "questions": QUESTIONS, "reassessments": []},
}

# ---- verify quotes ----
problems = []
seen_q = {}


def check_ev(tag, e, strict=False, owner=None):
    sid, quote = e["source_id"], e["quote"]
    text = TURNS.get(sid)
    if text is None:
        problems.append(f"{tag}: unknown source {sid}")
        return
    n = text.count(quote)
    if n != 1:
        problems.append(f"{tag}: {sid} count={n} :: {quote[:70]}")
    owner = owner or tag
    if (owner, sid, quote) in seen_q:
        problems.append(f"{tag}: duplicate quote within the same object :: {quote[:50]}")
    seen_q[(owner, sid, quote)] = tag


for c in spec["raw_candidates"]:
    for e in c["evidence"]:
        check_ev(c["candidate_id"], e)
for g in spec["goals"]:
    for e in g["evidence"]:
        check_ev(g["candidate_id"], e)
for r in REL:
    for e in r["evidence_quotes"]:
        check_ev(r["relation_id"], e, strict=True)
for g in GROUPS:
    for e in g["evidence_quotes"]:
        check_ev(g["group_id"], e, strict=True)
for s in ledger["source_checks"]:
    for e in s["evidence_candidates"]:
        check_ev(s["check_id"], e)

# goal ids referenced by entries / checks must exist
gids = {g["candidate_id"] for g in spec["goals"]}
cids = {c["candidate_id"] for c in spec["raw_candidates"]}
for cid, d, gs, _ in ENTRIES:
    assert cid in cids, cid
    for gid in gs:
        assert gid in gids, gid
for s in ledger["source_checks"]:
    for cid in s["candidate_ids"]:
        assert cid in cids, cid
    for gid in s["final_goal_ids"]:
        assert gid in gids, gid

if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
else:
    print(f"quotes ok: {len(seen_q)} unique evidence quotes; goals={len(GOALS)} candidates={len(C)}")
(A / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("written spec.json")
