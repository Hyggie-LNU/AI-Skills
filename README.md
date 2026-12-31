# AI Skills

本工作区用于创建、书写、完善和更新 AI skills。

## agent-reach

只读读取多个平台的内容：搜索、读帖、看评论、取字幕、查行情和职位。覆盖小红书、B 站、Twitter/X、Reddit、YouTube、GitHub、V2EX 等；公开内容优先用 Agent 自带工具，拿不到正文时再用它补缺口。不发帖、不评论、不点赞、不私信。上游仓库：https://github.com/Panniantong/Agent-Reach

## apple-design

按 Apple 人机界面指南审查、改进 iOS、macOS 和跨平台界面，也可按 Apple 风格新建网页。会核对无障碍、平台惯例、视觉工艺、交互和文案，并给出可落到具体框架的修改建议。库内路径：`skills/frontend-aesthetic-skills/apple-design/`。`html-presentation` 内另有一份：`skills/html-presentation/Auxiliary Skills/apple-design/`。上游仓库：https://github.com/dickwu/apple-design-skill

## bilibili-cli

用命令行浏览哔哩哔哩：查视频、搜内容、看 UP 主、热榜、动态、收藏，以及点赞、投币、三连等互动。给 AI Agent 优先输出 YAML，总结视频时先拉字幕。上游仓库：https://github.com/jackwener/bilibili-cli

## bro

把上一则回复改成白话重讲，去掉术语，像人跟人说话。只在用户点名，或讨论中用户表示没听懂时运行。库内路径：`skills/bro/`。`html-presentation` 内另有一份：`skills/html-presentation/Auxiliary Skills/bro/`。上游仓库：https://github.com/backnotprop/pstack

## design-to-motion

把静态设计稿做成像素级还原的动画展示：先复刻成 HTML，从空状态加载进来，再让图表、列表等视觉元素循环演示自己的功能，并导出 MP4 和 GIF。可用于 Figma 帧、截图、仪表盘、卡片组或应用界面；不负责产品内的 hover、菜单和 toast。库内路径：`skills/design-to-motion/`。上游为原仓库最后公开提交：https://github.com/elayadesign/ai-design-skills/tree/5e578402da175cdc539c900e4b09ceecfadcb37c/skills/design-to-motion

## figma-designer

在 Figma 里按固定设计系统出稿：先建变量、文字样式、自动布局和组件，再分节绘制页面，颜色、间距和圆角都绑定到 token。需要 Figma MCP，并叠在官方 Figma skill 之上。库内路径：`skills/figma-designer/`。上游仓库：https://github.com/elayadesign/ai-design-skills

## find-skills

在用户询问有没有能完成某项任务的现成 skill 时使用。它会搜索 skills.sh 上的候选 skill，核对安装量、来源和仓库情况，再给出建议；未经确认不会擅自安装。

## grill-me

对计划或设计做一轮用户点名才启动的追问入口，实际访谈交给 `grilling`。适合非代码场景里要把想法问清楚再动手。库内路径：`skills/needs-design-skills/grill-me/`。上游仓库：https://github.com/mattpocock/skills

## grilling

围绕计划、决定或想法持续追问，直到设计树上每一支都已拍板。它是 `grill-me` 背后的访谈原语；问事实由助手自己查，做决定留给用户，未确认共识前不执行。库内路径：`skills/needs-design-skills/grilling/`。`html-presentation` 内另有一份：`skills/html-presentation/Auxiliary Skills/grilling/`。上游仓库：https://github.com/mattpocock/skills

## html-presentation

把课程小组汇报做成可全屏放映的 HTML。默认用户是组长，一开始没有支撑观点的材料。先确定用户负责的部分并写 briefing，等用户说「开始讨论」后再用 grilling 敲定要点、逻辑、文献支撑、上页内容和呈现形式。讨论规则和审美规则分别记在 `learnings/discussion-ability.md` 与 `learnings/aesthetic-ability.md`，随 skill 一起发布。本 skill 不限定岭南大学使用者。讨论上页内容时按页给出完整建议，包括哪里需要图和搜索词，等用户拍板。拍板后先搜候选图，选定后再讨论呈现形式，并先问是否使用作者陳煦苓同学提供的岭南大学 Slides 模板 `LU-TemplateSlides/`。辅助 skill 放在 `Auxiliary Skills/`，当前收入 `grilling`、`bro`、`unslop`、`ppt-master-image-search`、`apple-design`。原文优先保存为 Markdown。确认后才做页。讨论用中文；课件和参考文献原词可保留，后面用括号补中文。讲解逻辑链时，先写中文稿，再按 `unslop` 清句子，再按 `bro` 改成白话后输出。库内路径：`skills/html-presentation/`。

