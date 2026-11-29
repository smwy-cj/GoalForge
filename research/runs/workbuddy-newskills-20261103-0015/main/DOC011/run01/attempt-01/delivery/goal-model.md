# 目标模型

版本：v1。人工待审。

- Collaborate asynchronously with teammates on shared course-project code in a common repository.
  适用条件：适用情境为小组课程作业（学生身份）；单人独立开发不适用
  以下各项都需满足
    - Submit changes from a working branch as a pull request with a title and description that give collaborators the context to review them.
      适用条件：改动位于独立分支，目标为主分支
    - Have a collaborator review each code change against the team's standard before it enters the main branch, approving or denying it accordingly.
      适用条件：评审者是仓库的其他协作者；标准为团队标准或评审者个人标准
    - Merge an approved pull request into the main branch so the changes become part of the official repository.
      适用条件：仅在评审通过、合并未被阻止时可用
- Prefer to push changes incrementally so that collaborators have less to review and the process keeps flowing.
  适用条件：个人偏好，非团队强制规则；单人开发时该偏好不适用：不使用 PR 或改用更大的一次性 PR
- Track and assign the team's development work on a Kanban project board, moving issues from the backlog to to-do once assignments are agreed.
  适用条件：看板项目须关联对应仓库；指派由团队会议商定；看板同时用于商定需求与改动规模/频率、查看谁在评审哪个 PR
- Link each pull request to its issue with a resolving keyword so the board reflects completion automatically when the pull request is merged.
  适用条件：看板项目已与仓库关联
- Keep the code in a cloud environment in a safe manner so that work survives machine loss and can be pulled onto another machine to continue.
  适用条件：本机可能损坏或丢失
- As a teaching assistant, monitor students' code to see how they are doing on their course projects.
  适用条件：助教身份，约每周 5 小时
- Search public repositories by keyword across GitHub, filtering by language, to examine other people's public code.
  适用条件：仅限 public 仓库及其公开的 PR、issue、讨论
- Track the history of changes to the repository through pull requests that are retained rather than deleted.
- Have a visual map of repository history showing branches, where they were merged, and related issues on a timeline (nice-to-have, not essential).
  适用条件：受访者明确其为便利性、非必需
- Have findable, GitHub-provided documentation or a discussion space (forum, blog or discussions tab) for building Actions workflows.
  适用条件：针对 GitHub Actions 的文档与工作流编写
- Have an AI assistant integrated into GitHub that users can consult to make better use of the resources available on GitHub.
  适用条件：面向未来功能的期望（would be nice），无采纳证据
- Have an AI assistant help review his own code, offer suggestions as an additional source of feedback, and guide him through steps such as making a pull request or sending an action file.
  适用条件：独立开发者自我评审情境；语气为 maybe / 设想
- Manually synchronize the local machine with the online repository by running pull and push commands.
  适用条件：同步不是自动的，需要手动执行命令
- Keep each person's in-progress work on its own branch so that it does not affect the main repository.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Submit changes from a working branch as a pull request with a title and description that give collaborators the context to review them. —[过程先后]→ Have a collaborator review each code change against the team's standard before it enters the main branch, approving or denying it accordingly.
  依据：先有带上下文的 PR 提交，评审才发生；原文按此顺序描述同一流程，不主张先后即因果。
- 有依据的联系：Have a collaborator review each code change against the team's standard before it enters the main branch, approving or denying it accordingly. —[过程先后]→ Merge an approved pull request into the main branch so the changes become part of the official repository.
  依据：评审通过（或未阻止合并）发生在合并动作之前，原文明确合并按钮位于评审状态之后。
- 有依据的联系：Prefer to push changes incrementally so that collaborators have less to review and the process keeps flowing. —[有助于]→ Have a collaborator review each code change against the team's standard before it enters the main branch, approving or denying it accordingly.
  依据：增量提交减少了协作者一次需要评审的内容量，对评审目标的负担有帮助，但不保证评审质量或充分性。
- 有依据的联系：Track and assign the team's development work on a Kanban project board, moving issues from the backlog to to-do once assignments are agreed. —[有助于]→ Collaborate asynchronously with teammates on shared course-project code in a common repository.
  依据：看板用于把开发工作拆成 issue 并商定指派，为异步协作提供任务分配基础；帮助不等于保证协作达成。
- 有依据的联系：Link each pull request to its issue with a resolving keyword so the board reflects completion automatically when the pull request is merged. —[有助于]→ Track and assign the team's development work on a Kanban project board, moving issues from the backlog to to-do once assignments are agreed.
  依据：PR 与 issue 的关联使看板在合并后自动反映完成状态，帮助看板保持准确，但不决定指派与规划。
- 有依据的联系：Have an AI assistant help review his own code, offer suggestions as an additional source of feedback, and guide him through steps such as making a pull request or sending an action file. —[范围具体化]→ Have an AI assistant integrated into GitHub that users can consult to make better use of the resources available on GitHub.
  依据：AI 代码评审是对通用 AI 助手目标在“独立开发者自我评审”情境下的具体化，原文自称其为 AI assistant。
  条件／假设：独立开发者缺少人类评审者
- 有依据的联系：Have a visual map of repository history showing branches, where they were merged, and related issues on a timeline (nice-to-have, not essential). —[有助于]→ Track the history of changes to the repository through pull requests that are retained rather than deleted.
  依据：可视化历史映射让分支与合并位置可见，弥补线性提交列表不足以呈现完整历史的问题，帮助历史追踪但不替代 PR 记录。

## 需要确认

- 增量提交是否只是受访者个人偏好？若团队要把它作为规范，需要哪些人确认？
- G012/G013/G014 属未来功能期望，是否应作为产品需求进入待办，还是仅记录为改进意向？
- G012/G013/G014 是受访者对 GitHub 未来功能的期望（would be great / really nice / maybe），缺少采纳与优先级证据；是否作为需求保留待确认。
- 增量提交是个人偏好并附单人例外，若作为团队规范需另行确认。
- 关系发现已逐对检查、确认无依据建立联系的组合：G008 与 G009（都涉及查看代码，但一为助教查看学生作业、一为检索公开仓库，无帮助/先后/实现方式依据）；G017 与 G003（原文只说分支副本不影响主仓库，未说该隔离是为避免未评审改动进入主分支，不能把 T077 读成评审门的依据）；G007/G012/G015 与其余目标（属平台使用背景或独立期望，未见支持、被支持或实现方式关系）；G004 与 G002（增量偏好作用于提交粒度，原文只把“减少评审量”归于评审目标 G003，未说影响 PR 的撰写方式）。这些组合仅同主题或方向不明，故不建边。
- 精化组判断已在全篇范围内执行：仅 GR1 满足 AND 共同充分性。另检查但未建组的候选——G005 的子步骤（建 issue / 会议决定指派 / 移到 to do）只是操作先后，原文没有“三者共同即足以完成看板管理”的自述；G010 与 G011 是单向帮助（R7），不足以构成完整替代方案；GR1 的替代方案（例如不走 PR 直接推送）原文未出现，故不设第二组。
- 转写稿含多处语音识别噪声（如 get pull、port request、combine board、canva board），按上下文分别理解为 git pull、pull request、Kanban board；引文保持原样未改动。
- 原文为单一受访者视角，团队其他成员的做法与同意情况未记录。
- G012/G013/G014 为受访者对未来功能的期望，原文无采纳或优先级证据。
- 第 17 轮中的周使用时长数字在源文件中带有编码噪声（2Â h 等），未用该片段作证据，仅记录使用模式。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
