---
name: publishing-branch-failed
description: >-
  Diagnoses and fixes Git publishing failures such as Publishing Branch failed,
  Connection was reset, Empty reply from server, or Could not connect to
  github.com. Use when git push, git pull, git ls-remote, or publishing a
  branch fails, especially on Windows when the browser can open GitHub but Git
  cannot.
disable-model-invocation: true
---

# Publishing Branch Failed

处理发布分支失败。浏览器能打开 GitHub，不代表 Git 也能访问。先快速判断，再重试；不要做一长串超时探测。

## 1. 先看本地状态

```bash
git status
git remote -v
git branch -vv
git log --oneline origin/<branch>..HEAD
```

确认当前分支、远程地址、是否领先远程。工作区不干净时先处理未提交变更。

Cursor 的发布失败不一定只发生在 `git push`。它也可能先执行：

```bash
git pull --tags origin <branch>
```

所以 `pull`、`ls-remote`、`push` 的同类网络错误都按本流程处理。

## 2. 识别典型网络错误

出现下面任一错误时，优先怀疑 Git 没走代理，或代理节点访问 GitHub 不稳定：

- `Recv failure: Connection was reset`
- `Empty reply from server`
- `Failed to connect to github.com port 443: Could not connect to server`
- `unable to access 'https://github.com/...git/'`

Windows 先读当前系统代理，不要写死端口：

```powershell
Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" |
  Select-Object ProxyEnable, ProxyServer
```

`ProxyEnable = 1` 时，记下 `ProxyServer` 里的地址和端口。Git 默认不会自动使用这个系统代理。

## 3. 用当前代理做一次短测试

不要先改 Git 配置。先用一次性参数测试，并强制 HTTP/1.1：

```bash
git -c http.proxy=http://127.0.0.1:<port> -c https.proxy=http://127.0.0.1:<port> -c http.version=HTTP/1.1 ls-remote --heads origin <branch>
```

判断：

- 很快成功：继续第 4 步推送。
- 代理能建立连接，但 GitHub 空响应、超时或长时间无输出：停止继续重试，告诉用户当前节点还不能稳定访问 GitHub。
- 直连失败、代理成功：原因就是 Git 没走系统代理。

单次测试超过大约 30 秒仍无结果，就视为失败，不要连续做多轮长超时探测。

## 4. 推送

连通后推送当前分支：

```bash
git -c http.proxy=http://127.0.0.1:<port> -c https.proxy=http://127.0.0.1:<port> -c http.version=HTTP/1.1 push -u origin <branch>
```

如果刚才失败的是 `pull --tags`，连通后先按需同步，再推送本地领先的提交。

## 5. 验证并说明

```bash
git status
git branch -vv
```

确认本地分支已跟踪远程，并且与远程一致。向用户说明：

1. 浏览器能打开仓库，但 Git 当时没有走代理，或代理节点当时不可用
2. 实际使用的代理地址
3. 推送结果

若以后还会遇到同样问题，询问是否要把该代理写入 Git 配置；未经确认不要改 `git config`。
