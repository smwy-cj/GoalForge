# 目标证据追溯审核文档

定位核验与语义判断分开；本文件不表示人工确认。

## G001 便捷管理开发中的代码和项目。

支持判断：直接支持

DOC022:T007 将代码编辑环境解释为帮助开发者轻松管理代码和项目的工具，目标保留该用途。

> easy to manage your code

来源：DOC022:T007；定位：exact；范围：full_text；全文位置：542—566；识别状态：native_text

> let them easily manage their works, their projects

来源：DOC022:T007；定位：exact；范围：full_text；全文位置：777—827；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G002 在日常开发和计算机专业学习中编辑代码及其他文本文件。

支持判断：推断支持

DOC022:T007 与 DOC022:T103 明确说基础用途是编辑文本文件，DOC022:T013 给出因开发和学习每日日常使用的依据。

> editor for any like text based file

来源：DOC022:T007；定位：exact；范围：full_text；全文位置：604—639；识别状态：native_text

> I'm a developer. And I'm a computer science student. So I have to do that every day.

来源：DOC022:T013；定位：exact；范围：full_text；全文位置：3290—3374；识别状态：native_text

> the editor is just for it's just to edit any text based file.

来源：DOC022:T103；定位：exact；范围：full_text；全文位置：40364—40425；识别状态：native_text

> start at coding.

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：32883—32899；识别状态：native_text

推断假设：日常明确依赖的基本编辑功能应继续可用。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G003 使用能适配开发中各类编程语言的代码编辑器。

支持判断：直接支持

DOC022:T009 明确表达工具必须适应各种所用语言；Java 是语言适配的实例。

> it has to like fit for any kind of language

来源：DOC022:T009；定位：exact；范围：full_text；全文位置：1314—1357；识别状态：native_text

> for example, if we like code into Java

来源：DOC022:T009；定位：exact；范围：full_text；全文位置：1364—1402；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G004 按编程语言调整编辑器的缩进宽度。

支持判断：直接支持

DOC022:T009 在语言适配问题中提到缩进距离可配置，DOC022:T011 解释 Python 缩进与函数体范围。

> if gonna write, write a function and you're gonna do an indent like a kind of like space to to tell, to tell the compiler that this piece of code belongs to this function.

来源：DOC022:T011；定位：exact；范围：full_text；全文位置：2135—2306；识别状态：native_text

> customize like in indent distance

来源：DOC022:T009；定位：exact；范围：full_text；全文位置：1461—1494；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G005 用可按语言定制的语法高亮识别代码片段的作用。

支持判断：直接支持

DOC022:T009 用高亮举例说明按语言定制，DOC022:T011 说明高亮如何区分代码作用，DOC022:T035 确认可在配置文件中调整。

> The syntax highlighting will help you like read the code better to like to see what piece of text is doing, what works they are doing.

来源：DOC022:T011；定位：exact；范围：full_text；全文位置：2940—3074；识别状态：native_text

> or some like highlighting

来源：DOC022:T009；定位：exact；范围：full_text；全文位置：1496—1521；识别状态：native_text

> I can make some different kind of like syntax, highlighting

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12591—12650；识别状态：native_text

> And all all of those things can can get customized just in the config file.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12704—12779；识别状态：native_text

> syntax, highlighting

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：31578—31598；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G006 按习惯配置编辑器的自动代码提示。

支持判断：直接支持

DOC022:T035 把自动建议列入配置文件可调整的内容，DOC022:T081 把自动建议列作开发编辑器的基础能力。

> or or like co auto suggestion, something like that. And all all of those things can can get customized just in the config file.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12652—12779；识别状态：native_text

> can support like like auto suggestion

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：31599—31636；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G007 在终端内完成日常的开发阶段工作。

支持判断：直接支持

DOC022:T051 明确说明日常编辑与运行在终端进行，DOC022:T087 说明同一用法限定到开发阶段，后续任务转浏览器。

> my workflow everything I can, I, everything I need I can down in the terminal.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16925—17003；识别状态：native_text

> Just for the code, the the development phase. I will stick to the terminal. But after that, basically everything I need to use my browser to finish that.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35004—35157；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G008 需要在只有命令行访问的服务器上改代码或文件时，能在终端用原生 Vim 直接编辑。

