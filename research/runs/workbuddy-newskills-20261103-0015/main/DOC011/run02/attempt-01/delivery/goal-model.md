# 目标模型

版本：v1。人工待审。

- Monitor students' code and follow how they are progressing on their projects when working as a teaching assistant.
  适用条件：teaching assistant for undergraduate courses；about 5 hours per week
- Collaborate asynchronously with teammates on a shared repository to get through course work.
  适用条件：student team sharing one repository；asynchronous, no in-person sessions
- Submit branch changes to the main branch through a pull request whose title and description give collaborators context to review.
  适用条件：changes prepared on a separate branch；base branch is main
- Review each other's code changes against team or personal standards and block merging into the main branch until a collaborator approves.
  适用条件：changes target the main branch；reviewer is another collaborator on the repository
- Push changes incrementally when collaborating, so collaborators have less content to review and the process keeps flowing.
  适用条件：as a collaborator with teammates
- Use larger pull requests when working alone, since I am the only reviewer.
  适用条件：no collaborators except myself；hypothetical use of pull requests when solo
- Track team work on a project board so the team can manage tasks, requirements and who is doing what.
  适用条件：project must be linked to the repository
- Record each requirement or task as an issue in the project backlog with a title, description and assignee field.
  适用条件：backlog items start unassigned
- Decide issue ownership in a team meeting and move issues from the backlog to ready so members can pick them up.
  适用条件：issues are unassigned while in backlog
- Link pull requests to issues by keyword so the project board updates automatically when a pull request merges.
  适用条件：project board linked to the repository；keyword such as resolves # used in the description
- Keep code stored in a cloud repository so work survives loss of my machine and can be pulled onto another machine.
  适用条件：machine could go corrupt or be lost
- Search public repositories by keyword and filter by language to look at other people's code.
  适用条件：public repositories only
- Keep merged pull requests as a record so I can see the history of changes made to the repository.
  适用条件：pull requests are saved rather than deleted
- Have in-product forum or blog documentation for building GitHub Actions workflows instead of relying on external sources.
  适用条件：current documentation is broad and hard to find；wish strength: it'd be great
- See a visual mapping of repository history showing branches, where they were merged and their issues on a timeline.
  适用条件：explicitly framed as nice-to-have, not essential
- Consult an integrated AI assistant for help using GitHub resources, including step-by-step guidance on making a pull request or an action file.
  适用条件：wish, adoption not confirmed
- Get AI-generated code review suggestions as an extra source of feedback when reviewing code.
  适用条件：reviewing my own code as an independent developer

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Submit branch changes to the main branch through a pull request whose title and description give collaborators context to review. —[实现方式]→ Review each other's code changes against team or personal standards and block merging into the main branch until a collaborator approves.
  依据：用 pull request 提交并填写标题与描述，是实现协作者审查的具体方式：描述直接用于让协作者理解改动并评审。
  条件／假设：changes are submitted from a branch to main
- 有依据的联系：Push changes incrementally when collaborating, so collaborators have less content to review and the process keeps flowing. —[有助于]→ Review each other's code changes against team or personal standards and block merging into the main branch until a collaborator approves.
  依据：增量推送带来的收益被明确表述为“协作者需要评审的内容更少”，对审查闸门有帮助，但不保证审查质量。
  条件／假设：collaborating with teammates
- 有依据的联系：Submit branch changes to the main branch through a pull request whose title and description give collaborators context to review. —[有助于]→ Collaborate asynchronously with teammates on a shared repository to get through course work.
  依据：受访者把 PR 合并做法与异步团队工作直接相连，并在总结处指出该做法帮助了异步流程；属于帮助而非充分保证。
  条件／假设：team cannot meet in person
- 有依据的联系：Record each requirement or task as an issue in the project backlog with a title, description and assignee field. —[有助于]→ Track team work on a project board so the team can manage tasks, requirements and who is doing what.
  依据：把任务写成 backlog 中的 issue 是项目板跟踪的输入：板上的条目即由此产生，帮助跟踪但不等于完整团队管理。
  条件／假设：Kanban board in use
