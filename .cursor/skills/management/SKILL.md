---
name: management
description: >-
  Manages every skill in the AI Skills workspace. Use when the user wants to
  create, find, write, crawl, convert, update, or globally enable a skill,
  check whether .gitignore fits a skill, or mentions management, 管理 skill,
  创建 skill, 更新 skill, 搬运 skill, or gitignore.
---

# Management

管理 `AI Skills` 工作区里的全部 skill。本 skill 在该工作目录下默认启用。

## 工作区约定

- 工作区根目录：当前 `AI Skills` 目录。
- 库内 skill：放在 `skills/<skill-name>/`。这里保存外部方案落地、自行新写、对话工作流整理、以及先入库后启用的 skill。
- 本工作区启用位置：`.cursor/skills/<skill-name>/` 或 `.agents/skills/<skill-name>/`。
- Cursor 全局可见仓库：`~/.cursor/skills/<skill-name>/`。
- 新建或改写 skill 时，目录名必须与 `SKILL.md` 里的 `name` 一致，只用小写字母、数字、连字符。
- 每次新增、更新或删除 skill 后，按名称字典序更新根目录 `README.md` 的中文说明。
- 先判断用户要的是下面哪一种管理方式；一次只做一种，除非用户明确要求连续做。

## 1. 先找方案，只输出可行方案

用户想创建某种类型的 skill 时：

1. 读取并遵循本工作区的 `find-skills`。
2. 用它搜索合适方案，核对安装量、来源和仓库。
3. **只在对话框输出可行方案**，不要安装，不要写入文件，不要启用。
4. 每个方案写清：名称、用途、来源、为何可行、主要风险。
5. 等用户选择方案 2、方案 3，或其他下一步。

## 2. 将其中一个方案写成 skill

用户选定某个方案后：

1. 把该方案落实为本工作区中的一个 skill 目录。
2. 若方案来自外部仓库，下载完整 skill 文件；`git clone` 失败时改用 zip 或原始文件。
3. 放到 `skills/<skill-name>/`，作为库内源文件。
4. 检查 `SKILL.md` 的 `name`、`description` 和目录名一致。
5. 更新 `README.md`。
6. 未经用户要求，不要全局启用。

## 3. 坚持自己新写一个 skill

用户明确要求自己新写，或不采用现成方案时：

1. 问清用途、触发场景、输入输出；已知信息不要重复问。
2. 在 `skills/<skill-name>/SKILL.md` 新建。
3. 只写这个 skill 必需的说明；需要时再加 `scripts/`、`references/`。
4. 更新 `README.md`。
5. 未经用户要求，不要全局启用。

## 4. 搬运到 Cursor 全局可见仓库并启用

用户要把某个 skill 全局启用时：

1. 在工作区定位该 skill 的完整目录。
2. 复制到 `~/.cursor/skills/<skill-name>/`，保留 `SKILL.md` 及脚本、参考资料等全部文件。
3. 工作区保留原件，作为继续编辑的源。
4. 若全局位置已有同名 skill，先说明差异，等用户确认后再覆盖。
5. 完成后告诉用户全局路径；新开对话后即可全局使用。

## 5. 爬取指定链接并总结可做成的 skill

用户给出链接时：

1. 爬取该链接正文，必要时再读它指向的 `SKILL.md`、仓库或文档。
2. **只在对话框输出**，先不创建文件。
3. 输出两部分：
   - 这个链接的内容可以怎么样
   - 总结成做什么的 skill
4. 说明适合直接改写成 skill、改写后可用，还是不适合做成 skill。

## 6. 将对话中的某个工作流整理成 skill

用户要把当前或刚才对话里的工作流做成 skill 时：

1. 抽出可复用步骤、判断条件和产出，去掉一次性细节。
2. 写成 `skills/<skill-name>/SKILL.md`。
3. 更新 `README.md`。
4. 未经用户要求，不要全局启用。

## 7. 更新某个 skill

用户要更新某个 skill 时：

1. 先改工作区里的源文件。
2. 若它已全局启用，询问是否同步到 `~/.cursor/skills/<skill-name>/`。
3. 若来自外部源，先对比上游变更，再决定覆盖或保留本地修改。
4. 若用途变了，同步更新 `README.md` 中对应说明，并保持字典序。

## 8. 根据某个 skill 检查 .gitignore

用户要根据某个 skill 检查当前 `.gitignore` 是否合理时：

1. 定位该 skill 目录，查看它实际包含和会生成的文件：素材、脚本缓存、密钥模板、输出目录等。
2. 对照根目录 `.gitignore`，判断会不会误忽略该保留的文件，或漏忽略不该进仓库的文件。
3. 若合理，直接在对话框说明结论。
4. 若不合理，**只在对话框输出修改方案**，写清要删、要加、要改的规则及原因。此时不要改文件。
5. 等用户确认后，再按确认后的方案修改 `.gitignore`。
