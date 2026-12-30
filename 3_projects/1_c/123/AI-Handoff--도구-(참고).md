`ai-handoff` 是一个 CLI 工具，可将 AI 编码工具的会话**导出为与工具内部结构无关的 Markdown（`HANDOFF.md`）**，并将其**注入**到其他工具的会话存储中。Cline<sup>SR</sup> 的 [AI Handoff 功能](../wiki/AI-Handoff)在内部调用的就是此工具。

> [!NOTE]
> - **仅本地运行** - 默认模式不使用网络，也不需要 API 密钥
> - **无运行时依赖** - 只要有 Node.js >= 18 即可运行
> - **双向** - 同时支持导出（export）和注入（inject/replay）
> - **适配器结构** - 新增一个工具只需添加一个适配器模块

包名：`@coding-assistant/ai-handoff`（发布于内部 registry）

---

## 工作结构

```
会话文件 ──> 适配器 ──> IR（工具中立） ──> 渲染器 ──> HANDOFF.md
                                        └─ 可选的 LLM 摘要
```

每个适配器只理解**一种工具的存储格式**，并将其转换为通用中间表示（IR）。渲染器只认识 IR，因此即使工具增多，渲染器也无需改动。

源码组成：

| 文件 | 职责 |
|------|------|
| `cli.mjs` | 入口。参数解析、模式分支、注入/撤销 |
| `claude-code.mjs` `codex.mjs` `gemini.mjs` `cline.mjs` `cline-sr.mjs` | 各工具的适配器（会话查找 + 解析） |
| `ir.mjs` | 中间表示定义 |
| `render.mjs` | IR → Markdown 渲染 |
| `synthetic.mjs` | 生成用于注入的合成会话 |
| `summarize.mjs` | `--summarize` LLM 摘要 |
| `utils/extract-chat.mjs` | 从 HANDOFF.md 重新提取对话 |

---

## 支持的工具与会话保存位置

| 工具 | 位置 |
|------|------|
| Claude Code | `~/.claude/projects/<encoded-path>/<session-id>.jsonl` |
| Codex CLI | `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`（反映 `CODEX_HOME`） |
| Cline | `<VS Code globalStorage>/saoudrizwan.claude-dev/tasks/<id>/api_conversation_history.json` |
| Cline<sup>SR</sup> | `~/.cline-sr/data/sessions/<id>/<id>.messages.json`（反映 `CLINE_SR_HOME`） |
| Gemini | Gemini CLI：`~/.gemini/tmp/<project>/chats/*.jsonl`、`~/.gemini/sessions/*.jsonl`<br>Gemini Code Assist：VS Code `User/globalStorage/state.vscdb`（Remote 环境下以日志文件替代） |

要查看当前检测到的会话：

```bash
ai-handoff --list
---

## 基本用法

### 导出（Export）

```bash
# 最近的 1 个会话（自动检测工具）
ai-handoff -o HANDOFF.md

# 指定工具，最近 5 个
ai-handoff --from codex --sessions 5 -o HANDOFF.md

# 指定工具，全部
ai-handoff --from codex --all -o HANDOFF.md

# 仅导出最后一次导出之后生成的会话（增量）
ai-handoff --from codex --all-latest -o HANDOFF.md

# 仅指定工作区的会话
ai-handoff --from claude-code --all --workspace /path/to/project -o HANDOFF.md
```

##### AI Handoff List 结果
![List](images/handoff/handoff_list.png)


使用 `--sessions <n>` 或 `--all` 时，结果虽然是**一个 Markdown 文件**，但内部会以 `S1`、`S2`... 区分会话（按最新顺序）。



### 注入（Inject）

```bash
# Single Turn: 将对话压缩为一个回合后注入
ai-handoff --inject-session cline-sr --handoff HANDOFF.md --yes

# Multi Turn: 重现原对话的回合结构
ai-handoff --replay-session cline-sr --handoff HANDOFF.md --yes

# 仅注入指定工作区的会话
ai-handoff --replay-session cline-sr --handoff HANDOFF.md --workspace /path/to/project --yes
```

> [!TIP]
> 写入前可先用 `--dry-run` 确认将生成哪些文件。不带 `--yes` 执行时工具会拒绝操作。

### 撤销（Revert）

```bash
ai-handoff --revert cline-sr --dry-run   # 先确认
ai-handoff --revert cline-sr --yes       # 实际删除
```

![revert image](images/handoff/handoff_revert.png)
---

## 主要选项

| 选项 | 说明 |
|------|------|
| `--from <tool>` | 源工具：`claude-code`、`codex`、`cline`、`cline-sr`、`gemini` |
| `--session <path>` | 直接指定会话文件（优先于 `--from` 检测） |
| `-o, --output <file>` | 输出文件（未指定时输出到 stdout） |
| `--sessions <n>` | 合并输出最新 N 个（默认 1） |
| `--all` | 合并输出所有检测到的会话 |
| `--all-latest` | 同 `--all`，但仅限最后一次导出之后生成的会话（必须 `-o`） |
| `--workspace <path>` | 仅限项目路径匹配的会话（export / inject / replay） |
| `--inject-session <tool>` | 将合成会话写入目标工具的存储 |
| `--replay-session <tool>` | 在保持对话结构的情况下以多个回合写入 |
| `--revert <tool>` | 删除注入到该工具的全部会话 |
| `--dry-run` | 不实际写入，仅显示目标 |
| `--yes` | 确认写入操作 |
| `--summarize` | 在顶部添加 LLM 摘要（需要 `ANTHROPIC_API_KEY`） |
| `--max-turns <n>` | 包含的对话回合数（默认 500） |
| `--list` | 输出检测到的会话列表后退出 |

完整列表可通过 `ai-handoff --help` 查看。

---

## 理解核心行为

### 工作区过滤器

`--workspace` 与**会话中记录的项目路径**进行比较。比较的不是运行时所在目录（cwd），而是该对话进行时记录的路径。

> [!WARNING]
> **低于 0.1.33 时，`--replay-session` 会静默忽略该选项。** 不会报错也不会警告，所有工作区的会话都会被注入。Cline<sup>SR</sup> 在使用 Multi Turn 时要求此版本。

应用顺序也有意义。过滤器**先**生效，之后才应用 `--sessions <n>`，因此 `--sessions 1 --workspace X` 的含义不是"全部会话中最新的 1 个恰好属于 X"，而是**"X 之中最新的 1 个"**。

如果没有匹配的会话，将以退出码 1 结束并给出可用的路径。

```
No sessions in HANDOFF.md match --workspace /path/to/other.
Available project paths:
  /home/user/project-a
