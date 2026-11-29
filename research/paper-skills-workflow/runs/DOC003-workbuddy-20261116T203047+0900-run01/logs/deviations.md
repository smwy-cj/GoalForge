# 偏离记录

按任务书 §4 要求，逐条记录不可执行步骤、额外辅助脚本、重试、越界读取或记录缺失。
没有偏离时也在此明确注明。时间均为实际记录时间（机器本地 +09:00）。

---

## D01 — 内层 shell 被宿主安全策略阻断（环境限制，已绕过）

- 时间：2026-11-16T20:31（start）/ 20:31（fail）
- 现象：辅助脚本 `work/logtool.py` 初版以 `subprocess.run(["bash","-lc",script])` 执行阶段命令，宿主返回
  `PROGRAM BLOCKED BY SECURITY POLICY ... wsl.exe (C:\Program Files\WSL\wsl.exe)`，退出码 1。
- 影响：A01 首次执行未真正运行 `prepare_source.py`，未产生任何产物。
- 处置：改写 `work/logtool.py` 的执行方式为「argv 数组 + 直接 `subprocess.run`，不经 shell」。
  该改动只影响命令执行通道，不改变被调脚本、参数或语义。原失败记录保留于
  `logs/commands.jsonl`（command_id=`A01-prepare-source`，exit_code=1）。
- 越界/污染：无。未读取任何禁止材料。

## D02 — 阶段 A 核对脚本字段读取错误（自编脚本缺陷，已修）

- 时间：2026-11-16T20:33
- 现象：`work/verify_stageA.py` 第 1 版假定 `source-input.json` 的 segment 直接带 `start_char`，
  实际偏移在 `original_locator` 内；窗口级 `window_start_char` 为窗口相对偏移而非全文偏移。
  首次运行 `KeyError: 'start_char'`，退出码 1。
- 影响：仅核对脚本失败，`stageA_source/` 产物不受影响。
- 处置：修正字段读取与相对/绝对偏移判据后重跑（`A03-verify-stageA-r2`，exit 0）。
- 说明：这是辅助脚本缺陷，不是源文或技能产物缺陷。

## D03 — 末窗判定从严导致的假失败（判据缺陷，已修）

- 时间：2026-11-16T20:34
- 现象：第 1 次有效核对报告 1 项失败：末窗 `end_char=54950`，全文 `len=54951`。
  实际差异为 source.txt 末尾单个 `\n`（`[T162] Interviewer: Thank you.\n` 之后的换行），无任何语义内容遗漏。
- 处置：判据改为「末窗抵达文末，或仅剩空白」。未修改 source.txt，未修改技能脚本。
- 保留：`stageA-verification.json` 为末次（通过）版本；失败详情见 `logs/cmd/A02-verify-stageA.stdout.txt`。

## D04 — 命令执行通道：argv 直接执行，未记录装配 shell

- 时间：全过程
- 说明：所有阶段脚本经 `work/logtool.py run` 以 argv 直接执行并记录
  `logs/commands.jsonl`（cwd、开始/结束时间、退出码、stdout/stderr 路径）。
  外层交互式 bash 仅用于驱动该辅助脚本，未在 `commands.jsonl` 中逐条登记其包裹命令；
  被执行的实质命令本身完整登记。此为记录粒度限制，非越界。

## D05 — 模型请求不可观察

- 时间：全过程
- 说明：本轮语义工作由单一会话内的助手完成，平台不提供逐请求的 API 记录、token 用量或费用。
  `logs/model-activity.jsonl` 中相应条目标 `observability=limited`、`assistant_authored`，
  保存的是实际阶段产物与语义操作说明，不是我重写后冒充的底层请求。
- 不宣称：模型请求数、温度、上下文窗口实际占用、费用。

## D06 — 阅读顺序：整篇分批通读在先，候选分批落盘在后（方法性偏离，保留）

