# 当前项目上传到 GitHub 仓库操作文档

> 适用项目：`/home/jingqinxue/workspace/leedcode`
>
> 当前状态：
>
> - 本地已经是 Git 仓库。
> - 当前分支是 `main`。
> - 当前已有一次提交：`Initial commit: LeetCode solutions and notes`。
> - 当前还没有配置 GitHub 远程仓库地址，即 `git remote -v` 为空。
> - 当前工作区还有未提交文件，需要先确认是否一起上传。

---

## 1. 在 GitHub 上创建新仓库

打开 GitHub：

```text
https://github.com
```

登录后点击右上角 `+`，选择：

```text
New repository
```

建议填写：

| 项目 | 建议 |
|------|------|
| Repository name | `leedcode` 或你想要的仓库名 |
| Description | `LeetCode solutions and notes` |
| Visibility | Public 或 Private 都可以 |
| Add a README file | 不勾选 |
| Add .gitignore | 不勾选 |
| Choose a license | 暂时不选 |

注意：因为本地项目已经有 Git 记录，GitHub 新仓库最好保持为空。不要在网页上初始化 README，否则第一次推送时可能出现历史冲突。

创建完成后，GitHub 会给出仓库地址，形如：

```text
https://github.com/你的用户名/leedcode.git
```

或者 SSH 地址：

```text
git@github.com:你的用户名/leedcode.git
```

下面文档用 HTTPS 举例。

---

## 2. 回到本地项目目录

在 WSL / VS Code 终端中执行：

```bash
cd /home/jingqinxue/workspace/leedcode
```

确认当前目录：

```bash
pwd
```

应该看到：

```text
/home/jingqinxue/workspace/leedcode
```

---

## 3. 检查当前 Git 状态

执行：

```bash
git status
```

你当前项目里已经有一些修改和新增文件，例如：

```text
modified:   docs/docs_stack/leetcode_20_valid_parentheses.md
modified:   hot100.ipynb
untracked:  docs/docs_binary_tree/binary_tree_guide.md
untracked:  docs/docs_two_pointers/leetcode_1_two_sum.md
untracked:  wsl_vscode_codex_setup_guide.md
```

这些文件如果要上传到 GitHub，需要先加入暂存区并提交。

---

## 4. 可选：添加 `.gitignore`

如果项目里有 Jupyter Notebook、Python 文件，建议创建 `.gitignore`，避免上传缓存文件。

在项目根目录新建 `.gitignore`，内容可参考：

```gitignore
__pycache__/
*.py[cod]
.ipynb_checkpoints/
.venv/
venv/
env/
.env
.DS_Store
```

然后检查：

```bash
git status
```

如果你希望 `hot100.ipynb` 也上传，就不要把 `*.ipynb` 写进 `.gitignore`。

---

## 5. 暂存要上传的文件

如果你想上传当前项目所有改动：

```bash
git add .
```

如果你只想上传部分文件，可以逐个添加：

```bash
git add docs/docs_binary_tree/binary_tree_guide.md
git add wsl_vscode_codex_setup_guide.md
git add hot100.ipynb
```

再次检查暂存区：

```bash
git status
```

看到文件在 `Changes to be committed` 下面，就说明已经准备提交。

---

## 6. 提交本地改动

执行：

```bash
git commit -m "Add LeetCode notes and setup guides"
```

如果没有任何文件被暂存，Git 会提示：

```text
nothing to commit
```

这说明你需要先执行 `git add ...`。

---

## 7. 绑定 GitHub 远程仓库

把下面命令里的地址换成你自己的 GitHub 仓库地址：

```bash
git remote add origin https://github.com/你的用户名/leedcode.git
```

例如：

```bash
git remote add origin https://github.com/jingqinxue/leedcode.git
```

检查是否绑定成功：

```bash
git remote -v
```

应该看到类似：

```text
origin  https://github.com/你的用户名/leedcode.git (fetch)
origin  https://github.com/你的用户名/leedcode.git (push)
```

