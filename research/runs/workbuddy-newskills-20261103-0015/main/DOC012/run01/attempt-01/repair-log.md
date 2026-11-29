# repair-log（同一 attempt 内修复）

## 修复 1：prepare_source 目录冲突
- 触发原因：首次运行 harness 前，我按技能脚本自行生成过 `work/`（source.txt、source-input.json、source-windows.json），harness 调用 prepare_source 时因“已有源文产物不可覆盖”以退出码 2 失败。
- 处理：删除自建的 `work/`（内容与 harness 将生成的一致：4/2 窗口、70 个窗口），原样重跑 harness。
- 语义改动：无。spec.json 未改。

## 修复 2：补齐“已检查但无依据”记录
- 触发原因：首轮成功后核对交付要求，判断包中缺少“逐条说明已检查但无依据”的记录（此前只写在分析过程中）。
- 处理：在 `decisions.questions` 增加 3 条 model 级条目，分别列明提交域、流媒体域、跨域与组候选的已检查组合及未建联系理由；随后删除全部生成物（work/、extraction.json、judgments.json、raw-candidates.json、extraction-ledger.json、coverage-check.json、tracing/、assembled/、inspection.json、kaos-decisions.json、delivery/、attempt-summary.json）后重建。
- 语义改动：只增加说明性问题条目，未改目标、证据、判断、联系或组。

## 结果
- 两次重跑均在同一 attempt-01 目录内完成，未新建 attempt-02/03。
- 最终 `ok=true`、`downgraded=[]`、`blocking_issues=0`。
