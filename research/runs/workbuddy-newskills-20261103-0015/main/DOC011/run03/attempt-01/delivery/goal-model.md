# 目标模型

版本：v1。人工待审。

- Collaborate asynchronously with teammates on the shared repository to make code changes and complete the coursework.
  适用条件：as a student, teammates share access to the same repository
- Monitor students' code and see how they are doing on their projects as a teaching assistant.
  适用条件：teaching assistant for undergraduate courses；about 5 hours per week
- Keep code stored in a cloud environment in a safe manner so that work survives machine corruption or loss and can be pulled onto another machine.
  适用条件：in case his own machine corrupts or the work is lost
- Keep the main repository safe from unknown code changes until they have been reviewed by others.
  适用条件：changes reach the main branch through pull requests
- Ensure mutual code review with collaborators, reviewing their changes and having own changes reviewed before they are merged.
  适用条件：collaborating on the same repository；review can approve or deny changes against team or personal standards
- Track the history of repository changes through pull requests.
  适用条件：pull requests are kept rather than deleted
- Plan and assign development tasks on a project board / Kanban board so each teammate knows which issue to pick up.
  适用条件：issues start unassigned in the backlog；the team meets to decide assignment
- Link pull requests to board issues so the board updates automatically when the pull request is merged.
  适用条件：the project board must be linked to the repository
- Prefer to push code changes incrementally so collaborators have less content to review and the process keeps flowing.
  适用条件：preference applies when working with collaborators；when working alone he would not use pull requests at all and would prefer larger pull requests；GitHub has no dedicated action for incremental pushing; it depends on local commits and file count
- Have a forum, blog or discussion tab with consolidated guidance on building GitHub Actions workflows, since the current documentation is broad and hard to find.
  适用条件：current documentation is hard to find and mostly comes from external sites such as Stack Overflow
- See a visual mapping of the repository history, including where branches were created and merged and the issues with their timelines, as a nice-to-have.
  适用条件：explicitly not essential, a convenience feature；current commit history is a linear stack of timestamped changes
- Integrate an AI assistant that users can consult to make better use of the resources available on GitHub.
  适用条件：framed as a future feature wish, not an essential need
- Obtain AI-assisted code review help and suggestions as an additional source of feedback when reviewing own code.
  适用条件：solo developer self-review；his own review only gets so far

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Ensure mutual code review with collaborators, reviewing their changes and having own changes reviewed before they are merged. —[有助于]→ Keep the main repository safe from unknown code changes until they have been reviewed by others.
  依据：互相评审是原文所说的让主仓库免受未审代码影响的“great way”；评审帮助把关但不等于保证（分支权限、绕过流程等情形另计）。
  条件／假设：合入主仓库需经过协作者评审
- 有依据的联系：Plan and assign development tasks on a project board / Kanban board so each teammate knows which issue to pick up. —[有助于]→ Collaborate asynchronously with teammates on the shared repository to make code changes and complete the coursework.
  依据：用看板建 issue 规划并分配任务，为异步协作提供分工与可领取的工作单元，帮助协作推进，但不单独构成全部协作方式。
  条件／假设：团队采用共享项目看板与 backlog
- 有依据的联系：Link pull requests to board issues so the board updates automatically when the pull request is merged. —[有助于]→ Plan and assign development tasks on a project board / Kanban board so each teammate knows which issue to pick up.
  依据：PR 与 issue 关联让合并后看板状态自动更新，减少人工维护看板的工作量，帮助规划与跟踪。
  条件／假设：项目看板已关联到对应仓库；PR 描述中使用 resolves #issue 关键字
- 有依据的联系：Prefer to push code changes incrementally so collaborators have less content to review and the process keeps flowing. —[有助于]→ Ensure mutual code review with collaborators, reviewing their changes and having own changes reviewed before they are merged.
  依据：增量推送的明确理由就是给协作者更少的评审内容并保持流程顺畅，直接帮助互相评审这件事可执行。
  条件／假设：与协作者一起工作时
- 有依据的联系：See a visual mapping of the repository history, including where branches were created and merged and the issues with their timelines, as a nice-to-have. —[有助于]→ Track the history of repository changes through pull requests.
  依据：原文认为现有提交历史只是线性堆叠、不能给出精确的仓库历史，可视化映射因此帮助历史追踪，属于帮助而非充分保证。
  条件／假设：仓库存在分支创建与合并的历史
- 有依据的联系：Ensure mutual code review with collaborators, reviewing their changes and having own changes reviewed before they are merged. —[有助于]→ Collaborate asynchronously with teammates on the shared repository to make code changes and complete the coursework.
  依据：原文把互相评审放在“people collaborate on my code”的语境里，说明评审是协作的一环并帮助协作进行，但不构成协作的全部内容。
  条件／假设：协作双方都参与代码评审

## 需要确认

- 增量推送是明确的个人偏好且有单独开发的例外，是否应作为可让步偏好保留，而不当作对平台的要求？
- 三条平台改进愿望（Actions 文档、历史可视化、AI 助手）强度分别为“It'd be great / nice to have / really nice”，是否应各自独立保留而非合并为一项改进诉求？
- 三条平台改进愿望（Actions 文档、历史可视化、AI 助手）强度分别为“It'd be great / nice to have / really nice”，是否应各自独立保留而非合并为一项改进诉求？
- 三条平台改进愿望（Actions 文档、历史可视化、AI 助手）强度分别为“It'd be great / nice to have / really nice”，是否应各自独立保留而非合并为一项改进诉求？
- AI 助手（资源咨询）与 AI 评审（代码反馈）是否应视为同一愿望的两个方面，还是两个独立目标？
- AI 助手（资源咨询）与 AI 评审（代码反馈）是否应视为同一愿望的两个方面，还是两个独立目标？
- 当协作者无法及时评审时，异步协作是否需要替代的合入机制（自审后补评审、临时放宽评审等）？原文未说明，故该组仅作候选。
- AI 辅助评审是应在无协作者的单独开发场景替代人工互评，还是仅作为额外反馈来源？原文只说明“另一来源的反馈”。
- 除评审外，主仓库安全是否还依赖分支隔离与权限设置？原文未展开，贡献关系不宜视为充分。
- 访谈以描述既有使用习惯为主，多个目标（G007、G008、G009）是实践或偏好而非明确需求，采纳状态需人工确认。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为英文访谈自动转写，存在识别噪声（如 'port request' 指 pull request、'combine board' 指 Kanban board、'5Â h' 指 5 小时），按上下文理解，未做人工听辨核对。
- 说话者仅依据 speaker 字段，未独立验证身份；访谈中部分功能描述由提问引导，可能夸大既有能力。
- 多个目标来自使用者对既有做法的描述（如看板分配、PR 关联 issue），是实践而非明确需求陈述，是否作为产品要求需人工确认。
- 未读取任何其他 run 目录、参考标注或外部资料，语义判断仅基于本次原文。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
