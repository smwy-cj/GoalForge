# repair-log（同一 attempt 内修正，未新建 attempt 目录）

## 修复 1：首轮前置引文错误（spec 编制阶段，未进入 harness）
- 触发：本地引文自检显示 C012 的 quote 以 "this way" 开头，但原文该处为 "...get churned, churned this way. I don't have to like burn a lot of cash..."，逐字符不匹配。
- 改动：C012 的 quote 改为 `I don't have to like burn a lot of cash for watching movies that were a little time ago on Netflix`。
- 理由：引文必须逐字符匹配；改后语义范围不变（仍是同一结果分句）。

## 修复 2：harness run #1 失败 — prepare_source 拒绝覆盖
- 触发：`prepare_source failed (2): Use a fresh output directory; existing source artifacts will not be overwritten`。
- 原因：为生成窗口索引，我先手工跑过一次 prepare_source（work/ 已存在源产物）。
- 改动：删除 work/ 下自己生成的 source-input.json、source-windows.json、source.txt（由 harness 以同样参数重新生成），未改 spec 语义。
- 理由：harness 要求全新输出目录；删除的是可重算的中间产物。

## 修复 3：harness run #2 失败 — Unknown inference reference
- 触发：`ValueError: Unknown inference reference`（judgment_template）。
- 原因：G005–G008 的 `inference.basis_candidate_ids` 填了原始候选 ID（C005/C007/C004…），而契约要求指向目标集合。
- 改动：G005→["G005"]、G006→["G006"]、G007→["G007"]、G008→["G008"]；对应的候选来路仍完整保留在 ledger.entries（keep/merge）。
- 理由：`basis_candidate_ids` 只能引用已有目标 ID；引用原始候选会造成语义层级混用。

## 修复 4：harness run #3 失败 — judgments.json 已存在
- 触发：`FileExistsError: ... judgments.json`。
- 原因：前两次失败运行已在 attempt 根目录留下 extraction.json / judgments.json / raw-candidates.json / work/。
- 改动：删除这些上一轮生成的输出（spec.json、source/、brief.md 未动），重跑成功。
- 理由：工具拒绝覆盖既有产物，且这些产物由 spec.json 完全可重算。

## 结果
第 4 次调用成功：ok=true，downgraded=[]，warnings=[]，blocking_issues=0，readiness=reviewable。spec 的语义内容（候选、目标、判断、联系、组）除修复 1 的引文与修复 3 的引用字段外未作改写。