支持判断：直接支持

DOC022:T015 把在服务器用原生 Vim 直接改文件视为主要选择理由，DOC022:T021 限定只能经命令行访问的情境，DOC022:T075 确认仍用此法。

> when I have to like change some things at at the server, I can just easily open the vim and and modify the code

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：4640—4751；识别状态：native_text

> I can also use the plain bin to to coding to modify any files in any server

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：5211—5286；识别状态：native_text

> when you need to access in machines like server, this don't have a user interface on it. and you can only run vim on the terminal, because you can only access to the command line interface.

来源：DOC022:T021；定位：exact；范围：full_text；全文位置：6355—6544；识别状态：native_text

> If I if I need to like modify code in a server, I can. I can still use me because I know how to use Vin

来源：DOC022:T075；定位：exact；范围：full_text；全文位置：30098—30201；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G009 快速打开终端里的 Vim，缩短开始编辑前的等待。

支持判断：直接支持

DOC022:T015 以轻便、打开快作为选择 Vim 的具体理由，DOC022:T027 进一步解释终端文本方式与启动等待。

> vim is very like, it's very light, and it opens. You can open like very quick.

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：4472—4550；识别状态：native_text

> being is just a plain editor embed in terminal.

来源：DOC022:T027；定位：exact；范围：full_text；全文位置：8013—8060；识别状态：native_text

> the system don't have to render it so that that just make make the speed way more faster when you use them.

来源：DOC022:T027；定位：exact；范围：full_text；全文位置：8318—8425；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G010 使用编辑器时保持较低的内存和 CPU 开销。

支持判断：推断支持

DOC022:T027 解释轻量时特别提出内存和 CPU 开销，DOC022:T015 表示轻量是选择因素。将对较低开销的重视保留为推断目标。

> it costs like like RAM usage or or CPU usage. It usually costs a lot. And yeah, that is that is what I mean about the lightness of win.

来源：DOC022:T027；定位：exact；范围：full_text；全文位置：8528—8663；识别状态：native_text

> vim is very like, it's very light

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：4472—4505；识别状态：native_text

推断假设：该比较表达个人选择理由，未作普遍性能测量。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G011 在本地终端用 Vim 进行日常项目编辑。

支持判断：直接支持

DOC022:T031 说明个人本地 Vim 通过终端运行，DOC022:T087 给出日常用 Vim 搭配 tmux 编辑项目的阶段。DOC022:T075 仍明确享受终端编码。

> when I mentioned around being on on my local environment is run by on my local terminal.

来源：DOC022:T031；定位：exact；范围：full_text；全文位置：9124—9212；识别状态：native_text

> you have to like like coding in Terminal, and that makes me feel I'm the kind of hacker or something.

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：3911—4012；识别状态：native_text

> I will. I will use, like T box and veeam to like, modify the code.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：33792—33858；识别状态：native_text

> Just for the code, the the development phase. I will stick to the terminal. But after that, basically everything I need to use my browser to finish that.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35004—35157；识别状态：native_text

> I still, I still enjoy coding in terminal.

来源：DOC022:T075；定位：exact；范围：full_text；全文位置：30640—30682；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G012 在配置文件中定制本地 Vim 及相关插件的界面外观，使之贴合个人使用习惯。

支持判断：直接支持

DOC022:T015 描述本地 Vim 的个性化界面，DOC022:T035 描述通过配置文件控制界面及插件外观。

> I will install a bunch of like cool plugins. I will like, customize the interface to make it. Just look really cool and like like fit to my my personal like experience.

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：5038—5206；识别状态：native_text

> how how does it look like? And all? And also I can like customize like like scenes like user interface.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12473—12576；识别状态：native_text

> And all all of those things can can get customized just in the config file.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12704—12779；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G013 在本地 Vim 的配置文件中声明所需插件，再用插件工具安装。

支持判断：直接支持

DOC022:T031 明确描述用配置文件声明插件与插件工具并执行安装命令，DOC022:T035 确认此配置及安装操作。

> I I just need to like, include the Plugin Plugin tool and tell the plugin tool what Plugins I use, and I and I execute the command. Something like Plugin install or something. and the system will it just install that Plugin

