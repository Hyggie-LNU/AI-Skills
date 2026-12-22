---
name: publishing-branch-failed
description: >-
  Diagnoses and fixes Git publishing failures such as Publishing Branch failed,
  Connection was reset, or Could not connect to github.com. Use when git push,
  git ls-remote, or publishing a branch fails, especially on Windows with a
  local proxy.
disable-model-invocation: true
---

# Publishing Branch Failed

处理发布分支失败。先查清是网络、代理还是仓库本身的问题，再重试推送。

## 1. 确认本地仓库状态

```bash
git status
git remote -v
git branch -vv
git log -5 --oneline
```

确认当前分支、远程地址、是否已有提交。工作区不干净时先处理未提交变更，再发布。

## 2. 对照浏览器和 Git 的连通性

浏览器或 `curl` 能打开 GitHub，但 Git 报下面这类错误时，优先怀疑 Git 没走代理：

- `Recv failure: Connection was reset`
- `Failed to connect to github.com port 443: Could not connect to server`
- `unable to access 'https://github.com/...git/'`

继续检查：

```bash
git ls-remote origin
git config --get http.proxy
git config --get https.proxy
```

Windows 再查系统代理：

```powershell
Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" |
  Select-Object ProxyEnable, ProxyServer, AutoConfigURL
```

若 `ProxyEnable` 为 `1`，记下 `ProxyServer`，例如 `127.0.0.1:3213`。Git 默认不会自动使用这个系统代理。

## 3. 通过代理重试

不要先改 Git 配置。用一次性参数测试：

```bash
git -c http.proxy=http://127.0.0.1:<port> -c https.proxy=http://127.0.0.1:<port> ls-remote origin
```

`ls-remote` 成功后再推送当前分支：

```bash
git -c http.proxy=http://127.0.0.1:<port> -c https.proxy=http://127.0.0.1:<port> push -u origin <branch>
```

空仓库的 `ls-remote` 可能没有输出，但退出码为 0 也算连通。

## 4. 验证

```bash
git status
git branch -vv
```

确认本地分支已跟踪远程分支，并且与远程一致。

## 5. 向用户说明

说清失败原因、实际使用的代理、推送结果。若以后还会遇到同样问题，询问是否要把该代理写入 Git 配置；未经确认不要改 `git config`。
