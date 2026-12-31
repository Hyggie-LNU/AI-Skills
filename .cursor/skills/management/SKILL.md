---
name: management
description: >-
  Manages every skill in the AI Skills workspace. Use when the user wants to
  create, find, write, crawl, convert, update, trial, enable in this workspace,
  or globally enable a skill, check whether .gitignore fits a skill, or mentions
  management, 管理 skill, 创建 skill, 更新 skill, 搬运 skill, 试用 skill,
  项目启用, or gitignore.
---

# Management

管理 `AI Skills` 工作区里的全部 skill。本 skill 在该工作目录下默认启用。

## 工作区约定

- 工作区根目录：当前 `AI Skills` 目录。
- 库内 skill：默认放在 `skills/<skill-name>/`。这里保存外部方案落地、自行新写、对话工作流整理、以及先入库后启用的 skill。
- 用户可以指定一个类的 skills 库，放在 `skills` 文件夹下，路径为 `skills/<library-name>/`。该类库里的 skill 放在 `skills/<library-name>/<skill-name>/`。库文件夹名只用小写字母、数字、连字符。库文件夹本身不是 skill，不要在库根目录放 `SKILL.md`。用户未指定类库时，仍放在 `skills/<skill-name>/`。
- 用户明确要求把 skill 放到当前 skill 目录下，或从现有 skill 拆出子 skill 并放进该 skill 目录时，放到该父 skill 目录下：`skills/<parent-skill>/<skill-name>/`。父 skill 若已在类库中，则放到 `skills/<library-name>/<parent-skill>/<skill-name>/`。这不是类库：父目录本身仍是 skill，保留自己的 `SKILL.md`。用户未这样指定时，不要把新 skill 嵌进另一个 skill。
- 本工作区启用位置：`.cursor/skills/<skill-name>/` 或 `.agents/skills/<skill-name>/`。
- Cursor 全局可见仓库：`~/.cursor/skills/<skill-name>/`。
- 新建或改写 skill 时，skill 目录名必须与 `SKILL.md` 里的 `name` 一致，只用小写字母、数字、连字符。
- 每次新增、更新或删除 skill 后，按名称字典序更新根目录 `README.md` 的中文说明。若 skill 在类库中，或嵌在另一个 skill 目录下，说明里写清库内路径。
- 先判断用户要的是下面哪一种管理方式；一次只做一种，除非用户明确要求连续做。
- 用户一次指定类库、多个 skill、上游来源，并要求入库或启用时，按同一类库批量做第 2 节和第 4 节。每个上游仓库只 clone 一次。全部 skill 落地并核对后，再统一更新 `README.md`，统一询问 `.gitignore`，统一复盘。
- 定位库内 skill 时，同时查看 `skills/<skill-name>/`、`skills/*/<skill-name>/` 和 `skills/*/*/<skill-name>/`。
- 库内 skill 若尚未放到本工作区启用位置或全局仓库，当前对话不一定会自动加载它。试用或调用时，直接读取该 skill 实际所在目录下的 `SKILL.md`。
- 从 0 创建 skill、把非 GitHub 仓库网址抓取到的内容写成 skill、或改现有 skill 时，默认读取并遵循 `skills/skill-creator/SKILL.md`。只做到起草或改写 skill 本身。用户没有明确要求时，不要写测试用例，不要对照有无该 skill 的运行结果做评估，也不要优化 `description` 以提高触发准确度。
- 每次配置完成一个新的 skill 后，询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`。此时不要自行改 `.gitignore`。用户同意后，再按第 8 节检查；若需修改，先给出方案，等确认后再改。

## 1. 先找方案，只输出可行方案

用户想创建某种类型的 skill 时：

若用户已经给出完整自写规格（名称 + 必须遵守的规则），或明确说不要查找、直接搭建，改走第 3 节，不再先搜方案。

1. 读取并遵循本工作区的 `find-skills`。
2. 用它搜索合适方案，核对安装量、来源和仓库。
3. **只在对话框输出可行方案**，不要安装，不要写入文件，不要启用。
4. 每个方案写清：名称、用途、来源、为何可行、主要风险。
5. 等用户选择方案 2、方案 3，或其他下一步。

## 2. 将其中一个方案写成 skill

用户选定某个方案后：

1. 把该方案落实为本工作区中的一个 skill 目录。用户一次指定多个 skill 时，按名单逐个落实；用户指定类库时，全部放入该类库。
2. 用户点名的 skill 若只是入口，或正文写明必须先运行另一个 skill 才能完成交付，把该入口依赖的 skill、以及完成交付所需的 setup skill 一并入库。入库前告诉用户多收了哪些、为什么收。用户只要其中一部分时，按用户最终确认的名单执行。
3. 若方案来自外部仓库，下载完整 skill 文件，按下面顺序做，不要跳步：
   1. 先 `git clone`。若 skill 只位于大仓库的某个子目录，优先 sparse clone 该子目录，再复制 skill 文件。同一上游仓库有多个 skill 时，只 clone 一次。
   2. clone 失败则下载 zip；`github.com` 的 zip 失败时，再试 `codeload.github.com`。
   3. 若 `git`、`curl` 或其他默认下载方式都失败，但本机另有工具仍能取到同一份上游 zip 或原始文件，改用那个工具继续下载。下载结果必须仍是上游原始 zip 或原始文件。
   4. zip 也失败，才逐个下载原始文件。
   5. 禁止把网页转成 Markdown 后的文本当作源文件落盘。那样会丢掉代码缩进和原始标记。
4. 放到 `skills/<skill-name>/`，作为库内源文件。用户已指定类库时，放到 `skills/<library-name>/<skill-name>/`。用户已指定放到当前 skill 目录下时，放到该父 skill 目录下。
5. 复制后核对文件清单；外部仓库再与上游做哈希比对。
6. 保留 `LICENSE` 等许可文件。若 skill 目录里没有 `LICENSE`，从该上游仓库或插件根目录复制对应许可文件到这个 skill 目录。
7. 在该 skill 目录或根目录 `README.md` 记下上游仓库原链接，方便以后复制和对照更新。
8. 检查 `SKILL.md` 的 `name`、`description` 和目录名一致。
9. 更新 `README.md`。一次入库多个 skill 时，全部落地并核对后再统一更新。
10. 若该 skill 依赖本机 CLI、脚本或外部服务才能工作，入库后做最小可运行检查：先确认命令或脚本能启动，再做一次最小真实调用。用户要求下载并配置时，先把该 CLI 装到本机，再做这项检查。
11. 告诉用户库内路径；当前对话若要立刻使用，直接读库内 `SKILL.md`。若源文件已落地但运行检查失败，明确说明卡在缺命令、网络、登录或其他哪一步，不要把入库成功说成已经能用。
12. 配置完成后，询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`。此时不要自行改 `.gitignore`。用户同意后，再按第 8 节检查；若需修改，先给出方案，等确认后再改。一次配置多个 skill 时，全部完成后再统一询问。
13. 若用户要求在本工作区启用，按第 4 节把完整 skill 目录复制到本工作区启用位置。工作区保留 `skills/` 原件，作为继续编辑的源。
14. 未经用户要求，不要全局启用，也不要在本工作区启用。
15. 配置完成后，按第 10 节做复盘。一次配置多个 skill 时，全部完成后再统一复盘。

