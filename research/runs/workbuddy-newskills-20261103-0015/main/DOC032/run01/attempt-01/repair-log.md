# repair-log（同一 attempt 内修复）

## 第 1 次 harness 运行（失败）

- 命令：`python .../logs/harness.py "."`
- 失败步骤：`ledger_template`，退出码 2
- stderr：`check_coverage.py: error: C031 has invalid tentative origin`
- 定位：`spec.raw_candidates` 中 C031（P2 补查项，T011 Discover 标签页照片分享）的 `origin` 写成 `uncertain`。契约只接受 `explicit/inferred/unknown`（`check_coverage.py` 第 98 行）。

## 修改内容

| 对象 | 字段 | 修改前 | 修改后 | 理由 |
|---|---|---|---|---|
| C031 | origin | uncertain | unknown | 该句是标签页能力介绍（"I could post my photos..."），既不能算明确表达的期望（explicit），也不足以按推断归入（inferred），按契约写作 unknown；处置仍为 exclude，未升级任何语义 |

未改动：全部 goals 的 statement/context/evidence、全部 judgment、relations、groups、questions、ledger entries/source_checks/passes。

## 过程中的清理

harness 的 `prepare_source.py` 拒绝覆盖既有产物（第 155-156 行），因此重跑前删除了**上一次失败运行自动生成**的中间物：`work/`、`raw-candidates.json`、`extraction.json`、`judgments.json`、`tracing/`。这些文件由 harness 确定性重建，`spec.json` 未因清理而改动。未新建 attempt 目录，仍为 `attempt-01`。

## 第 2 次 harness 运行（成功）

`ok: true`，全部 10 个命令退出码 0，`downgraded: []`，`warnings: []`。

**重跑次数：1 次修复 + 1 次重跑（harness 共运行 2 次）。**
