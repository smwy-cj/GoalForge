# WorkBuddy：DOC003 单篇全过程追踪

请在新的 WorkBuddy 会话中执行以下任务，直接完成材料准备、三个 skills 的完整运行、阶段记录、自检和交付。

## 1. 任务范围

项目根目录：`D:/Desktop/summer_pro/GoalForge/GoalForge`。

以 DOC003 的完整原文为输入，从头执行当前 `goal-extraction`、`goal-model-building`、`model-review`，保存能够逐步核对的实际过程。后续由 Codex 对照论文方法、代码和作者产物分析差异。

本轮只运行这一篇、一次主流程，不运行其他文档、不复用历史结果、不复现论文实验、不作两种方法的优劣判断。目标数、联系数、精化组数不设预期值。

这是带额外过程记录的单篇案例运行，记录工作本身会增加时间；不宣称它是严格预算受控实验。数据有未决问题时保留原状，不编造答案完成流程。

## 2. 输入、技能与输出位置

唯一业务输入：

- `D:/Desktop/summer_pro/GoalForge/GoalForge/datasets/processed/goalforge-v1/source/DOC003.json`
- `D:/Desktop/summer_pro/GoalForge/GoalForge/datasets/processed/goalforge-v1/source/DOC003.txt`

技能维护源：

- `D:/Desktop/summer_pro/GoalForge/GoalForge/skills/goal-extraction/`
- `D:/Desktop/summer_pro/GoalForge/GoalForge/skills/goal-model-building/`
- `D:/Desktop/summer_pro/GoalForge/GoalForge/skills/model-review/`

输出父目录：`D:/Desktop/summer_pro/GoalForge/GoalForge/research/paper-skills-workflow/runs/`。

在其中新建 `DOC003-workbuddy-<实际启动时间>-run01`，下文称 RUN。启动时间使用实际时钟，记录时区；目录已存在时另建新目录。全部新增文件保存在 RUN，不修改现有源码、技能、历史数据和其他报告。

先将两个业务输入复制到 RUN/inputs/，把三个技能完整复制到 RUN/versions/skills/，保持同级目录关系。保存逐文件 SHA-256、原路径与副本路径到 RUN/versions/manifest.json。随后读取冻结副本的 SKILL.md 及任务所需参考文件，执行脚本也使用冻结副本。若三个技能并非预期的 extraction-3 / kaos-2 入口，记录差异，不自动修改或迁移。

允许读取：本任务说明、两个源文件、三个技能及其必要依赖、本次 RUN 内的产物。运行环境必须加载的指令如影响执行，登记来源和影响；无法观察的加载行为记 unknown。

生成与自检期间禁止读取：论文代码及论文产物、datasets/baselines、datasets/benchmarks、development_reference、upstream_reference、extra 下历史运行/输出/评审、其他 DOC 输入、本任务目录中的 01 对照文档和代码索引、项目已有总结，以及含此案例答案的记忆。不要全仓库搜索目标内容，不联网查案例答案。若自动加载或误读了此案例答案，立即记录 contamination，保留现场；本轮不能再称清洁生成，交接说明需要另开干净会话。

## 3. 先冻结执行协议，再生成内容

RUN/protocol.md 与 RUN/run-metadata.json 记录：输入和技能哈希、实际模型标识、平台、可见温度/token/费用、会话是否新建、已知上下文来源、窗口参数、预算和停止条件。不可观察的项目写 unknown，不用 WorkBuddy 产品名替代底层模型名。

本轮采用窗口 size=4、stride=2，完整基础捕获后全篇校正。不强制每窗另开模型调用，不把窗口数、工具命令数或 pass 数冒充模型请求数。预算为一次完整主轮及至多两轮局部修复；修复属于同次运行，不能算独立重复。无新证据的语义疑点保持未决。完整性检查失败时保留错误；达到预算后仍失败则交付实际部分及阻碍，不伪造 passed。

## 4. 实时保存过程，禁止事后补造生成历史

每一阶段完成后，先保存该阶段产物与日志，再进入下一阶段。首次捕获、整理前后、首次判断、首次组装和修复版分别保存；不覆盖前一版本。最终文件可以汇总已有记录，但不得把最终目标倒写成早期候选，或根据最终交付倒推出从未发生的模型调用和步骤。