- 有依据的联系：Decide issue ownership in a team meeting and move issues from the backlog to ready so members can pick them up. —[有助于]→ Track team work on a project board so the team can manage tasks, requirements and who is doing what.
  依据：团队会议定人并把 issue 移到 ready，使板面反映谁在做什么，直接支持团队管理与分工。
  条件／假设：team meets to discuss assignment
- 有依据的联系：Link pull requests to issues by keyword so the project board updates automatically when a pull request merges. —[有助于]→ Track team work on a project board so the team can manage tasks, requirements and who is doing what.
  依据：PR 合并后看板自动反映状态，减少手工维护并提升板面准确性，对跟踪有帮助但不改变跟踪目标本身。
  条件／假设：project linked to the repository；resolves keyword used
- 有依据的联系：Get AI-generated code review suggestions as an extra source of feedback when reviewing code. —[有助于]→ Review each other's code changes against team or personal standards and block merging into the main branch until a collaborator approves.
  依据：受访者把 AI 评审建议定位为自审之外的“另一个反馈来源”，对审查环节有帮助；不自称替代人工批准。
  条件／假设：independent developer reviewing own code
- 有依据的联系：See a visual mapping of repository history showing branches, where they were merged and their issues on a timeline. —[有助于]→ Keep merged pull requests as a record so I can see the history of changes made to the repository.
  依据：受访者指出线性提交记录无法给出精确历史，可视化映射被期待用于提供仓库上下文，因此有助于历史追踪。
- 有依据的联系：Consult an integrated AI assistant for help using GitHub resources, including step-by-step guidance on making a pull request or an action file. —[有助于]→ Submit branch changes to the main branch through a pull request whose title and description give collaborators context to review.
  依据：逐步引导被表述为帮助完成“发起 pull request”等动作，对 PR 提交目标有帮助，但不代表助手能自动完成提交。
  条件／假设：assistant available

## 需要确认

- 合并前必须审查的要求是否也适用于个人项目？原文说独自开发时甚至不用 PR。
- 文档诉求是要求官方论坛，还是只要更易检索的说明即可？原文并列 forum 与 blog。
- 检索他人公开代码的用途是学习参考还是复用代码？
- 审查标准是团队标准还是个人标准，两者冲突时以哪个为准？原文并列且未给优先级。
- 独作时偏好较大 PR 是否仍是当前做法？原文以 if I were to use pull requests 的假设语气表述。
- AI 助手是替代人工评审，还是仅作补充反馈？T107 的互审表述与 T097 的 AI 建议并存，采纳程度未知。
- 异步协作组缺少评审人缺位、仓库权限与站外沟通等条件，是否还有原文未提及的必要子目标？
- 项目板跟踪是否还需覆盖进度更新与评审中状态，才能共同满足团队管理？
- 已检查但无依据：G001（助教监看学生代码）与 G012（检索他人公开代码）都涉及看代码，原文分属助教职责与自学场景，未表述任何一方服务另一方，故不建联系。
- 已检查但无依据：G011（云端存放代码以防机器丢失）与 G002（异步协作完成课业）虽同在 T075-T077 的云端讨论中，原文未说明备份对协作有帮助，仅同段共现，故不建联系。
- 已检查但无依据：G005（协作时增量推送）与 G006（独作时较大 PR）为不同条件下的相反粒度偏好，原文未表述二者互为手段或彼此实现，故不建联系。
- 已检查但无依据：G014（Actions 文档/论坛愿望）与 G016（AI 助手引导 action 文件）都指向 Actions，原文未说明助手替代或补充文档，故不建联系。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 转写稿有识别噪声（combine board=Kanban board、port request=pull request、get pull=git pull），按上下文理解为对应术语，引文未改动。
- 访谈未系统询问非功能要求、优先级与采纳决定，目标清单限于受访者实际陈述范围，不声称需求穷尽。
- AI 助手相关目标为假设性愿望，未获采纳确认，保留愿望强度。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
