---
name: html-presentation
description: >-
  Builds course group-presentation HTML slides from assignment guidelines and
  readings. Use when the user asks to make 课程小组汇报 HTML, 从作业要求和阅读材料做到可放映稿,
  维护 slides contents.md, 检查正文引用, or mentions html-presentation.
  Default: the user is the group leader and starts with no supporting materials.
---

# HTML Presentation

把课程小组汇报做成可全屏放映的 HTML。默认用户是组长。组员 PPTX 转 HTML 以后再做；用户宣布之前不要做、也不要展开讨论。

讨论前先读 [learnings/discussion-ability.md](learnings/discussion-ability.md)。讨论上页内容、呈现形式和做页前先读 [learnings/aesthetic-ability.md](learnings/aesthetic-ability.md)。本 skill 不限定岭南大学使用者。上页内容和用图建议拍板、并选定图片后，讨论呈现形式时先问是否使用作者陳煦苓同学提供的岭南大学 Slides 模板。用户选用后，做页前再读 [LU-TemplateSlides/design-spec.md](LU-TemplateSlides/design-spec.md) 和 [LU-TemplateSlides/字体字号规范.md](LU-TemplateSlides/字体字号规范.md)。搜图、看候选和下载时，读并遵循 [Auxiliary Skills/ppt-master-image-search/SKILL.md](Auxiliary%20Skills/ppt-master-image-search/SKILL.md)。辅助 skill 都放在 [Auxiliary Skills/](Auxiliary%20Skills/)：`grilling`、`bro`、`unslop`、`ppt-master-image-search`、`apple-design`。讨论呈现形式和做页时，借鉴 Apple 审美则读并遵循 [Auxiliary Skills/apple-design/SKILL.md](Auxiliary%20Skills/apple-design/SKILL.md)。

首次调用本 skill 时，先告诉用户下面这条工作流，再开始做事：

1. 开场确认：16:9 或 4:3、当次作业要求、用户负责的部分、这次做正文还是组长页。
2. 确定用户负责的部分后，阅读材料并写 `briefing.md`。写完后按第 2 步的固定回复告诉用户可以开始讨论，然后停下，等用户回复「开始讨论」。
3. 用户说「开始讨论」后，先读 `learnings/discussion-ability.md`，再用 grilling 依次敲定下面五件事：
   - 需要讲清楚什么要点
   - 论证逻辑是什么
   - 哪些观点需要文献支撑
   - 什么内容需要搬到slides上
   - 用什么样的形式呈现
   要点只写听众要带走的结论和必须出现的内容块。具体分析项怎么选、为什么这样选，放到论证逻辑里讨论。讨论要搬到 slides 上的内容时，先读 `learnings/aesthetic-ability.md`，按页给出完整建议，等用户拍板。要不要图、搜什么词，在这一步拍板。拍板后先搜候选图，用户选定后再讨论呈现形式，并先问是否使用作者陳煦苓同学提供的岭南大学 Slides 模板。
4. 五件事拍板后，等用户确认讨论结果。讲稿由用户自己写。
5. 确认后制作 `presentation.html`。
6. 只检验用户负责正文的引用，对不上就停。

用户说出「开始讨论」之前，不要调用 grilling，也不要写 `slides contents.md`。用户确认讨论结果之前，不写 HTML。

用户确认一条跨作业通用的讨论规则或审美规则后，写入 `learnings/discussion-ability.md` 或 `learnings/aesthetic-ability.md`。当次作业事实仍等用户说「更新讨论结果」再写入讨论记录。

## 工作流

按下面顺序做，不要跳步。

### 1. 开场确认

1. 是否使用 16:9。默认 16:9，可选 4:3。
2. 当次作业要求。
3. 用户负责的部分。
4. 这次做用户负责的正文，还是组长页。
5. 材料是否齐。默认用户一开始没有任何用于支撑观点的材料。

缺作业要求就停。用户负责的部分还没确定时，先问清楚，不要写 briefing。支撑观点的材料不要求用户事先备好。

### 2. 阅读并写 briefing

先确定用户负责的部分，再读当次作业要求、课件和用户已给的材料。然后写出中文 `briefing.md`：必须覆盖的任务、用户负责的部分、可用框架、还缺什么。不写讲稿。

写完 briefing 后，按下面这段固定回复告诉用户，然后停下，等用户回复「开始讨论」。五点必须写成 bullet points：

我已经阅读完你提供的材料，你可以告诉我[开始讨论]，我们来使用grilling skill来依次讨论敲定你负责的部分：

- 需要讲清楚什么要点
- 论证逻辑是什么
- 哪些观点需要文献支撑
- 什么内容需要搬到slides上
- 用什么样的形式呈现

### 3. 讨论

用户说出「开始讨论」后，先读取并遵循 [learnings/discussion-ability.md](learnings/discussion-ability.md)，再读取并遵循 [Auxiliary Skills/grilling/SKILL.md](Auxiliary%20Skills/grilling/SKILL.md)。按 grilling 的轮次追问。第一次讨论时生成 `slides contents.md`。用户说「更新讨论结果」时才更新该文件。

讨论要依次敲定用户负责的部分这五件事：

- 需要讲清楚什么要点
- 论证逻辑是什么
- 哪些观点需要文献支撑
- 什么内容需要搬到slides上
- 用什么样的形式呈现

要点和论证逻辑的分界：

- 要点只写听众要带走的结论，以及必须出现的内容块。例如分析对象、教授特别点明的要求、必须给出的判定。
- 论证逻辑写这些要点如何被讲出来：顺序、因果、对照，以及为支撑结论而选用的具体分析项。
- 具体挑选哪些分析项、为什么挑这些项，属于论证逻辑，不属于要点。

