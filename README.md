# GoalForge

**第一次使用**　下载[三个技能的安装包](docs/GoalForge.zip)，按[用户操作指南](<docs/07-Agent与Skills用户操作指南.md>)在 WorkBuddy 中加载技能、上传访谈问卷并查看建模结果。也可以打开[离线版](<docs/07-Agent与Skills用户操作指南.html>)填写文件名并复制提示词。

当前仅维护三个技能：目标提取与证据核验、KAOS建模、模型复核。本轮对比使用同一份视频平台访谈，详见 [DOC013 四组实验](research/runs/DOC013-codex-workbuddy/README.md)。历史结果请从[研究索引](research/README.md)查找。

| 入口 | 内容 |
|---|---|
| [全过程记录](全过程记录.md) | 从首次实施到本次整理的全部阶段、实际数据、修改原因和证据位置 |
| [goal-extraction](skills/goal-extraction/SKILL.md) | 分窗捕获、全篇校正、一目标一核心动作、支持核验与候选覆盖 |
| [goal-model-building](skills/goal-model-building/SKILL.md) | 充分精化与四类独立联系分别建模，HTML/JSON/MD/SVG交付 |
| [model-review](skills/model-review/SKILL.md) | 工程检查、语义复核和真实意见后的待审重建 |
| [数据入口](datasets/README.md) | 原始34篇资料、论文基准、最新开发比较与使用边界 |
| [当前测试](tests) | 当前三个技能的 Python 和 JavaScript 回归用例 |
| [历史归档](extra/README.md) | 旧技能、旧输出、阶段文档、运行证据与恢复位置 |
| [整理验收](extra/organization-2026-10-26/verification.json) | 文件移动哈希、数据完整性、测试及项目安装一致性 |

编辑维护源在`skills`；`.agents/skills`是项目发现副本，两者内容已核对。新任务可直接指定上述技能入口。提取时读取原文，不把基准目标或评审答案送入生成过程。

当前提取契约为extraction-3，模型为kaos-2，保留v1读取与核验。工程通过不等于语义正确、形式证明或人工采纳；八篇比较是开发数据，独立测试集和完整人工Gold尚未建立。

## 阅读目标模型

[阅读 DOC013 四组对比](research/runs/DOC013-codex-workbuddy/README.md) · [查看 Codex 模型中的视频浏览目标](research/runs/DOC013-codex-workbuddy/codex/模型/goal-model.html#G012) · [阅读目标简报](research/runs/DOC013-codex-workbuddy/codex/模型/goal-model.md) · [查看目标表述规范](skills/goal-model-building/references/goal-presentation.md)

框架图、联系图和清单共用“结果动词＋业务对象＋必要限定”的目标短名。点击目标先读需求描述，再展开“需求要素与模型原句”核对主体、场景、价值和已有达成标准。原文依据和推断标记用于判断转述是否准确。新建模型的展示文字保存在 `goal-presentation.json`，模型原句和关系保存在 `goal-model.json`。

## 提交审核和修订

在 Windows 上，双击项目内交付文件夹中的 `start-review.cmd`，用浏览器审核最新版本。点击「提交审核」后，意见会保存到当前模型的 `reviews` 目录。在「版本记录」里选择「准备修订」，复核原文并填写处理理由，生成待审新版。旧版继续保留，新版提供逐项对比。双击 HTML 可离线查看和导出。

其他环境可按[本地审核说明](skills/goal-model-building/references/tools.md#本地审核与版本记录)启动服务。

## 运行工程测试

```powershell
python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v
node --test tests/review_core.test.js tests/simple_review.test.js
```

需要打包或核对安装时使用[scripts/release_skills.py](scripts/release_skills.py)。本轮用户包见 [GoalForge.zip](docs/GoalForge.zip)。2026 年 10 月的历史快照位于[extra/dist/goalforge-2026-10-26-organized](extra/dist/goalforge-2026-10-26-organized)，版本标签区分本次目录/旧入口说明整理，目标建模算法未因此变更。

新运行使用新工作目录，保留已存在版本。历史文件中的旧位置不代表当前入口；不要继续往根目录叠加阶段报告或复制另一套旧技能。
