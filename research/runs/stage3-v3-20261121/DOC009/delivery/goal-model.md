# 目标模型

版本：v1。人工待审。

- Use AI assistants instead of traditional search engines to retrieve information, except when perfect factual accuracy is required.
  适用条件：Applies as a replacement for traditional search engines such as Google or Bing (overall assistant usage is 15 to 20 times daily per DOC009:T003 and DOC009:T005)；Exception: does not apply when results are required to be perfectly factually correct
- Use AI assistants to compose professional emails primarily, and personal emails to a lesser extent.
  适用条件：Listed among the top 2 or 3 most important day-to-day use cases (DOC009:T009)；Primarily used for professional emails and to a lesser extent personal emails, generated with just a few prompts (DOC009:T011)
- Compose short personal communication messages directly without switching to a separate third-party AI assistant website to copy and paste responses.
  适用条件：Applies to short personal messages sent on WhatsApp or Messenger to people known personally；Current preference/practice driven by avoiding the complicated workflow of visiting a third-party website and copying responses back
- Use AI assistants to create digital art and multimedia content for blog posts, social media posts, or work.
  适用条件：Listed among top day-to-day use cases, including multimedia ideation for blog posts, social media posts, or work (DOC009:T009)；Specifically used to create digital art embedded in blog posts or social media posts, speeding up art creation (DOC009:T013)
- Use AI assistants to write long-form documents for work or for permitted assignments.
  适用条件：Applies to writing long-form documents for work or assignments (DOC009:T015, DOC009:T009)；Only applies to assignments that permit the use of AI assistant tools; used about 3 to 4 times a week for writing documents and assignments (DOC009:T017)
- Use AI assistants to brainstorm different ideas for writing documents, permitted assignments, or topics.
  适用条件：Used for writing documents and assignments where AI assistant tools are permitted, about 3 to 4 times a week (DOC009:T017)；Identified as one of the primary tasks/use cases for AI assistants (DOC009:T017, DOC009:T021)
- Use AI assistants to articulate the stakeholder's own ideas better when writing documents and permitted assignments.
  适用条件：Used for writing documents and assignments where AI assistant tools are permitted, about 3 to 4 times a week (DOC009:T017)；Explicitly cited alongside brainstorming as one of two primary use cases (DOC009:T017)
- Use AI assistants to proofread self-written documents for spelling, grammar, and tone checks.
  适用条件：Applies to documents written by the stakeholder themselves (DOC009:T021)；Includes spelling checks, grammar checks, and tone checks, as part of core document proofreading usage (DOC009:T009, DOC009:T021)
- Support typed text input in a text box and optional accompanying attachments for interacting with AI assistants.
  适用条件：Inferred as a Maintain requirement from the stakeholder's primary everyday interaction workflow using typed text in an embedded site text box and occasional accompanying attachments (DOC009:T023)
- Consider using direct voice prompt input if AI assistants support capturing prompts over voice.
  适用条件：Tentative/conditional modality ('might consider using'): conditional on AI assistants directly supporting voice prompt capture (DOC009:T023)
- Use AI assistants to assist with coding and programming tasks at work.
  适用条件：Significant everyday work activity alongside document writing, email composition, assignments, and multimedia creation (DOC009:T027)
- Process and format inputs and outputs into standardized coding formats (such as JSON, XML, HTML, or LaTeX) in addition to natural language.
  适用条件：Needed for programming and coding tasks where inputs or outputs must follow standardized formats such as JSON, XML, HTML, or LaTeX in addition to natural language (DOC009:T027)
- Improve personal task productivity through the use of AI assistants.
  适用条件：Explicitly stated underlying premise for using AI assistants, with time identified as a crucial element (DOC009:T031)；Also motivates the desire to productivize tasks much better via automation (DOC009:T043)
- Provide brief, succinct responses to questions rather than verbose or lengthy conversational responses.
  适用条件：Strong preference ('definitely appreciate brevity') driven by productivity and time efficiency goals (DOC009:T031)
- Avoid requiring the user to repeat themselves in every query or conversation started with an AI assistant.
  适用条件：Described as super important across queries and conversations started with any assistant (DOC009:T033)
- Retain memory or history of previous interactions to preserve user context and requirements.
  适用条件：Considered super helpful for giving the assistant user context and requirements across interactions (DOC009:T033)
