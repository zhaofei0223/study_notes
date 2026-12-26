该功能用于把在其他 AI 编码工具（Claude Code、Codex、Gemini）中正在进行的对话迁移到 Cline<sup>SR</sup>。即使因 Token 过期等原因无法继续使用原工具，也可以保留正在开发的任务内容，并利用此前积累的上下文继续工作。VS Code Extension 和 CLI 两端均可使用。

> [!NOTE]
> - **按工作区（Workspace）导入** - 只挑选在当前打开的工作区中进行的对话导入
> - **选择导入范围** - 可选择全部 / 最后一次 Handoff 之后 / 最近 1 个
> - **保留对话结构** - 既可原样重现多个回合（Multi Turn），也可压缩为单个摘要回合（Single Turn）
> - **撤销** - 一次性移除已导入的会话

---

## 事先准备

### 1. 安装 ai-handoff 工具

AI Handoff 使用发布在内部 npm registry 上的 `ai-handoff` CLI 工具。使用 Handoff 功能前需要预先安装该工具。

> [!WARNING]
> 需要 **0.1.33 及以上**版本。旧版本在 Multi Turn 模式下会忽略工作区过滤器，导致**其他项目的对话被悄悄混入。** 如果使用低版本工具，将无法在 Cline<sup>SR</sup> 内运行。

各工具的使用说明中已介绍安装方法。如需手动安装：

```bash
npm config set prefix "$HOME/.npm-global"
export PATH="$HOME/.npm-global/bin:$PATH"
npm install -g @coding-assistant/ai-handoff \
  --registry=https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/
```

确认安装：

```bash
ai-handoff --version
```

### 2. 确认是否存在要导入的对话

`ai-handoff` 读取的是**各工具在本地保存的会话文件**。要导入的对话必须是在当前工作区中进行的。详细保存位置请参考 [AI Handoff 工具](../wiki/AI-Handoff-Tool) 文档。

---

## 在 VS Code 中使用

### 第 1 步. 打开设置界面

进入 Cline<sup>SR</sup> 设置中 **SR Feature** 区段的 **AI Handoff** 分组。

![install](images/handoff/Handoff_1.png)

### 第 2 步. 确认工具安装状态

如果工具尚未安装，会显示 **Install Handoff Tool** 按钮。点击后打开终端并开始安装。

![Uninstall](images/handoff/Handoff_2.png)

安装完成后会显示版本号；如有新版本，还会同时显示更新提示。

### 第 3 步. 选择要导入的工具和范围

勾选要导入的工具，并为每个工具选择范围。

| 范围 | 说明 |
|------|------|
| **All** | 该工具中保存的、属于本工作区的所有会话 |
| **Latest** | 仅限最后一次 Handoff **之后创建的**会话（增量） |
| **Last One** | 最近的 1 个会话 |

![dropdown](images/handoff/Handoff_3.png)

> [!TIP]
> **Latest** 是跳过此前已导入会话的增量模式。"导入到了哪里"这一记录会写入在工作区根目录生成的 `*_History_Handoff.md` 文件，且该记录由 **VS Code 与 CLI 共享**。

### 第 4 步. 选择 Inject Mode

| 模式 | 行为 | 适用场景 |
|------|------|-----------|
| **Multi Turn**（默认） | 原样重现原对话的多回合结构 | 想完整查看对话流程时 |
| **Single Turn** | 将整个对话压缩为一个回合后注入 | 只想快速交接上下文时 |

### 第 5 步. 执行 Handoff

点击 **Handoff** 按钮。会按所选工具依次处理，完成后各工具下方会显示最后一次执行时间。

![Complete](images/handoff/Handoff_4.png)

### 第 6 步. 查看导入的会话

在 **History** 标签页中可以查看并打开导入的会话。标题形如 `[claude-code][S1][原始首条消息...]`。

![history](images/handoff/Handoff_5.png)

### 撤销

**Revert** 按钮在至少执行过一次 Handoff 之后才会出现。

> [!CAUTION]
> Revert 会删除**所有工作区**中导入的会话，而不是只删除当前工作区的。

---

## 在 CLI 中使用

CLI 提供**子命令**和 **TUI 斜杠命令**两种方式。两种方式共享设置。

### 子命令

#### 第 1 步. 确认状态

```bash
cline handoff status
```

```
AI Handoff
  Tool     ai-handoff 0.1.33
  Latest   0.1.33
  Minimum  0.1.33 ok
```

![Status](images/handoff/Handoff_6.png)

在脚本中使用时加上 `--json`。

```bash
cline handoff status --json
```

```json
{"installed":true,"version":"0.1.33","latestVersion":"0.1.33",
 "updateAvailable":false,"minimumVersion":"0.1.33","meetsMinimum":true}
```

#### 第 2 步. 安装工具

```bash
cline handoff install
```

先将 npm 全局 prefix 设置到用户主目录下，再从内部 registry 安装。升级时也使用同一命令。

#### 第 3 步. 导入

```bash
# 将本工作区的 Claude Code 对话全部以 Multi Turn 方式导入
cline handoff run --from claude-code --scope all

# 一次导入多个工具
cline handoff run --from claude-code,codex --scope latest

# 仅最近 1 个，以 Single Turn 方式
cline handoff run --from gemini --scope latest-session --inject-mode single
```

| 选项 | 取值 | 默认值 |
|------|-----|--------|
| `--from` | `claude-code`、`codex`、`gemini`（逗号分隔） | 已保存的设置 |
| `--scope` | `all`、`latest`、`latest-session` | 已保存的设置 |
| `--inject-mode` | `single`、`multi` | `multi` |
| `-c, --cwd` | 工作目录 | 当前目录 |
| `--json` | 以 JSON 输出结果 | - |