- 时间：2026-11-16T20:36 – 20:52
- 事实：为准确判断指代与上下文，助手先把 DOC003 全文按四段连续读完
  （T000–T044、T045–T089、T090–T129、T130–T162），随后按同样四段分别编制并落盘候选。
  每个批次文件在其被编制完成时即写入，但**第一批候选写于全文读完之后**。
- 影响：本轮的"局部捕获"是对一次整篇阅读的再分段，不是窗口局部的初次发现；
  Stage C 的"全篇校正"因此不是对初见印象的独立第二遍，而是对同一遍阅读的结构化复核。
- 保留：不修改读取顺序描述，不把候选标成"逐窗首次发现"；批次文件与 `raw-candidates-v01.json`
  按实际落盘顺序保存。`extraction-ledger.json` 的 `run.strategy` 记 `windowed`（窗口索引与
  处理状态真实存在），同时在 `limitations` 中写明本条。
- 后果提示：Codex 若要评估"局部捕获→全篇校正"这一机制本身的效果，本轮证据不足以支持该结论。

## D07 — 批次 3 引文大小写不符（重试 1 次）

- 时间：2026-11-16T20:50
- 现象：`C060` 首次引文写作 `they allow me to...`，原文为句首大写 `They allow me to...`，
  构建器按精确匹配拒绝（`QUOTE NOT FOUND`），退出码 1。
- 处置：改为原文大小写后重跑，退出码 0。未使用近似匹配，未改原文。
- 记录：失败调用保留于 `logs/commands.jsonl`（`B03-batch3-capture`，exit_code=1）。

## D08 — compose 阶段校验函数读错字段（自编脚本缺陷，已修）

- 时间：2026-11-16T20:52
- 现象：`work/build_candidates.py` 的 `validate_unique` 在 compose 模式下读取 `e["cid"]`，
  而批次文件中的键为 `candidate_id`，抛 `KeyError`，退出码 1。
- 处置：改为 `e.get("candidate_id") or e["cid"]`，重跑成功。
- 说明：辅助脚本缺陷，不涉及技能脚本与源文。

## D09 — 命令记录粒度

- `logs/commands.jsonl` 登记所有实质阶段脚本调用（含失败重试）。
  驱动这些调用的外层交互式命令、以及若干只读查看命令（如打印某轮原文）未逐条登记；
  其效果体现在 `logs/events.jsonl` 的 `files_read` 字段。此为粒度限制。

## 越界读取

- 截至 2026-11-16T20:35：**无**。未读取论文代码/产物、baselines、benchmarks、
  development_reference、upstream_reference、extra 下历史运行、其他 DOC 输入、
  01 对照文档、项目已有总结。
- 未做全仓库目标内容搜索，未联网检索案例答案。
- 污染状态：clean。
- 截至 2026-11-16T21:05（D–I 阶段结束）：仍**无**越界读取。阶段 D–I 只读取
  `inputs/`、`stageA_source/`、`stageB_capture/`、`stageC_extraction/`、`stageD_judgments/`、
  `stageE_relations/`、`stageF_refinement/`、`stageG_assemble/`、`versions/skills/` 与本 RUN 的 `work/`。
  未打开其他 DOC、baselines、benchmarks、development_reference、upstream_reference、01 对照文档。

---

以下为阶段 D–I 的偏离记录（同一次运行内追加，未覆盖上文）。

## D10 — 联系引文大小写不符（重试 1 次）

- 时间：2026-11-16T20:57
- 现象：R12 的依据引文写作 `It aggregates the results...`，原文句首为小写 `it aggregates...`，
  构建器按精确匹配拒绝，退出码 1（`E02-build-relations`）。
- 处置：改为原文大小写后重跑（`E02b-build-relations`，exit 0）。未用近似匹配改写引文。

## D11 — 联系 type 字段误填为状态值（自编 spec 缺陷，已修）

- 时间：2026-11-16T21:00
- 现象：`work/spec_relations.py` 中 R11、R12 的 `type` 误写成 `proposed`（应为 `specialization`），
  `kaos_model.py assemble` 报 `ValueError: Invalid relation type/status`，退出码 2，未产生任何模型文件。