来源：DOC022:T031；定位：exact；范围：full_text；全文位置：9812—10035；识别状态：native_text

> At which plugins you want to install at the config file, and you can click, install.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12210—12294；识别状态：native_text

> I will install a bunch of like cool plugins.

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：5038—5082；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G014 通过保留并复制 Vim 配置文件，在服务器上沿用本地定制。

支持判断：直接支持

DOC022:T031 明确说明保存并放置个人配置以复用本地定制，DOC022:T069 描述携带维护的费力情境。

> If you keep that config file that like, if you put put it in the server and and the server will will be just like your local beam.

来源：DOC022:T031；定位：exact；范围：full_text；全文位置：10349—10479；识别状态：native_text

> You have to like, make it portable to every, every, to every device.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：27884—27952；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G015 用 Vim 的模糊搜索插件快速按名称查找项目文件。

支持判断：直接支持

DOC022:T033 说明快捷键呼出搜索界面，DOC022:T041 说明目的为快速按名找项目文件，并给出大型项目例子。

> I can bind bind the the open file into some some keyboard shortcut, and and it will like open open a interface that I can type which file. I want to search and let Leverage the fuzzy search to search the file I want.

来源：DOC022:T033；定位：exact；范围：full_text；全文位置：11136—11352；识别状态：native_text

> what fuzzy search use in vim is is helps you to find the file by its name.

来源：DOC022:T041；定位：exact；范围：full_text；全文位置：13160—13234；识别状态：native_text

> it leverage the fuzzy search to let you easily and quickly find your file when you like. Projects get very, very large

来源：DOC022:T041；定位：exact；范围：full_text；全文位置：13638—13756；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G016 便捷管理开发项目中的多个文件。

支持判断：直接支持

DOC022:T033 明说可在 Vim 容易地管理许多文件，并描述类标签页的表现，DOC022:T081 以文件管理为基础能力举例。

> it will like pop out like like a like a tabs, just like other like normal editors. So I can. I can. I can easily just manage many files in vein

来源：DOC022:T033；定位：exact；范围：full_text；全文位置：11443—11586；识别状态：native_text

> you can. You can ease easily manage your file

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：31642—31687；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G017 快速在 Vim 中打开需要处理的项目文件。

支持判断：直接支持

DOC022:T033 描述迅速打开找到的文件；DOC022:T051 分别描述从项目目录启用首文件、以及文件树和模糊搜索两种项目内打开方式。

> then, using that tool, I can just open each file like very quick

来源：DOC022:T033；定位：exact；范围：full_text；全文位置：11373—11437；识别状态：native_text

> I will 1st go to the Directory where the project is, and I will. I will just open a file, and and the command is very easy, like theme like Project Dot Json something like that.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：15387—15564；识别状态：native_text

> I can open files in the file tree, and I can also open files using fuzzy search.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：15945—16025；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G018 用模糊字符串匹配在项目的多个文件内容中查找目标文本。

支持判断：直接支持

DOC022:T041 单独提到跨项目文件内容匹配字符串，DOC022:T051 给出调用跨文件查询的个人键位。

> You can search, you can search the stream across every files in your project. And I also they also leverage fussy search because it's a string comparison. Algorithm.

来源：DOC022:T041；定位：exact；范围：full_text；全文位置：13955—14120；识别状态：native_text

> I will use like backslash P to to do the search across different different files.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16475—16556；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G019 在 Vim 编写代码时，借助 Copilot 插件收到 AI 生成的实现建议。

支持判断：直接支持

DOC022:T033 将 Copilot 和编写时显示 AI 生成建议连在同一插件例中。

> been also supports like copilot.

来源：DOC022:T033；定位：exact；范围：full_text；全文位置：11614—11646；识别状态：native_text

> when I coding it, will like pop out the AI generated code that suggests me to to execute, to to implement.

来源：DOC022:T033；定位：exact；范围：full_text；全文位置：11731—11837；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G020 通过 Vim 配置为常用操作设置个人快捷键。

支持判断：直接支持

DOC022:T035 明说插件快捷键可改，DOC022:T051 给出受访者为文件打开、缓冲区及跨文件搜索实际设置的键位。

> control. P is open the file in this project, and like control, E is select the the file that already be opened by the bin

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16112—16233；识别状态：native_text

