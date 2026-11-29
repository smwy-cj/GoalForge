# repair-log（DOC033 / run01 / attempt-01）

本次在同一 attempt 目录内修正，共 3 次修复、4 次执行，未新建 attempt 目录。

## 修复 1：prepare_source 拒绝已存在的工作目录

- 触发：首次执行 `harness.py "."`，`prepare_source` 报 `Use a fresh output directory`。原因是我先用技能脚本在 `work/` 生成了 source 产物做窗口核对。
- 修改：把手工生成的 `work/source-input.json`、`work/source.txt`、`work/source-windows.json` 移到 `aux/`，让 harness 自行生成；`spec.json` 语义未改。
- 理由：仅清理工具输出目录，不改变任何候选、目标或判断。

## 修复 2：G012 的 inference 引用指向原始候选

- 触发：`judgment_template` 报 `ValueError: Unknown inference reference`。
- 修改：`G012.inference.basis_candidate_ids` 由 `C036` 改为 `G004`（“播放视频助眠”目标）。
- 理由：契约要求 basis 指向目标集合；该避免型目标正是从 G004 的入睡情境中推断出来的，引用 G004 更符合语义。

## 修复 3：source_check S6 的 final_goal_ids 与 entries 不一致

- 触发：`coverage_check` 返回 `structure=failed`，错误 `S6 contradicts candidate dispositions`。S6 列了 `[G008, G002]`，但 C028/C029 在 entries 中只映射到 G008。
- 修改：S6 的 `final_goal_ids` 收窄为 `[G008]`；G008 与 G002 的关系仍由 R1（operationalization）单独记录，不在覆盖检查中重复声明。
- 理由：覆盖检查只核对候选到最终目标的映射；把关系目标混进 source_check 会造成映射矛盾。

修复后 harness 返回 `ok=true`，coverage `structure=passed / workflow=recorded`，inspection `structure=passed / readiness=reviewable`，无 blocking issue、无 downgraded。