在 RUN/logs/ 中维护以下记录：

1. `events.jsonl`：阶段/事件 ID、实际记录时间、动作类型、实际读取的文件与范围、输入输出文件及哈希、执行者、相应规则文件与章节、工具或函数位置、结果状态。记录边界不可观察时明确说明。
2. `commands.jsonl`：实际命令、工作目录、开始/结束时间、退出码、stdout/stderr 文件路径；敏感值不写日志。
3. `model-activity.jsonl`：平台可观察的模型请求、任务提示或助手语义操作。保存可获得的输入/响应及上下文范围；不能导出底层请求时写 `assistant_authored`、observability=limited，保存实际阶段产物，禁止将自己重写的提示称为真实底层请求。
4. `deviations.md`：不可执行步骤、额外辅助脚本、重试、越界读取或记录缺失；没有偏离也明确注明。

只需简短、可核对的依据和取舍说明，无需记录隐含思维过程。自己编写的辅助脚本、转换器或 spec 必须保存在 RUN，并说明其生成哪些内容。自动转换不得凭空补上语义判断、采样轮次、已读状态或人工确认。

## 5. 按以下顺序执行并保留阶段产物

### A. 忠实源文与窗口

使用冻结的 `prepare_source.py`，传入 DOC003.json、对应标准全文和 `--window-size 4 --window-stride 2`。保存 source.txt、source-input.json、source-windows.json，核对片段、全文偏移、说话者和哈希。

不能用摘要替代原文；发现材料或偏移不一致时先记录具体错误，不静默改原件。

### B. 局部候选捕获

实际逐窗或按明确的小批次读取，在每窗或该批次完成时保存对应候选增量，记录本次读到的 window_id/source_id。允许批次重叠，不假装每窗独立调用。

保留原句、暂定意图、主体、条件、语气、来源、pass_id 和窗口。本阶段先捕获，不提前跨窗压缩成最终需求清单。没有候选的窗口也记录实际处理结果。

完成基础捕获后冻结 `raw-candidates-v01.json`，随后才进行全篇校正和跨窗整理。按技能契约生成可供工具消费的 raw-candidates.json；若需转换，保留增量日志到该文件的对应关系。

### C. 全篇校正、语义拆合与覆盖回查

回到完整原文处理指代、条件继承、让步、相反证据和范围。全篇校正新增候选需注明首次发现阶段，另存候选新版，不能冒充窗口初轮已发现。

逐项决定 keep/merge/split/exclude/uncertain，并保存理由和最终目标 ID。按独立意图判断一目标一核心动作及其预期结果；保留状态、维持、避免、改善目标，不机械数动词，不为增加条目拆分例子和限定。

保存整理前后版本、extraction.json、extraction-ledger.json。逐项记录合并/拆分时哪些主体、条件、否定、强度与选定方式得到保留，哪些含义发生调整。用原文重要片段逆向回查最终承接，不用“所有窗口已读”证明没有遗漏。

使用 `check_coverage.py` 的模板和检查命令，保存实际 coverage-check.json。维持原契约；额外追踪字段另存 sidecar，不静默加进技能核心 schema。

### D. 证据核验与支持判断

先生成版本绑定的空判断模板，再根据当前原文编制 judgments.json；记录 direct/inferred/insufficient/contradicted、支持范围、缺口及必要假设。

调用 `trace_candidates.py` 核验实际原句、位置和版本，保存 tracing.json。保留首次提交判断与工具有效判断的区别。若收窄、拆分或改写目标，保存旧版、新版、ID 映射和原因，重核对应目标，并更新覆盖账本中受影响的处置；不能只改哈希。

### E. 联系发现

按技能规则寻找 specialization、operationalization、contribution、precedes 联系，记录方向、条件、证据和状态。先保存独立联系阶段的实际记录，再进入精化组核验。

无充分依据时保留 proposed 或具体问题。未评估的目标对保持未评估，不穷举所有目标对补 rejected。实际提出后排除的联系保存简短原因。不得为了连图补根；确需新增有依据的目标时，回到提取、覆盖和支持核验流程。

### F. 精化组判断

单独判断哪些子目标整组共同充分实现父目标。保存组成员、假设、依据、正常/异常场景、实际依赖的 relation_ids；分析构造的场景明确标为分析假设。