> I will use like backslash P to to do the search across different different files.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16475—16556；识别状态：native_text

> I can customize like, which shortcut I want to activate it.

来源：DOC022:T035；定位：exact；范围：full_text；全文位置：12381—12440；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G021 在 Vim 的面板中通过文件树查看项目的目录结构。

支持判断：直接支持

DOC022:T051 描述打开文件后使用文件树插件，并说明插件面板显示项目结构。

> after open a file. Every issue I will. I will like open another plugin called file tree.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：15600—15688；识别状态：native_text

> It will just show a a file, a file structure in in a pane

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：15698—15755；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G022 用个人快捷键在 Vim 已打开的缓冲区之间切换。

支持判断：直接支持

DOC022:T051 说明其用 Ctrl+E 在已经打开的缓冲区间切换，并把缓冲区类比于标签。

> control E is to like switching between different buffer

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16402—16457；识别状态：native_text

> the file that already be opened by the bin that is called buffer similar to similar to tab in in different editor.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16191—16305；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G023 用 tmux 在同一终端分开布置 Vim 与命令行操作区。

支持判断：直接支持

DOC022:T051 明确把窗口分为 Vim 与命令行两区，DOC022:T065 给出组合运用提升效率的理由。

> I will split the tmox split the window into half, and one is for command line one is for vim.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：15228—15321；识别状态：native_text

> tmox and vin, you have to like combine both of them to to maximize your efficiency.

来源：DOC022:T065；定位：exact；范围：full_text；全文位置：25267—25350；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G024 在 tmux 的命令行区运行修改后的代码，立即看到执行结果。

支持判断：直接支持

DOC022:T051 说明修改代码后切到 tmux 命令行执行，并立即看到结果。

> and after, like I modify the calls I will. I will use in Tmox to switch to another window. That is, the coming line is, and I will execute the code. There, I can. I can just see the result immediately.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16625—16826；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G025 运行发现错误时，从命令行区切回 Vim 继续处理。

支持判断：直接支持

DOC022:T051 把出现 bug 或错误后的切回 Vim 作为典型条件与动作。

> And there's any like bugs or error. I can just switch back to Vin page.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16827—16898；识别状态：native_text

> I can just see the result immediately.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：16788—16826；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G026 在电脑关机等中断后通过保存的 tmux 会话快速续接开发工作。

支持判断：直接支持

DOC022:T051 明确把保存 tmux 工作与电脑关机等中断后立即续接关联起来，目标保留受访者所重视的行为。

> I can also store the store. The process of the team up. So if I computer, just get shut down or anything, I can just resume back to my process like immediately.

来源：DOC022:T051；定位：exact；范围：full_text；全文位置：17008—17168；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G027 让初次学习 Vim 时更容易掌握基本用法。

支持判断：推断支持

DOC022:T055 说明初期曲线陡且实际通过了解他人工作流程学习，足以推断受访者重视降低入门负担。

> the initial stage, when you start using them is pretty struggle, cause it's learning curve is pretty pretty like pretty steep.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：17851—17977；识别状态：native_text

> I just like watch many like Youtube videos. And there will be, like many many people like introduce their how are you using?

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：18194—18318；识别状态：native_text

> I just see so many people's workflow. And and I, I try to like force myself to get used to it

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：18510—18603；识别状态：native_text

推断假设：痛点和受访者的入门选择反映其对低入门负担的重视；实施方式仍可选。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G028 通过渐进的真实项目练习，形成可长期保留的 Vim 操作习惯。

支持判断：推断支持

DOC022:T065 将真实项目练习、渐进提升和持久肌肉记忆连起来，DOC022:T055 支持练习后形成操作记忆的说法。具体时间保留为个人经历。

> when you like. Try to when you try to like using veem in your real world project

来源：DOC022:T065；定位：exact；范围：full_text；全文位置：24351—24431；识别状态：native_text

> and you will force yourself to learn it.

来源：DOC022:T065；定位：exact；范围：full_text；全文位置：24775—24815；识别状态：native_text

> you will get gradually improvement. And actually, you will take years, because because it's muscle memory.

来源：DOC022:T065；定位：exact；范围：full_text；全文位置：25466—25572；识别状态：native_text

