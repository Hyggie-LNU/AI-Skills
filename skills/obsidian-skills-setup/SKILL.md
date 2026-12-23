---
name: obsidian-skills-setup
description: >-
  Records how to install and configure the official Obsidian connector skills
  for Cursor. Use when the user wants to set up, reinstall, globally enable, or
  troubleshoot Obsidian skills, the Obsidian CLI, or the Obsidian Cursor plugin.
  Do not vendor the full official Obsidian skill files into this workspace.
---

# Obsidian Skills Setup

只保留官方 Obsidian skills 的配置方法。完整技能正文从官方源安装，不把 `obsidian-markdown`、`obsidian-bases`、`json-canvas`、`obsidian-cli`、`obsidian-headless`、`defuddle`、`knap` 的全文搬进本工作区。

官方说明：

- 连接器：https://obsidian.md/help/connectors
- Cursor 插件：https://cursor.com/marketplace/obsidian
- 源码：https://github.com/obsidianmd/obsidian-skills
- CLI：https://obsidian.md/help/cli

这套官方连接器是 Agent Skills 插件，用来教 Agent 读写本地仓库。官方 MCP 仍在路线图上，配置时不要把它当成已经发布的 MCP 服务器。

## 1. 确认要装什么

官方插件包含 7 个技能：

| 技能 | 作用 |
| --- | --- |
| `obsidian-markdown` | Obsidian 风格 Markdown、wikilink、嵌入、callout、properties |
| `obsidian-bases` | `.base` 视图、筛选、公式、汇总 |
| `json-canvas` | `.canvas` 白板 |
| `obsidian-cli` | 通过 CLI 搜索、读写、管理正在运行的仓库 |
| `obsidian-headless` | 不打开桌面应用做 Sync / Publish |
| `defuddle` | 从网页提取干净 Markdown |
| `knap` | 用 JSON / CSV 套模板生成笔记 |

Markdown、Bases、Canvas 只要能读写 vault 文件就能用。`obsidian-cli` 还需要桌面应用、足够新的安装包，以及已打开的 CLI。

## 2. 优先从 Cursor Marketplace 安装

1. 打开 https://cursor.com/marketplace/obsidian ，或在 Cursor 侧边栏打开 Customize 后搜索 `Obsidian`。
2. 如需登录，先登录 Cursor 账号。
3. 点 Install。
4. 范围选 **User**，这样所有项目都能看到。不要选 Project，除非用户只要当前仓库可用。
5. 新开一个对话，确认这 7 个技能已出现。

也可在对话里使用 `/add-plugin obsidian`，范围同样选 User。

## 3. Marketplace 装不上时，改装官方源文件

只在 Marketplace 无法完成时使用。从官方仓库取文件，不要改写成另一套技能。

```powershell
git clone --depth 1 https://github.com/obsidianmd/obsidian-skills.git "$env:TEMP\obsidian-skills-src"
```

用户级插件目录：

```text
~/.cursor/plugins/local/obsidian
```

把仓库里的 `plugins/obsidian/` 整目录复制到上述位置，保留 `plugin.json`、`.cursor-plugin/plugin.json` 和 `skills/`。

若当前环境从个人技能库加载用户技能，再把这 7 个技能目录复制到该用户技能库。每个目录都要带上 `SKILL.md` 以及 `references/`。不要只复制 `SKILL.md`。

同一套技能只保留一种全局来源。Marketplace、本地插件、个人技能库不要同时各放一份，否则会出现重复技能。

本工作区 `AI Skills` 只保存本配置 skill，不保存这 7 个官方技能的完整副本。

## 4. 打开 Obsidian CLI

`obsidian-cli` 需要同时满足：

- Obsidian 安装包版本 **1.12.7 或更高**。应用内自动更新不够，必须重新运行安装包。
- 下载地址：https://obsidian.md/download
- Windows 选择 **Windows Universal**。
- 覆盖安装到原来的程序目录，不必先卸载。Windows 默认常见路径是 `%LOCALAPPDATA%\Obsidian`。
- 程序安装目录和笔记仓库不是一回事。仓库可以在其他盘，例如 `D:\Obsidian Vaults\`。
- 打开 Obsidian 后进入 **设置 → 通用**，打开 **Command line interface**，按提示注册到 PATH。
- 注册后重启终端和 Cursor。

Windows 上，新安装包会在 `Obsidian.exe` 旁边放 `Obsidian.com`。没有这个文件，通常说明安装包仍是旧版。

验证：

```powershell
obsidian help
```

能列出命令即表示 CLI 可用。命令不存在时：

1. 确认 Obsidian 已打开。
2. 把 Command line interface 关掉再打开，并允许注册 PATH。
3. 再重启 Cursor。

不要安装无关的 npm 包 `obsidian-cli`。

## 5. 可选工具

`defuddle`、`knap`、`obsidian-headless` 不随技能捆绑。技能发现缺失时，先询问用户，再从 npm 安装。Headless 的 Sync / Publish 还需要对应订阅。不要在未询问时全局安装这些工具。

## 6. 完成后向用户说明

说清这几件事：

- 技能是 Marketplace 安装，还是从官方源复制。
- 范围是不是 User。
- CLI 是否已经可用。
- 本工作区没有保存官方技能全文。
- 需要新开对话后，全局技能才会加载。