## 3. 坚持自己新写一个 skill

用户明确要求自己新写，或不采用现成方案时；以及用户已经给出完整自写规格（名称 + 必须遵守的规则），或明确说不要查找、直接搭建时：

1. 读取并遵循 `skills/skill-creator/SKILL.md`，从 0 创建该 skill。已知信息不要重复问。
2. 只做到起草并写出 skill 文件。用户没有明确要求时，不要写测试用例，不要对照有无该 skill 的运行结果做评估，也不要优化 `description` 以提高触发准确度。
3. 在 `skills/<skill-name>/SKILL.md` 新建。用户已指定类库时，改在 `skills/<library-name>/<skill-name>/SKILL.md` 新建。用户已指定放到当前 skill 目录下，或要求从现有 skill 拆出子 skill 并放进该 skill 目录时，改在该父 skill 目录下新建。
4. 只写这个 skill 必需的说明；需要时再加 `scripts/`、`references/`。
5. 更新 `README.md`。
6. 若用户要求在本工作区启用，按第 4 节把完整 skill 目录复制到本工作区启用位置。工作区保留 `skills/` 原件，作为继续编辑的源。
7. 未经用户要求，不要全局启用，也不要在本工作区启用。
8. 配置完成后，询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`。此时不要自行改 `.gitignore`。用户同意后，再按第 8 节检查；若需修改，先给出方案，等确认后再改。
9. 配置完成后，按第 10 节做复盘。

## 4. 在本工作区启用，或搬运到 Cursor 全局可见仓库并启用

用户要把某个 skill 在本工作区启用时：

1. 在工作区定位该 skill 的完整目录。一次启用多个 skill 时，按名单逐个定位。
2. 复制到 `.cursor/skills/<skill-name>/`，保留 `SKILL.md` 及脚本、参考资料等全部文件。用户指定 `.agents/skills/` 时，改放到 `.agents/skills/<skill-name>/`。
3. 工作区保留 `skills/` 原件，作为继续编辑的源。
4. 若启用位置已有同名 skill，先说明差异，等用户确认后再覆盖。
5. 完成后告诉用户启用路径；当前项目即可加载。

用户要把某个 skill 全局启用时：

1. 在工作区定位该 skill 的完整目录。一次启用多个 skill 时，按名单逐个定位。
2. 复制到 `~/.cursor/skills/<skill-name>/`，保留 `SKILL.md` 及脚本、参考资料等全部文件。
3. 工作区保留原件，作为继续编辑的源。
4. 若全局位置已有同名 skill，先说明差异，等用户确认后再覆盖。
5. 完成后告诉用户全局路径；新开对话后即可全局使用。

## 5. 爬取指定链接并总结可做成的 skill

用户给出链接时：

1. 爬取该链接正文，必要时再读它指向的 `SKILL.md`、仓库或文档。
2. **只在对话框输出**，先不创建文件。
3. 先判断链接是不是已经指向一个现成 skill：
   - 若是：输出名称、用途、仓库原链接、许可、是否已在本工作区库内。等用户决定入库、试用，或其他下一步。链接指向现成 skill，且用户已经明确要求收录、入库或启用时，按第 2 节和第 4 节继续做，不要只输出说明后停下。
   - 若不是：输出两部分：
     - 这个链接的内容可以怎么样
     - 总结成做什么的 skill
     并说明适合直接改写成 skill、改写后可用，还是不适合做成 skill。
4. 若链接不是 GitHub 仓库，且用户要求把抓取到的内容写成 skill：读取并遵循 `skills/skill-creator/SKILL.md`，用抓取内容起草该 skill。只做到写出 skill 文件。用户没有明确要求时，不要写测试用例，不要对照有无该 skill 的运行结果做评估，也不要优化 `description` 以提高触发准确度。写完后更新 `README.md`。未经用户要求，不要全局启用，也不要在本工作区启用。配置完成后，询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`。此时不要自行改 `.gitignore`。用户同意后，再按第 8 节检查；若需修改，先给出方案，等确认后再改。然后按第 10 节做复盘。