> if you, if you learn it, learn something slow and you will never forget it.

来源：DOC022:T065；定位：exact；范围：full_text；全文位置：25600—25675；识别状态：native_text

> eventually you will develop a like kind of like muscle memory.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：18609—18671；识别状态：native_text

推断假设：用个人练习经历推断持久熟练的目的；成长速度因人而异。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G029 熟练后通过键盘完成日常编辑操作，提高操作效率。

支持判断：直接支持

DOC022:T055 说熟练后操作留在键盘上且更快，DOC022:T063 再次说明继续保留键盘工作方式是因为效率。

> you can just like switch switch files like modify code, or or get getting here, getting there like really, really quick.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：18695—18815；识别状态：native_text

> everything you do is on the keyboard, and you can. Your your hands will never like. Leave your keyboards, and you can, you can finish everything on it.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：19103—19254；识别状态：native_text

> I get used to it. So I will keep using it and actually actually keep keeping your hands on the keyboard. Just do improve your efficiency.

来源：DOC022:T063；定位：exact；范围：full_text；全文位置：23700—23837；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G030 从编辑器社区查到使用说明或遇到问题时可参考的解法。

支持判断：直接支持

DOC022:T055 与 DOC022:T109 分别给出通过编辑器社区找到指引、问题解法的作用。后者允许社区出现在不同平台。

> there's a great, a very huge community for vim. You can. You can easily like, like, find some instructions or some arrows. You can, you can find a solution in stack, overflow

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：19391—19565；识别状态：native_text

> when it when it has a community, you can, you can see how people solve issues.

来源：DOC022:T109；定位：exact；范围：full_text；全文位置：42062—42140；识别状态：native_text

> maybe like style overflows. Maybe like Reddit, maybe Youtube

来源：DOC022:T109；定位：exact；范围：full_text；全文位置：42335—42395；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G031 借助 GPT 修改 Vim 配置，减轻摸索配置语言的困难。

支持判断：直接支持

DOC022:T055 直接说用 GPT 帮忙改 Vim 配置很有用，并解释配置语言是此前学习的难点。

> the vim config file you can. You can just ask Gpt to to help you modify this. It is very, very useful.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：19605—19707；识别状态：native_text

> The most struggles thing is to like to to sort to figure out how how like config file works. So that's a whole different language.

来源：DOC022:T055；定位：exact；范围：full_text；全文位置：19764—19894；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G032 做前端开发时在编辑器中看到所需颜色。

支持判断：直接支持

DOC022:T061 明确说前端开发需要编辑器显示颜色，并对解决办法及成本留有疑问。

> when you have to develop like front end stuff and the front end stuff. Just need your editor to to like, show some some colors, something like that.

来源：DOC022:T061；定位：exact；范围：full_text；全文位置：22195—22343；识别状态：native_text

> Maybe you can sort things out. I don't know but that that will cost that will cost cause like much effort.

来源：DOC022:T061；定位：exact；范围：full_text；全文位置：22486—22592；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G033 减少维持个人 Vim 定制环境所需的工作量。

支持判断：推断支持

DOC022:T061 认为复杂配置整理耗时，DOC022:T069 说明多设备保持、安装及搬运费事，DOC022:T093 提供分散查找与编辑配置的例子。

> Nobody has has time to like to like sort things out like in a config file that's actually complicated.

来源：DOC022:T061；定位：exact；范围：full_text；全文位置：22079—22181；识别状态：native_text

> you have to like customize so many things you have to like, install so many things you have to. You have to keep growing your your customized file. You have to keep it. You have to like, make it portable to every, every, to every device. And that is actually that pretty pretty mess.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：27715—27998；识别状态：native_text

> for vim you have to like, go to see many github page or or like integrate to see how it works on on different places, and and place place a piece of code

来源：DOC022:T093；定位：exact；范围：full_text；全文位置：38316—38469；识别状态：native_text

推断假设：具体产品方案仍开放。受访者仍在相应情境使用 Vim。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G034 在 VS Code 的同一应用内完成所需的开发和交付管线工作。

支持判断：直接支持

DOC022:T069 评价 CI/CD 能力整合的价值，DOC022:T081 与 DOC022:T087 说明在一个应用内完成多项开发交付活动，DOC022:T091 解释扩展机制。

