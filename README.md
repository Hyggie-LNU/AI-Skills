# AI Skills

本工作区用于创建、书写、完善和更新 AI skills。

## agent-reach

只读读取多个平台的内容：搜索、读帖、看评论、取字幕、查行情和职位。覆盖小红书、B 站、Twitter/X、Reddit、YouTube、GitHub、V2EX 等；公开内容优先用 Agent 自带工具，拿不到正文时再用它补缺口。不发帖、不评论、不点赞、不私信。上游仓库：https://github.com/Panniantong/Agent-Reach

## bilibili-cli

用命令行浏览哔哩哔哩：查视频、搜内容、看 UP 主、热榜、动态、收藏，以及点赞、投币、三连等互动。给 AI Agent 优先输出 YAML，总结视频时先拉字幕。上游仓库：https://github.com/jackwener/bilibili-cli

## find-skills

在用户询问有没有能完成某项任务的现成 skill 时使用。它会搜索 skills.sh 上的候选 skill，核对安装量、来源和仓库情况，再给出建议；未经确认不会擅自安装。

## management

管理本工作区中的全部 skill。可先查找可行方案、把方案或对话工作流写成 skill、自行新写、爬取链接并总结可做成的 skill、识别已有 skill 链接并入库、按库内源文件试用某个 skill、更新已有 skill、把指定 skill 复制到 Cursor 全局仓库启用，以及按某个 skill 检查 `.gitignore` 是否合理；不合理时先给出修改方案，等确认后再改。外部方案入库时，默认下载失败可改用本机仍能取到上游原始文件的工具；依赖 CLI 的 skill 入库后要做最小可运行检查。每次配置完成新 skill 后，会复盘这次工作能否改进 management；没有实质改进时不硬写建议。

## obsidian-skills-setup

记录官方 Obsidian skills 在 Cursor 中的配置方法。用于安装或重装连接器、做成全局可见，以及打开 Obsidian CLI。本工作区只保留配置步骤，不保存官方技能全文。

## pdf-to-interactive-web

把难读的 PDF 或其中一节，做成可离线打开的单文件交互网页。适合论文、教材、财报、规则书、小说章节和讲义；页面会先给 30 秒重点，数字可点回原文页码和原句，并在交付前对照原文自检。

## ppt-master

用来生成、重建、美化或改写可在 PowerPoint 里继续编辑的 PPTX。可根据 PDF、文档、图片、网页或文字做演示文稿，也可做模板填充、旁白、动画和课件类幻灯片。

## publishing-branch-failed

在发布分支失败时使用，例如 `git push` 或 `git pull` 出现连接被重置、空响应或无法连上 GitHub。即使浏览器能打开仓库，它也会核对 Git 是否没走系统代理，再用当前代理做一次短测试并重试推送。

## resume-skill

按固定流程制作、优化和美化简历：先收集真实个人信息，再诊断现有简历、对照目标岗位改写、核对事实与排版，最后导出 Word/PDF，或生成可在浏览器打开并打印的单页 HTML 简历；需要时可附带面试自我介绍。