如果你之前添加错了地址，可以修改：

```bash
git remote set-url origin https://github.com/你的用户名/正确仓库名.git
```

---

## 8. 推送到 GitHub

确认当前分支是 `main`：

```bash
git branch --show-current
```

如果输出是：

```text
main
```

执行首次推送：

```bash
git push -u origin main
```

`-u` 的作用是把本地 `main` 和远程 `origin/main` 关联起来。以后再推送时，只需要：

```bash
git push
```

---

## 9. GitHub 登录认证方式

推送时如果要求登录，常见有三种方式。

### 方式 A：GitHub CLI 登录

如果安装了 `gh`，可以执行：

```bash
gh auth login
```

按提示选择：

```text
GitHub.com
HTTPS
Login with a web browser
```

登录完成后再执行：

```bash
git push -u origin main
```

### 方式 B：HTTPS + Personal Access Token

GitHub 不再支持直接用账号密码推送。HTTPS 推送时，如果要求密码，需要填写 GitHub Token。

Token 创建位置：

```text
GitHub -> Settings -> Developer settings -> Personal access tokens
```

常用权限：

```text
repo
```

然后推送时：

```text
Username: 你的 GitHub 用户名
Password: 粘贴 token
```

### 方式 C：SSH

如果你配置过 SSH key，可以使用 SSH 地址：

```bash
git remote set-url origin git@github.com:你的用户名/leedcode.git
git push -u origin main
```

测试 SSH 是否可用：

```bash
ssh -T git@github.com
```

成功时通常会看到类似：

```text
Hi 用户名! You've successfully authenticated...
```

---

## 10. 推送成功后的检查

推送完成后，刷新 GitHub 仓库页面，应该能看到：

- `docs/`
- `hot100.ipynb`
- `wsl_vscode_codex_setup_guide.md`
- 其他 Python / Markdown 文件

也可以在本地执行：

```bash
git status
```

如果看到：

```text
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

说明本地和 GitHub 已同步。

---

## 11. 以后日常更新项目的流程

以后每次修改代码或文档后，按下面四步走：

```bash
git status
git add .
git commit -m "Update notes"
git push
```

推荐提交前先看一下具体改动：

```bash
git diff
```

如果文件已经 `git add` 了，想看暂存区改动：

```bash
git diff --cached
```

---

## 12. 常见问题

### 1. `remote origin already exists`

说明已经配置过 `origin`。

查看：

```bash
git remote -v
```

修改地址：

```bash
git remote set-url origin https://github.com/你的用户名/leedcode.git
```

### 2. `Repository not found`

常见原因：

- GitHub 仓库地址写错；
- 仓库是私有的，但当前账号没有权限；
- 没有完成 GitHub 登录认证。

先检查：

```bash
git remote -v
```

### 3. `failed to push some refs`

如果你在 GitHub 网页创建仓库时勾选了 README，本地和远程都有不同历史，可能出现这个错误。

推荐处理方式：

```bash
git pull --rebase origin main
git push -u origin main
```

如果出现冲突，需要先解决冲突，再：

```bash
git add .
git rebase --continue
git push
```

### 4. WSL 里网络无法访问 GitHub

如果你在 WSL 中推送报网络错误，可以先测试：

```bash
curl -I https://github.com
```

如果你使用代理，可以参考项目中的：

```text
wsl_vscode_codex_setup_guide.md
```

先开启代理后再推送。

---

## 13. 本项目推荐的一次完整命令示例

假设你的 GitHub 仓库地址是：

```text
https://github.com/你的用户名/leedcode.git
```

完整流程：

```bash
cd /home/jingqinxue/workspace/leedcode

git status

git add .
git commit -m "Update LeetCode notes"

git remote add origin https://github.com/你的用户名/leedcode.git
git push -u origin main
```

如果 `origin` 已经存在，则把 `git remote add` 换成：

```bash
git remote set-url origin https://github.com/你的用户名/leedcode.git
```

