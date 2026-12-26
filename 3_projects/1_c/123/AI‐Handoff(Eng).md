AI Handoff 将你在其他 AI 编码工具（Claude Code、Codex、Gemini）中进行的对话导入到 Cline<sup>SR</sup>。当 token 过期或你只是想切换工具时，可以保留正在进行的工作，并延续已积累的上下文。VS Code 扩展和 CLI 均支持此功能。

> [!NOTE]
> - **工作区范围的导入** - 只导入在当前打开的工作区中进行的对话
> - **可选范围** - 全部会话 / 仅自上次 handoff 以来的会话 / 仅最近一次会话
> - **保留对话结构** - 按原始轮次重放（Multi Turn），或将全部内容压缩为单轮（Single Turn）
> - **回退（Revert）** - 一步移除已导入的会话

---

> [!IMPORTANT]
> 本文档中标记为 <kbd>📸 CAPTURE</kbd> 的项目表示**需要截图的位置**。发布到 wiki 之前，请截取屏幕并将标记替换为图片。

---

## 前置条件

### 1. 安装 ai-handoff 工具

AI Handoff 使用发布到内部 npm registry 的 `ai-handoff` CLI 工具。必须先安装该工具才能使用 Handoff 功能。

> [!WARNING]
> **需要 0.1.33 或更高版本。** 更早的版本会忽略 Multi Turn 模式下的工作区过滤器，因此**其他项目的对话会被静默混入**。如果安装了旧版本，Cline<sup>SR</sup> 将拒绝运行。

安装方法见下文各工具的使用章节。如需手动安装：

```bash
npm config set prefix "$HOME/.npm-global"
export PATH="$HOME/.npm-global/bin:$PATH"
npm install -g @coding-assistant/ai-handoff \
  --registry=https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/
```

验证安装：

```bash
ai-handoff --version
```

### 2. 确认存在可导入的对话

`ai-handoff` 读取的是**每个工具在本地存储的会话文件**。要导入的对话必须是在当前工作区中进行的。具体存储位置请参见 [AI Handoff Tool](../wiki/AI-Handoff-Tool(Eng)) 页面。

---

## 在 VS Code 中使用

### 步骤 1. 打开设置界面

在 Cline<sup>SR</sup> 设置中，进入 **SR Feature** 部分下的 **AI Handoff** 分组。

![install](images/handoff/Handoff_1.png)

### 步骤 2. 检查工具安装状态

如果工具未安装，会显示 **Install Handoff Tool** 按钮。点击它会打开终端并执行安装。

![Uninstall](images/handoff/Handoff_2.png)

安装完成后会显示版本号，如果有更新的版本还会显示更新提示。

### 步骤 3. 选择工具和范围

勾选要从中导入的工具，并为每个工具选择范围。

| 范围 | 说明 |
|-------|-------------|
| **All** | 该工具为此工作区存储的所有会话 |
| **Latest** | 仅**自上次 handoff 以来创建**的会话（增量） |
| **Last One** | 仅最近一次会话 |

![dropdown](images/handoff/Handoff_3.png)

> [!TIP]
> **Latest** 是一种增量模式，会跳过已导入的会话。进度标记存储在工作区根目录创建的 `*_History_Handoff.md` 文件内，且该标记**在 VS Code 和 CLI 之间共享**。

### 步骤 4. 选择 Inject Mode

| 模式 | 行为 | 适用场景 |
|------|----------|-------------|
| **Multi Turn**（默认） | 还原原始的多轮对话结构 | 希望按原样查看对话流程时 |
| **Single Turn** | 将整个对话压缩为一轮 | 只需要快速延续上下文时 |

### 步骤 5. 执行 handoff

点击 **Handoff** 按钮。每个选中的工具会按顺序处理，完成后会在各工具下方显示上次运行时间。

![Complete](images/handoff/Handoff_4.png)

### 步骤 6. 查看导入的会话

打开 **History** 标签页即可浏览并打开导入的会话。标题遵循 `[claude-code][S1][原对话的第一条消息...]` 的格式。

![history](images/handoff/Handoff_5.png)

### 回退（Revert）

**Revert** 按钮只有在执行过至少一次 handoff 后才会出现。

> [!CAUTION]
> Revert 会删除**所有工作区**中已导入的会话，而不仅仅是当前工作区。

---

## 在 CLI 中使用

CLI 提供两种方式：**子命令**和 **TUI 斜杠命令**。两者共享相同的设置。

### 子命令

#### 步骤 1. 检查状态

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

如需脚本化使用，可添加 `--json`。

```bash
cline handoff status --json
```

```json
{"installed":true,"version":"0.1.33","latestVersion":"0.1.33",
 "updateAvailable":false,"minimumVersion":"0.1.33","meetsMinimum":true}
```

#### 步骤 2. 安装工具

```bash
cline handoff install
```

该命令会将 npm 全局前缀设置到你的主目录下，并从内部 registry 安装。升级时使用相同命令。

#### 步骤 3. 导入

```bash
# All Claude Code conversations for this workspace, as Multi Turn
cline handoff run --from claude-code --scope all

# Several tools at once
cline handoff run --from claude-code,codex --scope latest

# Only the most recent one, as Single Turn
cline handoff run --from gemini --scope latest-session --inject-mode single
```

| 选项 | 取值 | 默认值 |
|--------|--------|---------|
| `--from` | `claude-code`、`codex`、`gemini`（逗号分隔） | 保存的设置 |
| `--scope` | `all`、`latest`、`latest-session` | 保存的设置 |
| `--inject-mode` | `single`、`multi` | `multi` |
| `-c, --cwd` | 工作目录 | 当前目录 |
| `--json` | 以 JSON 格式输出结果 | - |