- Complete language tasks directly using a single AI assistant without comparing outputs across multiple assistants.
  适用条件：Applies to language tasks where current LLMs (e.g., Gemini, GPT, Perplexity, Claude) perform sufficiently well (DOC009:T035)
- Cross-check AI-generated answers for mathematical problems across multiple assistants to guard against math mistakes.
  适用条件：Current workaround when solving mathematical problems because individual AI assistants are prone to making math mistakes (DOC009:T035)
- Use an AI assistant platform with continuous support and regular ongoing improvements (currently preferring ChatGPT).
  适用条件：ChatGPT is currently preferred and used the most because it receives continuous support and regular updates roughly every other month (DOC009:T039)
- Review and proofread AI-generated content with a human in the loop for critical tasks while assistants remain prone to hallucinations.
  适用条件：Necessary current safeguard for critical tasks because AI assistants are prone to hallucinations and can generate factually inaccurate statements (DOC009:T041, DOC009:T043)；Applies under current incomplete reliability; does not conflict with desired full pipeline automation
- Completely automate certain task pipelines without human-in-the-loop review to better productivize tasks.
  适用条件：Desired capability currently blocked because factual inaccuracies force human-in-the-loop review (DOC009:T043, DOC009:T041)
- Detect and correct hallucinations in AI assistant outputs to enable reliable automation.
  适用条件：Recognized by the stakeholder as a wider technical challenge requiring a technological breakthrough, with no specific solution proposed (DOC009:T045)；Prompted by interviewer question on making AI more reliable and processes more automatic (DOC009:T044)
- Maintain technical and factual accuracy across tasks and avoid generating wildly inaccurate statements.
  适用条件：Lack of technical accuracy and risk of wildly inaccurate statements concern the stakeholder and discourage tool use (DOC009:T047)；Higher perceived accuracy for most tasks is a key criterion favoring ChatGPT over competing assistants (DOC009:T053)；Factual inaccuracies from hallucinations currently prevent trusting unproofed or automated outputs (DOC009:T041, DOC009:T043)
- Provide a clean, well-designed user interface that avoids distracting screen clutter.
  适用条件：Too much happening on the screen (e.g., Perplexity) is distracting, and confusing web page design (e.g., Gemini) throws the stakeholder off, leading to a UI preference for ChatGPT (DOC009:T053)
- Support text-to-video generation in addition to text-to-image generation.
  适用条件：Wished missing feature considered super helpful and a useful addition; text-to-image is already supported, whereas text-to-video is not yet seen as productionized (DOC009:T055)
- Act as an autonomous agent that executes user-described tasks end-to-end across external clients instead of only returning text for manual copy-pasting.
  适用条件：Pivotal desired direction moving from ask-and-response LLMs to large language agents (DOC009:T055)；Example given: opening an email client, composing, and sending an email directly instead of outputting text for copy-pasting (DOC009:T055)

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Retain memory or history of previous interactions to preserve user context and requirements. —[实现方式]→ Avoid requiring the user to repeat themselves in every query or conversation started with an AI assistant.
  依据：DOC009:T033 explicitly proposes holding memory or history of previous interactions as the concrete mechanism for giving the assistant user context and requirements so the user does not have to repeat themselves.
  条件／假设：Applies across queries and conversations started with an AI assistant (DOC009:T033)；Assumes prior interaction memory accurately captures user context and requirements relevant to follow-up queries
- 有依据的联系：Use AI assistants to brainstorm different ideas for writing documents, permitted assignments, or topics. —[有助于]→ Use AI assistants to write long-form documents for work or for permitted assignments.
  依据：DOC009:T017 explicitly explains that when writing documents and permitted assignments, AI assistants primarily help by brainstorming different ideas.
  条件／假设：Applies to writing documents and assignments where AI assistant tools are permitted (DOC009:T017)
- 有依据的联系：Use AI assistants to articulate the stakeholder's own ideas better when writing documents and permitted assignments. —[有助于]→ Use AI assistants to write long-form documents for work or for permitted assignments.
  依据：DOC009:T017 explicitly explains that when writing documents and permitted assignments, AI assistants primarily help by articulating the stakeholder's own ideas better.
  条件／假设：Applies to writing documents and assignments where AI assistant tools are permitted (DOC009:T017)