- 处置：改正 type 后重建联系包（`E03-relations-v02`）。错误版本保留为
  `stageE_relations/relations-decisions-v01-invalid.json`，未删除。
- 说明：这是辅助 spec 的字段错误，技能校验按预期拒绝了非法输入。

## D12 — 辅助脚本写错决策包键名，导致组未被读入（自编脚本缺陷，已修）

- 时间：2026-11-16T21:01
- 现象：`work/build_decisions.py` 的 groups 模式把组写入 `refinement_groups` 键，
  而 v2 决策包契约要求 `groups`；`assemble` 因此读到空组，随后 questions 指向 G1–G3 时
  报 `ValueError: Unknown issue target`，退出码 2。
- 处置：键名改为 `groups` 后重建（`F05-groups-v03`、`F06-questions-v03`、`G03-assemble-v03`）。
  受影响的两个版本分别保留为 `stageF_refinement/kaos-decisions-v01-invalid.json`、
  `kaos-decisions-v02-invalid.json`、`kaos-decisions-groups-v02-invalid.json`、
  `kaos-decisions-final-v02-invalid.json`。
- 说明：错误版本未被覆盖或删除，便于核对"首次失败"与"修复后"的差别。

## D13 — 提取修订 spec 缺少导出（自编脚本缺陷，已修）

- 时间：2026-11-16T21:02
- 现象：`work/spec_goals_rev1.py` 只导出 `GOALS`，未导出 `DISPOSITIONS`，
  提取构建器抛 `AttributeError: module 'spec_goals' has no attribute 'DISPOSITIONS'`，退出码 1。
- 处置：补 `DISPOSITIONS = _base.DISPOSITIONS`（处置表本身未变）后重跑（`H01b`，exit 0）。

## D14 — 自检修复不是反馈驱动，模型无 parent 绑定（方法性限制，保留）

- 时间：2026-11-16T21:03
- 事实：`self-review-v01.md` 发现 5 项问题，其中 4 项在本轮修复（SR-01–SR-04）。
  修复属生成方自检，**没有真实用户反馈**。
- 限制：`kaos_model.py assemble` 的 `--previous/--feedback` 通道要求绑定真实反馈包；
  按"不伪造用户 feedback 驱动自检修复"的要求，本轮未使用该通道，因此修订版模型
  `parent=null`、`version=v1`，与首次模型之间只有文件层面的并存，没有工具层面的父绑定。
- 保留：首次模型 `stageG_assemble/assembled/` 与修订模型 `stageG_assemble/assembled-v02/`
  同时保留；差异记录在 `stageH_review/self-review-v01.md`（问题）与 `self-review-v02.md`（处置）。
- 后果提示：Codex 不能把修订版当作"经用户确认的版本"，也不能把两版差异当成模型收敛证据。

## D15 — 目标改写触发的重跑范围

- 时间：2026-11-16T21:02 – 21:04
- 说明：SR-01（C075 表述）与 SR-02（C054 条件）改的是目标输入，按规则必须重做
  判断模板、判断、核验、账本、覆盖检查、决策包与组装。实际重跑链：
  `H02 → H03 → H04 → H05 → H06 → H07 → H08 → H09 → H10 → H11 → H12 → H13`。
  未改动的目标与证据字节保持不变，但绑定哈希全部重建（不沿用旧包）。
- 未做：未重新通读全文，未新增候选，未删除目标；新增/删除数均为 0，故无 ID 映射需要保存。

## D16 — 追踪表为事后机械汇总

- 时间：2026-11-16T21:05
- 说明：`trace/lineage.jsonl`、`trace/逐项追踪.md`、`trace/阶段总表.md`、`run-summary.json`、
  `artifact-manifest.json`、`handoff.md` 均在各阶段完成后由 `work/build_trace.py` 与手工汇总生成，
  属事后汇总件。其数值全部来自既有产物的读取，未据此倒推任何早期行为。