## in-your-own-words

让助手用自己的话复述它理解的目标和问题，方便在动手前发现误读。只在用户点名 `/in-your-own-words` 时运行。库内路径：`skills/needs-design-skills/in-your-own-words/`。上游仓库：https://github.com/cursor/plugins/tree/main/pstack

## landing-page-design

从零做高转化落地页：先收集唯一行动、受众、异议和证明材料，再定页面结构、布局和转化文案，并按固定视觉规则处理字体、间距、圆角、背景、图标和动效。库内路径：`skills/landing-page-design/`。上游仓库：https://github.com/elayadesign/ai-design-skills

## lieflat-charts

做数据可视化的 skill。支持青瓷蓝、椰林绿、编辑部红三套彩色预设，也支持用户明确给出品牌色或色值后的自定义配色方案；默认交付可在浏览器打开的 HTML 图表。库内路径：`skills/lieflat-charts/`。上游仓库：https://github.com/larashero3-dotcom/lieflat-charts

## management

管理本工作区中的全部 skill。可先查找可行方案、把方案或对话工作流写成 skill、自行新写、爬取链接并总结可做成的 skill、识别已有 skill 链接并入库、按库内源文件试用某个 skill、更新已有 skill、把指定 skill 复制到本工作区启用位置或 Cursor 全局仓库启用，以及按某个 skill 或整个类库检查 `.gitignore` 是否合理；不合理时先给出修改方案，等确认后再改。从 0 创建 skill、把非 GitHub 仓库网址抓取到的内容写成 skill、或改现有 skill 时，默认调用库内 `skill-creator`；用户没有明确要求时，不自动写测试用例，不对照有无该 skill 的运行结果做评估，也不优化 `description` 以提高触发准确度。用户已给出完整自写规格（名称和必须遵守的规则），或明确说不要查找、直接搭建时，跳过查找，直接自行新写。用户可以指定一个类的 skills 库，放在 `skills` 文件夹下；该类库中的 skill 放在 `skills/<library-name>/<skill-name>/`。用户一次指定类库、多个 skill 和上游来源并要求入库或启用时，按同一类库批量处理：每个上游仓库只 clone 一次，全部落地后再统一更新说明、询问 `.gitignore` 并复盘。点名的 skill 若只是入口，或必须先运行另一个 skill 才能完成交付，会把配套 skill 一并入库，并先说明多收了哪些。外部方案入库时，默认下载失败可改用本机仍能取到上游原始文件的工具；skill 位于大仓库子目录时优先 sparse clone；skill 目录没有许可文件时，从上游仓库或插件根目录补复制。依赖 CLI 的 skill 入库后要做最小可运行检查。链接指向现成 skill 且用户已明确要求收录、入库或启用时，直接继续入库或启用。每次配置完成新 skill 后，会询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`，并复盘这次工作能否改进 management；没有实质改进时不硬写建议。

## obsidian-skills-setup

记录官方 Obsidian skills 在 Cursor 中的配置方法。用于安装或重装连接器、做成全局可见，以及打开 Obsidian CLI。本工作区只保留配置步骤，不保存官方技能全文。

## pdf-to-interactive-web

把难读的 PDF 或其中一节，做成可离线打开的单文件交互网页。适合论文、教材、财报、规则书、小说章节和讲义；页面会先给 30 秒重点，数字可点回原文页码和原句，并在交付前对照原文自检。

## ppt-deaistylize

按编辑式排版生成或改写幻灯片，去掉常见的 AI 套版痕迹。默认产出可继续编辑的 PPTX；用户指定时也可出 HTML。用留白、对齐、字号和细线建立层级，限制为一种主色、一种强调色和不超过两种字体，并按每页叙事任务单独定版式。改写旧片时先读完全文和图页，保留原意、结构和必须出现的事实。

评论：这个skill会使得ai味ppt走向much too wordy的极端，个人感觉用完还不如不用观感好

## ppt-master

用来生成、重建、美化或改写可在 PowerPoint 里继续编辑的 PPTX。可根据 PDF、文档、图片、网页或文字做演示文稿，也可做模板填充、旁白、动画和课件类幻灯片。

## ppt-master-image-search

按搜索词在开放许可图库里搜图并下载，同时记下出处和许可。库内路径：`skills/html-presentation/Auxiliary Skills/ppt-master-image-search/`。Openverse 和 Wikimedia 不用密钥；配置 Pexels 或 Pixabay 密钥后会优先用这两家。适合给 slides 找菜单、价目牌、现场照片或其他视觉证据。

## presentation-slides

按指定模板和字体字号规范制作小组 presentation 幻灯片。当前可把 PPTX 转成可全屏放映的 HTML，默认支持 Prev/Next、点击当前页左右半页和滚轮翻页，全屏时后两种仍可用；也可按 APA 7 维护 References.md、制作 References 页，先在对话框给出英文 Outline 表、确认后写成 Outline.md，按 Outline 直接生成小章页 HTML，按内容安排直接生成正文页 HTML，并把这些 HTML 页按演讲顺序合并成一份底稿。

## publishing-branch-failed

在发布分支失败时使用，例如 `git push` 或 `git pull` 出现连接被重置、空响应或无法连上 GitHub。即使浏览器能打开仓库，它也会核对 Git 是否没走系统代理，再用当前代理做一次短测试并重试推送。

## redesign-existing-projects

诊断并原地升级已有网站或应用：先找出通用 AI 痕迹、缺失状态和粗糙实现，确认后再按优先级改字体、颜色、交互、布局、动效和文案。沿用现有技术栈，不推倒重写。库内路径：`skills/redesign-existing-projects/`。上游仓库：https://github.com/elayadesign/redesign-skill

## reframe

在说不清自己要做什么时，从现有文件和原话出发，补上专家用语和邻近领域的类比，再改写描述，让后续提问更准确。只在用户点名 `/reframe` 时运行。库内路径：`skills/needs-design-skills/reframe/`。上游仓库：https://github.com/cursor/plugins/tree/main/pstack

## resume-skill

按固定流程制作、优化和美化简历：先收集真实个人信息，再诊断现有简历、对照目标岗位改写、核对事实与排版，最后导出 Word/PDF，或生成可在浏览器打开并打印的单页 HTML 简历；需要时可附带面试自我介绍。

## self-improvement

在用户纠正、命令失败、发现知识缺口或更好做法时，把可复用经验记到项目 `.learnings/`，并在反复验证后提升到项目记忆。库内路径：`skills/self-improvement/`。上游仓库：https://github.com/pskoett/pskoett-ai-skills

## setup-matt-pocock-skills

为工程类 skill 配置当前仓库：选定 issue 跟踪方式、分诊标签用语，以及领域文档位置。`to-spec` 和 `to-tickets` 发布规格或工单前需要先跑一次。库内路径：`skills/needs-design-skills/setup-matt-pocock-skills/`。上游仓库：https://github.com/mattpocock/skills

## sharpen

把任务改得更深，而不是更大：先指出该领域高手会多做的事、会从哪份原始材料开始、会用哪些方法和工具，以及用什么外部标准判断结果对不对，再交回改写后的提示词，本身不执行任务。只在用户点名 `/sharpen` 时运行。库内路径：`skills/needs-design-skills/sharpen/`。上游仓库：https://github.com/cursor/plugins/tree/main/pstack

## skill-creator

创建新 skill、修改现有 skill，并在需要时评估 skill 表现。本工作区从 0 创建、把非 GitHub 网页写成 skill、或更新已有 skill 时默认使用它；除非用户明确要求，否则不自动写测试用例、不做有无 skill 的对照评估，也不优化 description。库内路径：`skills/skill-creator/`。上游仓库：https://github.com/anthropics/skills

## teach

在单独的学习目录里，跨多次会话教你一门知识或技能。它会先问清学习目标，再根据可信资料写出短 HTML 课、速查页和学习记录，方便下次接着学。只在用户点名 `/teach` 时运行。库内路径：`skills/teach/`。上游仓库：https://github.com/mattpocock/skills

## to-spec

把已经讨论清楚的内容综合成一份规格，并发布到项目的 issue 跟踪处。它不再重新访谈，只记录已经拍板的决定。库内路径：`skills/needs-design-skills/to-spec/`。上游仓库：https://github.com/mattpocock/skills

## to-tickets

把计划、规格或当前对话拆成一组可独立验收的竖切工单，并写明互相阻塞关系。发布前会先请用户确认粒度和依赖。库内路径：`skills/needs-design-skills/to-tickets/`。上游仓库：https://github.com/mattpocock/skills

## unslop

删掉文字里的 AI 腔、套话和含糊说法，保留原意和语气。只在用户点名，或讨论中需要清句子时运行。库内路径：`skills/unslop/`。`html-presentation` 内另有一份：`skills/html-presentation/Auxiliary Skills/unslop/`。上游仓库：https://github.com/backnotprop/pstack
