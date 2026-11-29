# 目标模型

版本：v1。人工待审。

- Obtain clear explanations of unfamiliar terminology and other class logic from ChatGPT while studying.
  适用条件：when a term or after-class question is not understood；when no office hours are available；basic-level terminology
- Be able to ask study questions at any time instead of waiting until tomorrow or next week for office hours.
  适用条件：office hours are not available today
- Obtain additional ideas and alternative perspectives that let me refine my project ideas before starting.
  适用条件：own thinking is limited；at the beginning of a project
- Get an outline of what to do and which points are important at the start of a project, to see how to implement it before starting.
  适用条件：beginning of a project；after describing what I plan to do
- Prefer not to use ChatGPT in the middle of a project, because the whole context has to be supplied and ChatGPT misses some of it, giving inaccurate answers.
  适用条件：mid-project, when the project has become complicated；context must be provided in full
- Check ChatGPT's explanations of basic terminology against references from books or papers found online before treating them as correct.
  适用条件：basic terminology explanations；reference material is available online
- Recalculate computational results myself and check whether the result ChatGPT gives is correct.
  适用条件：computational questions
- Be really careful with answers to very high level questions, where ChatGPT's mistakes are hard to detect.
  适用条件：very high level question；errors are hard to see
- Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  适用条件：ChatGPT is not always correct；earlier models made logic mistakes when explaining
- Make ChatGPT understand my question and context by organizing my language before sending it.
  适用条件：before sending the question；misunderstanding would produce unexpected answers
- Attach images and documents to my questions so that ChatGPT understands them better.
  适用条件：plain text alone is hard to explain everything
- Retrieve earlier conversations from the chat history to see the previous answer and its logic.
  适用条件：history is stored in a bar on the left
- Review the logic and terminologies learned in past chats for study.
  适用条件：study use；new material
- Access the more advanced model that comes with the ChatGPT Plus membership.
  适用条件：plus membership is paid；advanced model is o1 (better at logic)
- Ask more follow-up questions to the higher-level model without being cut off by the usage limit and told to wait until tomorrow.
  适用条件：normal-user usage limit is low；wants to keep following up on a question
- Generate an image to visualize a new product design and then have ChatGPT refine it according to my requirements.
  适用条件：when designing a new product；not used often
- Avoid long waits for answer generation and forced regeneration that waste time and consume the usage limit.
  适用条件：generation can take a very long time；answer sometimes gets stuck and must be regenerated

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Attach images and documents to my questions so that ChatGPT understands them better. —[有助于]→ Make ChatGPT understand my question and context by organizing my language before sending it.
  依据：附加图片与文档的目的就是让 ChatGPT 更好理解问题，正是 G010 的核心结果；原文以 so 明示该帮助关系，但仅为有帮助而非充分替代组织语言。
  条件／假设：when plain text cannot express the question fully
- 有依据的联系：Retrieve earlier conversations from the chat history to see the previous answer and its logic. —[实现方式]→ Review the logic and terminologies learned in past chats for study.
  依据：回看历史记录（G012）是手段，复习已学逻辑与术语（G013）是其服务的目的；原文用 go back and review the chat to review the things you've learned 直接表达该目的关系。
  条件／假设：study use
- 有依据的联系：Check ChatGPT's explanations of basic terminology against references from books or papers found online before treating them as correct. —[有助于]→ Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  依据：用外部参考资料核对基础术语解释，帮助避免采用错误答案，服务于答案逻辑正确这一目标；仅为有帮助，不等于保证所有情形正确。
  条件／假设：basic terminology explanations
- 有依据的联系：Recalculate computational results myself and check whether the result ChatGPT gives is correct. —[有助于]→ Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  依据：自行计算后再核对结果，帮助发现工具给出的错误数值，服务于获得正确答案的目标。
  条件／假设：computational questions
- 有依据的联系：Be really careful with answers to very high level questions, where ChatGPT's mistakes are hard to detect. —[有助于]→ Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  依据：在高阶问题上的谨慎帮助避免把难以察觉的错误答案当作正确结论；它只降低风险，不产出正确答案本身。
  条件／假设：very high level questions where errors are hard to detect
