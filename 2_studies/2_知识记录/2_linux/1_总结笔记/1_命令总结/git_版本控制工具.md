Git 是一款开源的分布式版本控制系统，由 Linux 之父 Linus Torvalds{id="entity_1"} 于 2005 年为管理 Linux 内核开发而设计，用来替代当时收回授权的 BitKeeper。

🧠 核心概念

1. 分布式架构：每个开发者本地都有完整的代码仓库，不依赖中央服务器就能提交、分支、回滚，比 SVN 这类集中式系统更灵活、容错性更强。
2. 三个核心区域：工作区（你编辑文件的目录）、暂存区（git add 后的缓冲区）、本地仓库（git commit 后的版本数据库）。
3. 远程仓库：托管在网络上的仓库（如 GitHub、Gitee），通过 git push / git pull 同步代码，支持多人协作。

📥 Linux 安装 Git

不同发行版用对应的包管理器，一条命令搞定：

- Debian/Ubuntu 系：`sudo apt update && sudo apt install git -y`
- CentOS/RHEL 系：`sudo yum install git -y`（CentOS 7 及以下）或 `sudo dnf install git -y`（CentOS 8+）
- Arch 系：`sudo pacman -S git`

装完验证：`git --version`，能看到版本号就说明成功。

⚙️ 首次配置

装好后先告诉 Git 你是谁，否则 commit 会报错：

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

`--global` 表示全局生效，作用于当前用户。查看配置用 `git config --list`。

🔄 日常核心命令

三板斧——add、commit、push，是每天最常用的流程：

```bash
git init                          初始化仓库
git add.                         把修改添加到暂存区
git commit -m "提交说明"          提交到本地仓库
git push origin master            推送到远程仓库
```

其他高频命令：

- `git status`：查看当前状态，红色是工作区有改动，绿色是已暂存
- `git log`：查看提交历史，`--oneline` 参数精简显示
- `git diff`：查看具体改了什么内容
- `git clone <仓库地址>`：克隆远程仓库到本地
- `git pull`：拉取远程最新代码并合并到当前分支

🌿 分支管理

分支是 Git 最强大的特性之一，让你并行开发互不干扰：

```bash
git branch              查看所有分支
git checkout -b feature 创建并切换到新分支
git switch feature      切换分支
git merge feature       合并分支到当前分支
git branch -d feature   删除分支
```

团队中一般用 master/main 作为主分支，开发人员在功能分支上开发，完成后合并回主分支。

⚠️ 常见坑与建议

1. git add. 要谨慎：在多人协作项目里可能误提交临时文件、日志甚至密钥。建议先看 `git status` 再决定 add 什么，用 `.gitignore` 文件提前过滤不需要的文件。
2. merge 与 rebase 的选择：merge 保留分支分叉的真实轨迹，适合团队评审分支；rebase 让历史呈直线，适合个人短周期分支准备合入主干。不要对共享分支执行 rebase，会产生新哈希导致他人历史错位。
3. fetch 与 pull 的区别：pull 是 fetch + merge 的组合。fetch 只下载远程更新但不改动工作区，pull 直接合并。在共享分支上先 fetch 再 diff 确认差异，更稳妥。
4. 冲突处理：多人改同一文件同一位置会冲突，文件里出现 `<<<<<<< HEAD` 和 `>>>>>>>` 标记。手动保留需要的内容，删掉标记，再 `git add` 和 `git commit` 完成合并。

🔗 远程协作

配置 SSH 密钥可实现免密推送，一劳永逸：

```bash
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"
cat ~/.ssh/id_rsa.pub   复制公钥到 GitHub/Gitee 的 SSH 设置里
ssh -T git@gitee.com    验证是否配置成功
```

若只在几个人之间私有协作，一台 SSH 服务器加裸仓库就足够了，不需要更复杂的配置。
