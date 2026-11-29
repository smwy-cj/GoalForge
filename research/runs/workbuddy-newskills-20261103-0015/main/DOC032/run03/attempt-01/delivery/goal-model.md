# 目标模型

版本：v1。人工待审。

- Communicate with friends and family through the messaging app as the main use of the app.
  适用条件：the contacts also use WeChat
- Send a message to a colleague by searching their name in the top search bar, then typing and sending the message in the private chat or the shared group chat that appears.
  适用条件：the colleague's name is known
- Keep the chats with the friends, family and groups cared about most pinned at the top of the chat list so that they are seen first when the app opens.
  适用条件：the pinning feature exists in the app
- Search messages from anyone across group and private chats by typing keywords into the search bar at the top of the screen.
- Search the messages exchanged with one specific person inside that chat through the chat's additional settings (three-dot) menu.
  适用条件：the chat with that person is open；the search is reached from the three-dot additional settings menu
- Retrieve a previously sent image by typing text keywords such as 'credit card' instead of scrolling back to the date it was sent.
  适用条件：the image was sent earlier in a chat
- Pay a friend or a merchant through WeChat Pay by scanning or presenting a QR code, confirming the amount, and authenticating with face ID or fingerprint.
  适用条件：a credit or debit card is bound to WeChat Pay；the payment is confirmed with face ID or fingerprint
- Send files to friends, and when a file exceeds the roughly 25 MB transfer limit, save it on a cloud drive and send a download link instead.
  适用条件：the file transfer limit is about 25 MB as recalled by the stakeholder
- Keep all messages available at all times by storing them in cloud storage instead of only on the phone.
  适用条件：messages are currently stored only on the phone
- Avoid the time-consuming manual transfer of all messages when changing to a new phone.
  适用条件：a new phone is bought
- Avoid permanent loss of all messages if the phone is lost.
  适用条件：the phone is lost
- Free up the phone storage that the stored messages occupy.
  适用条件：stored messages occupy much of the iPhone storage
- Manage and organize the conversations in the main chat list beyond leaving them as they are.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Search the messages exchanged with one specific person inside that chat through the chat's additional settings (three-dot) menu. —[范围具体化]→ Search messages from anyone across group and private chats by typing keywords into the search bar at the top of the screen.
  依据：T025 先讲顶部搜索会弹出与任何人、群聊或私聊相关的消息，再讲'只想搜与某人的消息'时可进入聊天界面用 additional settings 检索。后者是同一检索动作在更窄范围上的具体化，方向为具体→一般；不是说单聊检索覆盖了全局检索的全部范围。
  条件／假设：检索范围限于与某一个人的会话内；单聊内检索与顶部全局检索面向同一检索需要，后者范围更宽
- 有依据的联系：Retrieve a previously sent image by typing text keywords such as 'credit card' instead of scrolling back to the date it was sent. —[范围具体化]→ Search the messages exchanged with one specific person inside that chat through the chat's additional settings (three-dot) menu.
  依据：T027 在描述单聊内搜索后紧接'even search for image that just with apple in it'，图片文本检索是该界面支持的一类具体检索对象，故为 G005 的具体化。T045 的'chat box'表述使范围存在歧义，已记入问题。
  条件／假设：检索对象限于图片，且在该会话的搜索入口内；T027 所述的'even search for image'发生在刚描述的单聊搜索界面
- 有依据的联系：Keep all messages available at all times by storing them in cloud storage instead of only on the phone. —[有助于]→ Avoid the time-consuming manual transfer of all messages when changing to a new phone.
  依据：T071 把'换机时不再担心'直接放在云端存消息这一期望之后，说明云端留存对避免手动迁移有帮助；但原文没有说明迁移是否还包括本地设置、附件等，故只记帮助关系，不声称足以实现 G010。
  条件／假设：消息已存于云端并可在新手机上取回；云端留存后无需逐条手工迁移
