# DOC013 教学练习的技能版本核对

[原对比报告](DOC013-Codex与WorkBuddy对比.md) · [逐文件差异](核验/WorkBuddy到Codex的Skills差异.diff) · [文件校验值和交叉检查结果](核验/Skills文件与交叉检查.json)

本次将用户指定的 WorkBuddy 安装目录与 Codex 运行 DOC013 时实际解压的目录逐文件比较，并用 DOC013 随附压缩包中的原始文件复核 Codex 副本。两边采用同一套 GoalForge 技能，目标提取部分存在版本差异。**本次关心的目标拆分、上层目的回查及精化成立条件，在两套文件中一致。**

## 比较范围

- WorkBuddy 安装目录为 `C:\Users\Clausius Fan\.workbuddy\skills`。仅检查下列三个同名目录。
- Codex 使用[原始教学包](../../../../outputs/DOC013-教学/GoalForge教学.zip)内的 skills 目录。整理时，[项目技能源](../../../../skills)的 52 个文件与包内版本逐字节一致。复核当时版本以压缩包为准。
- WorkBuddy [运行记录](../workbuddy/hy4/work-doc013/extraction-ledger.json)只记录技能名，没有保存当时全套文件的校验值。下表描述所指定的安装文件。文件存在不能单独证明某次运行调用过相应技能。

| 技能 | 逐字节相同 | 内容差异 |
| --- | ---: | --- |
| goal-extraction，提取与核验目标 | 10 / 14 | 主说明、两份操作文档和覆盖检查脚本 |
| goal-model-building，建立目标模型 | 30 / 30 | 无 |
| model-review，复核模型 | 8 / 8 | 无 |
| 合计 | 48 / 52 | 无增删文件 |

## 四个文件具体差在哪里

1. **SKILL.md** 是提取技能的主说明。Codex 版增加每次修订另建目录、以固定文件名读写、逐项注明回查依据的操作要求。
2. **references/coverage-contract.md** 规定如何保存候选、拆分、合并及排除记录。Codex 版明确每条回查必须引用支持处置的原文，补充了修订步骤。
3. **references/semantic-judgments.md** 说明如何核验目标。Codex 版把生成模板、逐项填写、执行核验分开说明，调整了示例路径。支持标签和语义标准相同。
4. **scripts/check_coverage.py** 是记录完整性检查脚本。Codex 版支持传入一个版本目录自动定位文件，并细化版本不符、缺少依据等报错。两版原本都要求每条回查至少有一条原文依据，WorkBuddy 版见第 58、226 行，Codex 版见第 63 至 65、239 行。

WorkBuddy 提取技能主说明第 24 行和 Codex 版第 26 行均要求核对整体目的与独立结果，允许同时保留总体和可独立验收的子目标。两版的[目标边界](../../../../skills/goal-extraction/references/goal-boundaries.md)与[精化规则](../../../../skills/goal-model-building/references/modeling-rules.md)逐字节相同。建模技能主说明第 16 行也都要求将复合目标交回提取环节拆分核验。

## 固定输入后交叉执行

分别使用两个目录中的脚本处理双方 DOC013 已经保存的目标、语义判断、原文和建模决定。每次在独立临时目录执行覆盖检查、组装模型和模型检查，再逐字节对照该份输入所属的原交付。

| 脚本来源 | 使用的判断记录 | 覆盖检查报告 | 组装后的模型 | 模型检查报告 |
| --- | --- | --- | --- | --- |
| Codex | Codex | 相同 | 相同 | 相同 |
| WorkBuddy | Codex | 相同 | 相同 | 相同 |
| Codex | WorkBuddy | 相同 | 相同 | 相同 |
| WorkBuddy | WorkBuddy | 相同 | 相同 | 相同 |

“相同”均指和该行判断记录原来生成的结果相同。更换脚本后，Codex 的输入仍生成 47 项、4 组成立和 1 组待确认。WorkBuddy 的输入仍生成 21 项、0 组精化。

## 对原报告的补充

第 12 轮的浏览意图在 [WorkBuddy 的处置记录](../workbuddy/hy4/work-doc013/fill_ledger.py)第 42 行被整体保留为 G004。在 [Codex 的处置记录](../codex/work/v1/extraction-ledger.json)中，原始候选 C008 被拆成 G012 至 G015。WorkBuddy [建模判断脚本](../workbuddy/hy4/model-work-doc013/fill_decisions.py)第 87 至 92 行又明确写入空精化组，并说明其判断理由。故差异在组装前已经形成。

交叉执行复用了已有判断，没有让两个助手重新提取。它能验证两版脚本对这两份输入的处理一致。提示词、助手实际读取的材料及其语义判断仍无法从本次实验单独区分。
