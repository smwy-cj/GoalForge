# 目标模型

版本：v1。人工待审。

- Compose professional emails primarily, with personal emails only to a lesser extent, from just a few prompts.
  适用条件：职业邮件为主，个人邮件为次；少量提示即可生成
- Provide assistance in writing long-form documents for work and for assignments, using AI only in assignments that permit AI tool use.
  适用条件：工作或作业场景；仅限允许使用 AI 工具的作业
- Proofread the stakeholder's own documents, covering spelling, grammar and tone checks.
  适用条件：对象为自己撰写的文档
- Create digital art with AI to embed in blog posts and social media posts.
  适用条件：用于博客与社交媒体帖子配图
- Brainstorm ideas for blog posts, social media posts and work topics.
- Articulate the stakeholder's own ideas better with AI assistance.
  适用条件：自己的想法
- Assist with work coding and programming tasks.
  适用条件：工作场景（编程）
- Accept and produce input or output in standardized formats such as JSON or XML for programming tasks, in addition to natural language.
  适用条件：用于编程/编码任务时；语气为建议（would make sense）
- Receive succinct responses rather than verbose, conversational replies, to save time.
  适用条件：以提升效率、时间紧迫为前提；偏好强度而非强制
- Retain memory or history of past interactions so the stakeholder does not have to repeat himself across queries and conversations.
- Cross-check answers across multiple assistants for mathematical problems, because a single assistant is error-prone on math.
  适用条件：数学问题；语言任务不需此比较
- Ensure AI-generated content is factually accurate and free of hallucinations, especially for critical tasks.
  适用条件：关键任务尤其需要；原文未给出可行方案，仅指出需技术突破
- Fully automate the content pipelines that currently require a human review step, so tasks become more productive.
  适用条件：针对因内容可能不准而需人工复核的管线；以准确性可保证为前提
- Keep a human reviewing AI-generated content for critical tasks instead of automating them out of the box.
  适用条件：适用于关键任务
- Prefer an interface with little on-screen clutter that does not distract, over busy screens such as Perplexity's.
  适用条件：偏好而非强制要求
- Generate video from text (text-to-video) in addition to the existing text-to-image capability.
  适用条件：现有能力为文本生成图像
- Perform described tasks end-to-end as an agent, for example opening the email client, composing and sending the email, instead of returning text to copy and paste.
  适用条件：从大语言模型转向可执行任务的代理
- Accept prompts given directly by voice, which the stakeholder might then use in addition to text input.
  适用条件：以文本输入为主；语气为 might consider，非承诺

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Cross-check answers across multiple assistants for mathematical problems, because a single assistant is error-prone on math. —[有助于]→ Ensure AI-generated content is factually accurate and free of hallucinations, especially for critical tasks.
  依据：多助手交叉核对用于发现单一模型在数学上的错误，有助于提高答案的事实准确性；不保证整体准确性。
  条件／假设：数学问题
- 有依据的联系：Ensure AI-generated content is factually accurate and free of hallucinations, especially for critical tasks. —[有助于]→ Fully automate the content pipelines that currently require a human review step, so tasks become more productive.
  依据：受访者明确把内容可能不准导致的人工复核视为无法自动化的原因；提升准确性有助于这些管线自动化，但并非充分条件。
  条件／假设：内容准确性可保证
- 有依据的联系：Accept and produce input or output in standardized formats such as JSON or XML for programming tasks, in addition to natural language. —[实现方式]→ Assist with work coding and programming tasks.
  依据：按编程任务需要输入/输出特定格式（JSON/XML 等）是使编程协助可用的实施方式，服务于编程协助目的；格式支持本身不等于完成编程任务。
  条件／假设：编程/编码任务
- 有依据的联系：Perform described tasks end-to-end as an agent, for example opening the email client, composing and sending the email, instead of returning text to copy and paste. —[有助于]→ Compose professional emails primarily, with personal emails only to a lesser extent, from just a few prompts.
  依据：代理直接打开邮件客户端、撰写并发送，减少了把回复复制粘贴到邮件客户端的环节，因而有助于邮件撰写这一用例；不表示代理能提高邮件内容质量。
  条件／假设：以邮件撰写为示例
- 有依据的联系：Brainstorm ideas for blog posts, social media posts and work topics. —[有助于]→ Provide assistance in writing long-form documents for work and for assignments, using AI only in assignments that permit AI tool use.
  依据：受访者把头脑风暴列为写文档/作业时的主要帮助之一，说明构思对成文有贡献；不表示构思足以成稿。
  条件／假设：写文档与作业场景
- 有依据的联系：Articulate the stakeholder's own ideas better with AI assistance. —[有助于]→ Provide assistance in writing long-form documents for work and for assignments, using AI only in assignments that permit AI tool use.
  依据：同一句中“把已有想法表达得更好”被列为写文档/作业的主要帮助，构成对成文的表达层面贡献；不表示可独立完成文档。
  条件／假设：写文档与作业场景

## 需要确认

- 完全自动化管线与关键任务保留人工复核的边界如何划分？
- 完全自动化管线与关键任务保留人工复核的边界如何划分？
- 语音输入只是 might consider，是否应作为需求保留？
- 已检查 G007（编程协助）与 G008（JSON/XML 等格式）能否构成 AND 精化组：G008 仅覆盖输入输出格式，未覆盖代码生成、调试等编程协助内容，共同充分性不成立，故未建组；是否需要补充其他编程协助子目标？
- 已检查 G016（文生视频）是否为 G004（为博客/社交帖子创作数字艺术）的具体化或贡献：原文只说文生视频是 useful addition，未与帖子配图用途相连，故未建联系。
- 已检查 G003（拼写/语法/语气校对）与 G012（事实准确性）是否相关：校对维度不涉及事实核验，原文也未把两者连在一起，故未建联系。
- G013（完全自动化管线）与 G014（关键任务保留人工复核）在同一段并置，条件不同（前者针对被人力复核卡住的管线，后者针对关键任务），未按冲突处理，但自动化范围边界仍待确认。
- 全篇为需求访谈，未出现“某个上层目的被一组子目标共同充分满足”的显式分解；本次成立精化组为 0，仅保留 1 个因反例而降级的候选组 GR1。是否接受以多根/孤立目标为主的模型？
- 这组层级仍需确认，尚未作为成立的精化展示。
- 访谈为口语转写，存在重复词与疑似识别误差（如 geminize、Camus、ea assistant），引用一律按原文字面保留，未做语义纠正。
- 访谈未追问实现方式、优先级与验收标准，多个目标之间的联系和充分性只能按分析假设判断。
- 仅读取本任务分配的原文与冻结技能文件，未参考历史目标、关系或评分，也未联网核对。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