执行结果示例：

```
  + Claude Code 3 sessions
  - Codex        no history for this workspace

Imported sessions are available in cline history.
```

![execute](images/handoff/Handoff_7.png)

> [!NOTE]
> 在该工作区中没有历史记录的工具会被处理为**跳过而非报错**，退出码保持为 0。

#### 第 4 步. 确认

```bash
cline history
```

#### 撤销

```bash
cline handoff revert --yes
```

不带 `--yes` 执行时只输出警告并中止。

```
Reverted 3 imported sessions.
```

### TUI 斜杠命令

在 TUI 中输入 `/handoff`，或在命令面板中选择 **AI Handoff**（<kbd>Opt</kbd>+<kbd>I</kbd>）。

![tui](images/handoff/Handoff_8.png)

| 按键 | 行为 |
|----|------|
| <kbd>↑</kbd> <kbd>↓</kbd> | 移动选项 |
| <kbd>Space</kbd> | 启用/禁用工具，切换 Inject Mode |
| <kbd>←</kbd> <kbd>→</kbd> | 更改范围 |
| <kbd>r</kbd> | 执行 Handoff |
| <kbd>x</kbd> | 撤销（再按一次确认） |
| <kbd>Esc</kbd> | 关闭 |

![revert](images/handoff/Handoff_9.png)
---

## 问题排查

### "ai-handoff is not installed"

工具未安装或不在 `PATH` 中。

```bash
cline handoff install     # 或使用 VS Code 的 Install Handoff Tool 按钮
```

如果安装后仍出现同样的提示，说明安装路径不在 `PATH` 中。可打开新 shell，或检查以下内容。

```bash
echo $PATH | tr ':' '\n' | grep npm-global
ls ~/.npm-global/bin/ai-handoff
```

### "Multi Turn requires ai-handoff >= 0.1.33"

安装的工具版本过旧。**在此状态下执行 Multi Turn 会把其他工作区的对话混入**，因此被有意拦截。

```bash
cline handoff install     # 升级
```

如果暂时无法升级，请使用 Single Turn。Single Turn 在旧版本下工作区过滤器也能正常工作。

### 提示没有可导入的会话

```
- Claude Code   no history for this workspace
```

`ai-handoff` 根据**会话中记录的项目路径**筛选目标。如果是在其他目录中运行的工具，则无法匹配。你可以直接查看有哪些路径。

```bash
ai-handoff --list
```

如果列出的路径与当前工作区不同，说明该对话是在那个路径下进行的，无法导入。

### History 中看不到会话

`ai-handoff` 总是注入到 `~/.cline-sr/data/sessions`。如果你通过 `--data-dir` 或 `CLINE_DIR` 等方式迁移了会话存储位置，注入位置和读取位置就会不一致。此时 CLI 会输出警告。

```
Warning: ai-handoff always writes to /home/<user>/.cline-sr/data/sessions,
but this session store is <其他路径>.
```

### Revert 之后 History 中仍然残留

`ai-handoff` 的撤销分两步：**删除会话目录 → 删除会话 DB 行**，其中第二步在其他 Cline 进程占用 SQLite 写锁时可能失败。即使如此，工具本身也会以成功状态退出。

CLI 考虑到这一点，会在撤销后用 SDK 再次清理残留会话，如仍有残留会予以提示。

```
N imported session(s) could not be removed. Close other Cline windows and retry.
```

看到该提示时，请关闭其他 Cline 窗口（VS Code、其他终端中的 TUI）后重新执行。

### 画面显示错乱

在 TUI 中打开历史时如果文字乱码或列错位，可能是终端设置问题。

```bash
echo $TERM                        # 查看值
TERM=xterm-256color cline         # 指定后运行
```

此问题与 AI Handoff 无关，在包含大量韩文/中文的会话中尤其明显。

---

## 内部行为

点击 Handoff 按钮时，内部会按顺序执行以下操作。
```
1) 导出 :  ai-handoff --from <工具> <范围> --workspace <工作区> -o <文件>.md
2) gitignore : 将生成的 *_History_Handoff.md 添加到 .gitignore
3) 注入 : ai-handoff --replay-session cline-sr --handoff <文件>.md --workspace <工作区> --yes
4) 记录 : 保存各工具的最后一次执行时间
```

- 第 2 步生成的文件创建在**工作区根目录**：`Claude_History_Handoff.md`、`Codex_History_Handoff.md`、`Gemini_History_Handoff.md`
- 该文件内以 HTML 注释形式记录**增量导出用的水印（watermark）**。由于 VS Code 和 CLI 写的是同一个文件，`Latest` 范围的基准点会自动共享。
- 第 3 步中 `--replay-session` 对应 Multi Turn，`--inject-session` 对应 Single Turn。
- 即使某个工具失败，其余工具仍会继续处理。

设置的保存位置因应用而异。

| 应用 | 位置 |
|----|------|
| VS Code | Extension 全局状态 |
| CLI | `~/.cline-sr/data/settings/global-settings.json` 中的 `aiHandoff` |

> [!NOTE]
> 设置虽然按应用独立，但如上所述**水印基于工作区文件，因此是共享的**。在 VS Code 中以 `Latest` 导入后，再在 CLI 中以 `Latest` 执行时，已导入的会话会被跳过。

---

## 参考

- [AI Handoff 工具](../wiki/AI-Handoff-Tool) — `ai-handoff` 工具本身的结构与选项