```

### 增量导出水印

`--all-latest` 会在输出文件内以隐藏的 HTML 注释记录"已导出到这里"。

```html
<!-- ai-handoff-state: {"v":1,"exported":["<session-id>", ...]} -->
```

- 该标记插入在 `# Handoff` 标题之后，在渲染后的 Markdown 中不可见
- **`--all` 也会更新水印**（记录全部已导出内容）
- **`--sessions <n>` 不会留下水印**

因此，持续使用同一个输出文件时增量会不断累积。删除文件后基准点也会消失。

### 不重复导出自身

如果将注入的会话再次导出，上下文会无限膨胀。`ai-handoff` 通过两个层面防止这一点。

1. **标记** — `source: "ai-handoff"`（Cline / Cline<sup>SR</sup> 元数据、Claude Code / Gemini 首条记录）或 `ai_handoff_imported`（Codex `session_meta`）
2. **生成文本比对** — 针对标记引入之前创建的会话，将首个用户回合和首个助手回合与工具生成的固定语句进行比对

第 2 步**只检查最初两个回合**是有意为之。重放会话的正文会引用原会话的合成语句，如果搜索整个文件，连真正的会话也会被误过滤。

通过 `--session <path>` 直接指定的文件不做过滤。


### Cline<sup>SR</sup> 注入的两个步骤

使用 `cline-sr` 注入时会写入两处。

1. **会话目录** — `~/.cline-sr/data/sessions/<id>/` 下的 `.json` 与 `.messages.json`
2. **会话索引** — `~/.cline-sr/data/db/sessions.db` 中的行

History 列表基于 **DB 行**生成，对话正文之后再从文件读取。因此如果只处理了其中一处，症状就会显得不一致。

> [!WARNING]
> 撤销的顺序是**删除目录 → 删除 DB 行**，其中第二步在其他进程占用 SQLite 写锁时会失败。即使如此，工具仍以**退出码 0** 结束，只在 stderr 留下警告。
> ```
> Warning: Failed to remove sessions from sessions.db: ...
> ```
> 结果可能出现文件已删除但 History 条目仍残留的情况。Cline<sup>SR</sup> CLI 会检测这种情况，并用 SDK 重新清理残留会话。

---

## 限制事项

> [!CAUTION]
> - **会话格式是非官方的，且会随版本变化。** 尤其是 Codex 有过每次发布都更改行格式的先例。适配器以防御性方式编写，会跳过无法识别的部分，但工具更新仍可能导致提取失败。请检查结果
> - **Gemini Code Assist** 将 IDE 聊天保存在 VS Code `state.vscdb` 中。读取需要 Node.js 22.5+（`node:sqlite`）。在 Remote 环境下无法访问 UI 侧 DB 时，会改用 JSON-RPC 日志重建。非标准配置文件可通过 `GEMINI_CODE_ASSIST_DB` / `GEMINI_CODE_ASSIST_LOGS` 指定
> - **Gemini Code Assist 仅保留最近 20 个线程、每线程最近 20 条条目。** 已被丢弃的历史无法恢复
> - `--target` 选项在 `cline-sr` 中**已废弃**。仍接受该参数但会被忽略，所有环境都解析为 `~/.cline-sr/data/sessions`

---

## 问题排查

### 第一次运行失败、第二次成功

这是引用了未包含在包中的模块所致。请检查 `package.json` 的 `files` 列表。

```bash
node -e "console.log(require('./package.json').files)"
```

最可靠的复现方式是在**打包后的 tarball 中运行**，而不是在 checkout 目录中。

```bash
npm pack && npm i -g ./coding-assistant-ai-handoff-*.tgz && ai-handoff --version
```

### 传了 `--workspace` 却没有过滤效果

请检查版本。低于 0.1.33 的版本在 `--replay-session` 中会忽略该选项。

```bash
ai-handoff --version
```

`--list` 不反映 `--workspace`，因此不能用于验证过滤器。请改用 `--dry-run` 或临时文件执行实际导出，确认 stderr 中输出的匹配结果。

```
--workspace /path/to/project: 20 of 58 detected sessions:
```

### 注入后 History 中看不到

如果 `sessions.db` 不存在，工具会提示。

```
no sessions.db at <path> (launch Cline SR once); sessions cannot be deleted from the History view
```

请先运行一次 Cline<sup>SR</sup> 以生成 DB，然后再重新注入。

### 撤销后 History 中仍有残留

请参考上文 **"Cline<sup>SR</sup> 注入的两个步骤"** 一节。关闭所有其他 Cline 进程（VS Code、其他终端中的 TUI）后重新执行，大多数情况即可解决。

确认哪个进程占用了 DB：

```bash
lsof ~/.cline-sr/data/db/sessions.db
```

---

## 参考

- [AI Handoff 功能使用方法](../wiki/AI-Handoff) — 在 VS Code / CLI 中的使用方式
