# WSL + VS Code + Codex 插件登录失败排查与配置总结

> 适用场景：Windows 端 Codex 可以使用，但 VS Code Remote-WSL / WSL 终端中的 Codex 登录失败，常见报错包括：
>
> ```text
> Sign-in could not be completed
> Token exchange failed: error sending request for url (https://auth.openai.com/oauth/token)
>
> Error code
> token_exchange_failed
> ```
>
> 本文总结了一套完整排查流程，包括 WSL 代理配置、Clash Verge 设置、nvm / Node.js / Codex CLI 安装、VS Code 插件环境变量、日志查看等。

---

## 1. 问题现象总结

最初的问题是：

- Windows 端 Codex 可以正常使用；
- WSL 中使用 VS Code Codex 插件登录失败；
- 报错为：

```text
Sign-in could not be completed
Token exchange failed: error sending request for url (https://auth.openai.com/oauth/token)

Error code
token_exchange_failed
Details
Token exchange failed: error sending request for url (https://auth.openai.com/oauth/token)
```

在 WSL 中测试网络：

```bash
curl -I https://auth.openai.com/oauth/token
```

一开始报错：

```text
curl: (7) Failed to connect to 172.21.240.1 port 7897 after 0 ms: Connection refused
```

这说明：

- WSL 已经读取到了代理环境变量；
- WSL 正在访问 Windows 宿主机的代理端口；
- 但是 Windows 上的代理没有对 WSL 暴露，或者端口写错。

---

## 2. Windows 端 Clash Verge / Mihomo 的关键设置

### 2.1 检查代理端口是否监听

在 Windows PowerShell 中执行：

```powershell
netstat -ano | findstr 7897
```

如果看到：

```text
TCP    127.0.0.1:7897    0.0.0.0:0    LISTENING
```

说明代理只监听 Windows 本机 `127.0.0.1`。

这时 Windows 自己可以访问代理，但 WSL 访问：

```text
172.x.x.1:7897
```

会失败。

### 2.2 开启 Allow LAN

在 Clash Verge / Mihomo / Clash for Windows 中打开：

```text
Allow LAN / 允许局域网连接
```

然后重启代理软件。

再次检查：

```powershell
netstat -ano | findstr 7897
```

理想结果应该是：

```text
TCP    0.0.0.0:7897    0.0.0.0:0    LISTENING
```

这表示 Windows 代理已经允许 WSL 访问。

---

## 3. WSL 中动态获取 Windows 宿主机 IP

WSL 中访问 Windows 宿主机，一般使用默认网关 IP：

```bash
ip route | awk '/default/ {print $3; exit}'
```

例如输出：

```text
172.21.240.1
```

这个地址可能会变化，所以不要写死。

---

## 4. 在 `~/.bashrc` 中写入 `proxy_on` / `proxy_off`

编辑：

```bash
nano ~/.bashrc
```

加入下面内容：

```bash
# ===== WSL2 智能代理配置 =====
function proxy_on() {
    # 自动获取 Windows 宿主机 IP
    local host_ip
    host_ip=$(ip route | awk '/default/ {print $3; exit}')

    if [ -z "$host_ip" ]; then
        echo "❌ 错误: 未能获取到 Windows 宿主机 IP"
        return 1
    fi

    # Clash / Mihomo HTTP 或 Mixed Port
    local proxy_port=7897

    export http_proxy="http://${host_ip}:${proxy_port}"
    export https_proxy="http://${host_ip}:${proxy_port}"
    export HTTP_PROXY="$http_proxy"
    export HTTPS_PROXY="$https_proxy"
    export ALL_PROXY="$http_proxy"

    # 可选：给 Git 也设置代理
    git config --global http.proxy "$http_proxy"
    git config --global https.proxy "$https_proxy"

    echo "⚡ 代理已开启！Windows 宿主机 IP: ${host_ip}"
    echo "当前代理地址: ${http_proxy}"
}

function proxy_off() {
    unset http_proxy
    unset https_proxy
    unset HTTP_PROXY
    unset HTTPS_PROXY
    unset ALL_PROXY

    git config --global --unset http.proxy 2>/dev/null
    git config --global --unset https.proxy 2>/dev/null

    echo "🛑 代理已关闭"
}
```

保存后重新加载：

```bash
source ~/.bashrc
```

开启代理：

```bash
proxy_on
```

检查环境变量：

```bash
env | grep -i proxy
```

应该看到类似：

```text
http_proxy=http://172.21.240.1:7897
https_proxy=http://172.21.240.1:7897
HTTP_PROXY=http://172.21.240.1:7897
HTTPS_PROXY=http://172.21.240.1:7897
ALL_PROXY=http://172.21.240.1:7897
```

测试网络：

```bash
curl -I https://auth.openai.com
curl -I https://auth.openai.com/oauth/token
```

