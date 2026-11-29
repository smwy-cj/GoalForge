# 目标模型

版本：v1。人工待审。

- Use ChatGPT to explain unfamiliar course terminology and class logic when no office hours are available, so that the material is understood.
  适用条件：in study；no office hours available；applies to basic-level terminology; accuracy is weaker for higher-level content
- Use ChatGPT to generate creative ideas and alternative perspectives for own projects.
  适用条件：own projects
- Obtain from ChatGPT an outline and the important points for implementing a project before starting it.
  适用条件：at project start；before starting
- Avoid using ChatGPT in the middle of a project.
  适用条件：because the full context must be supplied and ChatGPT misses context, giving inaccurate answers；preference strength: 'don't really like', not a prohibition
- Generate an image with ChatGPT to visualize a new product design.
  适用条件：only when designing a new product and needing to visualize it；image generation is used only occasionally
- Have ChatGPT refine the generated product image according to the stakeholder's stated requirements.
  适用条件：after an image has been generated；only occasionally, together with G005
- Check ChatGPT's basic terminology explanations against references in books or papers online.
  适用条件：basic terminology answers；recommendation strength ('you can')
- Verify ChatGPT's computational results by calculating them independently and comparing.
  适用条件：computational questions；recommendation strength ('you should')
- Exercise extra caution with ChatGPT answers to high-level questions, where errors are hard to detect.
  适用条件：high-level questions
- Organize the wording of a question so that ChatGPT understands the intended context before sending it.
  适用条件：before sending the question
- Attach images and documents to a question so that ChatGPT understands the question better.
  适用条件：when plain text is hard to explain；sometimes, not always
- Retrieve past answers from the chat history to review previously learned logic and terminology.
  适用条件：study use
- Use the highest-level model (o1) for questions that need logical analysis and reasoning, to get more accurate answers.
  适用条件：through the paid ChatGPT Plus membership；o1 takes longer but is described as more accurate
- Ask more follow-up questions to the highest-level model without hitting the normal user's daily usage limit.
  适用条件：paid Plus membership；original wording self-corrects from 'unlimited' to 'more' follow-ups
- Visualize a new product design.
  适用条件：occasional need; image generation is not used often
- Avoid wasting time and model usage quota when generation is slow or gets stuck and the answer must be regenerated.
  适用条件：when generation takes long or gets stuck
- Obtain accurate, logically sound answers from ChatGPT.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Generate an image with ChatGPT to visualize a new product design. —[过程先后]→ Have ChatGPT refine the generated product image according to the stakeholder's stated requirements.
  依据：原文 'generate the image for me, and I will ask Chatgpt to refine it later' 表明先出图、后按需求精修的时间先后；仅为顺序关系，不表示因果或精化。
- 有依据的联系：Generate an image with ChatGPT to visualize a new product design. —[实现方式]→ Visualize a new product design.
  依据：生成图像是'把新产品设计可视化'这一目的所选用的具体方式，原文以 'to generate the image for me' 直接承接该目的。
  条件／假设：when the stakeholder designs a new product and wants to visualize it
- 有依据的联系：Have ChatGPT refine the generated product image according to the stakeholder's stated requirements. —[实现方式]→ Visualize a new product design.
  依据：按需求精修生成图，是为使可视化结果贴合设计要求而采用的方式，服务于同一可视化目的。
  条件／假设：after an initial image exists
- 有依据的联系：Check ChatGPT's basic terminology explanations against references in books or papers online. —[有助于]→ Use ChatGPT to explain unfamiliar course terminology and class logic when no office hours are available, so that the material is understood.
  依据：核对术语解释的正确性，有助于达成借助 ChatGPT 理解课堂术语的学习目的；有帮助不等于充分保证理解。
  条件／假设：the explanation being checked is the one ChatGPT gave for course terminology
- 有依据的联系：Exercise extra caution with ChatGPT answers to high-level questions, where errors are hard to detect. —[有助于]→ Obtain accurate, logically sound answers from ChatGPT.
  依据：对高层问题保持额外谨慎可减少采纳错误答案，从而有助于获得准确的答案。
  条件／假设：high-level questions
- 有依据的联系：Use the highest-level model (o1) for questions that need logical analysis and reasoning, to get more accurate answers. —[有助于]→ Obtain accurate, logically sound answers from ChatGPT.
  依据：原文称 o1 'the answer will be more accurate'，使用高档模型有助于答案准确；准确性仍受其他条件影响。
- 有依据的联系：Ask more follow-up questions to the highest-level model without hitting the normal user's daily usage limit. —[有助于]→ Use the highest-level model (o1) for questions that need logical analysis and reasoning, to get more accurate answers.
  依据：更多追问额度使受访者能在高档模型上持续追问，从而支持'在需要逻辑分析时使用高档模型'的目标。
  条件／假设：paid Plus membership
- 有依据的联系：Retrieve past answers from the chat history to review previously learned logic and terminology. —[有助于]→ Use ChatGPT to explain unfamiliar course terminology and class logic when no office hours are available, so that the material is understood.
  依据：回看历史中的旧解释与逻辑，有助于复习并巩固课程术语与课堂逻辑的理解。
  条件／假设：study use
- 有依据的联系：Organize the wording of a question so that ChatGPT understands the intended context before sending it. —[有助于]→ Obtain accurate, logically sound answers from ChatGPT.
  依据：整理措辞以避免模型误解问题，可减少非预期答案，从而有助于获得准确答案。
  条件／假设：question submitted as text

## 需要确认

- 原文先说 plus 版有 'unlimited access'，随后自我修正为 'not unlimited, but you can ask more'；G014 按较弱强度表述是否足够，还是应进一步限定为'更高而非无限额度'？
- T033 明确图像生成'不常使用'，G015/G005/G006 是否应视为偶发情境目标而非稳定的常规需求？
- 该组是否只是原文选定的实现方式（生成+精修），而非对'可视化产品设计'的共同充分精化？异常场景下图像无法准确表达结构，是否应长期保持 proposed/partial？
- 已检查 G010+G011 能否围绕 T017 的'让 ChatGPT 理解问题/上下文'组成精化组：原文该目的只是这两个动作的理由，未表达为独立目标；且附加文档与整理措辞不构成充分条件，故未造父目标、未建组。
- 已检查 G007+G008+G009 对 G017 的 AND 充分性：三者只覆盖术语核对、计算核对与高层问题谨慎，未覆盖答案准确的其余条件（模型能力、问题表述等），故不建组，仅保留 R5。
- 已检查 G002+G003 能否组成'项目启动阶段获得规划支持'的精化组：原文未把该上层目的表达为目标，且创意与大纲是并列产出、不构成充分条件，故不建组。
- 已检查 G013+G014 对 G017 的组：高档模型与更多追问只是准确性的部分条件，原文未主张两者足以保证准确，故不建组，保留 R6/R7 贡献链。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 源文为语音转写，含识别异常（如 'docked'、'tragic'、'chat, gpt' 断词），引文按字面逐字符引用；G016 中的 'gets docked' 按上下文理解为生成卡住或中断，该词识别不确定。
- 未取得原始音频，无法核对转写与语音是否一致；recognition_status 不是 human_verified。
- T032 的三点缺点是采访者归纳，受访者未逐项确认，未转为目标。
- T031 关于 'people' 在宕机时恐慌的叙述主体为第三方，未转为受访者目标。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
