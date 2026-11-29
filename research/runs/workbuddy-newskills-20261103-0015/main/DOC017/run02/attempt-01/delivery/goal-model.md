# 目标模型

版本：v1。人工待审。

- Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
- Deliver a job update at the moment a posting appears while the applicant is actively looking for a job.
  适用条件：when the applicant is actively looking for a job
- Deliver job updates once a week while the applicant is not actively looking for a job.
  适用条件：when the applicant is not actively looking for a job
- Deliver job updates by email, preferably to a professional email address.
- Keep mobile job notifications from filling up the phone's notification tab.
  适用条件：mobile notifications are otherwise acceptable
- Keep the job update email concise while still containing the details the applicant needs.
- Include a direct apply button in the email so the applicant can apply without navigating to the app and the company portal.
  适用条件：the email is the chosen update channel
- Provide a complete job update inside the email, with all the details present there.
  适用条件：the email is the chosen update channel
- Show the reviews from current employees, the work the team does, the tech stack in use, and how the applicant would contribute.
- Present job details such as the tech stack in list, card or table formats that are easy to scan.
- Avoid missing important job opportunities because the notification stream is noisy or inaccurate.
- Assess a posting's fit by matching its required skill set against the applicant's skills.
- Factor work eligibility (such as visa status and required experience) into the relevance assessment.
- Build the job list from the applicant's stored profile (roles, work experience, skills, projects) so that no additional filters are needed.
  适用条件：the profile already holds roles, experience and skills
- Let the applicant customise a few search keywords in the profile to improve result relevance.
- Let the applicant mark a posting as uninteresting so it stops appearing in the list.
- Let the applicant apply quickly and directly, without being routed to another site or waiting for a manual hand-off.
  适用条件：applying through the platform or the email update
- Show the job description and the responsibilities in separate UI sections.
- Provide an integrated in-page view of the company's job portal, carrying the applicant's details over to the company site.
  适用条件：integration with the company's job portal is available
- Exclude postings that are six months to a year old from the job updates.
  适用条件：posting date is available in the update
- Avoid making the applicant re-enter details already provided in the resume, while still allowing custom details for a few roles.
  适用条件：exception: details may still be customised for a few roles
- Provide built-in saving and tracking of interesting jobs inside the job portal.
- Keep the applicant's profile details persistent so they do not have to be entered again.
- Keep the applicant's job applications private from other users.
- Prevent the applicant's data from being exposed to people outside the platform.
- Use AI features to identify job openings that fit the applicant.
- Require AI-written application content to be verified by the applicant instead of being sent automatically.
  适用条件：AI is used to draft application content
- Provide a quick apply button on the job posting.
- Show the status of each application the applicant has submitted.
- Provide employer feedback on applications so the applicant can improve future applications.
  适用条件：employers provide feedback data

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Include a direct apply button in the email so the applicant can apply without navigating to the app and the company portal. —[实现方式]→ Let the applicant apply quickly and directly, without being routed to another site or waiting for a manual hand-off.
  依据：邮件内直接申请按钮是“申请不必跳转”的一种实现方式；原文把按钮与“不必浪费时间去应用再跳公司门户”直接连在一起。
  条件／假设：邮件为更新渠道
- 有依据的联系：Provide an integrated in-page view of the company's job portal, carrying the applicant's details over to the company site. —[实现方式]→ Let the applicant apply quickly and directly, without being routed to another site or waiting for a manual hand-off.
  依据：内嵌公司门户视图把申请留在平台内，服务于“不被转到其他站点”的目的；跳转被视为多余努力正是原文理由。
  条件／假设：公司门户可集成
- 有依据的联系：Provide an integrated in-page view of the company's job portal, carrying the applicant's details over to the company site. —[实现方式]→ Avoid making the applicant re-enter details already provided in the resume, while still allowing custom details for a few roles.
  依据：内嵌视图并已把本人资料带到公司站点，是避免重复填写的一种实现方式；原文将二者写在同一句偏好中。
  条件／假设：公司站点接收已填资料
- 有依据的联系：Provide a quick apply button on the job posting. —[实现方式]→ Let the applicant apply quickly and directly, without being routed to another site or waiting for a manual hand-off.
  依据：列表上的快速申请按钮让投递在列表处发起，减少进入其他站点的步骤，服务于直接/快速申请。
- 有依据的联系：Assess a posting's fit by matching its required skill set against the applicant's skills. —[有助于]→ Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
  依据：按技能集匹配判断岗位有助于让更新列表与本人技能相符，但单独不保证领域、时效与资质的完整覆盖。
- 有依据的联系：Build the job list from the applicant's stored profile (roles, work experience, skills, projects) so that no additional filters are needed. —[有助于]→ Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
  依据：由资料（角色、经历、技能、项目）生成列表有助于岗位与本人条件相符，并省去重复筛选。
- 有依据的联系：Let the applicant customise a few search keywords in the profile to improve result relevance. —[有助于]→ Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
  依据：自定义少量搜索关键词有助于获得更相关的结果，属帮助而非充分保证。
- 有依据的联系：Keep mobile job notifications from filling up the phone's notification tab. —[有助于]→ Avoid missing important job opportunities because the notification stream is noisy or inaccurate.
  依据：控制通知数量、不占满通知栏有助于避免重要岗位被大量通知淹没，从而减少漏失。
- 有依据的联系：Let the applicant mark a posting as uninteresting so it stops appearing in the list. —[有助于]→ Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
  依据：把无关岗位标记为不感兴趣有助于后续列表保持相关，是帮助关系而非充分条件。
- 有依据的联系：Use AI features to identify job openings that fit the applicant. —[实现方式]→ Receive job updates limited to roles in the applicant's domain (such as software engineering or machine learning) and matching his skill set.
  依据：用 AI 识别岗位是实现“收到匹配更新”的一条实现路径；原文称其用于识别岗位很好，但未声称唯一或充分。
  条件／假设：AI 识别基于本人资料

## 需要确认

- G008（邮件内包含全部信息）与 G006/G007 是同一要求的不同层级，还是应合并为一个目标？
- 资料持久化是对现有产品的赞许，还是对未来应用的维持要求？
- HR 与招聘机构视角的目标未纳入（原文仅列为受益方），是否需要补充？
- 已逐一评估精化组候选：G001 与 G012/G014/G015 只是贡献关系，无法声称共同充分（缺时效、资质与领域过滤的完整覆盖）；G017 与 G007/G019/G028 是并列实现方式而非 AND 子目标；故只保留 GR1 且未成立。
- T019 的申请取舍顺序（角色>薪资>地点>公司声誉）未转为排序目标，是否需要把它作为岗位排序或展示要求？
- 雇主门户要求单独注册或填写问题时（T011），快速申请按钮能否真正完成投递，仍需确认。
- 雇主反馈依赖外部雇主提供数据，应用侧能否获得尚不明确。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 转写稿存在识别噪声（如 list cars、what text、Eas、no wrecking），引文按原文逐字符保留，个别词义依赖上下文判断。
- 受访者为单一求职者，未包含招聘方或平台运营方的直接陈述。
- 未评估实现可行性、外部数据可得性（雇主反馈、公司门户集成）与合规要求。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
