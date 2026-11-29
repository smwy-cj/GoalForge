# -*- coding: utf-8 -*-
"""编制 DOC011 run01 spec.json：候选、最终目标、判断、联系、精化组、覆盖账本。
生成后逐条校验引文是否为对应 source_id 的精确子串，并检查唯一性。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = json.loads((ROOT / "source" / "DOC011.json").read_text(encoding="utf-8"))
TEXT = {t["source_id"]: t["text"] for t in SRC["turns"]}
WINDOWS = json.loads((ROOT / "work" / "source-windows.json").read_text(encoding="utf-8"))["windows"]
WIN_OF_TURN = {}
for _w in WINDOWS:
    for _sid in _w["source_ids"]:
        WIN_OF_TURN.setdefault(_sid, []).append(_w["window_id"])

def ev(sid, quote, role="basis"):
    return {"source_id": sid, "quote": quote, "role": role}

# ---------------------------------------------------------------- 原始候选
C = []
def cand(cid, statement, modality, ctx, origin, evidence, window_ids):
    C.append({"candidate_id": cid, "statement": statement, "actor": "Stakeholder",
              "modality": modality, "context": ctx, "origin": origin, "pass_id": "P1",
              "window_ids": window_ids, "evidence": evidence})

cand("C001", "Uses GitHub in three capacities: student, independent developer, and teaching assistant.",
     "reported role description", [], "explicit",
     [ev("DOC011:T007", "I use it as a student, as an independent developer, and I also use it as a teaching assistant for my undergraduate courses.")],
     ["DOC011:W0003", "DOC011:W0004"])
cand("C002", "Learned GitHub in freshman year because courses published code there and required pulling assignment code from repositories.",
     "reported past experience", [], "explicit",
     [ev("DOC011:T009", "my classes were, had all their code published on Github and required us to work with the Github repositories online to pull code for our assignments")],
     ["DOC011:W0005", "DOC011:W0006"])
cand("C003", "Explains that a repository is a folder containing files or code and that pulling means copying online code onto the local machine.",
     "definition", [], "explicit",
     [ev("DOC011:T011", "So Repository just refers to like a folder that contains files or other like more folders of code."),
      ev("DOC011:T013", "when I say Pull, I mean, I am essentially copying whatever code is online on the online folder or slash repository onto my local machine")],
     ["DOC011:W0006", "DOC011:W0007"])
cand("C004", "Manually synchronizes the local machine with the online repository by running pull and push commands.",
     "stated obligation (not automatic)", ["同步不是自动的，需要手动执行命令"], "explicit",
     [ev("DOC011:T015", "It's not automatically synced. But you would have to manually synchronize it by running commands, such as get pull, which will pull in the latest code from the repository, or you can run, get, push, to push your latest code into the online repository.")],
     ["DOC011:W0008", "DOC011:W0009"])
cand("C005", "As a teaching assistant, monitors and looks through students' code to see how they are doing on their course projects.",
     "stated purpose of ~5 hours weekly use", ["助教身份"], "explicit",
     [ev("DOC011:T017", "so I can monitor my students code and actually look through and see how they're doing on their in their projects.")],
     ["DOC011:W0009", "DOC011:W0010"])
cand("C006", "Describes weekly usage volume per role and works on personal projects on an ad hoc basis.",
     "reported usage volume", [], "explicit",
     [ev("DOC011:T017", "This is really just me working on my own personal projects on ad hoc basis, and with the same case use case of pushing and pulling.")],
     ["DOC011:W0009", "DOC011:W0010"])
cand("C007", "Describes himself as a medium-to-large capacity user who uses the platform throughout the entire day, on a daily basis.",
     "self-assessment", [], "explicit",
     [ev("DOC011:T019", "I would argue that I use it in like a medium large cap, large capacity"),
      ev("DOC011:T021", "A platform that I'm using throughout the entire day.")],
     ["DOC011:W0010", "DOC011:W0011"])
cand("C008", "Main goal: collaborate asynchronously with teammates on shared course-project code in a common repository, with teammates also able to update it.",
     "main goal as reported", ["小组课程作业；队友拥有仓库更新权限"], "explicit",
     [ev("DOC011:T023", "we are asynchronous collab, asynchronously collaborating on this code. We're making changes and such to get a get through of our course work.")],
     ["DOC011:W0012", "DOC011:W0013"])
cand("C009", "Opens a pull request from the branch holding the changes and fills in a title and description to give collaborators context for review.",
     "selected method", ["改动须在独立分支上，目标为主分支"], "explicit",
     [ev("DOC011:T025", "I would go and click on, pull request, go to the right side of my screen and press a green button, called New pull request."),
      ev("DOC011:T025", "And this allows me to provide context for my code changes for my collaborators, like my teammates, to review.")],
     ["DOC011:W0013", "DOC011:W0014"])
cand("C010", "Describes pull request screen layout and steps: tab list, compare-changes banner, base branch versus compare branch, green create button.",
     "UI walkthrough", [], "explicit",
     [ev("DOC011:T025", "there's a banner that takes up the full width of the screen with a base branch and a compare Branch, and the Compare Branch is the branch with the changes you want to push to the brace branch.")],
     ["DOC011:W0013", "DOC011:W0014"])
cand("C011", "A collaborator reviews the change to check it meets the team's or their personal standard before the change is made in the main branch.",
     "requirement described as how review works", [], "explicit",
     [ev("DOC011:T031", "Or, like the code, is up to standard of the team or their personal standard, to have those changes made in the main branch of the Repository.")],
     ["DOC011:W0015", "DOC011:W0016"])
cand("C012", "Reviewer either approves the change or denies it when it does not meet the standards.",
     "explicit either/or", [], "explicit",
     [ev("DOC011:T033", "Either approved, or they can also be denied if they don't meet the standards.")],
     ["DOC011:W0016", "DOC011:W0017"])
cand("C013", "Clicks Merge pull request so the approved changes are reflected and embedded into the main branch, which is what allows the collaboration.",
     "explicit action and result", ["合并仅在评审通过后进行"], "explicit",
     [ev("DOC011:T037", "and below that there would be a button that says Merge, pull, request, and once you click, that your code changes will be reflected in the main branch."),
      ev("DOC011:T039", "And that's what allows that collaboration.")],
     ["DOC011:W0018", "DOC011:W0019"])
cand("C014", "Personally prefers pushing changes incrementally so collaborators have less to review and the process keeps flowing; notes it is an individual choice and that as a solo developer he would not use pull requests or would use a larger one.",
     "personal preference, explicitly not a team rule", ["个人选择；单人开发时不使用 PR 或改用更大的 PR"], "explicit",
     [ev("DOC011:T043", "I personally prefer to do it incrementally"),
      ev("DOC011:T045", "It provides less content for my collaborators to have to review. and it keeps a more flowing process.")],
     ["DOC011:W0021", "DOC011:W0023"])
cand("C015", "Uses the Projects Kanban board to assign tasks, agree requirements and change size/frequency, and see who is reviewing which pull request.",
     "described use of a feature", ["看板须与仓库关联"], "explicit",
     [ev("DOC011:T053", "Layout or a Kanban board where you're actually assigning tasks, and you can facilitate team management that way."),
      ev("DOC011:T067", "You just have to make sure that the canva board the project is actually linked to the repository")],
     ["DOC011:W0026", "DOC011:W0027"])
cand("C016", "Creates an issue with a title and description in the backlog, then meets with the team to decide who is assigned and moves the issue from backlog to to-do.",
     "described team routine", ["我先创建 issue，指派由团队会议决定"], "explicit",
     [ev("DOC011:T059", "we would add that to the backlog, we would meet together as a team. discuss who should be assigned, what? And move those those issues that I mentioned, those entities from the backlog to another part of the combine board.")],
     ["DOC011:W0028", "DOC011:W0030"])
cand("C017", "Links a pull request to an issue with a resolving keyword (e.g. resolves #) so the Kanban board updates automatically once the pull request is merged.",
     "described convenient feature", ["项目看板已关联仓库"], "explicit",
     [ev("DOC011:T069", "I can use a feature in Github called There's keywords. and one of them, for example, is resolves."),
      ev("DOC011:T069", "when that port request is merged, the Kanban board would automatically reflect that.")],
     ["DOC011:W0033", "DOC011:W0035"])
cand("C018", "If GitHub were not available, would revert to another platform such as GitLab or an AWS service with very similar features.",
     "counterfactual answer", ["假设 GitHub 不存在"], "explicit",
     [ev("DOC011:T073", "Well, I would probably revert to a different platform that actually has the same very vote, not exact same, but very, very similar features to Github to manage git repositories.")],
     ["DOC011:W0035", "DOC011:W0036"])
cand("C019", "Stores code in a cloud environment in a safe manner, so that if the machine corrupts or is lost the work can be pulled onto another machine and continued.",
     "stated additional use case", ["本机可能损坏或丢失"], "explicit",
     [ev("DOC011:T075", "I guess another use case is just having a convenient place to store my code in a in a in a safe manner."),
      ev("DOC011:T075", "I would still have my work in a cloud environment that I could simply I'm gonna use the keyword pull onto a different machine and continue working on my code base.")],
     ["DOC011:W0036", "DOC011:W0037"])
cand("C020", "Others can keep their own work on a separate branch, which is a copy with its own changes that do not affect the main repository.",
     "feature description with stated protection", [], "explicit",
     [ev("DOC011:T077", "It's like it's a copy with its own different changes which don't affect the main repository.")],
     ["DOC011:W0037", "DOC011:W0038"])
cand("C021", "Searches public repositories by keyword (file names, variable names, code language) across GitHub and filters by language to look at other people's public code, pull requests, issues and discussions.",
     "described capability used", [], "explicit",
     [ev("DOC011:T081", "it can then search the entire Github database for public repositories that I can look at"),
      ev("DOC011:T081", "I can also filter based on language.")],
     ["DOC011:W0039", "DOC011:W0040"])
cand("C022", "Values the pull request feature because it keeps the main repository safe from unknown changes before review, and because retained pull requests give a convenient way to track history.",
     "most-liked feature with two stated benefits", [], "explicit",
     [ev("DOC011:T083", "it's a great way to make sure that the main repository stays safe from unknown code changes before they are reviewed by others."),
      ev("DOC011:T083", "It's also a very convenient way to track history. because once a pull request is made, it is it's not deleted.")],
     ["DOC011:W0040", "DOC011:W0041"])
cand("C023", "Finds the GitHub Actions documentation too broad and hard to find, mostly relying on external sources; suggests a GitHub forum, blog or discussions tab with information on building action workflows.",
     "need-improvement request / suggestion", ["现有文档难以检索"], "explicit",
     [ev("DOC011:T085", "The issue I have with this feature is their documentation overall is a little broad. or it's it's very. It's very difficult to find."),
      ev("DOC011:T085", "Could have a forum or such, or like a a blog, tab forward discussions or information on building these action workflows. It'd be great.")],
     ["DOC011:W0041", "DOC011:W0042"])
cand("C024", "Would like a visual mapping of repository history showing new branches, where they merged, and the issues on their timeline; explicitly a nice-to-have rather than essential.",
     "nice to have, not essential", ["限定为便利性、非必需"], "explicit",
     [ev("DOC011:T087", "not an essential feature, it's more so. Just like convenience. Nice to have feature."),
      ev("DOC011:T087", "It would be to see a visual mapping of the repository history.")],
     ["DOC011:W0042", "DOC011:W0043"])
cand("C025", "Would like GitHub to integrate an AI assistant that users can consult to make better use of all the resources available on GitHub.",
     "would be really nice", [], "explicit",
     [ev("DOC011:T093", "I think if a Github was to integrate such an assistant to allow users to consult with it to have better to use all the resources available on Github. It'd be really nice.")],
     ["DOC011:W0045", "DOC011:W0046"])
cand("C026", "Would like an AI assistant to help review his own code, provide suggestions as another source of feedback, and guide him through steps such as making a pull request or sending an action file.",
     "tentative wish (attributed to the solo-review situation)", ["独立开发者自我评审场景"], "explicit",
     [ev("DOC011:T097", "if I was to have maybe an AI assistant or something that would review help me with code reviews, provide suggestions."),
      ev("DOC011:T097", "or I could have a almost like an assistant to guide me through. maybe making a pull request")],
     ["DOC011:W0047", "DOC011:W0048"])
cand("C027", "Believes GitHub has everything its competitors offer and is the top platform for collaborative git environments.",
     "belief / evaluation", [], "explicit",
     [ev("DOC011:T099", "I can confidently say, like, Github has everything that has to offer.")],
     ["DOC011:W0048", "DOC011:W0049"])
cand("C028", "Junior-year iOS project group developed asynchronously: project boards with issues to plan development, pull requests to merge changes, and peer code review to keep quality high in the official repository.",
     "concrete past instance of the same workflow", ["无法凑齐线下讨论时间"], "explicit",
     [ev("DOC011:T101", "We set up our project boards to make issues to plan out the development process."),
      ev("DOC011:T101", "We said in terms of the code, we always use our pull request to merge and changes. We would look at each other's code, for, like a collaborator, reviews and help ensure, we had top quality code going into the main repository"),
      ev("DOC011:T103", "It really did help facilitate our asynchronous workflows.")],
     ["DOC011:W0049", "DOC011:W0051"])
cand("C029", "Pull request is the most-used feature: he wants to review collaborators' code and have his own code reviewed.",
     "most used feature, mutual review intent", [], "explicit",
     [ev("DOC011:T107", "I want to ensure that I review their code. If I am collaborating someone else's code. They review my code.")],
     ["DOC011:W0052", "DOC011:W0053"])

# ---------------------------------------------------------------- 最终目标
G = []
def goal(gid, statement, ctx, evidence, label, rationale, *parts):
    G.append({"candidate_id": gid, "statement": statement, "actor": "Stakeholder",
              "context": ctx, "origin": "explicit", "inference": None, "evidence": evidence,
              "judgment": {"label": label, "rationale": rationale,
                           "supported_parts": list(parts), "unsupported_parts": [],
                           "assumptions": [], "reasoning_steps": []}})

goal("G001", "Collaborate asynchronously with teammates on shared course-project code in a common repository.",
     ["适用情境为小组课程作业（学生身份）；单人独立开发不适用"], 
     [ev("DOC011:T023", "we are asynchronous collab, asynchronously collaborating on this code. We're making changes and such to get a get through of our course work.")],
     "direct", "受访者把团队协作称为主要目标，并明确说是异步协作、共同改动同一仓库代码以完成课程作业；主体、场景与结果均一致。",
     "主体为受访者及其队友", "异步协作方式", "共同仓库中的课程代码")
goal("G002", "Submit changes from a working branch as a pull request with a title and description that give collaborators the context to review them.",
     ["改动位于独立分支，目标为主分支"], 
     [ev("DOC011:T025", "I would go and click on, pull request, go to the right side of my screen and press a green button, called New pull request."),
      ev("DOC011:T025", "And this allows me to provide context for my code changes for my collaborators, like my teammates, to review.")],
     "direct", "原文完整描述了从分支发起 PR、填写标题与描述的目的（让协作者带着上下文评审）；标题/描述是该选定方式的组成部分，未额外扩大范围。",
     "由分支发起 pull request", "填写标题与描述", "为协作者提供评审上下文")
goal("G003", "Have a collaborator review each code change against the team's standard before it enters the main branch, approving or denying it accordingly.",
     ["评审者是仓库的其他协作者", "标准为团队标准或评审者个人标准"], 
     [ev("DOC011:T031", "Or, like the code, is up to standard of the team or their personal standard, to have those changes made in the main branch of the Repository."),
      ev("DOC011:T033", "Either approved, or they can also be denied if they don't meet the standards."),
      ev("DOC011:T083", "it's a great way to make sure that the main repository stays safe from unknown code changes before they are reviewed by others.")],
     "direct", "原文明确评审发生在进入主分支之前、标准是团队或个人标准、结论为批准或拒绝，并说明其作用是避免未经评审的改动进入主仓库；批准/拒绝是同一评审门的两种结论，未拆分。",
     "进入主分支前的评审门", "以团队标准为准", "批准或拒绝两种结论")
goal("G004", "Prefer to push changes incrementally so that collaborators have less to review and the process keeps flowing.",
     ["个人偏好，非团队强制规则", "单人开发时该偏好不适用：不使用 PR 或改用更大的一次性 PR"], 
     [ev("DOC011:T043", "I personally prefer to do it incrementally"),
      ev("DOC011:T045", "It provides less content for my collaborators to have to review. and it keeps a more flowing process.")],
     "direct", "原文用 prefer 并两次说明这是个人选择，给出两个理由（评审量更小、流程更连贯）；目标保留 prefer 强度与单人例外，未升级为规范。",
     "强度为偏好而非必须", "两个预期结果：减少他人评审量、保持流程连贯", "单人场景例外")
goal("G005", "Track and assign the team's development work on a Kanban project board, moving issues from the backlog to to-do once assignments are agreed.",
     ["看板项目须关联对应仓库", "指派由团队会议商定", "看板同时用于商定需求与改动规模/频率、查看谁在评审哪个 PR"], 
     [ev("DOC011:T053", "Layout or a Kanban board where you're actually assigning tasks, and you can facilitate team management that way."),
      ev("DOC011:T059", "we would add that to the backlog, we would meet together as a team. discuss who should be assigned, what? And move those those issues that I mentioned, those entities from the backlog to another part of the combine board.")],
     "direct", "原文把看板描述为指派任务、推进议题的团队管理载体，并具体说明 backlog→to-do 的移动发生在团队商定指派之后；状态、对象与条件一致。",
     "以 issue 为工作项", "团队会议决定指派", "从 backlog 移动到 to do")
goal("G006", "Link each pull request to its issue with a resolving keyword so the board reflects completion automatically when the pull request is merged.",
     ["看板项目已与仓库关联"], 
     [ev("DOC011:T069", "I can use a feature in Github called There's keywords. and one of them, for example, is resolves."),
      ev("DOC011:T069", "when that port request is merged, the Kanban board would automatically reflect that.")],
     "direct", "原文说明在 PR 描述中用 resolves 关键词关联 issue，合并后看板自动反映；方式与结果都在原文中明确。",
     "使用 resolving 关键词", "合并后看板自动更新")
goal("G007", "Keep the code in a cloud environment in a safe manner so that work survives machine loss and can be pulled onto another machine to continue.",
     ["本机可能损坏或丢失"], 
     [ev("DOC011:T075", "I guess another use case is just having a convenient place to store my code in a in a in a safe manner."),
      ev("DOC011:T075", "I would still have my work in a cloud environment that I could simply I'm gonna use the keyword pull onto a different machine and continue working on my code base.")],
     "direct", "原文把它列为另一个使用目的，并给出两个预期结果（机器损坏后仍在、可 pull 到另一台机器继续）；未额外添加备份策略。",
     "云端存放", "机器丢失/损坏后仍可用", "可拉取到另一台机器继续工作")
goal("G008", "As a teaching assistant, monitor students' code to see how they are doing on their course projects.",
     ["助教身份，约每周 5 小时"], 
     [ev("DOC011:T017", "so I can monitor my students code and actually look through and see how they're doing on their in their projects.")],
     "direct", "原文明确助教身份下每周约 5 小时用于查看学生代码并了解项目进展；主体、对象与目的齐全。",
     "助教身份", "查看学生代码", "了解项目进展")
goal("G009", "Search public repositories by keyword across GitHub, filtering by language, to examine other people's public code.",
     ["仅限 public 仓库及其公开的 PR、issue、讨论"], 
     [ev("DOC011:T081", "it can then search the entire Github database for public repositories that I can look at"),
      ev("DOC011:T081", "I can also filter based on language.")],
     "direct", "原文给出搜索对象（public 仓库及公开 PR/issue/讨论）、关键词类型与语言过滤；目标保留公开范围与过滤方式。",
     "搜索 public 仓库", "按语言过滤", "查看他人公开代码")
goal("G010", "Track the history of changes to the repository through pull requests that are retained rather than deleted.",
     [], 
     [ev("DOC011:T083", "It's also a very convenient way to track history. because once a pull request is made, it is it's not deleted.")],
     "direct", "原文把追踪历史列为 PR 功能带来的第二个好处，并说明原因是 PR 不删除而是留存；目标与该结果一致。",
     "以保留的 PR 作为历史记录")
goal("G011", "Have a visual map of repository history showing branches, where they were merged, and related issues on a timeline (nice-to-have, not essential).",
     ["受访者明确其为便利性、非必需"], 
     [ev("DOC011:T087", "not an essential feature, it's more so. Just like convenience. Nice to have feature."),
      ev("DOC011:T087", "It would be to see a visual mapping of the repository history.")],
     "direct", "原文明确这是对未来功能的期望且属 nice-to-have，并描述内容（分支、合并位置、issue 时间线）；强度与范围均已保留。",
     "强度为 nice-to-have", "内容含分支、合并、issue 时间线")
goal("G012", "Have findable, GitHub-provided documentation or a discussion space (forum, blog or discussions tab) for building Actions workflows.",
     ["针对 GitHub Actions 的文档与工作流编写"], 
     [ev("DOC011:T085", "The issue I have with this feature is their documentation overall is a little broad. or it's it's very. It's very difficult to find."),
      ev("DOC011:T085", "Could have a forum or such, or like a a blog, tab forward discussions or information on building these action workflows. It'd be great.")],
     "direct", "原文先陈述文档过于宽泛、难以查找的困难，再以建议语气提出论坛/博客/讨论入口；目标是可查找的文档与讨论空间，未把它写成已被承诺的需求。",
     "困难：文档宽泛难找", "建议形式：forum/blog/discussions", "对象：Actions 工作流")
goal("G013", "Have an AI assistant integrated into GitHub that users can consult to make better use of the resources available on GitHub.",
     ["面向未来功能的期望（would be nice），无采纳证据"], 
     [ev("DOC011:T093", "I think if a Github was to integrate such an assistant to allow users to consult with it to have better to use all the resources available on Github. It'd be really nice.")],
     "direct", "原文以假设句提出集成 AI 助手供用户咨询、以便更好使用 GitHub 资源，并用 it'd be really nice 表态；目标保留该建议强度。",
     "集成在 GitHub 内", "用户可咨询", "目的：更好利用平台资源")
goal("G014", "Have an AI assistant help review his own code, offer suggestions as an additional source of feedback, and guide him through steps such as making a pull request or sending an action file.",
     ["独立开发者自我评审情境", "语气为 maybe / 设想"], 
     [ev("DOC011:T097", "if I was to have maybe an AI assistant or something that would review help me with code reviews, provide suggestions."),
      ev("DOC011:T097", "or I could have a almost like an assistant to guide me through. maybe making a pull request")],
     "direct", "原文在被问到 AI 能否帮助代码时给出具体设想：补足自我评审的局限、提供建议作为额外反馈来源、并在发起 PR 或提交 action 文件时引导；主体与三个结果均可核对。",
     "自我评审局限为动因", "提供评审建议", "引导 PR / action 文件步骤")
goal("G015", "Manually synchronize the local machine with the online repository by running pull and push commands.",
     ["同步不是自动的，需要手动执行命令"], 
     [ev("DOC011:T015", "It's not automatically synced. But you would have to manually synchronize it by running commands, such as get pull, which will pull in the latest code from the repository, or you can run, get, push, to push your latest code into the online repository.")],
     "direct", "原文明确说明平台不会自动同步，必须手动用 pull/push 命令同步本地与线上；目标保留手动方式这一约束。",
     "不同步自动发生", "pull 取最新代码", "push 推自己的改动")
goal("G016", "Merge an approved pull request into the main branch so the changes become part of the official repository.",
     ["仅在评审通过、合并未被阻止时可用"], 
     [ev("DOC011:T037", "and below that there would be a button that says Merge, pull, request, and once you click, that your code changes will be reflected in the main branch."),
      ev("DOC011:T039", "And that's what allows that collaboration.")],
     "direct", "原文说明批准后点击 Merge 即把改动反映到主分支，并称这正是协作得以发生的原因；动作与结果一致。",
     "以合并按钮完成", "结果：改动进入主分支", "前提为评审已通过")
goal("G017", "Keep each person's in-progress work on its own branch so that it does not affect the main repository.",
     [], 
     [ev("DOC011:T077", "It's like it's a copy with its own different changes which don't affect the main repository.")],
     "direct", "原文说明分支是仓库副本、带有自己的改动且不影响主仓库；该隔离结果即为目标，未加入原文没有的分支策略。",
     "分支承载各自的改动", "不影响主仓库")
# ---------------------------------------------------------------- 联系
REL = []
def rel(rid, s, t, typ, rationale, quotes, cond=None, assume=None):
    REL.append({"relation_id": rid, "source_id": s, "target_id": t, "type": typ,
                "status": "supported", "conditions": cond or [], "assumptions": assume or [],
                "rationale": rationale, "evidence_ids": [], "evidence_quotes": quotes})

rel("R1", "G002", "G003", "precedes",
    "先有带上下文的 PR 提交，评审才发生；原文按此顺序描述同一流程，不主张先后即因果。",
    [ev("DOC011:T025", "And this allows me to provide context for my code changes for my collaborators, like my teammates, to review.")])
rel("R2", "G003", "G016", "precedes",
    "评审通过（或未阻止合并）发生在合并动作之前，原文明确合并按钮位于评审状态之后。",
    [ev("DOC011:T037", "scroll to the bottom. once it has been reviewed by a collaborator.")])
rel("R3", "G004", "G003", "contribution",
    "增量提交减少了协作者一次需要评审的内容量，对评审目标的负担有帮助，但不保证评审质量或充分性。",
    [ev("DOC011:T045", "It provides less content for my collaborators to have to review.")])
rel("R4", "G005", "G001", "contribution",
    "看板用于把开发工作拆成 issue 并商定指派，为异步协作提供任务分配基础；帮助不等于保证协作达成。",
    [ev("DOC011:T101", "We set up our project boards to make issues to plan out the development process.")])
rel("R5", "G006", "G005", "contribution",
    "PR 与 issue 的关联使看板在合并后自动反映完成状态，帮助看板保持准确，但不决定指派与规划。",
    [ev("DOC011:T069", "when that port request is merged, the Kanban board would automatically reflect that.")])
rel("R6", "G014", "G013", "specialization",
    "AI 代码评审是对通用 AI 助手目标在“独立开发者自我评审”情境下的具体化，原文自称其为 AI assistant。",
    [ev("DOC011:T097", "if I was to have maybe an AI assistant or something that would review help me with code reviews, provide suggestions."),
     ev("DOC011:T093", "I think if a Github was to integrate such an assistant to allow users to consult with it")],
    cond=["独立开发者缺少人类评审者"])
rel("R7", "G011", "G010", "contribution",
    "可视化历史映射让分支与合并位置可见，弥补线性提交列表不足以呈现完整历史的问题，帮助历史追踪但不替代 PR 记录。",
    [ev("DOC011:T087", "Doesn't give like a an exact history of the repository because of visual mapping. For this to visually see there was new branches made where they were merged in")])

# ---------------------------------------------------------------- 精化组
GROUP = [{
    "group_id": "GR1", "parent_id": "G001", "child_ids": ["G002", "G003", "G016"],
    "kind": "and", "status": "supported", "completeness": "complete",
    "rationale": "三个子目标构成异步代码协作的完整环路：改动以 PR 形式提出并带上下文（G002）→ 协作者按团队标准评审并可拒绝（G003）→ 评审通过后合并进主分支（G016）。原文自述团队开发时“always use our pull request to merge changes”并逐份互审以保证进入官方仓库的代码质量（T101），且明确“merging is blocked”直到评审完成（T037），评审未过时改动被拒绝（T033），因此三者对该父目标是流程语义上的缺一不可，共同满足即可完成异步的代码集成协作。",
    "assumptions": [
        "队友都通过 PR 提交改动，而非直接向主分支推送（原文以团队流程自述，未逐人核实）",
        "评审者有权限批准或拒绝该改动（原文以协作者身份描述）"],
    "evidence_ids": [],
    "evidence_quotes": [
        ev("DOC011:T101", "We said in terms of the code, we always use our pull request to merge and changes. We would look at each other's code, for, like a collaborator, reviews and help ensure, we had top quality code going into the main repository"),
        ev("DOC011:T037", "if you're not allowed to merge it in, you'll get a red like a box with a red circle or red with a cross in it that says merging is blocked."),
        ev("DOC011:T033", "Either approved, or they can also be denied if they don't meet the standards.")],
    "relation_ids": ["R1", "R2"],
    "checks": [
        {"kind": "normal", "origin": "source", "evidence_ids": ["K0001"],
         "scenario": "小组按 PR 流程开发：改动在分支上提交 PR 并写明上下文，同伴评审通过后合并进主分支（T101 的 iOS 项目实例）。",
         "outcome": "supports",
         "rationale": "原文自述该组合是团队异步开发的实际做法，并称其帮助保住了进入官方仓库的代码质量。"},
        {"kind": "exception", "origin": "source", "evidence_ids": ["K0003"],
         "scenario": "评审者认定改动不符合团队标准而拒绝合并（T033）。",
         "outcome": "supports",
         "rationale": "拒绝分支已被 G003 的结论覆盖，改动留在分支、主分支不受影响，环路仍成立，不需要额外子目标。"},
        {"kind": "exception", "origin": "analysis_assumption",
         "scenario": "评审者不直接批准而是留下评论要求修改后再次评审（分析假设，依据 T037 的评论框流程）。",
         "outcome": "supports",
         "rationale": "同一 PR 通道可迭代，合并（G016）仍在评审通过后发生，三个子目标无需增减即可覆盖该情形。"}]}]

SPEC = {
    "document_id": "DOC011",
    "raw_candidates": C,
    "goals": G,
    "review_questions": [
        {"candidate_ids": ["G004"], "question": "增量提交是否只是受访者个人偏好？若团队要把它作为规范，需要哪些人确认？",
         "reason": "原文两次说明这是个人选择，并给出单人场景下改用更大 PR 的例外，不能直接当作团队流程要求。"},
        {"candidate_ids": ["G013"], "question": "G012/G013/G014 属未来功能期望，是否应作为产品需求进入待办，还是仅记录为改进意向？",
         "reason": "原文用 would be great / really nice / maybe 表达，缺少采纳、优先级或验收标准。"}],
    "limitations": [
        "转写稿含多处语音识别噪声（如 get pull、port request、combine board、canva board），按上下文分别理解为 git pull、pull request、Kanban board；引文保持原样未改动。",
        "原文为单一受访者视角，团队其他成员的做法与同意情况未记录。",
        "G012/G013/G014 为受访者对未来功能的期望，原文无采纳或优先级证据。",
        "第 17 轮中的周使用时长数字在源文件中带有编码噪声（2Â h 等），未用该片段作证据，仅记录使用模式。"],
    "ledger": {
        "model": "deepseek-v4.1-flash", "temperature": "unknown",
        "budget": "1 initial pass + <=2 repair rounds", "usage": "unknown",
        "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        "prompt_revision": "task-prompt-v1", "planned_passes": 1,
        "stop_reason": "完成全部 55 个窗口的捕获、全篇校正与核验，无剩余有据但未处理的新候选；两次工具报错修正后通过全部检查，未再用完修复预算。",
        "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                    "window_results": [{"window_id": w["window_id"], "status": "processed", "reason": ""} for w in WINDOWS]}],
        "full_context_review": {
            "status": "completed",
            "reason": "回查全部 111 轮：核对跨轮指代（“that collaboration”指合并入主分支、“the combine board”指 Kanban 看板、“the port request feature”指 pull request）；核对条件继承（评审门与合并的前后条件、看板的仓库关联前提、单人场景对增量偏好的例外）；核对让步与强度（nice to have、prefer、maybe、would be great）；核对相反证据（T099 称 GitHub 已具备竞品功能，据此排除“需要竞品功能”的推断）。"},
        "entries": [],
        "source_checks": []},
    "decisions": {"relations": REL, "groups": GROUP,
                  "questions": [
                      {"target_type": "model", "target_id": "DOC011-goal-model",
                       "message": "G012/G013/G014 是受访者对 GitHub 未来功能的期望（would be great / really nice / maybe），缺少采纳与优先级证据；是否作为需求保留待确认。"},
                      {"target_type": "goal", "target_id": "G004",
                       "message": "增量提交是个人偏好并附单人例外，若作为团队规范需另行确认。"},
                      {"target_type": "model", "target_id": "DOC011-goal-model",
                       "message": "关系发现已逐对检查、确认无依据建立联系的组合：G008 与 G009（都涉及查看代码，但一为助教查看学生作业、一为检索公开仓库，无帮助/先后/实现方式依据）；G017 与 G003（原文只说分支副本不影响主仓库，未说该隔离是为避免未评审改动进入主分支，不能把 T077 读成评审门的依据）；G007/G012/G015 与其余目标（属平台使用背景或独立期望，未见支持、被支持或实现方式关系）；G004 与 G002（增量偏好作用于提交粒度，原文只把“减少评审量”归于评审目标 G003，未说影响 PR 的撰写方式）。这些组合仅同主题或方向不明，故不建边。"},
                      {"target_type": "model", "target_id": "DOC011-goal-model",
                       "message": "精化组判断已在全篇范围内执行：仅 GR1 满足 AND 共同充分性。另检查但未建组的候选——G005 的子步骤（建 issue / 会议决定指派 / 移到 to do）只是操作先后，原文没有“三者共同即足以完成看板管理”的自述；G010 与 G011 是单向帮助（R7），不足以构成完整替代方案；GR1 的替代方案（例如不走 PR 直接推送）原文未出现，故不设第二组。"}],
                  "reassessments": []},
}

# ---------------------------------------------------------------- 覆盖处置
E = {
    "C001": ("exclude", [], "身份背景（学生/独立开发者/助教），用于界定各目标主体情境，本身不是期望结果。"),
    "C002": ("exclude", [], "过去如何接触 GitHub 的经历叙述，无当前期望结果。"),
    "C003": ("exclude", [], "repository 与 pull 的术语解释，属背景知识；其操作含义已由 G015 承接。"),
    "C004": ("keep", ["G015"], "保留手动 pull/push 同步的完整含义与“非自动”约束。"),
    "C005": ("keep", ["G008"], "助教查看学生代码以了解进展，独立目标。"),
    "C006": ("exclude", [], "各身份每周使用时长属使用量事实，不构成期望状态；数字片段另有编码噪声。"),
    "C007": ("exclude", [], "对自身使用强度的自评，属描述性事实。"),
    "C008": ("keep", ["G001"], "主要目标原句，保留异步协作与课程作业情境。"),
    "C009": ("keep", ["G002"], "PR 提交及标题/描述提供评审上下文，保留为选定方式。"),
    "C010": ("exclude", [], "界面导航步骤（标签页、绿色按钮、base/compare），为实现 G002 的操作细节，不另立目标。"),
    "C011": ("keep", ["G003"], "评审门与团队标准的核心依据。"),
    "C012": ("merge", ["G003"], "批准/拒绝是同一评审门的两种结论，合并进 G003 而不拆成两个目标。"),
    "C013": ("keep", ["G016"], "点击 Merge 使改动进入主分支，动作与结果独立于评审，单列。"),
    "C014": ("keep", ["G004"], "保留 prefer 强度、两个理由与单人例外（写入 context）。"),
    "C015": ("keep", ["G005"], "看板指派与团队管理用途；关联仓库条件保留。"),
    "C016": ("merge", ["G005"], "issue 创建与 backlog→to-do 移动是同一看板跟踪目标的过程步骤，与 C015 合并。"),
    "C017": ("keep", ["G006"], "PR 与 issue 关联及合并后自动反映，独立结果。"),
    "C018": ("exclude", [], "假设 GitHub 不存在的反事实回答；T099 表明受访者认为现有平台已足够，无迁移意图。"),
    "C019": ("keep", ["G007"], "云端安全存放与跨机器继续工作，独立目标。"),
    "C020": ("keep", ["G017"], "分支隔离以不影响主仓库，独立状态目标。"),
    "C021": ("keep", ["G009"], "检索 public 仓库与语言过滤，独立目标。"),
    "C022": ("keep", ["G010"], "追踪历史为 PR 的第二个好处；其“保护主分支”的一半已由 G003 承接，历史部分单列。"),
    "C023": ("keep", ["G012"], "文档难找的困难与 forum/blog/discussions 建议，合并为一个可查找文档目标。"),
    "C024": ("keep", ["G011"], "可视化历史映射，保留 nice-to-have 强度。"),
    "C025": ("keep", ["G013"], "集成 AI 助手供咨询，保留建议强度。"),
    "C026": ("keep", ["G014"], "AI 辅助自我评审与步骤引导，独立于通用助手目标的场景化期望。"),
    "C027": ("exclude", [], "对竞品的评价/信念，非期望结果；亦无“需补齐竞品功能”的意图。"),
    "C028": ("split", ["G001", "G003", "G005"], "iOS 项目实例同时复述看板规划、PR 合并与互审三项既有意图，作为情境例分别归入，不另建固定项目目标。"),
    "C029": ("merge", ["G003"], "最常用 PR 的原因是互相评审代码，与 G003 同义，补充“双向评审”依据。"),
}
for c in C:
    _wins = []
    for _e in c["evidence"]:
        for _wid in WIN_OF_TURN[_e["source_id"]]:
            if _wid not in _wins:
                _wins.append(_wid)
    c["window_ids"] = sorted(_wins)

for c in C:
    d, ids, reason = E[c["candidate_id"]]
    SPEC["ledger"]["entries"].append({"candidate_id": c["candidate_id"], "disposition": d,
                                      "final_goal_ids": ids, "reason": reason})

def chk(cid, quotes, cands, goals, outcome, reason):
    SPEC["ledger"]["source_checks"].append({
        "check_id": cid, "evidence_candidates": quotes, "candidate_ids": cands,
        "final_goal_ids": goals, "outcome": outcome, "reason": reason})

chk("S1", [ev("DOC011:T029", "it's essentially another collaborator on this repository like this folder is making sure that the code is."),
           ev("DOC011:T033", "Either approved, or they can also be denied if they don't meet the standards.")],
    ["C011", "C012"], ["G003"], "represented", "评审的主体、标准与两种结论合并为同一目标，未拆成批准/拒绝两个节点。")
chk("S2", [ev("DOC011:T007", "I use it as a student, as an independent developer, and I also use it as a teaching assistant for my undergraduate courses.")],
    ["C001"], [], "excluded", "身份背景，仅用于界定 G001/G008/G014 的适用情境。")
chk("S3", [ev("DOC011:T025", "there's a banner that takes up the full width of the screen with a base branch and a compare Branch")],
    ["C010"], [], "excluded", "界面步骤仅在 G002 的“从分支发起 PR”中概括保留，不单独建目标。")
chk("S4", [ev("DOC011:T073", "Well, I would probably revert to a different platform that actually has the same very vote, not exact same, but very, very similar features to Github to manage git repositories.")],
    ["C018"], [], "excluded", "反事实假设，且 T099 明确表示现平台功能已足够，无迁移或补齐意图。")
chk("S5", [ev("DOC011:T101", "We set up our project boards to make issues to plan out the development process."),
           ev("DOC011:T103", "It really did help facilitate our asynchronous workflows.")],
    ["C028"], ["G001", "G003", "G005"], "represented", "具体项目实例复述同一协作流程，分别映射到三个既有目标，并作为 GR1 的关键证据。")
chk("S6", [ev("DOC011:T045", "But me individually well, I wouldn't even use pull requests, in the 1st place, because I don't have any collaborators except for myself.")],
    ["C014"], ["G004"], "represented", "单人例外写入 G004 的 context，避免把协作偏好当作所有情境的要求。")
chk("S7", [ev("DOC011:T085", "Could have a forum or such, or like a a blog, tab forward discussions or information on building these action workflows. It'd be great.")],
    ["C023"], ["G012"], "represented", "建议语气保留（It'd be great），未写成已承诺需求。")
chk("S8", [ev("DOC011:T087", "not an essential feature, it's more so. Just like convenience. Nice to have feature.")],
    ["C024"], ["G011"], "represented", "nice-to-have 的强度写入目标表述与 context，未被强化为必须。")
chk("S9", [ev("DOC011:T017", "This is really just me working on my own personal projects on ad hoc basis")],
    ["C006"], [], "excluded", "使用量与工作方式的事实描述，不构成目标。")
chk("S10", [ev("DOC011:T097", "I have another source of feedback that I can incorporate")],
    ["C026"], ["G014"], "represented", "额外反馈来源这一结果写入 G014，保留 maybe 的设想语气。")
chk("S11", [ev("DOC011:T083", "It's also a very convenient way to track history.")],
    ["C022"], ["G010"], "represented", "同一句的“保护主分支”部分进入 G003，“追踪历史”部分单独成为 G010，各自判断依据。")
chk("S12", [ev("DOC011:T107", "I want to ensure that I review their code. If I am collaborating someone else's code. They review my code.")],
    ["C029"], ["G003"], "represented", "双向互审补充 G003 的评审主体范围，未新增目标。")

# ---------------------------------------------------------------- 引文核验
problems = []
def check_quote(sid, quote, where):
    text = TEXT.get(sid)
    if text is None:
        problems.append(f"{where}: unknown source {sid}")
        return
    n = text.count(quote)
    if n == 0:
        problems.append(f"{where}: NOT FOUND in {sid}: {quote[:60]!r}")
    elif n > 1:
        problems.append(f"{where}: AMBIGUOUS x{n} in {sid}: {quote[:60]!r}")

for c in SPEC["raw_candidates"]:
    for e in c["evidence"]:
        check_quote(e["source_id"], e["quote"], c["candidate_id"])
for g in SPEC["goals"]:
    for e in g["evidence"]:
        check_quote(e["source_id"], e["quote"], g["candidate_id"])
for r in REL:
    for e in r["evidence_quotes"]:
        check_quote(e["source_id"], e["quote"], r["relation_id"])
for gr in GROUP:
    for e in gr["evidence_quotes"]:
        check_quote(e["source_id"], e["quote"], gr["group_id"])
for s in SPEC["ledger"]["source_checks"]:
    for e in s["evidence_candidates"]:
        check_quote(e["source_id"], e["quote"], s["check_id"])

# 覆盖完整性
cand_ids = [c["candidate_id"] for c in SPEC["raw_candidates"]]
entry_ids = [e["candidate_id"] for e in SPEC["ledger"]["entries"]]
if sorted(cand_ids) != sorted(entry_ids):
    problems.append(f"entries mismatch: candidates={len(cand_ids)} entries={len(entry_ids)}")
goal_ids = {g["candidate_id"] for g in SPEC["goals"]}
for e in SPEC["ledger"]["entries"]:
    for gid in e["final_goal_ids"]:
        if gid not in goal_ids:
            problems.append(f"entry {e['candidate_id']} -> unknown goal {gid}")
covered = {gid for e in SPEC["ledger"]["entries"] for gid in e["final_goal_ids"]}
if goal_ids - covered:
    problems.append(f"goals without candidate origin: {sorted(goal_ids - covered)}")
for s in SPEC["ledger"]["source_checks"]:
    for cid in s["candidate_ids"]:
        ents = [e for e in SPEC["ledger"]["entries"] if e["candidate_id"] == cid]
        if not ents:
            problems.append(f"{s['check_id']} unknown candidate {cid}")
        elif s["outcome"] == "represented" and set(s["final_goal_ids"]) - set(ents[0]["final_goal_ids"]):
            problems.append(f"{s['check_id']} goal mapping inconsistent with entry {cid}")

(ROOT / "spec.json").write_text(json.dumps(SPEC, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("candidates:", len(cand_ids), "goals:", len(goal_ids), "relations:", len(REL),
      "groups:", len(GROUP), "entries:", len(entry_ids), "checks:", len(SPEC["ledger"]["source_checks"]),
      "windows:", len(WINDOWS))
print("PROBLEMS:" if problems else "quotes OK")
for p in problems:
    print(" -", p)
