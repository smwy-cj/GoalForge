# 目标模型

版本：v1。人工待审。

- Prevent content that is not suitable for some viewers from being seen by those viewers.
  适用条件：The affected viewer group is not specified beyond 'some viewers'.
- Prohibit streamers from sharing certain content, such as explicit language, with anybody.
  适用条件：The set of prohibited content is exemplified but not enumerated.
- Let viewers find a specific type of video or content through text search or filters.
- Let viewers search visually by browsing a large volume of options as thumbnails with descriptions and creator details.
- Deliver video as a seamless stream of buffered data so that playback does not freeze.
- Let a streamer create content by uploading a video or starting a live stream.
- Let the uploader attach a description, a transcript and captions to the video.
  适用条件：Description and transcript/captions are qualifiers of the same upload step.
- Let the uploader edit the video, including adding sound effects, trimming and cropping.
  适用条件：Presented as 'very useful', i.e. a soft feature preference rather than a hard requirement.
- Let viewers search with vague criteria and still get meaningful results.
- Let viewers gain the information they want quickly, for entertainment or education, rather than by reading a book.
- Accept the video formats creators already have and avoid length limits that block uploads.
  适用条件：Raised as a technical complication; no specific formats or length limits are given.
- Make publishing an uploaded video simple, so the creator does not have to wait for the whole video to finish uploading.
  适用条件：Stated as an open concern about the publishing process, not as a confirmed requirement.
- Allow a live stream to begin only 24 hours after the streaming account is set up.
  适用条件：Applies to live streaming; the 24-hour period starts when the streaming account is set up.
- Let viewers add content to a watch list.
- Let viewers follow or subscribe to creators and see those creators' latest content in a subscriptions area.
- Offer a paid premium tier that gives access to all content without ads or interruptions.
  适用条件：Described as existing in the reference service; plan variants are recorded separately as an excluded detail.
- Let viewers control playback from the player with play/pause, next, mute, volume, elapsed and total time, captions, settings and full screen.
  适用条件：Described while walking through the player of a reference service.
- Keep the playback controls easy to find, including when they auto-hide while the video is playing.
  适用条件：Controls are described as disappearing during playback.
- Make auto-generated captions accurate, particularly for viewers who are not native English speakers.
  适用条件：No accuracy threshold or language coverage is given.
- Provide the ability to adjust colours for colour-blind viewers.
  适用条件：Raised as a possible area for work ('could be grounds for some work'), not a firm requirement.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Let viewers find a specific type of video or content through text search or filters. —[实现方式]→ Let viewers gain the information they want quickly, for entertainment or education, rather than by reading a book.
  依据：T016 把 'quick search' 直接作为获取信息的手段（'I want to have a quick search. Give me some information'），检索目标服务于快速获取信息这一目的，方向为方式→目的。
  条件／假设：观众需要先检索到内容才能获得信息
- 有依据的联系：Let viewers search with vague criteria and still get meaningful results. —[有助于]→ Let viewers find a specific type of video or content through text search or filters.
  依据：T014 把'用模糊条件检索仍要有意义结果'与检索能力写在同一句；有意义的模糊检索提高检索目标的可达成度，但不是其充分条件，故用 contribution。
  条件／假设：检索条件的模糊程度不改变内容是否在库
- 有依据的联系：Accept the video formats creators already have and avoid length limits that block uploads. —[有助于]→ Let a streamer create content by uploading a video or starting a live stream.
  依据：T018 把格式兼容与长度要求列为上传既有视频时的技术麻烦；消除这两类阻碍有助于'上传视频'目标，但不等于创建内容的全部条件。
  条件／假设：格式不兼容或长度限制会导致上传失败或复杂化
- 待确认联系：Prohibit streamers from sharing certain content, such as explicit language, with anybody. —[有助于]→ Prevent content that is not suitable for some viewers from being seen by those viewers.
  依据：T006 以 'from the other side' 并列两侧限制：禁止 streamer 分享可减少不当内容进入平台，从而有助于观众看不到；但原文未把前者说成后者的手段，故标 proposed。
  条件／假设：被禁止分享的内容正是部分观众不应看到的内容
- 有依据的联系：Keep the playback controls easy to find, including when they auto-hide while the video is playing. —[有助于]→ Let viewers control playback from the player with play/pause, next, mute, volume, elapsed and total time, captions, settings and full screen.
  依据：T040 指出控件令人困惑且在播放时消失，用户须自行发现鼠标位置；控件难以发现会削弱播放控制目标的实际可用性，故可发现性有助于该目标。
  条件／假设：控件在播放时自动隐藏

## 需要确认

- T018 的格式兼容、长度要求与发布等待均以反问/顾虑提出，是否应作为要求保留？
- T018 的格式兼容、长度要求与发布等待均以反问/顾虑提出，是否应作为要求保留？
- T038 描述的是通用参考服务的播放器，是否应把全部控件视为本平台要求？
- 色盲配色仅为 'could be grounds for some work' 的弱建议，是否纳入正式范围？
- 联系阶段逐项检查后，以下组合未找到可支撑的联系原句，故不建边：① G004 可视化浏览与 G003 文本检索是并列的发现方式，原文未分主次或手段-目的；② G005 流畅播放与 G010 快速获取信息分处 T014/T016，无一句把前者作为后者手段；③ G007 描述/字幕与 G003 检索之间未说明检索会用到这些元数据；④ G014/G015 与 G010 只有主题相近；⑤ G016 无广告与 G005 不冻结是两类不同中断；⑥ G007/G008 编辑与 G006 上传之间只说明编辑在上传后可选，未说明帮助关系；⑦ G013 的 24 小时等待是 G006 直播方式的附加条件，已在目标条件中保留而不另建联系。上述均为'已检查但无依据'，不表示这些目标互不相关。
- GR1 缺'能够播放视频'的子目标，且异常情境（内容不在库/已知直链）显示不充分；是否应改为更窄的'帮助观众找到内容'父目标，或补充播放能力目标后重评？
- premium 的套餐结构（个人月/年付、家庭 5 人、学生 1 个月试用）未纳入目标，仅作为被排除的参考服务细节；若这些组合是本平台要求，应回提取拆为目标。
- 字幕准确性没有阈值与语言范围，目标只保留'尤其对非英语母语者准确'；是否需明确可接受准确率或语言清单？
- 这组层级仍需确认，尚未作为成立的精化展示。
- 这项联系尚待确认，不表示充分精化。
- 访谈为语音转写，存在识别噪声（如 T028 的 '24Â h'）与断句错误；引用按原文逐字符保留，未做规范化。
- 原文大量篇幅是对通用视频服务的演示性描述，无法区分哪些界面细节是本平台要求，故只保留有意图依据的部分。
- 访谈者的问题不视为涉众目标；'streamer 侧如何管理已有内容'的提问未获回答，该范围缺失。
- 未进行独立语义评审、形式证明或人工采纳；所有目标与联系仍为待审状态。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
