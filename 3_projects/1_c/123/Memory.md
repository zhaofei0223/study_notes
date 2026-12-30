# Memory（记忆）([➡️ English Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Memory(Eng)))

Memory 是 Cline<sup>SR</sup> 在执行任务过程中自动学习并管理重要信息的功能。
用户无需单独编写项目级规则文件，也无需每次将所需信息添加到上下文中，任务中识别出的用户偏好、工作方式、项目上下文等都会作为记忆
被保存，并在后续任务中自动使用。

借此，用户可以减少需要反复设置的信息，Cline<sup>SR</sup> 则会参考已保存的偏好与项目上下文，提供更加个性化的编码环境。

> **自动管理的信息**
>
> - **用户信息**：用户的角色、技术水平、偏好的工作方式
> - **工作方式**：响应修改请求历史、反复采用的开发偏好与协作方式
> - **项目上下文**：进行中的工作、日程、目标、重要决策事项
> - **外部参考信息**：项目使用的系统、文档、参考资源信息

## 使用方法
### 步骤 1. 启用 Memory
- 设置 > SR Features > 勾选 Enable Memory

<img width="500" alt="Enable Memory 设置" src="images/advanced-features/auto-memory-1.png">


### 步骤 2. 发起任务与保存记忆（Remembering）
- 向 Cline<sup>SR</sup> 请求执行任务。
- 如果 Memory 已启用，Cline<sup>SR</sup> 在执行任务时会以以下两种方式保存记忆。

**1. 会话中保存**
- 当用户在对话中明确提出"帮我记住这个"之类的请求时，Cline<sup>SR</sup> 会立即保存。
- 保存完成后，响应底部会显示 `Wrote N memories` 卡片，点击文件名即可直接查看已保存的记忆文件。

<img width="500" alt="会话中保存记忆" src="images/advanced-features/auto-memory-2.png">


**2. 任务结束时批量保存**
- 在离开当前任务的时间点（New Task、Start a New Task 等），会审查全部对话历史，筛选出值得保存的信息。
- 审查进度会在 Cline<sup>SR</sup> 主页中央如下显示：
  - 进行中：`Organizing memories…`
  - 完成：`N memories saved`


<img width="500" alt="任务结束时批量保存记忆" src="images/advanced-features/auto-memory-3.png">


> [!TIP]
> 审查在后台进行，无论审查进度如何，你都可以继续手头的工作。

### 步骤 3. 回忆记忆（Recalling）
- 已保存的记忆会在之后的对话中被自动使用。
- Cline<sup>SR</sup> 会自动判断是否存在与用户查询相关的记忆，如有相关记忆，其内容会被添加到提示词中一并传递。
- 通过用户消息下方显示的 `Recalled N memories` 卡片，可以确认哪些记忆被回忆了。点击文件名即可在编辑器中查看相应记忆的内容。

<img width="500" alt="记忆回忆卡片" src="images/advanced-features/auto-memory-4.png">

## 记忆管理
已保存的记忆可以在记忆管理面板或编辑器中直接查看、修改、删除。

### 保存位置
- 记忆按工作区（workspace）为单位管理，保存在 `~/.cline-sr/memory/projects/{WORKSPACE_ID}` 路径下。`WORKSPACE_ID` 基于工作区路径生成。
- 每个工作区的记忆文件夹中同时保存着管理记忆索引的 `MEMORY.md` 文件和各个独立的记忆文件。

### 索引文件（`MEMORY.md`）
Cline<sup>SR</sup> 保存记忆时，会先创建独立的记忆文件，然后在 `MEMORY.md` 中添加指向该文件的索引条目。索引按以下原则管理。

- 索引条目以 `[标题](文件名.md)` 形式的单行摘要记录。
- 保存记忆时会先检查已有记忆，如存在重复条目，则更新既有内容而不是新建。
- `MEMORY.md` 始终包含在系统提示词中，且最多只包含 200 行。
  - 如果索引过长，可能需要随时进行整理：合并相关联的记忆，删除过时或不再需要的记忆。

<details>
<summary>索引文件示例</summary>

```
# Project Memory - home-seongjoon-...
## User Memories
- [user-profile-tizen-runtime-dev](user-profile-tizen-runtime-dev.md) — 한국어, Tizen CoreCLR 포크의 VM 내부 수준 개발자
## Project Memories
- [dotnet-runtime-test-workflow](dotnet-runtime-test-workflow.md) — 코드 수정 후 테스트 빌드·실행 방법 (사전 빌드 subset, src 선빌드, /t:Test)
- [coreclr-native-repro-workflow](coreclr-native-repro-workflow.md) — CoreCLR 증분 빌드, C 재현 호스트 함정(coreclr_shutdown_2, host contract, TPA 절대경로), CORERUN_FORK_MODE 회귀
- [prefork-worker-exit-sigsegv](prefork-worker-exit-sigsegv.md) — 진행 중 버그: prefork worker가 fork 없이 정상 종료 시 SIGSEGV (2026-09-04~)
```

</details>

### 记忆管理面板
- 点击侧边栏顶部的 **Memory** 按钮，进入记忆管理面板。

<img width="1000" alt="记忆管理面板" src="images/advanced-features/auto-memory-5.png">


- 管理面板中可以使用以下功能。
  - **查看**：点击记忆条目，会在编辑器中打开相应文件。
  - **搜索**：通过顶部搜索框按标题或 Description 搜索记忆。
  - **删除**：支持逐条删除与全部删除（`Delete All`）。
  - **修复**：当 `MEMORY.md` 索引损坏时（条目指向的实际文件不存在、条目格式错误），会显示提示信息与 `Repair` 按钮，点击后自动整理索引。

<img width="1000" alt="记忆索引修复（Repair）" src="images/advanced-features/auto-memory-6.png">


### 直接修改
- 要直接修改记忆内容，可在编辑器中编辑目标记忆文件与 `MEMORY.md` 索引文件的内容。

> [!IMPORTANT]
> 如果直接重命名了某个记忆文件，或新建/删除了记忆文件，必须同步按格式更新索引文件中的相应内容。重新打开记忆管理面板时，如果 `Repair` 按钮处于激活状态，请通过它整理索引。
## 注意事项
- 启用 Memory 功能后，它会在所有模式下无需单独批准即自动运行。
- 对于必须牢记的重要信息，建议在对话中明确请求保存。