supported+complete、proposed/partial 如实记录；没有成立组也可以完成任务。贡献、具体化和过程先后不自动转成成立精化。保存首次 kaos-decisions.json。

### G. 首次组装与检查

使用冻结的 `kaos_model.py template/assemble/inspect`，默认 v2。保存首次 assembled、实际 inspection，以及全部失败报错。schema、引用和哈希问题按真实原因修复；不要手填检查通过或为通过而删除有依据的目标。

工程检查、语义自检、独立语义审查、形式证明、人工意见分别记录。未执行的独立审查与形式证明为 not_run，human 为 pending。

### H. 生成方语义自检与局部修订

使用 model-review 的语义复核规则，本次单篇检查全部最终目标、全部已提交联系和全部精化组，并回查合并/拆分/排除处置及关键原文的遗漏风险。逐项写 self-review.md：对象、原句、问题类别、依据、建议、状态；核对过且未发现问题的对象也登记覆盖范围。

这属于生成方自检。发现问题时在剩余修复预算内保存新版，重跑受影响的覆盖、支持、组装和检查；不伪造用户 feedback 来驱动自检修复。没有真实用户意见时，人审反馈与反馈重建分支标 not_run，原因写“尚无真实用户反馈”。保留首次模型及每轮变化。

### I. 最终交付

使用 `finalize --svg` 输出 HTML、JSON、MD、精化 SVG、联系 SVG、附件和 manifest。需要时保留 blocked 状态的待审包；交付成功不表示全部语义问题解决。若工具因完整性错误不能交付，保留失败状态和可检查文件，不制作假成品。

核对最终交付实际引用的是哪一版源文、目标、判断与决策，指出仍未解决的问题。记录结束状态和实际结束时间。

## 6. 为后续分析建立追踪表

额外生成 RUN/trace/lineage.jsonl 与可读的 RUN/trace/逐项追踪.md。只汇总本次实时保存的产物，不补造早期行为。

追踪范围覆盖全部原始候选、全部最终目标、全部已提交联系和全部精化组；不只挑成功或漂亮的例子。

每条追踪记录至少能定位：

- 原文 source_id、window_id、quote 与偏移；
- 原始候选 ID、首次出现阶段和产物版本；
- 校正、合并、拆分、排除或待定处置及简短依据；
- 最终目标 ID、statement/context、支持判断及实际核验结果；
- 相关联系 ID、类型、方向、状态，以及精化组 ID/成员/状态；
- 修订前后映射、最终交付对象，或者明确的未承接/排除/未评估状态；
- 对应文件、JSON 路径或行号、文件哈希、真实事件 ID；
- 该决定依据的技能规则章节；确定性操作的脚本/函数位置。语义决定填写“助手判断”，不要把保存文件的函数当成语义判断算法。

允许一对多、多对一、空映射与共享证据，不强迫每个目标都有联系或成立精化。额外表只是证据索引，不进入现有模型 schema，也不提升支持状态。

另写 RUN/trace/阶段总表.md：每阶段实际输入→执行者与规则/代码→输出→检查结果→后续去向。标明哪些机制按规范执行、哪些仅有作者声明、哪些无法从记录确认。

## 7. 交接给 Codex

最后生成 RUN/handoff.md、RUN/run-summary.json 与 RUN/artifact-manifest.json。manifest 记录实际文件相对路径、用途、阶段及 SHA-256；排除它自身，避免自引用哈希。

handoff.md 必须包含：

1. RUN 的绝对路径、输入和技能版本、任务实际完成范围；
2. 每阶段文件入口，首次模型、修订版和最终交付的明确路径；
3. 候选/目标/联系/组数量与状态，注明这只是产物统计；
4. 实际修复次数、失败记录、偏离和污染状态；
5. 模型/调用/token/费用/时间的可观察值与 unknown 项；工具用时不能当成完整语义生成用时；
6. 未解决问题、未执行分支，以及需要 Codex重点核查的对象和证据；
7. 日志是否实时形成、哪些记录缺失或属于事后汇总；
8. 人工反馈、独立语义审查和形式证明的实际状态。

完成后只向用户报告：输出目录、handoff 路径、最终 HTML/JSON 路径、完成/部分完成/失败状态和必要限制。由 Codex 接收后做逐步追踪、论文侧对齐及差异归因。本轮不要自行生成双方优劣结论。