## 6. 将对话中的某个工作流整理成 skill

用户要把当前或刚才对话里的工作流做成 skill 时：

1. 抽出可复用步骤、判断条件和产出，去掉一次性细节。
2. 写成 `skills/<skill-name>/SKILL.md`。用户已指定类库时，改写成 `skills/<library-name>/<skill-name>/SKILL.md`。用户已指定放到当前 skill 目录下时，改写到该父 skill 目录下。
3. 更新 `README.md`。
4. 若用户要求在本工作区启用，按第 4 节把完整 skill 目录复制到本工作区启用位置。工作区保留 `skills/` 原件，作为继续编辑的源。
5. 未经用户要求，不要全局启用，也不要在本工作区启用。
6. 配置完成后，询问是否需要把该 skill 需要忽略的文件补充进 `.gitignore`。此时不要自行改 `.gitignore`。用户同意后，再按第 8 节检查；若需修改，先给出方案，等确认后再改。
7. 配置完成后，按第 10 节做复盘。

## 7. 更新某个 skill

用户要更新某个 skill 时：

1. 读取并遵循 `skills/skill-creator/SKILL.md`，先改工作区里的源文件。用户没有明确要求时，不要写测试用例，不要对照有无该 skill 的运行结果做评估，也不要优化 `description` 以提高触发准确度。
2. 若它已在本工作区启用，询问是否同步到 `.cursor/skills/<skill-name>/` 或实际启用目录。
3. 若它已全局启用，询问是否同步到 `~/.cursor/skills/<skill-name>/`。
4. 若来自外部源，先对比上游变更，再决定覆盖或保留本地修改。
5. 若用途变了，同步更新 `README.md` 中对应说明，并保持字典序。

## 8. 根据某个 skill 检查 .gitignore

用户要根据某个 skill 检查当前 `.gitignore` 是否合理时：

1. 定位该 skill 目录，查看它实际包含和会生成的文件：素材、脚本缓存、密钥模板、输出目录等。用户一次为多个 skill 或整个类库检查时，逐个查看这些 skill 会生成的文件。
2. 对照根目录 `.gitignore`，判断会不会误忽略该保留的文件，或漏忽略不该进仓库的文件。
3. 若合理，直接在对话框说明结论。一次检查多个 skill 时，给出一份合并后的结论。
4. 若不合理，**只在对话框输出修改方案**，写清要删、要加、要改的规则及原因。一次检查多个 skill 时，给出一份合并后的修改方案。此时不要改文件。
5. 等用户确认后，再按确认后的方案修改 `.gitignore`。

## 9. 试用库内 skill

用户要试用某个已入库 skill 时：

1. 读取该 skill 实际所在目录下的 `SKILL.md`，以及它的 `references/`、`scripts/` 等配套文件。
2. 若用户指定了工作根目录，先切换到该目录，再开始试用。
3. 核对该 skill 需要的输入是否齐全。缺 PDF、缺数据、缺原图或其他必需材料时，先说明缺口；再按现有材料继续，或停下询问用户。
4. 严格按该 skill 自己的流程做，不跳过它规定的中间步骤和自检。
5. 交付时写清产物路径、实际用了哪些输入、哪些内容是示意，以及还缺什么。
6. 未经用户要求，不要全局启用，也不要借试用去改 management 自身。

## 10. 配置完成后复盘 management

每次配置完成一个新的 skill 后，先在对话框复盘：根据这一次配置工作，当前的 management 还能怎样优化。

必须严格思考，不要为了输出而输出。并不是每次配置新 skill，都能优化当前的 management。

1. 只根据这一次真实做过的步骤、卡住的地方、返工和缺口来判断。
2. 若发现 management 没写到、写错了、或写了却执行不到的规则，就在对话框给出具体修改建议。此时先不改 management 文件，等用户确认。
3. 若这一次没有暴露新的管理问题，就明确说这次没有可改进之处，不要硬凑条目。
4. 不要把刚配置的那个 skill 的业务规则写进 management。
