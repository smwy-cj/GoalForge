# 目标模型

版本：v1。人工待审。

- Keep the messaging app simple and straightforward.
- Use the messaging app used by surrounding contacts.
- Find friends and family by name search.
- Find people through the contact list.
- Communicate with friends and family.
- Send messages to colleagues in private or group chats.
- Improve management of the chat list.
- Pin cared-about chats at the top for immediate visibility.
- Search relevant messages across private and group chats.
- Search messages within a selected conversation.
- Find previously shared images by text describing their content.
  适用条件：Keyword search within the selected conversation; credit-card retrieval is an illustrative scenario, not a fixed mandatory business case.
- Transfer money to friends through WeChat.
- Pay merchants through WeChat without carrying cash or cards.
  适用条件：Payment amount is confirmed and face or fingerprint authentication is used in the described routine; no fixed amount is required.
- Make payments by scanning a recipient QR code or presenting a payer QR code.
- Transfer files to friends despite the messaging file-size limit.
  适用条件：The recalled 25 MB limit is uncertain; no exact replacement threshold is specified.
- Share oversized files through a cloud-drive download link.
  适用条件：Current workaround when the messaging app file-size limit prevents sending; the recalled 25 MB is uncertain, not a required cap.
- Reduce time-consuming manual message migration when changing phones.
- Avoid losing message history when the phone is lost.
- Store all messages in the cloud.
  适用条件：Desired improvement; highest-priority improvement named by the stakeholder.
- Keep all messages available all the time.
- Reduce message storage consumption on the phone.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Pin cared-about chats at the top for immediate visibility. —[实现方式]→ Improve management of the chat list.
  依据：Pinning is a concrete, limited method of organizing cared-about chats, not a complete replacement for chat management.
- 有依据的联系：Make payments by scanning a recipient QR code or presenting a payer QR code. —[实现方式]→ Pay merchants through WeChat without carrying cash or cards.
  依据：QR scanning or presenting a payer code are reported direct methods of merchant payment.
- 有依据的联系：Share oversized files through a cloud-drive download link. —[实现方式]→ Transfer files to friends despite the messaging file-size limit.
  依据：Cloud-drive links allow friends to download files blocked by the messaging size limit.
- 有依据的联系：Store all messages in the cloud. —[实现方式]→ Keep all messages available all the time.
  依据：Cloud message storage is expressly selected to keep all messages available.
- 有依据的联系：Store all messages in the cloud. —[有助于]→ Reduce message storage consumption on the phone.
  依据：Cloud storage is explicitly expected to save local phone space.
- 有依据的联系：Store all messages in the cloud. —[有助于]→ Reduce time-consuming manual message migration when changing phones.
  依据：Cloud storage is expected to remove the worry of changing phones, but migration details remain unspecified.
- 有依据的联系：Search messages within a selected conversation. —[范围具体化]→ Search relevant messages across private and group chats.
  依据：Searching a selected conversation is a narrower search scope of message retrieval.

## 需要确认

- All-time availability requires an outage/offline policy not supplied by the interview; candidate refinement remains incomplete.
- 这组层级仍需确认，尚未作为成立的精化展示。
- Interview self-report only; application architecture, limits and reliability are not independently verified.

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
