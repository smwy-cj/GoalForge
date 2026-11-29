# 目标模型

版本：v1。人工待审。

- Check email daily to receive messages from recruiters without losing any new information.
  适用条件：applying for jobs；checked at least 5 times a day (10 to 20)
- Check school-broadcast news and notifications received by email.
  适用条件：second stated goal of using email
- Use email to book dentist or clinic appointments.
  适用条件：personal use
- Receive merchandise sales and discount information by email.
  适用条件：personal use
- Occasionally contact friends by email.
  适用条件：rare / occasional use
- Keep the inbox manageable by deleting unimportant or ended-conversation mail and by keeping separate accounts for recruiting, school and deals.
  适用条件：two strategies the stakeholder applies: deletion and separate accounts；separate accounts cover recruiting, school notifications and special deals
- Tag emails that need a follow-up task and come back to finish them when available.
  适用条件：task must be done after replying but cannot be done at once
- Have a built-in AI assistant compose a well-organized email from rough main points, then adjust the draft before sending.
  适用条件：input is a two or three sentence statement of purpose/main points；assistant should be built into the client；draft is adjusted by the user before sending
- Format outgoing email by adjusting font size and bolding important sentences before sending.
  适用条件：part of the usual compose-and-send routine
- Edit an email after it has been sent so the recipient sees the corrected version while the earlier version and the edit history remain viewable.
  适用条件：after the three-second undo window has passed；no new email is sent instead
- Warn before sending when the email refers to an attachment that is not actually attached.
  适用条件：example: the text says to attach the resume but no file is attached
- Use an AI assistant to summarize a received email and get its main points.
  适用条件：applies to received email
- Highlight keywords and important lines in received emails so they can be scanned faster and not missed.
  适用条件：example: a small line said the assessment should not be taken a second time and was missed
- Reduce the time spent reading every incoming email by using an AI assistant.
  适用条件：reading all emails is the routine task named as most worth simplifying
- Prevent important emails from being classified into the spam folder, accepting extra spam rather than missing important messages.
  适用条件：current automatic categorization can misplace important mail；explicit trade-off: more spam is acceptable
- Ensure inbound emails are actually delivered to the inbox instead of silently never arriving.
  适用条件：example: website registration or verification mail never arrives
- Notify about important incoming messages, without fully relying on automatic importance detection unless it is reliable.
  适用条件：current clients have no good way to identify important messages；AI importance detection may miss important mail
- Search emails quickly and reliably, including filtering by tags, as the highest-priority feature used every day.
  适用条件：ranking question among searching, filtering and scheduling；highest rank, used daily
- Schedule emails to be sent at a chosen later time, as the second-priority feature.
  适用条件：ranking: second after search
- Forward received emails, a feature the stakeholder calls important when working under a tight deadline.
  适用条件：existing feature；tight-deadline scenario
- Send BCC emails to all members of a group or team, a feature the stakeholder calls important under a tight deadline.
  适用条件：'BBC' in the transcript is BCC；used to reach the whole group quickly under a deadline
- Support category-based addressing so that a sender and a recipient who share a self-defined category ID can communicate.
  适用条件：stakeholder herself says it is probably not that practical；category ID shared between two users, example 8000；recruiting/HR tag categories as a second example
- Embed an AI assistant in the email client to help read and write emails.
  适用条件：stated as a future feature

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Have a built-in AI assistant compose a well-organized email from rough main points, then adjust the draft before sending. —[实现方式]→ Embed an AI assistant in the email client to help read and write emails.
  依据：内建 AI 助手按要点代写邮件，是“AI 助手帮助写邮件”的具体实现方式；T091 把嵌入助手与读写帮助直接并述。
- 有依据的联系：Use an AI assistant to summarize a received email and get its main points. —[实现方式]→ Embed an AI assistant in the email client to help read and write emails.
  依据：AI 摘要来信要点是“AI 助手帮助读邮件”的具体方式，T041 直接以 AI 助手作为该能力的主体。
- 有依据的联系：Use an AI assistant to summarize a received email and get its main points. —[有助于]→ Reduce the time spent reading every incoming email by using an AI assistant.
  依据：摘要减少逐封通读所需时间，直接帮助“减少读信时间”的目标；T053 说明读信耗时是待简化的问题，AI 辅助被认为有帮助。
  条件／假设：邮件内容可被摘要
- 有依据的联系：Highlight keywords and important lines in received emails so they can be scanned faster and not missed. —[有助于]→ Reduce the time spent reading every incoming email by using an AI assistant.
  依据：高亮关键词让扫读更快并减少漏看后的返工，从而帮助减少读信时间；T047 的漏看实例说明漏看会造成时间浪费。
  条件／假设：关键词高亮识别正确
- 待确认联系：Prevent important emails from being classified into the spam folder, accepting extra spam rather than missing important messages. —[有助于]→ Check email daily to receive messages from recruiters without losing any new information.
  依据：避免重要邮件被归入垃圾箱可减少漏掉招聘信息的风险，但原文没有把垃圾误判具体指向招聘邮件，仅能作为待确认联系。
  条件／假设：落入垃圾箱的邮件属于招聘类重要邮件；招聘邮件是受访者最不愿漏掉的一类重要邮件

## 需要确认

- 类别/协议寻址被受访者自己称为“可能不实用”，是否保留为正式目标？
- 重要邮件提醒是否必须等识别可靠后才提供，还是可以先以较低可靠性上线？
- 垃圾邮件误判与“不想漏招聘信息”是否属于同一情境？若重要邮件包含招聘邮件，R5 可升为有依据联系；原文未明示。
- “help us read and write emails”是否包括关键词高亮、分类、提醒与附件检查？这决定 GR1 能否声称完整。
- 采访者提出的周期性汇总（三封代替三十封）是否应作为独立的减负方式？受访者只回答 could be one solution，未采纳，故未建目标。
- 需要按邮件执行任务（回复、打开附件或链接）时，摘要加高亮是否仍能减少通读时间？该异常场景未解决。
- 是否应把“重要邮件”限定为招聘类邮件，从而确认 G015 对 G001 的贡献？
- 关系检查记录（已检查但无依据，故未建边）：G002/G003/G004/G005 仅并列列举使用目的，彼此无目的-手段或先后原句；G020 与 G021 同属截止期情境下的并列功能，无相互支撑句；G016（投递可靠性）与 G001 之间，原文例子是注册验证邮件而非招聘邮件；G018（搜索）与 G001 之间，原文只说每天使用但未说搜索招聘邮件；G017（重要邮件通知）与 G001 之间同样缺原句；G010（改已发邮件）与 G008（AI 代写）分属不同环节，无先后结果依据；G022（类别寻址）无任何其他目标与之构成目的或手段关系。以上均为逐对核对后的结论，未评估的对不写成 rejected。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这项联系尚待确认，不表示充分精化。
- 访谈为口语转写，个别词按原拼写引用并据上下文理解：'market'（疑为 mark）、'BBC'（BCC）、'routing test'（疑为 routine task）、'spans'（spam）。未改写原文。
- 受访者对安全/隐私明确表示无个人需求，未据此生成目标。
- 仅有访谈材料，未核对产品现状或既有实现；目标均为受访者表达的期望或对现状做法的推断。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