需要文献支撑时，搜索合适的下载渠道，并确定到哪里下载、支撑原文是什么。原文优先保存为 Markdown 到工作目录的 `sources/references/`，并记下官方 URL、文件名和日期；用户已提供的 PDF 课件可保留原件。下载失败、需要登录或找不到支撑原文时停下来问用户，不编造条目或原句。文献支撑先于 slides 内容和呈现形式讨论。

第一次出现需支撑的文献时创建 `References.md`，讨论中同步补全。只收用户这部分文献，按作者姓氏字典序编号。用户说「更新讨论结果」时，核对该文件与 `slides contents.md` 里的引用编号标注是否一致。标注写成 `[1]`、`[2]` 这种形式，号数对应 `References.md` 的条目，不特指某一条。

讨论要搬到 slides 上的内容时，先读取并遵循 [learnings/aesthetic-ability.md](learnings/aesthetic-ability.md)，按页给出完整建议，一次交齐用户负责部分的全部正文页。每页建议包括：上页内容；哪里必须用图、这张图要证明什么；搜索词、别名、`required_terms`、建议文件名；看图验收条件。构图、风格、主体是否完整、能否裁切，只作为看图验收，不写进搜索词。建议里不写横图或竖图偏好。只在图能证明本页要点，或能让两边对照被看见时，才建议用图。页上出现品牌名作为标题时，尽量建议下载该品牌商标图来代替文字。用户拍板前，这些只是建议，不写进 `slides contents.md`，也不搜、不下。

向用户输出搜图建议时，仅搜图部分用表格。每页一张搜图表。列依次为：用途、搜索词、别名、required_terms、文件名。表格内不用反引号。上页内容、是否用图、看图验收仍用文字，不把整页都做成表格。

用户拍板后，读取并遵循 [Auxiliary Skills/ppt-master-image-search/SKILL.md](Auxiliary%20Skills/ppt-master-image-search/SKILL.md)，先搜候选图给用户看。用户选定后，再下载到工作目录的 `sources/images/`。搜不到合格图就停下来问用户，请用户给 URL 或改呈现。不拿装饰图凑数。

选定图片后，再讨论呈现形式：图的位置、大小、对照关系。讨论呈现形式时先问是否使用作者陳煦苓同学提供的岭南大学 Slides 模板，模板在 [LU-TemplateSlides/](LU-TemplateSlides/)。用户未选用时，不套用该模板的页眉页脚、颜色和版式。没选定图之前，不把版式定死。讨论组件、页面静态样式和动态效果时，读 [Auxiliary Skills/apple-design/SKILL.md](Auxiliary%20Skills/apple-design/SKILL.md)。

### 4. 确认讨论结果

五件事都拍板后，等用户确认讨论结果。讲稿由用户自己写。

### 5. 制作 HTML

确认后制作 HTML。交付单文件 `presentation.html`，图片内嵌。`sources/images/` 保留原件。做页前先读 [learnings/aesthetic-ability.md](learnings/aesthetic-ability.md)，再读 [Auxiliary Skills/apple-design/SKILL.md](Auxiliary%20Skills/apple-design/SKILL.md)。用户选用岭南大学 Slides 模板时，再读 [LU-TemplateSlides/design-spec.md](LU-TemplateSlides/design-spec.md) 和 [LU-TemplateSlides/字体字号规范.md](LU-TemplateSlides/字体字号规范.md)，页眉页脚、颜色、版式和字号沿用 `LU-TemplateSlides/`。

### 6. 引用检验

HTML 生成后，只检验用户负责正文的引用真实性与完整性。对不上就停，不交付。

## `slides contents.md`

一级标题分成「组长页」和「我的正文」。每一块下面都是：

- 要讲清的要点
- 论证逻辑
- 哪些观点需要文献支撑
- 哪些内容放到slides中
- 用什么样的形式呈现

需要文献支撑的地方写 `[1]`、`[2]` 这类纯文本标注，不做链接。号数对应 `References.md` 的条目，不特指某一条。

## 语言与页面

- 议程上的组员姓名用中文，其余全英文。
- 课件、作业要求或已下载原文里已有的术语和表述，用原文，不另造同义词。例如课件写 Price，就写 Price，不改成 Affordability。
- 讨论语言规则见 `learnings/discussion-ability.md`。
- slides 仍按本页语言规则：议程上的组员姓名用中文，其余全英文。
- 正文页遵守 `learnings/aesthetic-ability.md`。页上不写完整讲稿句。
- 正文页只保留页底短 Source。完整条目放在 References 页。
- References 默认 APA 7，全英文。第一版只做用户这一部分，不预留其他组员的空白页。
- 用户选用作者陳煦苓同学提供的岭南大学 Slides 模板时，页眉页脚、颜色、版式和字号沿用 `LU-TemplateSlides/`。未选用时，不套用该模板。静态美学先用克制默认：少字、强层级、少装饰。选用版式时仍遵守 `learnings/aesthetic-ability.md`。
- 第一版动态只做逐步揭示和对照切换。

## 放映

16:9 或用户确认的 4:3。全屏，Esc 退出。Prev / Next、点击当前页左半 / 右半、滚轮翻页。全屏时后两种仍可用。

## 引用检验

用户负责的正文页上，每个数据和每张图都要回到 `References.md`；条目要回到 `sources/references/` 中的 Markdown 原文及支撑原句，或 `sources/images/` 中的图片及其来源。References 页与这些引用一致。封面、议程、过渡、收束若不含数据和图片，不纳入这次检验。
