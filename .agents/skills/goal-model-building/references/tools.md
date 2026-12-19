# 建模与交付工具

命令从项目根目录执行，三项正式 Skill（goal-extraction、goal-model-building、model-review）保持同级；只用本次资料和判断。输出文件或目录需尚未被占用。

## 准备判断

先按[提取契约](../../goal-extraction/references/output-contract.md)生成 work/extraction.json 与 work/source.txt，再按[支持判断](../../goal-extraction/references/semantic-judgments.md)生成空模板并依据原文编制 work/judgments.json。核验脚本已迁入 goal-extraction，建模不再依赖旧 goal-tracing 目录。

```text
python skills/goal-model-building/scripts/kaos_model.py template work/extraction.json work/judgments.json work/kaos-decisions.json
```

默认生成v2判断包。relations、groups、questions由助手根据原文填写，不复制空标签当结论；字段见[模型契约](output-contract.md)。仅维护旧流程时加template --schema-version 1；Python库的decision_template保留version=1兼容默认，新调用显式传version=2。

## 构建、核验、交付

```text
python skills/goal-model-building/scripts/kaos_model.py assemble work/extraction.json work/judgments.json work/source.txt work/kaos-decisions.json work/assembled
python skills/goal-model-building/scripts/kaos_model.py inspect work/assembled/model-input.json work/inspection.json
python skills/goal-model-building/scripts/kaos_model.py presentation-template work/assembled/model-input.json work/goal-presentation.json
```

根据[目标短名与需求描述](goal-presentation.md)填写并核对每项短名、视角和需求描述。新 v2 模型的 finalize 需要表述文件，可用 --presentation 指定，也可放在模型输入文件同目录。格式不合格、同名、缺项或目标和证据已变化时先更正。旧 v1 可按原命令读取与交付。

```text
python skills/goal-model-building/scripts/kaos_model.py finalize work/assembled/model-input.json work/inspection.json work/delivery --presentation work/goal-presentation.json --svg
```

assemble 用实际支持包重执行核对，不要求重复输出人工追溯报告。inspect 核对当前结构、实际源文和输入；finalize 比对实际检查与内容，不接受口头 passed。阻断问题显式保留，资料或绑定错误拒绝交付。

默认输出离线 HTML 审核页、JSON、Markdown 阅读简报、必要附件和清单。Markdown 中的编号可打开同目录的 HTML 并定位到对应记录。HTML 优先显示模型框架，没有精化组时先显示已有联系或清单。加 finalize --svg 可同时输出框架 goal-model.svg 与联系 goal-relations.svg，并在简报中链接图件。HTML 也可分别导出这两张图。

在“模型框架”里，沿箭头从上层目标读到子目标。实线表示成立精化，虚线与“待确认”表示候选精化。共享目标只画一次，窄屏改为缩进分支，共享引用可点开。通过“定位分支”查看一组目标，通过“其他目标”查看未参与精化的目标。点击目标或精化组可对照原文并审核。待确认事项可从“待确认”进入，“更多”中可继续上次审核。

Markdown、HTML 和 SVG 统一用 **AND** 标记组内各项均须满足的精化组。同一上层目标有多个已成立的精化组时，用 **OR** 标记这些组之间的选择。候选不参与 **OR** 判断。

“联系图”的网络只画有依据的普通联系，箭头按联系的原方向绘制。点击连线即可核对该联系。“逐条查看”保留全部状态，虚线表示待确认，点线和叉号表示已否定。窄屏默认逐条查看，可切回网络。

用加减按钮或 Ctrl 加滚轮缩放，拖动平移。点击“适应全图”或双击空白处还原，按 Esc 退出专注模式或返回全图。独立 SVG 中的记录可打开同目录的 goal-model.html，请将图和审核页放在一起。

## 明确升级旧模型

```text
python skills/goal-model-building/scripts/kaos_model.py upgrade-template old/goal-model.json work/upgrade-decisions.json
python skills/goal-model-building/scripts/kaos_model.py assemble old/attachments/extraction.json old/attachments/judgments.json old/attachments/source.txt work/upgrade-decisions.json work/upgraded --migrate-from old/goal-model.json
```

先编制upgrade-decisions再assemble。模板仅绑定旧模型及实际输入，groups/relations均为空，不自动复制旧判断或猜测类型。升级保持同一核验过的目标集合；若需改目标，先完成版本修订。旧文件保留，新模型保存迁移父绑定，再inspect/finalize。

## 本地审核与版本记录

在 Windows 上，将交付目录放在 GoalForge 项目内，确保命令行可以运行 Python。双击目录中的 `start-review.cmd` 自动打开最新版本。保持启动窗口开启，结束时按 Ctrl+C。其他环境或项目外的交付目录可从项目根目录执行下方命令，将 `work/delivery` 换成实际交付路径。

```text
python skills/goal-model-building/scripts/serve_model.py work/delivery --open --latest
```

1. 页面只连接本机。逐项「记录并继续」会保存浏览器草稿。通过「审阅小结」填写整体意见。未记录的表单需要先保存或撤回。
2. 点击「提交审核 → 确认提交」。服务核对来源、模型版本、内容和审核对象，写入当前版本的 `reviews/<审核编号>/`，校验后显示路径。相同意见再次提交会返回原回执。选「更多 → 导出意见」仍可在 `exports` 单独保存文件。
3. 点击「准备修订」。也可以在「版本记录」中选中一次提交继续。每次新版本绑定一份提交，如果有多份，先核实需要纳入的意见。工作副本位于当前版本的 `revisions/<审核编号>/`。
4. 在页面中复核原文，更新被审核联系或精化组的判断依据，填写处理意见和关联复核理由。点击「保存修订草稿」可中断后继续。涉及目标、关系结构或证据的调整，请用「复制修订指令」让助手按[修订规范](reassessment.md)处理工作副本，再从「版本记录」重新打开。
5. 点击「生成待审新版」。系统重新构建并检查，通过后写到首版交付目录下的 `versions/v1.r1/`。下一次修订为 `versions/v1.r1.r1/`。在「版本与对比」回看旧版和意见，按修改前后逐项复审。每个新版附有可读的 `changes.md`、结构化的 `changes.json` 和上轮模型快照。

本地服务仅监听 127.0.0.1，默认使用 8772 端口，已占用时自动选择空闲端口。可以用 `--port` 指定端口。浏览器草稿属于当前浏览器和地址，切换地址前请导出草稿。双击静态 HTML 只能预览、下载和复制。此时请保存草稿，再在本地审核页通过「更多 → 导入审核文件」恢复并提交。模型和审核记录不会上传到外部服务。

### 命令行使用同一套归档与修订流程

下面的 `REVIEW_ID` 代表提交回执的 `id`。页面已提交过时可直接查询记录。准备后先按副本内的 README.md 复核和编辑文件，再生成新版。继续后续轮次时，请把交付目录改成当前最新版本。

```text
python skills/goal-model-building/scripts/review_workflow.py submit work/delivery --feedback work/review-feedback.json
python skills/goal-model-building/scripts/review_workflow.py history work/delivery
python skills/goal-model-building/scripts/review_workflow.py prepare work/delivery --review REVIEW_ID
python skills/goal-model-building/scripts/review_workflow.py publish work/delivery --review REVIEW_ID
```

## 反馈

```text
python skills/goal-model-building/scripts/kaos_model.py feedback work/delivery/goal-model.json work/review-feedback.json work/feedback-output
```

此步记录真实意见并生成待办，不做自然语言语义修改。之后按[修订规范](reassessment.md)重新判断、构建和交付。保存选择器、其他应用和文件打开方式按实际环境验证，不预设均可用。
