# Memory（记忆）([➡️ 中文指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Memory))

Memory 让 Cline<sup>SR</sup> 在执行任务的过程中自动捕获并管理重要信息。
无需为每个项目维护规则文件，也无需每次重新提供相同的上下文 —— 你的偏好、工作方式和项目上下文会在任务中被保存为记忆，并在之后的任务中自动应用。

其结果是减少重复设置，并带来贴合你实际工作方式的编码体验。

> **会捕获哪些内容**
>
> - **用户信息**：你的角色、技能水平和偏好的工作方式
> - **工作方式**：你要求过的修正、反复出现的开发偏好以及协作方式
> - **项目上下文**：进行中的工作、日程、目标和关键决策
> - **外部参考**：项目中使用的系统、文档和其他资源

## 快速开始

### 步骤 1. 启用 Memory
- 进入 Settings > SR Features，勾选 **Enable Memory**。

<img width="500" alt="Enable Memory 设置" src="images/advanced-features/auto-memory-1.png">


### 步骤 2. 在工作中保存记忆（Remembering）
- 像平常一样给 Cline<sup>SR</sup> 分配任务。
- 启用 Memory 后，记忆会通过两种方式保存。

**1. 会话过程中**
- 在对话中明确提出 —— 例如"记住这一点" —— Cline<sup>SR</sup> 会立即保存。
- 响应底部会出现一个 `Wrote N memories` 卡片。点击文件名即可打开已保存的记忆文件。

<img width="500" alt="会话过程中保存记忆" src="images/advanced-features/auto-memory-2.png">


**2. 任务结束时批量保存**
- 当你离开一个任务（New Task、Start a New Task 等）时，会对完整对话进行审查，并保存值得保留的内容。
- 审查进度会显示在 Cline<sup>SR</sup> 主页面中央，如下所示：
  - 进行中：`Organizing memories…`
  - 完成：`N memories saved`

> [!TIP]
> 审查在后台运行 —— 审查进行期间你可以继续工作。

<img width="500" alt="任务结束时批量保存记忆" src="images/advanced-features/auto-memory-3.png">


### 步骤 3. 回忆记忆（Recalling）
- 已保存的记忆会在之后的对话中自动应用。
- Cline<sup>SR</sup> 会检查是否有与你的查询相关的记忆，如果有，则将它们添加到提示词中。
- 你的消息下方的 `Recalled N memories` 卡片会显示使用了哪些记忆。点击文件名即可在编辑器中打开。

<img width="500" alt="Recalled memories 卡片" src="images/advanced-features/auto-memory-4.png">

## 管理记忆
可以在记忆管理面板中或直接在编辑器中查看、编辑和删除已保存的记忆。

### 存储位置
- 记忆按工作区管理，位于 `~/.cline-sr/memory/projects/{WORKSPACE_ID}` 下。`WORKSPACE_ID` 由工作区路径派生。
- 每个工作区的记忆文件夹中包含各个记忆文件以及一个 `MEMORY.md` 索引文件。

### 索引文件（`MEMORY.md`）
保存记忆时，Cline<sup>SR</sup> 会写入一个单独的记忆文件，并在 `MEMORY.md` 中为它添加一条条目。索引的工作方式如下：

- 每条条目都是 `[标题](文件名.md)` 形式的单行摘要。
- 保存前会检查已有记忆；重复的记忆会被就地更新，而不是重复添加。
- `MEMORY.md` 始终包含在系统提示词中，最多 200 行。
  - 如果索引变得过长，请定期清理：合并相关记忆并删除过时的记忆。

<details>
<summary>索引文件示例</summary>

```
# Project Memory - home-seongjoon-...
## User Memories
- [user-profile-tizen-runtime-dev](user-profile-tizen-runtime-dev.md) — Korean, VM-internals-level developer on the Tizen CoreCLR fork
## Project Memories
- [dotnet-runtime-test-workflow](dotnet-runtime-test-workflow.md) — How to build and run tests after code changes (pre-build subset, build src first, /t:Test)
- [coreclr-native-repro-workflow](coreclr-native-repro-workflow.md) — CoreCLR incremental build, C repro host pitfalls (coreclr_shutdown_2, host contract, TPA absolute paths), CORERUN_FORK_MODE regression
- [prefork-worker-exit-sigsegv](prefork-worker-exit-sigsegv.md) — Ongoing bug: SIGSEGV when a prefork worker exits normally without forking (2026-09-04~)
```

</details>

### 记忆管理面板
- 点击侧边栏顶部的 **Memory** 按钮打开面板。

<img width="1000" alt="记忆管理面板" src="images/advanced-features/auto-memory-5.png">


- 通过面板你可以：
  - **查看**：点击条目即可在编辑器中打开文件。
  - **搜索**：按标题或描述搜索记忆。
  - **删除**：删除单个条目，或使用 `Delete All` 一次性删除全部。
  - **修复**：如果 `MEMORY.md` 索引损坏（条目指向缺失的文件、条目格式错误），会出现提示和 `Repair` 按钮。点击它可自动清理索引。

<img width="1000" alt="记忆索引修复（Repair）" src="images/advanced-features/auto-memory-6.png">


### 手动编辑
- 如果你想自己编辑记忆，请在编辑器中修改目标记忆文件和 `MEMORY.md` 索引。

> [!IMPORTANT]
> 如果直接重命名、创建或删除记忆文件，请以正确的格式同步更新索引文件。如果下次打开面板时 `Repair` 按钮处于可用状态，请使用它来清理索引。

## 注意事项
- 启用后，Memory 在所有模式下都会运行，无需单独批准。
- 对于绝不能丢失的内容，建议在对话中明确要求 Cline<sup>SR</sup> 保存它。