- 有依据的联系：Keep all messages available at all times by storing them in cloud storage instead of only on the phone. —[有助于]→ Avoid permanent loss of all messages if the phone is lost.
  依据：T065 说明消息只在本机导致丢失即永久丢失，T071 要求消息始终可用；云端留存是避免这一后果的手段，但账号恢复流程原文未提，故只记帮助关系。
  条件／假设：手机丢失且消息已在云端留存；账号可重新登录并取回云端消息
- 有依据的联系：Keep all messages available at all times by storing them in cloud storage instead of only on the phone. —[有助于]→ Free up the phone storage that the stored messages occupy.
  依据：T071 明确把'消息占了我 iPhone 大量存储'与'支持该功能我就能省出空间'连在一起，云端留存对释放空间有帮助；原文没有给出容量或释放比例，不声称充分。
  条件／假设：消息从本机移出后不再占用本机存储；云端保留不要求在本机留完整副本
- 已否定联系：Keep the chats with the friends, family and groups cared about most pinned at the top of the chat list so that they are seen first when the app opens. —[实现方式]→ Communicate with friends and family through the messaging app as the main use of the app.
  依据：已检查：置顶只改变会话在列表中的顺序，原文把'在意这些人'作为置顶理由，没有把它表述为服务于'与朋友家人沟通'这一目的的实现方式；把显示整理当作沟通目的的实现方式缺乏依据，故不成立。
- 已否定联系：Send a message to a colleague by searching their name in the top search bar, then typing and sending the message in the private chat or the shared group chat that appears. —[有助于]→ Communicate with friends and family through the messaging app as the main use of the app.
  依据：已检查：G001 的对象是朋友与家人，G002 的对象是同事；原文没有说明给同事发消息有助于该目标，仅因'都是发消息'不能建立贡献关系，范围不一致故不成立。

## 需要确认

- 原文尚不足以支持这项目标，或存在相反证据。
- 受访者说想整理聊天框却无从下手，这是否应作为一条需求？若要，期望的整理结果是什么？
- 图片的文本检索究竟发生在顶部全局搜索还是单聊内搜索？
- 文件传输上限是否确为 25 MB？
- 精化组判断：已逐一检查可能的父目标——G001（与朋友家人沟通）：原文未给出任何子目标组合，G002 的同事范围与 G007 的支付目的都不在其内；G004（消息检索）：G005/G006 只是范围与对象的具体化，缺少它们仍可用顶部搜索检索全部消息，不构成共同满足；G008（文件传输）：云盘上传与发链接是同一目标的步骤而非独立目标，拆出即为机械拆分；G009–G012（消息留存）：G009 对 G010–G012 只是帮助关系（R3–R5），且云端留存不覆盖账号恢复、迁移附件等，整组不足以声称实现；故未建立任何 AND 组。
- 联系判断：其余目标对已检查但未建立联系——G004→G001、G008→G001、G007→G001 在原文中只有并列描述，没有手段-目的或帮助关系的原句；G002→G003 同属会话操作但顺序不等于精化；G013 支持不足，不能作为任何 supported 联系的端点。
- 整理聊天列表是否应作为需求？若要，期望达到什么状态（分类、归档、批量处理）？
- 图片文本检索应归入全局搜索还是单聊内搜索？这决定 R2 的方向是否成立。
- 文件传输上限的准确值是多少？原文为受访者回忆的约 25 MB。
- 原文为口语访谈转写，含拼写与识别误差（如用 'ping' 指 pin、'assess' 指 access、'on clock' 疑为 on cloud），引文按转写原样保留，未做拼写修正。
- 受访者只谈单一应用 WeChat 的个人使用经验，范围为 provided_material，不宣称需求穷尽。
- 25 MB 文件上限、消息仅存本机等细节来自受访者个人回忆，未与产品文档核对。
- 未执行独立语义评审、形式证明与人工确认；review 状态保持 pending。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