> you can integrate your aws server, you can integrate your Github actions. You can. You can just simply combine the whole Cicd process in Vs code, and that is actually very, very helpful.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：26560—26746；识别状态：native_text

> Vs. Code, you can like manage like so many things on on a single app

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：31877—31945；识别状态：native_text

> the whole pipeline is integrating Vs code

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：32810—32851；识别状态：native_text

> If I use Vs code, I can do, I can do those things just in Vs code.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35205—35271；识别状态：native_text

> the modifying code. push a code code review deployment monitoring and and also access to access to cloud like aws. Everything can do it. Everything. Everything can be finished on Vs code

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35327—35513；识别状态：native_text

> Vs code, just run lots of the pipeline. Just use every like, every different extensions

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：36458—36545；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G035 借助 VS Code 的 Vim 插件及个人 Vim 配置，沿用熟悉的 Vim 快捷键。

支持判断：直接支持

DOC022:T069 给出 VS Code 内使用 Vim 扩展及原有配置的办法，DOC022:T075 明确目的为沿用个人 Vim 快捷键。

> you can install being plugins in Vs code.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：26891—26932；识别状态：native_text

> Vs code, can perfectly integrate with by your beam config file so you can. You can like like easily turn turn your Vs code just looks like your beam

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：26971—27119；识别状态：native_text

> I can make Vs code just looks like my vin. So I can use like, just just identical to my vin shortcut to develop in, to develop in Vs code

来源：DOC022:T075；定位：exact；范围：full_text；全文位置：30207—30344；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G036 通过 VS Code 账号在换设备时恢复自己的编辑器设置。

支持判断：直接支持

DOC022:T069 说明个人设置存于 VS Code 账号并能在换设备时启用，对其便利性给出正面评价。

> you can just use the account and and all of your setting will store in that account, and you can activate your setting on every device that is way more easier.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：28029—28188；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G037 用 VS Code 的 Copilot 获取针对选中代码的修改建议。

支持判断：直接支持

DOC022:T069 在 VS Code 的 Copilot 例中，同时说明选中代码、选择参考文件以及得到修改建议。

> there, there's a copilot plugin. You can just simply like, select a bunch of a bunch of piece of code. And you you can select like, like, which which file you have to look for for the AI tool. And you can just easily, like, like, tell you how to modify your code.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：28507—28770；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G038 根据实际开发场景选择更有效率的编辑器。

支持判断：直接支持

DOC022:T069 把效率作为编辑器选择原则，DOC022:T075 重申依据不同场景评估和选用，受访者两种工具并用。

> I also use Vs code for some some sort of scenario

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：28294—28343；识别状态：native_text

> which tool give us better efficiency. We will use that that tool.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：28984—29049；识别状态：native_text

> I don't think we need to like like, stick to a single tool for a developer.

来源：DOC022:T075；定位：exact；范围：full_text；全文位置：30744—30819；识别状态：native_text

> evaluate the situation you got, and just choose the best plan for you.

来源：DOC022:T075；定位：exact；范围：full_text；全文位置：30947—31017；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G039 熟悉两套开发做法，便于在不同设备上开始工作。

支持判断：直接支持

DOC022:T087 明说受访者要熟悉两种做法并在不同设备上开始工作，DOC022:T015 说明开发中切换机器的缘由。

> I will just try to like get used to every tool that that I can. I can both. I can leverage both methods.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35687—35791；识别状态：native_text

> I can start work at any device. And that is that is what I thought.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35937—36004；识别状态：native_text

> You have to work at different machines.

来源：DOC022:T015；定位：exact；范围：full_text；全文位置：4131—4170；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G040 在开发阶段构建项目代码。

支持判断：直接支持

DOC022:T087 明说在终端构建代码，DOC022:T081 在 VS Code 开发管线内列举构建步骤。

> I will use the terminal to like, build a code to test it and and push it to the code base like Github.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：33869—33971；识别状态：native_text

> you build code

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：32918—32932；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G041 在开发阶段运行测试来检查代码。

支持判断：直接支持

DOC022:T087 逐项描述在终端构建、测试与推送，编码阶段的测试有直接目的。

