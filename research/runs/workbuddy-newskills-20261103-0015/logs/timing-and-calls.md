# 耗时与调用数口径说明

生成于 2026-11-09。复算脚本：`evaluation/analysis/timing.py`，输出 `evaluation/analysis/timing-results.json`。
本文件回答「哪些时间/次数是可复算的、哪些不能当完整任务成本」。

## 1. 四种口径必须分开

| 口径 | 数值 | 来源 | 能否代表完整任务耗时 |
|---|---|---|---|
| **模型生成耗时** | **未知** | 平台未暴露；隔离子代理会话读原文、逐窗捕获候选、全篇校正、编制 `spec.json`、写自检，全过程无计时 | 否 |
| **脚本执行耗时** | 合计 **786.5 秒**；单任务 4.30–13.44 秒，均值 7.71 秒 | `attempt-summary.json.commands[].seconds` 求和（1020 条命令） | 否，只覆盖 10 条脚本命令 |
| **harness 窗口 wall clock** | 合计 **882.0 秒**；单任务 5–15 秒，均值 8.65 秒 | `attempt-summary.started_at → finished_at` | 否，窗口起点见第 2 节 |
| **脚本命令数** | **1020 条**（102 任务 × 固定 10 条） | `commands` 数组长度 | 是，可逐任务复算 |
| **模型调用数** | **未知** | 窗口 4 轮 / 步 2 是**读取组织方式，不等于模型调用**；平台未提供逐任务调用计量 | — |
| **harness 上层调用数** | 仅 1 份日志可解析：`DOC008-run01` 自述「共 7 次调用、4 次失败、3 次成功」；其余 53 份格式不统一 | `repair-log.md` | 全量未知 |
| **修复事件数** | 54 份日志中 15 份可解析，合计 37 次；39 份无编号 → 全量未知 | `repair-log.md` | — |

10 条固定命令标签（每任务各 1 次）：`prepare_source`、`capture_template`、`judgment_template`、`trace_candidates`、`ledger_template`、`coverage_check`、`kaos_template`、`assemble`、`inspect`、`finalize`。

## 2. 为什么 786.5 / 882.0 秒不能当「总耗时」

`harness.py` 的计时**从读取已编制好的 `spec.json` 之后开始**：此时语义判断（读完整原文、逐窗候选捕获、全篇校正指代/条件/例外、整理「一目标一核心动作」、编制 evidence 与 kaos 决策）已经由隔离子代理会话完成并落盘。harness 只负责把这些已编制内容灌进工具链，执行 10 条确定性脚本命令。

因此：

- 786.5 秒是**工具链机器时间**，不含任何模型语义生成时间；
- 882.0 秒是同一窗口的墙钟时间，两者差额约 95.5 秒来自进程调度与 I/O，仍在同一窗口内；
- 二者都**不能**用来计算「每任务成本」「总实验成本」或与 Codex 基线做等预算/成本对照；
- 协议里「1 主轮 + ≤2 修复轮」是**流程预算**，不是计时预算；`planned_budget` 的 token 仍记 `unknown`。

## 3. 时间戳本身也不可靠

- **41 个任务**的 `attempt-summary.started_at` 日期（11-03）与 `delivery/goal-model.json` 的 mtime 日期（11-07）不一致。
- **54 个** delivery 文件的 mtime 集中在 `2026-11-07T15:01:22~26` 这 5 秒内，说明发生过一次**目录级批量复制/重建**，文件系统时间被重置。
- `order` 与实际时间不单调：order 102 `DOC006-run03` 的时间戳为 11-03 00:25，早于 order 1 的 00:45。
- 结论：`started_at` / `finished_at` / 文件 mtime 均**不能**用于重建任务执行时序、并行度或总历时；细节见 `deviations.md` D2、D3。

## 4. 其他计数口径提醒

- 1020 条命令 `exit_code` 全为 0，只代表**最终成功那一轮**的脚本命令；harness 上层的失败调用写在 `repair-log.md`，不体现在 `commands`。
- 54 份 `repair-log.md` 中 50 份位于最终有效 attempt、4 份在中间 attempt；按任务统计故障时应说明用的是哪种口径（`anomalies-full.csv` 用最终 attempt 口径，得 40 个任务）。
- 1 次平台 429（`DOC011-run01`）不属于脚本命令，也没有计时记录。

## 5. 可复算项与不可复算项

**可复算**（脚本 `timing.py`）：脚本命令数 1020、命令耗时合计 786.5 秒、单任务耗时分布、wall clock 合计 882.0 秒、10 条命令标签分布、时间戳与 mtime 不一致的任务数 41、15:01 窗口文件数 54。

**不可复算 / 未知**：模型生成耗时、逐任务模型调用数、token、温度、费用、全量 harness 上层调用数、39 份无编号日志的修复次数、完整任务历时、并行度。这些在 `handoff.md` 与 `deviations.md` 中一律标 `unknown`，不用脚本时间冒充。
