# 目标模型

版本：v1。人工待审。

- Be able to edit code on remote servers and other machines, including environments that expose only a command line.
  适用条件：the target machine offers only a terminal (no graphic interface)
- Keep the editor configuration portable so that any machine or server reproduces his local setup, either by copying the config file or by syncing settings through an account.
  适用条件：the config file or the account can be loaded/signed in on the target machine
- Keep the editor lightweight so that it opens quickly and avoids heavy RAM and CPU use.
- Do editing and file switching entirely from the keyboard, without moving to the mouse, in order to work faster.
- Carry out the whole edit, build and test loop inside the terminal.
  适用条件：a terminal with a multiplexer (tmux) is available
- Preserve the terminal session state so that work can be resumed immediately after a shutdown or interruption.
  适用条件：tmux-style session persistence is available
- Locate the target file quickly by fuzzy search bound to keyboard shortcuts.
  适用条件：a fuzzy-search plugin with configurable shortcuts
- Customize the local editor environment — plugins, interface and keybindings — to fit his personal experience.
  适用条件：local development environment
- Keep using vim as his everyday editor.
- Use VS Code alongside vim for the scenarios where it fits better, including front-end work that needs colour rendering.
  适用条件：front-end or other work where a GUI editor is needed
- Run the whole development pipeline — edit, build, test, push, review, deploy and monitor — inside a single editor.
  适用条件：the needed extensions exist for the editor
- Run vim keybindings and his vim configuration inside VS Code so that the GUI editor behaves like vim.
  适用条件：vim plugin and vim config file can be loaded in VS Code
- Choose the editor that fits the current situation instead of committing to a single tool.
- The editor must support plugins or extensions so that it can be fitted to every development requirement.
- Prefer an editor with a large, active community where problems are discussed and solved.
- Reduce the time and effort spent configuring the editor.
- Achieve better development efficiency.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Do editing and file switching entirely from the keyboard, without moving to the mouse, in order to work faster. —[实现方式]→ Achieve better development efficiency.
  依据：只用键盘是他提升效率的具体策略：原文把“手不离键盘”直接与“improve your efficiency”相连，故为实现方式→目的。
- 有依据的联系：Keep the editor lightweight so that it opens quickly and avoids heavy RAM and CPU use. —[有助于]→ Achieve better development efficiency.
  依据：轻量使打开与操作更快（原文“make the speed way more faster”），有助于效率，但不保证整体效率。
- 有依据的联系：Locate the target file quickly by fuzzy search bound to keyboard shortcuts. —[有助于]→ Achieve better development efficiency.
  依据：快速定位文件缩短查找时间，帮助提高开发效率；未声称足以实现效率目标。
- 有依据的联系：Keep the editor configuration portable so that any machine or server reproduces his local setup, either by copying the config file or by syncing settings through an account. —[有助于]→ Be able to edit code on remote servers and other machines, including environments that expose only a command line.
  依据：配置随机器可用使服务器上的 vim 与本地一致，从而更容易在服务器上直接改代码；仍需远程访问等条件，故只是有助于。
  条件／假设：目标机器上可加载该配置文件与插件
- 有依据的联系：Run vim keybindings and his vim configuration inside VS Code so that the GUI editor behaves like vim. —[有助于]→ Do editing and file switching entirely from the keyboard, without moving to the mouse, in order to work faster.
  依据：在 VS Code 内复用 vim 快捷键，使键盘操作在该编辑器中仍可行，帮助维持全键盘编辑。
- 有依据的联系：The editor must support plugins or extensions so that it can be fitted to every development requirement. —[有助于]→ Run the whole development pipeline — edit, build, test, push, review, deploy and monitor — inside a single editor.
  依据：扩展/插件是把流水线各环节接入同一编辑器的途径（原文称 VS Code 用各个扩展跑起整条 pipeline），有助于但不保证覆盖全部环节。
- 有依据的联系：Use VS Code alongside vim for the scenarios where it fits better, including front-end work that needs colour rendering. —[实现方式]→ Run the whole development pipeline — edit, build, test, push, review, deploy and monitor — inside a single editor.
  依据：采用 VS Code 是他把修改、推送、评审、部署、监控收进一个应用的具体方式：原文逐项列举后总结“都能在 VS Code 完成”。
- 有依据的联系：Preserve the terminal session state so that work can be resumed immediately after a shutdown or interruption. —[有助于]→ Carry out the whole edit, build and test loop inside the terminal.
  依据：会话可恢复使终端内的工作流在关机等中断后能立即续上，有助于维持终端工作流；不构成充分条件。
  条件／假设：中断发生在会话被保存之后
- 有依据的联系：Choose the editor that fits the current situation instead of committing to a single tool. —[实现方式]→ Achieve better development efficiency.
  依据：按情境选工具（含按效率高低选）是他追求效率的策略：原文把“谁效率更高就用谁”作为选择原则。

## 需要确认

- “把整条流水线放进一个编辑器”是对 VS Code 的正面评价，还是他自己对编辑器的明确要求？
- “轻量/启动快”与“降低配置成本”是明确要求，还是仅仅是对 vim 与 VS Code 的解释性评价？
- “轻量/启动快”与“降低配置成本”是明确要求，还是仅仅是对 vim 与 VS Code 的解释性评价？
- “前端需要颜色渲染所以用 GUI 编辑器”是否应作为 G010 的固定条件，而不是一般性的“某些场景”？
- 在只有命令行的服务器上改代码，是否还需要单独保留“远程访问/连接方式”这一环？
- 在只有命令行的服务器上改代码，是否还需要单独保留“远程访问/连接方式”这一环？
- 在只有命令行的服务器上改代码，是否还需要单独保留“远程访问/连接方式”这一环？
- GR1（G002+G005 共同满足 G001）在前端类文件上出现反例，且缺“远程访问”这一必要环节，暂不作为成立精化；请确认是否需要补入远程访问相关目标，或把范围限定为纯文本/后端代码。
- 精化组与联系已逐项检查，未成立者及理由：①{G004,G007,G003}→G017：三者只覆盖输入速度，缺部署/评审等环节，且 G010+G011 是另一条替代路径，共同充分性不成立；②{G009,G010}→G013：属两个具体选择（具体化/替代），且 T087 称仍在适应 VS Code，作为 AND 精化会造成“同时完全采用两者”的误读；③{G014,G012}→G011：仅有插件机制与 vim 键位不足以覆盖测试/部署/监控，还缺具体扩展；④G015→G009、G001→G017、G011→G017、G002→G016：原文没有把两端结果直接联系起来的句子，属相关而非联系，未建边；⑤precedes：全文只有工作流内的操作顺序（编辑→构建→推送→部署→监控），不是两个目标结果之间的先后依赖，故 0 条。
- 这组层级仍需确认，尚未作为成立的精化展示。
- 原文为口语访谈自动转写，存在重复词与拼写偏差（如 vein/beam/being 指 vim，Tmox 指 tmux，Vs cord 指 VS Code）；引文一律按转写原文逐字符保留，未做规范化。
- 受访者为单一开发者/在读学生，所述偏好不代表组织或全体开发者需求。
- 多处目标是“选择某工具的理由”，只能推断为对编辑器属性的偏好，强度不高于原文；未补造阈值或指标。
- 未执行独立语义审查与形式证明；覆盖检查通过只表示记录完整，不代表语义穷尽。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
