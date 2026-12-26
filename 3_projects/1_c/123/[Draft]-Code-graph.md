## Code Graph（Beta 服务）
 * 启用 Code Graph 功能后，可以使用 `code_graph_search` 工具。
 * `code_graph_search` 工具基于将工作区代码索引为图（调用 `CALLS`、包含 `CONTAINS`、继承 `INHERITS` 关系）的数据库，一次性查询跨多个文件的代码关系。
   - "实现这种行为的代码在哪里？" --> 使用 [Codebase Indexing](Codebase-Indexing) 的 `semantic_code_search`
   - "这段代码调用了谁，又有谁调用了这段代码？" --> `code_graph_search`

 > ※ Code Graph 目前为 Beta 服务，**仅在 Cline<sup>SR</sup> CLI 中**支持。

<!-- TODO: 설치 안내. Code Graph 가 포함된 workspace-rag 정식 버전이 배포된 후 작성 -->

---

## 功能启用

* Cline<sup>SR</sup> CLI --> `/settings` --> 打开 ✅ **Code Graph** 开关
* 功能启用后，可以使用 `/graph_*` 斜杠命令与 `code_graph_search` 工具。

---

## 使用方法：需要先建立初始索引

* 查询之前，需要先对工作区执行初始索引。
  ```bash
  /graph_index                    # 在 Cline TUI 中
  cline graph_index               # 在终端中
  ```
* 索引始终是**全量重建**。如果代码发生了大量变更，请重新执行。
* 索引进行期间，`code_graph_search` 会返回"索引中"状态而非结果。
* 同一工作区同一时间只能执行一个索引任务。（包括其他 Cline 进程）
* 执行索引后，工作区中会生成 `.cache/repo_id` 文件。如有需要，请在 `.gitignore` 中添加 `.cache/`。

### 工具使用
 * Cline<sup>SR</sup> 会在需要时自动调用 `code_graph_search` 工具。搜索词也由 Cline<sup>SR</sup> 根据问题生成后再检索，因此用户只需像平常一样提问即可。

---

## 命令一览

| 命令（TUI） | 终端命令 | 说明 |
|----------|----------|----------|
| `/graph_status` | - | 查看 Code Graph 运行时与索引状态 |
| `/graph_index` | `cline graph_index` | 对工作区建立索引（全量重建） |
| `/graph_clear` | `cline graph_clear --yes` | 删除当前工作区的图（TUI 执行前会确认） |

 * 终端命令可用 `--cwd <path>` 指定目标工作区，用 `--json` 指定 JSON 输出。
 * 即使 Code Graph 开关处于关闭状态，`cline graph_clear` 也可以执行。

---

## 支持的语言

 * Python、C、C++、C#
 * 其他文件将被排除在索引之外。

---

## 故障排查

| 消息 | 处理方式 |
|----------|----------|
| `Code Graph is disabled in settings.` | 请在 `/settings` 中打开 Code Graph 开关。 |
| `No code graph for this workspace. Index it with /graph_index ...` | 请使用 `/graph_index` 执行初始索引。 |
| `... is already running for this workspace` | 其他 Cline 进程正在建立索引。请等待结束后重试。 |