> I will use the terminal to like, build a code to test it and and push it to the code base like Github.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：33869—33971；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G042 开发完成后把代码推送到代码仓库。

支持判断：直接支持

DOC022:T087 给出终端推送代码库的工作流，DOC022:T091 补充开发完成后经 VS Code 扩展推送到 GitHub。

> I will use the terminal to like, build a code to test it and and push it to the code base like Github.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：33869—33971；识别状态：native_text

> after I developing the code, I can push the code to Github just by the extension in Vs code.

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：36599—36691；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G043 审查他人的代码，以便处理后续合并。

支持判断：直接支持

DOC022:T087 描述浏览器里的审查和后续合并，DOC022:T091 明确在 VS Code 也可经扩展审查他人代码，DOC022:T081 再确认集成审查。

> after that I will like open my browser to like, for example, to go Github like or to review others, others code to like merge code into into our product branch something like that.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：33982—34162；识别状态：native_text

> after I push the code I can. I can also review others code just on Vs code. And there's another extension

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：36700—36805；识别状态：native_text

> you can do code review on Vs code.

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：33019—33053；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G044 将需要合并的代码合入产品分支。

支持判断：直接支持

DOC022:T087 提到之后把代码合入产品分支，DOC022:T091 指出合并在适当配置下可以触发后续自动化。

> to like merge code into into our product branch something like that.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34094—34162；识别状态：native_text

> when I want to like merge code, and you, it will like Trigger, some sort of like, for example, Github actions

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：36827—36936；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G045 代码准备好后触发部署，使生产代码在目标服务器运行。

支持判断：直接支持

DOC022:T087 解释用部署工具触发服务器拉取、构建、运行的路径，DOC022:T091 说明可用 VS Code 的 GitHub Actions 扩展触发，DOC022:T081 纳入部署这一阶段。

> after the code is done we have to like deploy to a system.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34187—34245；识别状态：native_text

> I will use such of tools to to trigger the trigger. The command on the server. The server will automatically pull the code from the code base and build the the production code on the server, and it will run it

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34343—34552；识别状态：native_text

> when I want to like merge code, and you, it will like Trigger, some sort of like, for example, Github actions and the Github actions will maybe deploy the code to to the server

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：36827—37003；识别状态：native_text

> that action can also be triggered by Vs code by the Github Action extension in Vs code.

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：37013—37100；识别状态：native_text

> you deploy it to your server.

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：32975—33004；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G046 在 VS Code 内直接访问部署所用的云服务界面。

支持判断：直接支持

DOC022:T087 将访问云界面明确列入集成操作，DOC022:T091 用 VS Code 的 Azure 扩展说明直接访问。

> and also access to access to cloud like aws. Everything can do it. Everything. Everything can be finished on Vs code

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：35397—35513；识别状态：native_text

> I can just access to my azure interface by by Vs code.

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：37238—37292；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G047 部署后查看云端机器状态和健康信息。

支持判断：直接支持

DOC022:T087 说明部署后打开云平台看机器状态，DOC022:T091 说明 VS Code 中可查看扩展提供的统计和健康检查。

> I will use the browser to to open like maybe aws to see the status of the machine.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34567—34649；识别状态：native_text

> when the code is deployed to the server, I can. I can use I can use. Like, for example, some azure extension in Vs code

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：37117—37236；识别状态：native_text

> there's some stats, there's some health check. And all of those things can can be seen on the Vs code.

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：37347—37449；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G048 部署后监视生产环境的错误和真实用户使用情况。

支持判断：直接支持

DOC022:T087 说明部署后观察生产错误及实际客户使用情况，DOC022:T091 将同类监控接入作为扩展示例。

> monitor the production situation to see is there any errors or or did? Is there, like real real customer use are using the production call

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34794—34932；识别状态：native_text

> maybe maybe I will use some, maybe something like data docs or Kibana to monitor the production situation

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34721—34826；识别状态：native_text

> And also for like data dogs for Kibana, something like that.

来源：DOC022:T091；定位：exact；范围：full_text；全文位置：37450—37510；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G049 部署后打开实际的生产页面检查运行情况。

支持判断：直接支持

DOC022:T087 单独描述上线后打开实际生产页面来看运行情况。

> I will like go to the real production page to see how it goes.

