# 目标模型

版本：v1。人工待审。

- Achieve better development efficiency.
  适用条件：作为工具取舍的最终判据
- Be able to modify code on any machine, including servers that have no graphical interface.
  适用条件：开发者需在不同机器上工作；服务器只有命令行、无图形界面
- Use vim in the terminal to edit files on servers.
  适用条件：仅能访问命令行界面（无图形界面）
- Keep one vim config file that makes any server behave like my local setup.
- Be able to start work on any device.
  适用条件：以熟悉的环境（本地定制/账号设置）为前提
- Store editor settings in an account so they are available on every device.
- Customize my local editing environment with plugins and interface tweaks so it fits my personal experience.
  适用条件：定制集中在配置文件
- Use a lightweight editor that opens quickly and consumes little RAM and CPU.
  适用条件：编辑器为终端内纯文本界面，无需渲染 UI
- Quickly locate the file I need in a large project by fuzzy name search and project-wide string search bound to keyboard shortcuts.
  适用条件：项目很大（例如包含大量日志文件）；快捷键由配置文件定制
- Run the code in a terminal pane beside the editor and see the result immediately, then switch back to fix errors.
  适用条件：tmux 将终端分为命令行与 vim 两个窗格
- Keep the terminal session alive so that after a shutdown I can resume my work immediately.
  适用条件：使用 tmux 保存会话
- Use tmux together with vim, since combining both is needed to maximise efficiency.
  适用条件：效率是判据
- Operate the editor entirely from the keyboard without moving my hands to the mouse.
- Become proficient in vim through daily use until its commands become muscle memory.
  适用条件：初期学习曲线陡峭；主要靠观看他人 YouTube 工作流而非官方文档；在真实项目中强制自己使用
- The editor must support plugins or extensions so that tools can be tailored to all of my requirements.
  适用条件：插件/扩展生态意味着有社区支持
- Install extensions with one click from a marketplace that shows documentation, ratings and community discussion.
- Use an editor that has a large, active community where I can see how others solve issues and that real people keep improving the product.
  适用条件：社区平台不限（Stack Overflow、Reddit、YouTube 等）；强度为“重要”，非 must
- Carry out the whole development pipeline — editing, pushing, reviewing, deploying and monitoring — inside one editor instead of switching to the terminal and browser.
  适用条件：对比基线：用 vim 时这些步骤分散在终端与浏览器
- Avoid writing and maintaining a complicated, machine-specific config file.
- For front-end development that needs colour display, use a graphical editor instead of vim.
  适用条件：前端工作需要编辑器显示颜色；对该情境为不建议使用 vim，而非全面否定
- Choose whichever editor gives better efficiency for the situation at hand rather than sticking to a single tool.
- Keep coding in the terminal because I still enjoy it.
  适用条件：“看起来酷”的动机已淡化，仅保留享受本身；强度为偏好，非要求
- Get vim keybindings inside a graphical editor (VS Code) so I keep my familiar shortcuts while gaining that editor's strengths.

## 目标之间的联系

下列联系不表示充分精化；待确认及已否定记录保留各自状态。

- 有依据的联系：Operate the editor entirely from the keyboard without moving my hands to the mouse. —[有助于]→ Achieve better development efficiency.
  依据：原句把“手不离开键盘”直接与“提升效率”相连，属有帮助而非充分保证，故为 contribution。
- 有依据的联系：Use tmux together with vim, since combining both is needed to maximise efficiency. —[有助于]→ Achieve better development efficiency.
  依据：受访者称必须组合 tmux 与 vim 才能最大化效率，组合是有助于效率目标的手段，未声称其在所有情境下充分。
- 有依据的联系：Use vim in the terminal to edit files on servers. —[实现方式]→ Be able to modify code on any machine, including servers that have no graphical interface.
  依据：在无界面服务器上只能运行终端编辑器，故“在终端用 vim 编辑”是实现“能在任意机器改代码”的具体方式。
  条件／假设：服务器只有命令行、无图形界面
- 有依据的联系：Keep one vim config file that makes any server behave like my local setup. —[有助于]→ Be able to start work on any device.
  依据：携带配置文件使服务器与本地一致，有助于“在任何设备直接开工”，但不是唯一途径（账号同步亦为路径）。
- 有依据的联系：Store editor settings in an account so they are available on every device. —[有助于]→ Be able to start work on any device.
  依据：账号保存并在每台设备激活设置，直接帮助在其他设备以熟悉环境开工；未声称其保证全部环境一致。
- 有依据的联系：For front-end development that needs colour display, use a graphical editor instead of vim. —[范围具体化]→ Choose whichever editor gives better efficiency for the situation at hand rather than sticking to a single tool.
  依据：“前端不用 vim、改用图形编辑器”是“按情境评估后选最合适工具”这一一般主张的具体情境落点，方向为具体→一般。
  条件／假设：前端工作需要颜色显示

## 需要确认

- 把“所有开发者都想要效率”作为独立目标是否过度泛化，还是仅应作为工具取舍的判据？
- 扩展安装的偏好是否应作为目标，还是仅是 VS Code 现状描述？
- “继续在终端编码因为享受”属偏好还是口味背景，是否应保留为目标？
- 服务器上只用 vim 与“在 VS Code 内用 vim 键位”是否应合并为同一目标？
- 服务器上只用 vim 与“在 VS Code 内用 vim 键位”是否应合并为同一目标？
- AND 精化组已逐项检查：候选父目标 G001（效率）与子目标 G013（键盘操作）、G012（tmux+vim）、G008（轻量）之间，原文只有“有助于/提升效率”的表述，没有任何“这些子目标共同满足即足以实现效率目标”的自述，异常场景（例如效率瓶颈来自项目复杂度而非编辑器）也无覆盖，故不建组。
- 另一组候选：G005（任意设备开工）下的 G004（携带配置文件）与 G006（账号同步）是两种替代实现，而非互补子目标；分别为它们声明完整性与替代性均无原文依据，故既不建 AND 组也不建 OR 方案。
- 第三组候选：G018（全流程在单一编辑器内）若按编辑/推送/评审/部署/监控拆成子目标，仅是对 VS Code 现有能力的叙述性枚举，子项缺独立意图依据，且“整组充分”无自述或流程上缺一不可的结构，故不拆组。
- 其余目标对（如 G009 与 G001、G015 与 G016、G019 与 G023）仅有主题相近或弱手段-目的迹象，未找到可作为关系原句的完整表述，故未建联系；这不表示已证明它们无关。
- G016 的一键安装偏好由对比描述推断而来，原文无直接第一人称愿望句，请确认是否应降为“可考虑”的建议强度。
- G001“提升开发效率”是原文明确的总体诉求，但也可能只应作为取舍判据而非独立目标，请确认是否保留为节点。
- 原文为自动语音转写，多处语法破碎且专名被误写（beam/vin/being=vim，Tmox/team up=tmux，item=IntelliJ 一类，frossy=fuzzy），仅按可辨识语义判断，未做人工回听核对。
- 未获得受访者的团队角色或产品归属信息，actor 统一记为 Stakeholder，不代表实现责任。
- T045“No.”、T099“Hi-ye!”等极短回应语义不明，未据其推断目标。

原文与层级依据可在 HTML 中展开。结构检查不等于语义证明，意见导出后交回助手。
