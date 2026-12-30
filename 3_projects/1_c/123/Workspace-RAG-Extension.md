## Extension 界面确认
   - 安装后，VS Code 左侧会像下图那样，在 Sidebar 条目的 `Explorer` 中生成一个名为 `WORKSPACE RAG STATUS` 的新视图。
   - **注意⚠️**：必须打开 project 文件夹
   - 点击 `WORKSPACE RAG STATUS` 视图中的设置图标，可以打开 Workspace-RAG 设置。

|Explorer|WORKSPACE RAG STATUS|
|--|--|
|![image](https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/10916/683719a7-df7b-4e72-8fb4-1baeaf41a029)|![image](https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/10916/61579e24-ec8c-4abe-b4bb-eb3de4b0364e)|

   - `WORKSPACE RAG STATUS` 的界面构成如下图所示。



## 步骤 1. Docker 配置

1. **Docker 设置部分**
   - ① 号按钮（Refresh）：更新 `WORKSPCE RAG STATUS` 视图中显示的 Docker 相关信息。
   - ② 号按钮（Download）：可从 BART 下载 Docker 镜像。
   - ③ 号按钮（Run）：可运行用于 Workspace RAG 的 Container。
   - ④ 号按钮（Stop）：可停止并删除正在运行的 Workspace RAG Container。
   - ⑤ 号按钮（Logs）：可查看正在运行的 Workspace RAG Container 的日志（显示最后 100 行）。

   <p align="left">
    <img src="https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/8682/5e20ee30-b4c7-42ab-865a-3a078a0cef29" width="700">
   </p>

2. **下载 Docker 镜像**
   - 在 `WORKSPACE RAG STATUS` 视图中点击 ② 号**镜像下载按钮**，从 BART 下载 Docker 镜像。
   - 下载镜像后，可以看到如下所示的下载进度。
<p align="left">
  <img src="https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/10916/fad4229b-8142-4416-ac05-ebce02f984fe">
</p>


3. **运行 Container**
   - 点击 ③ 号按钮，即可运行 Workspace RAG container。
   - Container 运行后，会同时显示 Container 信息。
   - Container 内部系统加载完成后，`WORSPACE RAG STATUS` 视图会像下图那样发生变化。

|Container 运行前|Container 运行后|
|--|--|
|![스크린샷 2025-11-13 133654](https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/10916/6f4006c4-30f9-4c2f-b1d5-d235a219eb12)|![스크린샷 2025-11-13 133633](https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/10916/63ae7c5e-eec2-484b-a83e-794a4372e36d)|

***

## 步骤 2. 配置索引（Indexing）
- 点击 Vector 区域（下图 1 号）可进行 Vector Indexing。（参见下方 Vector Indexing 流程）
- 索引完成后，可查看完成时间（下图 3 号）。
<p align="left">
  <img src="https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/8682/c4c353d9-a7f5-48ae-9efc-5a45cee92492" width="500">
</p>

> ### Vector Indexing 流程
> - VScode 右侧区域会像下图那样打开用于 Vector Indexing 的窗口。
> - 点击'Index All'按钮，可对整个 Repository 执行 Vector Indexing。
> <p align="left">
>   <img src="https://github.sec.samsung.net/AIPP/workspace-rag-extension/assets/8682/ab459586-bfea-4694-bb52-ffd7b4a4d5a4" width="900">
> </p>


## 增量索引（Incremental Indexing）
* 自动检测自已建索引的数据库生成以来发生变化的文件列表。
  1. :bell:  调用 Cline Tool 时，自动仅对发生变化的文件进行索引
  2. :bell:  每 10 分钟一次，如有变更文件则自动执行增量索引
  5. :bell:  如果文件变更一次性很多，建议通过 Extension UI 执行全量索引
  6. 可在 UI 中仅对变更的文件进行索引

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/73bf5974-2b49-45bb-8b2b-15596541d94c)