- 有依据的联系：Access the more advanced model that comes with the ChatGPT Plus membership. —[实现方式]→ Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  依据：通过会员访问高级模型（o1）是实现答案逻辑与准确性要求的方式：原文说明 o1 逻辑推理更好、答案更准确，且这是使用会员的理由。
- 有依据的联系：Ask more follow-up questions to the higher-level model without being cut off by the usage limit and told to wait until tomorrow. —[有助于]→ Obtain logically sound and accurate answers for explanation and reasoning tasks, since ChatGPT is not always correct.
  依据：可对高级模型持续追问，使需要反复推理的问题得到更符合逻辑的答案；原文明确这是会员功能'很有用'的场景。
  条件／假设：when a question needs the high-level model to reason
- 已否定联系：Be able to ask study questions at any time instead of waiting until tomorrow or next week for office hours. —[有助于]→ Obtain clear explanations of unfamiliar terminology and other class logic from ChatGPT while studying.
  依据：已检查但无依据：原文把'解释清楚'与'随时可问'并列为使用理由（so that's the reason why I use it for my study），未说明随时可用帮助实现解释质量；两者是并列的理由，不构成手段—目的。
- 已否定联系：Obtain additional ideas and alternative perspectives that let me refine my project ideas before starting. —[有助于]→ Get an outline of what to do and which points are important at the start of a project, to see how to implement it before starting.
  依据：已检查但无依据：原文用 and also 把'给创意'与'给大纲'并列为开始阶段的两个产出，未说明创意帮助获得大纲；同时两者均服务于'开工前更清楚如何实施'，但该目的在原文中是两者共同的结果，无法据以定向连边。

## 需要确认

- T015 的'项目中期不喜欢用 ChatGPT'是否仅为偏好，还是应作为明确的禁止性条件？当前保留为偏好（don't really like to）。
- T011 的新产品可视化是否只是情境举例，需不需要提升为固定的业务目标？
- 生成慢与被迫重新生成属体验问题，是否应作为对工具的明确改进要求，还是仅记为已遇障碍？
- 三类核对做法（参考资料、自行计算、高阶谨慎）能否共同保证答案正确？在高阶问题上是否缺少可执行手段？
- 三类核对做法（参考资料、自行计算、高阶谨慎）能否共同保证答案正确？在高阶问题上是否缺少可执行手段？
- 三类核对做法（参考资料、自行计算、高阶谨慎）能否共同保证答案正确？在高阶问题上是否缺少可执行手段？
- 项目中期回避使用的强度：原文为 don't really like，是否应视为硬性禁止？当前按偏好保留。
- 生成慢与被迫重新生成是否需要作为明确的改进要求（如响应时限、避免重复消耗额度）？原文未给阈值，未编造。
- GR1 在高阶问题上存在反例，是否应补一个'对高阶答案做额外验证或替代来源'的子目标，或将该组降为部分贡献？
- T031 中'他人依赖 ChatGPT 做时限性工作、宕机引发恐慌'是否应建为受访者自身的避免依赖目标？当前因主体不符记为 uncertain（C033）。
- T019 的'多个可选模型、可按问题选择'是否应作为目标？当前按界面功能描述排除（C024），仅以 o1 依据承接于 G009/G014。
- 答案逻辑要求的直接依据部分来自采访者转述加 Yeah 确认（C029），是否足以支撑该目标作为 direct？
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为英文访谈自动转写，含重复词、断句与明显识别噪声（如 'docked'、'tragic'、'changeability'），仅按可读语义判断，未做原文改写。
- 36 轮中有大量采访者提问轮，受访者回答较短，部分意图（如对答案逻辑的关注）依赖采访者转述加 Yeah 确认，属弱确认。
- 未获得可核实的访谈时间、地点与受访者背景信息，主体仅记为 Stakeholder。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