只要不是连接失败即可。返回 `404`、`405`、`401` 等都说明网络已经通了。

---

## 5. 不要把 VS Code 代理 IP 写死成错误地址

之前 VS Code `settings.json` 中写过：

```json
"http.proxy": "http://192.168.240.1:7897",
"http.proxyStrictSSL": false
```

但 WSL 中实际检测到的 Windows 宿主机 IP 是：

```text
172.21.240.1
```

这两个地址不同：

```text
192.168.240.1 != 172.21.240.1
```

因此可能导致 VS Code 插件与 WSL 终端使用不同代理。

推荐写法：

```json
{
    "http.proxy": "http://172.21.240.1:7897",
    "http.proxyStrictSSL": false
}
```

但是注意：

- `settings.json` 主要影响 VS Code 自己；
- WSL 中的 CLI、Codex、curl 主要看环境变量；
- 如果 WSL IP 会变化，`settings.json` 中的 IP 仍需要手动更新；
- 更关键的是配置 WSL 和 VS Code Remote Server 的环境变量。

---

## 6. 安装 nvm

建议不要直接混用 Windows 的 Node / npm / Codex。

在 WSL 内安装独立的 Node.js 环境。

执行：

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
```

重新加载 shell：

```bash
source ~/.bashrc
```

检查 nvm：

```bash
command -v nvm
```

如果输出：

```text
nvm
```

说明安装成功。

---

## 7. 安装 Node.js

推荐安装 Node.js LTS 或较新的稳定版本，例如 Node 22：

```bash
nvm install 22
nvm use 22
nvm alias default 22
```

确认：

```bash
node -v
npm -v
which node
which npm
```

理想输出类似：

```text
v22.22.3
10.x.x 或 11.x.x
/home/xuejq/.nvm/versions/node/v22.22.3/bin/node
/home/xuejq/.nvm/versions/node/v22.22.3/bin/npm
```

重点是路径必须在 WSL 的 home 目录下，而不是 `/mnt/c/...`。

---

## 8. Node / npm 版本兼容问题

曾经尝试执行：

```bash
npm install -g npm@11.17.0
```

报错：

```text
npm ERR! code EBADENGINE
npm ERR! engine Unsupported engine
npm ERR! notsup Required: {"node":"^20.17.0 || >=22.9.0"}
npm ERR! notsup Actual:   {"npm":"10.2.4","node":"v21.6.2"}
```

原因是：

- Node 21 是奇数版本，兼容性不好；
- npm 11 要求 Node `^20.17.0` 或 `>=22.9.0`；
- Node 21.6.2 不满足要求。

解决方法：

```bash
nvm install 22
nvm use 22
nvm alias default 22
```

不建议使用 Node 21。

---

## 9. 在 WSL 中安装 OpenAI Codex CLI

注意：不要安装 Python 的 `codex` 包。

错误的情况可能表现为：

```text
/home/xuejq/miniconda3/envs/xuejq/lib/python3.12/urllib/request.py
pypi.python.org/pypi/codex/json
```

这说明运行的是 Python 包里的 `codex`，不是 OpenAI 官方 Codex CLI。

### 9.1 检查是否误装了 Python codex

```bash
pip show codex
```

如果存在，卸载：

```bash
pip uninstall codex
```

### 9.2 安装官方 Codex CLI

```bash
npm install -g @openai/codex
```

确认：

```bash
which codex
codex --version
npm list -g @openai/codex
```

理想输出：

```text
/home/xuejq/.nvm/versions/node/v22.22.3/bin/codex
codex-cli 0.139.0
```

如果 `which codex` 显示：

```text
/mnt/c/Users/Xuejq/AppData/Roaming/npm/codex
```

说明 WSL 正在调用 Windows 里的 Codex，不推荐。

---

## 10. 避免 WSL 调用 Windows 的 npm / codex

错误表现：

```bash
which codex
```

输出：

```text
/mnt/c/Users/Xuejq/AppData/Roaming/npm/codex
```

然后执行：

```bash
codex --version
```

报错：

```text
/mnt/c/Users/Xuejq/AppData/Roaming/npm/codex: 15: exec: node: not found
```

原因：

- `codex` 是 Windows 里的 npm 脚本；
- 它在 WSL 中执行时找不到 WSL 内的 `node`；
- 说明 PATH 顺序混乱。

解决方法：

```bash
nvm use 22
npm install -g @openai/codex
hash -r
which node
which codex
codex --version
```

必要时可以临时移除 Windows npm 路径：

```bash
export PATH=$(echo "$PATH" | tr ':' '\n' | grep -v '/mnt/c/Users/Xuejq/AppData/Roaming/npm' | paste -sd:)
hash -r
which codex
```

---

## 11. 清除 bash 命令缓存

有时 `which codex` 已经正确，但执行 `codex` 仍然报旧路径：

```text
bash: /home/xuejq/miniconda3/envs/xuejq/bin/codex: No such file or directory
```

这是 bash 缓存了旧命令路径。

执行：

```bash
hash -r
```

或者重新打开终端：

```bash
exec bash
```

然后再检查：

```bash
which codex
codex --version
```

---

## 12. Codex CLI 登录

确保代理开启：

```bash
proxy_on
```

执行：

```bash
codex login --device-auth
```

正常会显示：

```text
Welcome to Codex [v0.139.0]
OpenAI's command-line coding agent

