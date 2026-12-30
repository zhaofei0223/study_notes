`ai-handoff` 是一个 CLI 工具，用于将 AI 编码工具的会话**导出**为独立于任何工具内部格式的 markdown（`HANDOFF.md`），并将其**注入**到另一个工具的会话存储中。Cline<sup>SR</sup> 的 [AI Handoff 功能](../wiki/AI-Handoff(Eng)) 底层调用的就是这个工具。

> [!NOTE]
> - **仅限本地** - 默认模式不使用网络。无需 API key
> - **无运行时依赖** - 只需要 Node.js >= 18
> - **双向** - 同时支持导出和注入/重放
> - **基于适配器** - 新增一个工具只需添加一个适配器模块

包：`@coding-assistant/ai-handoff`（发布到内部 registry）

---

## 架构

```
session file(s) ──> adapter ──> IR (tool-neutral) ──> renderer ──> HANDOFF.md
                                                     └─ optional LLM summary
```

每个适配器只理解**单一工具的存储格式**，并将其转换为共享的中间表示（IR）。渲染器只认识 IR，因此随着工具的添加无需改动。

源码结构：

| 文件 | 作用 |
|------|------|
| `cli.mjs` | 入口。参数解析、模式分发、注入/回退 |
| `claude-code.mjs` `codex.mjs` `gemini.mjs` `cline.mjs` `cline-sr.mjs` | 各工具的适配器（会话发现 + 解析） |
| `ir.mjs` | 中间表示定义 |
| `render.mjs` | IR → markdown 渲染 |
| `synthetic.mjs` | 构建用于注入的合成会话 |
| `summarize.mjs` | `--summarize` LLM 摘要 |
| `utils/extract-chat.mjs` | 从 HANDOFF.md 重新提取对话 |

---

## 支持的工具与会话位置

| 工具 | 位置 |
|------|----------|
| Claude Code | `~/.claude/projects/<encoded-path>/<session-id>.jsonl` |
| Codex CLI | `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`（遵循 `CODEX_HOME`） |
| Cline | `<VS Code globalStorage>/saoudrizwan.claude-dev/tasks/<id>/api_conversation_history.json` |
| Cline<sup>SR</sup> | `~/.cline-sr/data/sessions/<id>/<id>.messages.json`（遵循 `CLINE_SR_HOME`） |
| Gemini | Gemini CLI：`~/.gemini/tmp/<project>/chats/*.jsonl`、`~/.gemini/sessions/*.jsonl`<br>Gemini Code Assist：VS Code `User/globalStorage/state.vscdb`（在 Remote 环境中回退到日志文件） |

查看当前检测到的会话：

```bash
ai-handoff --list
```


## 基本用法

### 导出

```bash
# The single most recent session (tool auto-detected)
ai-handoff -o HANDOFF.md

# A specific tool, the newest five
ai-handoff --from codex --sessions 5 -o HANDOFF.md

# A specific tool, everything
ai-handoff --from codex --all -o HANDOFF.md

# Only what was created since the last export (incremental)
ai-handoff --from codex --all-latest -o HANDOFF.md

# Only sessions from a specific workspace
ai-handoff --from claude-code --all --workspace /path/to/project -o HANDOFF.md
```

##### AI Handoff List 结果
![List](images/handoff/handoff_list.png)

使用 `--sessions <n>` 或 `--all` 时，结果仍是**单个 markdown 文件**，但在内部会话被拆分为 `S1`、`S2`、...（最新的在前）。

### 注入

```bash
# Single Turn: compress the conversation into one turn
ai-handoff --inject-session cline-sr --handoff HANDOFF.md --yes

# Multi Turn: reproduce the original turn structure
ai-handoff --replay-session cline-sr --handoff HANDOFF.md --yes

# Inject only the sessions belonging to one workspace
ai-handoff --replay-session cline-sr --handoff HANDOFF.md --workspace /path/to/project --yes
```

> [!TIP]
> 先用 `--dry-run` 查看会创建哪些文件。不带 `--yes` 时，工具拒绝写入。

### 回退

```bash
ai-handoff --revert cline-sr --dry-run   # preview first
ai-handoff --revert cline-sr --yes       # actually delete
```

![revert image](images/handoff/handoff_revert.png)

---

## 关键选项

| 选项 | 说明 |
|--------|-------------|
| `--from <tool>` | 源工具：`claude-code`、`codex`、`cline`、`cline-sr`、`gemini` |
| `--session <path>` | 指定特定会话文件（覆盖 `--from` 的检测） |
| `-o, --output <file>` | 输出文件（省略时输出到 stdout） |
| `--sessions <n>` | 合并最新的 N 个会话（默认 1） |
| `--all` | 合并所有检测到的会话 |
| `--all-latest` | 类似 `--all`，但只包含自上次导出以来创建的内容（需要 `-o`） |
| `--workspace <path>` | 仅限项目路径匹配的会话（导出 / 注入 / 重放） |
| `--inject-session <tool>` | 将合成会话写入目标工具的存储 |
| `--replay-session <tool>` | 写入多个轮次，保留对话结构 |
| `--revert <tool>` | 删除注入到该工具的所有会话 |
| `--dry-run` | 仅显示目标而不写入 |
| `--yes` | 确认写入操作 |
| `--summarize` | 在开头附加 LLM 摘要（需要 `ANTHROPIC_API_KEY`） |
| `--max-turns <n>` | 包含的对话轮次数（默认 500） |
| `--list` | 打印检测到的会话并退出 |

完整列表请运行 `ai-handoff --help`。

---

## 理解核心行为

### 工作区过滤器

`--workspace` 与**会话中记录的项目路径**进行比较 —— 不是当前工作目录，而是对话发生时记录的路径。