输出示例：

```
  + Claude Code 3 sessions
  - Codex        no history for this workspace

Imported sessions are available in cline history.
```

![execute](images/handoff/Handoff_7.png)

> [!NOTE]
> 某个工具在此工作区没有历史记录时会被视为**跳过而非失败**，退出码保持为 0。

#### 步骤 4. 验证

```bash
cline history
```

#### 回退（Revert）

```bash
cline handoff revert --yes
```

不带 `--yes` 时，命令会打印警告并停止。

```
Reverted 3 imported sessions.
```

### TUI 斜杠命令

在 TUI 中输入 `/handoff`，或从命令面板中选择 **AI Handoff**（<kbd>Opt</kbd>+<kbd>I</kbd>）。

![tui](images/handoff/Handoff_8.png)

| 按键 | 操作 |
|-----|--------|
| <kbd>↑</kbd> <kbd>↓</kbd> | 在行之间移动 |
| <kbd>Space</kbd> | 切换工具的开/关，切换 Inject Mode |
| <kbd>←</kbd> <kbd>→</kbd> | 更改范围 |
| <kbd>r</kbd> | 执行 handoff |
| <kbd>x</kbd> | 回退（再次按下以确认） |
| <kbd>Esc</kbd> | 关闭 |

![revert](images/handoff/Handoff_9.png)

---

## 故障排除

### "ai-handoff is not installed"

工具未安装，或不在你的 `PATH` 中。

```bash
cline handoff install     # 或 VS Code 中的 Install Handoff Tool 按钮
```

如果安装后仍出现相同提示，说明安装位置不在你的 `PATH` 中。打开一个新的 shell，或检查以下内容。

```bash
echo $PATH | tr ':' '\n' | grep npm-global
ls ~/.npm-global/bin/ai-handoff
```

### "Multi Turn requires ai-handoff >= 0.1.33"

安装的工具版本过旧。这是有意阻止的，因为**在这种状态下运行 Multi Turn 会混入其他工作区的对话**。

```bash
cline handoff install     # 升级
```

如果暂时无法升级，请改用 Single Turn —— 它的工作区过滤器即使在旧版本上也能正常工作。

### 提示没有可导入的会话

```
- Claude Code   no history for this workspace
```

`ai-handoff` 根据**会话中记录的项目路径**来选择会话。如果你是在其他目录下运行另一个工具的，将无法匹配到任何内容。你可以检查存在哪些路径：

```bash
ai-handoff --list
```

如果列出的路径与当前工作区不同，说明那些对话属于其他位置，无法在这里导入。

### 会话没有出现在 History 中

`ai-handoff` 始终注入到 `~/.cline-sr/data/sessions`。如果你通过 `--data-dir`、`CLINE_DIR` 等方式重定向了会话存储，注入目标与读取位置将不一致。CLI 会对此发出警告：

```
Warning: ai-handoff always writes to /home/<user>/.cline-sr/data/sessions,
but this session store is <a different path>.
```

### 已回退，但会话仍在 History 中

`ai-handoff` 中的 Revert 是两步操作 —— **先删除会话目录，再删除会话数据库记录** —— 当其他 Cline 进程持有 SQLite 写锁时，第二步可能失败。即便如此，工具本身仍会正常退出。

CLI 已考虑到这一点：回退后会通过 SDK 扫描残留的会话，并在仍有残留时告知你。

```
N imported session(s) could not be removed. Close other Cline windows and retry.
```

如果看到此消息，请关闭其他 Cline 窗口（VS Code、另一终端中的 TUI）后重试。

### 屏幕显示乱码

如果在 TUI 中打开历史会话时文本错乱或列错位，可能是终端配置问题。

```bash
echo $TERM                        # 检查该值
TERM=xterm-256color cline         # 设置后运行
```

这与 AI Handoff 无关，在包含大量 CJK 文本的会话中最为明显。

---

## 内部工作原理

按下 Handoff 按钮会按顺序执行以下步骤。

```
1) Export     : ai-handoff --from <tool> <range> --workspace <workspace> -o <file>.md
2) gitignore  : add the generated *_History_Handoff.md to .gitignore
3) Inject     : ai-handoff --replay-session cline-sr --handoff <file>.md --workspace <workspace> --yes
4) Record     : save the last run time per tool
```

- 步骤 2 中创建的文件位于**工作区根目录**：`Claude_History_Handoff.md`、`Codex_History_Handoff.md`、`Gemini_History_Handoff.md`
- 这些文件以 HTML 注释的形式携带**增量导出水印**。由于 VS Code 和 CLI 写入的是相同的文件，`Latest` 范围的参考基准会自动共享。
- 步骤 3 中，`--replay-session` 对应 Multi Turn，`--inject-session` 对应 Single Turn。
- 如果某个工具失败，其余工具仍会继续运行。

两个应用的设置存储在不同的位置。

| 应用 | 位置 |
|-----|----------|
| VS Code | 扩展全局状态 |
| CLI | `~/.cline-sr/data/settings/global-settings.json` 中的 `aiHandoff` |

> [!NOTE]
> 各应用的设置相互独立，但**上述水印基于工作区文件，因此是共享的**。如果你在 VS Code 中用 `Latest` 导入，然后又在 CLI 中运行 `Latest`，已导入的会话将被跳过。

---

## 另请参阅

- [AI Handoff Tool](../wiki/AI-Handoff-Tool(Eng)) — `ai-handoff` 工具本身的结构和选项