Follow these steps to sign in with ChatGPT using device code authorization:

1. Open this link in your browser and sign in to your account
   https://auth.openai.com/codex/device

2. Enter this one-time code
   XXXX-XXXXX

Successfully logged in
```

如果 CLI 登录成功，说明：

- OpenAI 账号正常；
- WSL 代理正常；
- Node 正常；
- Codex CLI 正常；
- 问题不再是账号或网络，而可能是 VS Code 插件环境问题。

---

## 13. 让 VS Code Remote-WSL 继承 Node / Codex / Proxy 环境

VS Code Remote-WSL 的插件进程不一定会自动继承你普通终端里的 `.bashrc` 环境。

因此可以写入：

```bash
~/.vscode-server/server-env-setup
```

不要写死 IP，推荐动态获取 Windows 宿主机 IP：

```bash
mkdir -p ~/.vscode-server

cat > ~/.vscode-server/server-env-setup <<'EOF'
# ---------- Node / nvm ----------
export NVM_DIR="$HOME/.nvm"

if [ -s "$NVM_DIR/nvm.sh" ]; then
    . "$NVM_DIR/nvm.sh"
fi

# 使用默认 Node 版本
nvm use default >/dev/null 2>&1

# ---------- Proxy ----------
HOST_IP=$(ip route | awk '/default/ {print $3; exit}')
PROXY_PORT=7897

export http_proxy="http://${HOST_IP}:${PROXY_PORT}"
export https_proxy="http://${HOST_IP}:${PROXY_PORT}"
export HTTP_PROXY="$http_proxy"
export HTTPS_PROXY="$https_proxy"
export ALL_PROXY="$http_proxy"

# ---------- PATH ----------
if command -v node >/dev/null 2>&1; then
    NODE_BIN_DIR="$(dirname "$(command -v node)")"
    export PATH="$NODE_BIN_DIR:$PATH"
fi
EOF
```

然后关闭所有 VS Code 窗口，在 Windows PowerShell 中执行：

```powershell
wsl --shutdown
```

重新打开 VS Code 的 WSL 项目。

---

## 14. 在 VS Code WSL 终端中确认环境

重新打开 VS Code 后，在 VS Code 内置 WSL 终端中执行：

```bash
which node
which codex
node -v
codex --version
echo $http_proxy
env | grep -i proxy
```

理想结果：

```text
/home/xuejq/.nvm/versions/node/v22.22.3/bin/node
/home/xuejq/.nvm/versions/node/v22.22.3/bin/codex
v22.22.3
codex-cli 0.139.0
http://172.x.x.1:7897
```

如果这些都正常，但 VS Code 插件仍失败，说明问题在插件自身状态、缓存、登录状态或扩展日志中。

---

## 15. 查看 Codex 插件日志

不要只看 Developer Tools 的 Console。那里看到的可能只是 VS Code 自身日志。

例如：

```text
Failed to fetch remote embeddings cache from https://embeddings.vscode-cdn.net/...
Response status: 404
```

这些不是 Codex 登录失败的关键原因，可以先忽略。

### 15.1 打开 Output 面板

在 VS Code 主窗口中：

```text
Ctrl + Shift + U
```

或者：

```text
View -> Output
```

如果当前打开的是 Developer Tools 窗口，需要先切回 VS Code 主窗口。

### 15.2 选择 Codex 日志

在 Output 面板右上角下拉框中选择：

```text
Codex
OpenAI
Extension Host
Log (Window)
Log (Extension Host)
```

重点搜索关键词：

```text
codex
auth.openai.com
oauth
token_exchange_failed
proxy
node
PATH
fs/readFile
No such file or directory
```

曾经看到的 Codex Output 日志包括：

```text
[warning] [IpcClient] Received broadcast but no handler is configured method=client-status-changed
[info] [CodexMcpConnection] Initialize received id=1
[error] Request failed conversationId=none durationMs=78 error={"code":-32603,"message":"No such file or directory (os error 2)"} method=fs/readFile
[error] Statsig: error while bootstrapping post-login client error={}
```

其中比较关键的是：

```text
No such file or directory (os error 2)
method=fs/readFile
```

这说明插件可能正在读取某个不存在的本地文件、工作区文件、缓存文件或登录状态文件。

---

## 16. 如果 Codex 插件仍然失败，可以清理缓存

在 WSL 中执行：

```bash
rm -rf ~/.codex
rm -rf ~/.config/codex
rm -rf ~/.cache/codex
```

然后重新登录：

```bash
proxy_on
codex login --device-auth
```

关闭 VS Code，再执行：

```powershell
wsl --shutdown
```

重新打开 VS Code。

---

## 17. 如果仍然失败，重装 VS Code Codex 插件

在 VS Code 中：

```text
Extensions -> Codex -> Uninstall
```

然后关闭 VS Code。

Windows PowerShell：

```powershell
wsl --shutdown
```

重新打开 VS Code，再安装 Codex 插件。

---

## 18. 重新打开 WSL 项目

确认 VS Code 打开的目录是真实存在的：

```bash
pwd
ls -la
```

如果需要，可以在 WSL 终端中重新打开项目：

```bash
code ~/workspace/machine_learning_tutorial
```

---

## 19. 常用排查命令汇总

### 19.1 Windows PowerShell

检查代理是否监听：

```powershell
netstat -ano | findstr 7897
```

关闭 WSL：

```powershell
wsl --shutdown
```

### 19.2 WSL 网络与代理

```bash
ip route | awk '/default/ {print $3; exit}'
proxy_on
env | grep -i proxy
curl -I https://auth.openai.com
curl -I https://auth.openai.com/oauth/token
```

### 19.3 Node / npm / Codex

```bash
which node
which npm
which codex