> [!WARNING]
> **0.1.33 以下版本中，`--replay-session` 会静默忽略此选项。** 没有错误也没有警告，所有工作区的会话都会被注入。Cline<sup>SR</sup> 的 Multi Turn 要求此版本。

应用顺序也很重要。过滤器**先**应用，`--sessions <n>` 在其后 —— 因此 `--sessions 1 --workspace X` 的含义不是"整体最新的会话，如果它属于 X"，而是**"X 内最新的会话"**。

当没有任何匹配时，以退出码 1 退出并列出可用的路径。

```
No sessions in HANDOFF.md match --workspace /path/to/other.
Available project paths:
  /home/user/project-a
```

### 增量导出水印

`--all-latest` 会在输出文件内以隐藏 HTML 注释的形式记录"已导出到此处"。

```html
<!-- ai-handoff-state: {"v":1,"exported":["<session-id>", ...]} -->
```

- 该标记插入在 `# Handoff` 标题之后，在渲染后的 markdown 中不可见
- **`--all` 也会更新水印**（记录它导出的全部内容）
- **`--sessions <n>` 不留下水印**

因此复用同一个输出文件会累积增量。删除文件也会移除参考基准。

### 不重复导出自己的输出

重新导出已注入的会话会让上下文无限增长。`ai-handoff` 通过两层机制防止这种情况。

1. **标记** — `source: "ai-handoff"`（Cline / Cline<sup>SR</sup> 元数据，Claude Code / Gemini 开头记录）或 `ai_handoff_imported`（Codex `session_meta`）
2. **生成文本比对** — 对于标记出现之前写入的会话，将第一个用户轮次和第一个助手轮次与工具生成的文本进行比对

第 2 层**只检查前两个轮次**是有意为之。重放会话的正文引用了构建它所用的会话的合成文本，如果搜索整个文件会错误地过滤掉真正的会话。

通过 `--session <path>` 显式指定的文件永远不会被过滤。

### Cline<sup>SR</sup> 注入的两个阶段

注入到 `cline-sr` 会写入两个位置。

1. **会话目录** — `~/.cline-sr/data/sessions/<id>/` 下的 `.json` 和 `.messages.json`
2. **会话索引** — `~/.cline-sr/data/db/sessions.db` 中的一行

History 列表基于 **DB 记录**构建，对话正文随后从文件中读取。这就是为什么只处理两者之一会出现看似矛盾的现象。

> [!WARNING]
> Revert 按**删除目录 → 删除 DB 记录**的顺序执行，当其他进程持有 SQLite 写锁时第二步会失败。即便如此，工具仍以**退出码 0** 退出，只在 stderr 留下警告。
> ```
> Warning: Failed to remove sessions from sessions.db: ...
> ```
> 结果可能是 History 中仍有条目而文件已被删除。Cline<sup>SR</sup> CLI 会检测这种情况，并通过 SDK 清理残留会话。

---

## 注意事项

> [!CAUTION]
> - **这些会话格式是非官方且随版本变化的。** 尤其 Codex 在各版本间改变了行格式。适配器采用防御性写法，会跳过无法识别的内容，但工具更新仍可能导致提取失败。请验证输出结果
> - **Gemini Code Assist** 将 IDE 对话存储在 VS Code 的 `state.vscdb` 中。读取它需要 Node.js 22.5+（`node:sqlite`）。当 Remote shell 无法访问 UI 侧的数据库时，该工具会从 JSON-RPC 日志重建对话线程。对于非标准 profile，请设置 `GEMINI_CODE_ASSIST_DB` / `GEMINI_CODE_ASSIST_LOGS`
> - **Gemini Code Assist 最多保留最近 20 个对话线程，且每个线程最多保留最后 20 条内容。** 扩展已丢弃的内容无法恢复
> - `--target` 选项**对 `cline-sr` 已弃用**。它会被接受但被忽略；所有环境都解析到 `~/.cline-sr/data/sessions`

---

## 故障排除

### 第一次运行失败但第二次成功

这种情况发生在模块被引用但未包含在包中的时候。请检查 `package.json` 中的 `files` 列表。

```bash
node -e "console.log(require('./package.json').files)"
```

可靠的复现方式是**从打包后的 tarball 运行**，而不是从代码检出目录运行。

```bash
npm pack && npm i -g ./coding-assistant-ai-handoff-*.tgz && ai-handoff --version
```

### 传入了 `--workspace` 但没有发生过滤

请检查版本。0.1.33 以下版本中，`--replay-session` 会忽略此选项。

```bash
ai-handoff --version
```

`--list` 不遵循 `--workspace`，因此不能用它来验证过滤器。请改为运行一次实际的导出（用 `--dry-run` 或输出到临时文件），并读取 stderr 上打印的匹配结果。

```
--workspace /path/to/project: 20 of 58 detected sessions:
```

### 注入后 History 中没有显示任何内容

如果缺少 `sessions.db`，工具会提示你。

```
no sessions.db at <path> (launch Cline SR once); sessions cannot be deleted from the History view
```

请先启动一次 Cline<sup>SR</sup> 以创建数据库，然后重新注入。

### 已回退，但 History 中仍有条目

参见上文 **"Cline SR 注入的两个阶段"** 章节。关闭所有其他 Cline 进程（VS Code、另一终端中的 TUI）后重试，可解决大多数情况。

查看哪个进程占用了数据库：

```bash
lsof ~/.cline-sr/data/db/sessions.db
```

---

## 另请参阅

- [AI Handoff](../wiki/AI-Handoff(Eng)) — 如何在 VS Code 和 CLI 中使用该功能
