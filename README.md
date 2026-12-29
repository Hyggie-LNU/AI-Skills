# AI Skills

本工作区用于创建、书写、完善和更新 AI skills。

## agent-reach

只读读取多个平台的内容：搜索、读帖、看评论、取字幕、查行情和职位。覆盖小红书、B 站、Twitter/X、Reddit、YouTube、GitHub、V2EX 等；公开内容优先用 Agent 自带工具，拿不到正文时再用它补缺口。不发帖、不评论、不点赞、不私信。上游仓库：https://github.com/Panniantong/Agent-Reach

## apple-design

按 Apple 人机界面指南审查、改进 iOS、macOS 和跨平台界面，也可按 Apple 风格新建网页。会核对无障碍、平台惯例、视觉工艺、交互和文案，并给出可落到具体框架的修改建议。库内路径：`skills/frontend-aesthetic-skills/apple-design/`。上游仓库：https://github.com/dickwu/apple-design-skill

## bilibili-cli

用命令行浏览哔哩哔哩：查视频、搜内容、看 UP 主、热榜、动态、收藏，以及点赞、投币、三连等互动。给 AI Agent 优先输出 YAML，总结视频时先拉字幕。上游仓库：https://github.com/jackwener/bilibili-cli

## find-skills

在用户询问有没有能完成某项任务的现成 skill 时使用。它会搜索 skills.sh 上的候选 skill，核对安装量、来源和仓库情况，再给出建议；未经确认不会擅自安装。

## lieflat-charts

做数据可视化的 skill。支持青瓷蓝、椰林绿、编辑部红三套彩色预设，也支持用户明确给出品牌色或色值后的自定义配色方案；默认交付可在浏览器打开的 HTML 图表。库内路径：`skills/lieflat-charts/`。上游仓库：https://github.com/larashero3-dotcom/lieflat-charts

## management

管理本工作区中的全部 skill。可先查找可行方案、把方案或对话工作流写成 skill、自行新写、爬取链接并总结可做成的 skill、识别已有 skill 链接并入库、按库内源文件试用某个 skill、更新已有 skill、把指定 skill 复制到本工作区启用位置或 Cursor 全局仓库启用，以及按某个 skill 检查 `.gitignore` 是否合理；不合理时先给出修改方案，等确认后再改。从 0 创建 skill、把非 GitHub 仓库网址抓取到的内容写成 skill、或改现有 skill 时，默认调用库内 `skill-creator`；用户没有明确要求时，不自动写测试用例，不对照有无该 skill 的运行结果做评估，也不优化 `description` 以提高触发准确度。用户已给出完整自写规格（名称和必须遵守的规则），或明确说不要查找、直接搭建时，跳过查找，直接自行新写。用户可以指定一个类的 skills 库，放在 `skills` 文件夹下；该类库中的 skill 放在 `skills/<library-name>/<skill-name>/`。外部方案入库时，默认下载失败可改用本机仍能取到上游原始文件的工具；依赖 CLI 的 skill 入库后要做最小可运行检查。每次配置完成新 skill 后，会询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`，并复盘这次工作能否改进 management；没有实质改进时不硬写建议。

## obsidian-skills-setup

记录官方 Obsidian skills 在 Cursor 中的配置方法。用于安装或重装连接器、做成全局可见，以及打开 Obsidian CLI。本工作区只保留配置步骤，不保存官方技能全文。

## pdf-to-interactive-web

把难读的 PDF 或其中一节，做成可离线打开的单文件交互网页。适合论文、教材、财报、规则书、小说章节和讲义；页面会先给 30 秒重点，数字可点回原文页码和原句，并在交付前对照原文自检。

## ppt-deaistylize

按编辑式排版生成或改写幻灯片，去掉常见的 AI 套版痕迹。默认产出可继续编辑的 PPTX；用户指定时也可出 HTML。用留白、对齐、字号和细线建立层级，限制为一种主色、一种强调色和不超过两种字体，并按每页叙事任务单独定版式。改写旧片时先读完全文和图页，保留原意、结构和必须出现的事实。

评论：这个skill会使得ai味ppt走向much too wordy的极端，个人感觉用完还不如不用观感好

## ppt-master

用来生成、重建、美化或改写可在 PowerPoint 里继续编辑的 PPTX。可根据 PDF、文档、图片、网页或文字做演示文稿，也可做模板填充、旁白、动画和课件类幻灯片。

## presentation-slides

按指定模板和字体字号规范制作小组 presentation 幻灯片。当前可把 PPTX 转成可全屏放映的 HTML，默认支持 Prev/Next、点击当前页左右半页和滚轮翻页，全屏时后两种仍可用；也可按 APA 7 维护 References.md、制作 References 页，先在对话框给出英文 Outline 表、确认后写成 Outline.md，按 Outline 直接生成小章页 HTML，按内容安排直接生成正文页 HTML，并把这些 HTML 页按演讲顺序合并成一份底稿。

## publishing-branch-failed

在发布分支失败时使用，例如 `git push` 或 `git pull` 出现连接被重置、空响应或无法连上 GitHub。即使浏览器能打开仓库，它也会核对 Git 是否没走系统代理，再用当前代理做一次短测试并重试推送。

## resume-skill

按固定流程制作、优化和美化简历：先收集真实个人信息，再诊断现有简历、对照目标岗位改写、核对事实与排版，最后导出 Word/PDF，或生成可在浏览器打开并打印的单页 HTML 简历；需要时可附带面试自我介绍。

## self-improvement

在用户纠正、命令失败、发现知识缺口或更好做法时，把可复用经验记到项目 `.learnings/`，并在反复验证后提升到项目记忆。库内路径：`skills/self-improvement/`。上游仓库：https://github.com/pskoett/pskoett-ai-skills

## skill-creator

创建新 skill、修改现有 skill，并在需要时评估 skill 表现。本工作区从 0 创建、把非 GitHub 网页写成 skill、或更新已有 skill 时默认使用它；除非用户明确要求，否则不自动写测试用例、不做有无 skill 的对照评估，也不优化 description。库内路径：`skills/skill-creator/`。上游仓库：https://github.com/anthropics/skills