node -v
npm -v
codex --version

npm list -g @openai/codex
pip show codex
```

### 19.4 Codex 登录

```bash
proxy_on
codex login --device-auth
```

### 19.5 清除 shell 命令缓存

```bash
hash -r
exec bash
```

---

## 20. 推荐最终状态

最终推荐状态是：

```bash
which node
```

输出：

```text
/home/xuejq/.nvm/versions/node/v22.22.3/bin/node
```

```bash
which codex
```

输出：

```text
/home/xuejq/.nvm/versions/node/v22.22.3/bin/codex
```

```bash
codex --version
```

输出：

```text
codex-cli 0.139.0
```

```bash
env | grep -i proxy
```

输出类似：

```text
http_proxy=http://172.x.x.1:7897
https_proxy=http://172.x.x.1:7897
HTTP_PROXY=http://172.x.x.1:7897
HTTPS_PROXY=http://172.x.x.1:7897
ALL_PROXY=http://172.x.x.1:7897
```

Windows PowerShell：

```powershell
netstat -ano | findstr 7897
```

应看到：

```text
TCP    0.0.0.0:7897    0.0.0.0:0    LISTENING
```

此时：

```bash
codex login --device-auth
```

应能正常登录。

如果 VS Code 插件仍失败，就重点检查：

```text
Output -> Codex
Output -> Extension Host
Developer: Open Logs Folder
```

而不是继续怀疑账号或 WSL 代理。

---

## 21. 排查逻辑总结

这次问题实际经历了几个阶段：

1. **代理连接被拒绝**
   - 表现：`Connection refused`
   - 原因：Clash 只监听 `127.0.0.1:7897`
   - 解决：开启 Allow LAN，使其监听 `0.0.0.0:7897`

2. **误调用 Python codex**
   - 表现：日志中出现 Python `urllib` 和 `pypi.python.org/pypi/codex/json`
   - 原因：安装了错误的 Python `codex` 包
   - 解决：`pip uninstall codex`，改装 `npm install -g @openai/codex`

3. **WSL 调用了 Windows 的 codex**
   - 表现：`/mnt/c/Users/Xuejq/AppData/Roaming/npm/codex: exec: node: not found`
   - 原因：PATH 中 Windows npm 路径优先
   - 解决：WSL 内安装 nvm / Node / Codex，确保 `which codex` 指向 `~/.nvm/.../bin/codex`

4. **CLI 登录成功，但插件失败**
   - 表现：`codex login --device-auth` 成功，但 VS Code 插件仍 `token_exchange_failed`
   - 原因：插件可能没继承 WSL 的 Node / Codex / Proxy 环境，或插件缓存状态异常
   - 解决：写入 `~/.vscode-server/server-env-setup`，重启 WSL，查看 Output 中 Codex 日志，必要时清理缓存或重装插件

---

## 22. 一句话经验

以后遇到类似问题，优先按这个顺序排查：

```text
Windows 代理是否监听 0.0.0.0
        ↓
WSL curl 是否能访问 auth.openai.com
        ↓
which node / which codex 是否都在 ~/.nvm 下
        ↓
codex login --device-auth 是否成功
        ↓
VS Code Remote-WSL 是否继承代理和 PATH
        ↓
查看 Output -> Codex 日志
```