- 有依据的联系：Process and format inputs and outputs into standardized coding formats (such as JSON, XML, HTML, or LaTeX) in addition to natural language. —[有助于]→ Use AI assistants to assist with coding and programming tasks at work.
  依据：DOC009:T027 states that during programming tasks the stakeholder often needs inputs or outputs in standardized formats like JSON or XML, so supporting those formats helps coding tasks.
  条件／假设：Applies to coding and programming tasks at work (DOC009:T027)
- 有依据的联系：Provide brief, succinct responses to questions rather than verbose or lengthy conversational responses. —[有助于]→ Improve personal task productivity through the use of AI assistants.
  依据：DOC009:T031 explicitly links appreciating brevity and succinct responses directly to the premise of using AI assistants to improve productivity where time is crucial.
  条件／假设：Driven by time efficiency as a crucial element (DOC009:T031)
- 有依据的联系：Completely automate certain task pipelines without human-in-the-loop review to better productivize tasks. —[有助于]→ Improve personal task productivity through the use of AI assistants.
  依据：DOC009:T043 explicitly states that being able to completely automate certain pipelines would allow the stakeholder to productivize their tasks much better.
  条件／假设：Conditional on pipelines becoming reliably automatable without factual inaccuracies (DOC009:T043)
- 有依据的联系：Maintain technical and factual accuracy across tasks and avoid generating wildly inaccurate statements. —[有助于]→ Completely automate certain task pipelines without human-in-the-loop review to better productivize tasks.
  依据：DOC009:T043 states that complete pipeline automation is currently prevented because generated content can be factually inaccurate and therefore needs a human in the loop.
  条件／假设：Applies to automated pipelines where factual errors would otherwise force human review (DOC009:T043)
- 有依据的联系：Detect and correct hallucinations in AI assistant outputs to enable reliable automation. —[有助于]→ Maintain technical and factual accuracy across tasks and avoid generating wildly inaccurate statements.
  依据：DOC009:T041 states that proneness to hallucinations degrades factual accuracy, and DOC009:T045 identifies detecting and correcting hallucinations as the technical challenge needed to improve reliability.
  条件／假设：Requires overcoming wider technical challenges in hallucination detection and correction (DOC009:T045)；Assumes detecting and correcting hallucinations reduces factually inaccurate statements
- 有依据的联系：Detect and correct hallucinations in AI assistant outputs to enable reliable automation. —[有助于]→ Completely automate certain task pipelines without human-in-the-loop review to better productivize tasks.
  依据：In response to how AI could be made reliable enough for automation (DOC009:T044), DOC009:T045 identifies detecting and correcting hallucinations as the key challenge to solve.
  条件／假设：Requires a technological breakthrough to detect and correct hallucinations reliably (DOC009:T045)；Assumes hallucination detection and correction reduces factual inaccuracies enough to lower human-in-the-loop review barriers

## 需要确认

- Please confirm whether maintaining typed text-box and file-attachment input should be kept as an explicit system requirement alongside potential future voice input (G010).
- Should direct voice prompt capture be prioritized as an active goal or kept as an optional future consideration?
- Should hallucination detection and correction be kept as a product-level target or tracked solely as a long-term research challenge?
- Which task pipelines are acceptable for full automation versus requiring mandatory human-in-the-loop review under current reliability limits?
- Which task pipelines are acceptable for full automation versus requiring mandatory human-in-the-loop review under current reliability limits?
- No AND refinement groups were marked complete/supported because observed relations (such as G016->G015 operationalization and G006/G007->G005 or G022/G023->G021 contributions) help their targets without jointly guaranteeing full satisfaction on their own. Please confirm whether additional subgoals should be elicited if formal AND refinements are desired.
- Please clarify whether autonomous end-to-end task execution by agents (G026) should still require human-in-the-loop confirmation (G020) for critical actions until hallucination/factual accuracy challenges (G022, G023) are resolved.
- Please clarify whether text-to-video generation (G025) is primarily desired for blog/social media multimedia creation (G004) or broader workflows.
- Single stakeholder interview transcript from ASR with minor transcription artifacts (e.g., 'ea assistant', 'Camus', 'proof it', 'in useful addition'); original audio was not provided.
- Scope covers provided interview transcript only; organizational policies (such as which specific assignments permit AI tools) and quantitative accuracy/latency thresholds are not specified in the source.

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