来源：DOC022:T087；定位：exact；范围：full_text；全文位置：34654—34716；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G050 在 VS Code 内的扩展市场搜索想用的扩展。

支持判断：直接支持

DOC022:T093 和 DOC022:T097 均明确说明在 VS Code 内的市场搜索扩展。

> Vs code got a marketplace. You can search many, many extension on it.

来源：DOC022:T093；定位：exact；范围：full_text；全文位置：37924—37993；识别状态：native_text

> for Vs code, you just go to the marketplace and search the extension you want

来源：DOC022:T097；定位：exact；范围：full_text；全文位置：39411—39488；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G051 在扩展市场查看信息，了解扩展用法及社区反馈。

支持判断：直接支持

DOC022:T093 解释查看扩展说明和讨论的用途，DOC022:T097 补充评分和操作演示。

> You can easily see how the Plugin how the extension works. It's document or discussion, something like that.

来源：DOC022:T093；定位：exact；范围：full_text；全文位置：38059—38167；识别状态：native_text

> you can easily see like how to use it. It's document. And you can see the whole community discuss about it. You can see the ratings. You can see some. some, some fancy fancy walkthrough of it

来源：DOC022:T097；定位：exact；范围：full_text；全文位置：39494—39685；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G052 在 VS Code 扩展市场点击安装，把选中的扩展接入编辑器。

支持判断：直接支持

DOC022:T093 与 DOC022:T097 均说可以直接点击安装并将扩展接入编辑器。

> You can. You can just click, install. and the the plug, the plug. The extension will be installed on your Vs code Vs code system.

来源：DOC022:T093；定位：exact；范围：full_text；全文位置：38168—38297；识别状态：native_text

> you just click, install, and that, and then the extension just perfectly integrated to your vehicle system.

来源：DOC022:T097；定位：exact；范围：full_text；全文位置：39691—39798；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G053 所用开发编辑器必须支持插件或扩展，以适配个人开发需要。

支持判断：直接支持

DOC022:T103 明确把支持插件或扩展列为开发编辑器必须有的能力，目的在适配个人开发需要。

> The the editor must supports plugins or extensions, so that so that tools will fit like every requirements for me.

来源：DOC022:T103；定位：exact；范围：full_text；全文位置：40832—40946；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G054 选择编辑器时重视拥有众多参与用户和活跃讨论的社区。

支持判断：直接支持

DOC022:T103 说明有社区支持的价值，DOC022:T109 明确将实际用户与讨论规模作为关注点，并说明平台可变。

> plug in your extension. That means there's a whole community supporting it.

来源：DOC022:T103；定位：exact；范围：full_text；全文位置：40541—40616；识别状态：native_text

> the important is not. The platform of the community is, is the is the how? How big is the community? Yeah, how like we like, how many people is using that product and discuss discuss about it.

来源：DOC022:T109；定位：exact；范围：full_text；全文位置：42500—42692；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G055 重视编辑器能由真实使用者持续改进。

支持判断：推断支持

DOC022:T109 主动以真实使用者持续改善产品作为社区重要的原因，支持保留相应的选用偏好。

> You can see, you can see there's that like real people keep improving the product. And that is how that is why it's important.

来源：DOC022:T109；定位：exact；范围：full_text；全文位置：42141—42267；识别状态：native_text

推断假设：这是一项偏好，原文未设更新频率或参与形式。

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G056 在实际开发工作中保持较高效率。

支持判断：直接支持

DOC022:T069 明确把开发效率作为期望结果并说会据此选择工具。

> eventually, all the developer we all we want is efficiency and which tool give us better efficiency.

来源：DOC022:T069；定位：exact；范围：full_text；全文位置：28921—29021；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## G057 在 VS Code 工作流中接入项目所需的测试框架。

支持判断：直接支持

DOC022:T081 把接入测试框架单独列为在 VS Code 完成管线的一个可实施操作。

> you integrate your test framework

来源：DOC022:T081；定位：exact；范围：full_text；全文位置：32937—32970；识别状态：native_text

问题：未另列问题

人工决定：

修改意见：

审核备注：

## 限制

- 定位工具不判断语义；语义结论来自另外保存的当前助手或人工判断，非独立审核。
- 处理目标清单中已有目标；不会自动新增或改写目标。
