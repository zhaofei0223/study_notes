## Workspace RAG
 - 在 Cline<sup>SR</sup> 中启用 Workspace RAG Tools 后，可以使用 `semantic_code_search` 工具。
 - `semantic_code_search` 工具使用基于 vector 的搜索，在大型项目中实现更高效的代码检索。
 - 通过 vector 检索到的条目还会使用 Reranker 模型进行二次过滤。
 - **使用场景**
   - "Z 在哪里被处理？请一并找出相关代码。请使用 semantic 搜索工具。"
   - "找出做[某事]的代码。请一并找出相关示例。请使用 semantic 搜索工具。"
   - "做[某事]的函数是什么？请使用 semantic 搜索工具。"

     ![Peek 2025-12-23 20-35](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/ad3f4c1f-443d-4639-9fda-89e52e93ba98)




 ### 在 Cline<sup>SR</sup> 中启用工具功能：
 - Cline<sup>SR</sup> --> Settings（⚙️ 图标）--> SR Feature Settings --> ✅ Enable Workspace RAG Tools

   ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/3805a9aa-2486-492a-8537-a548e7932efe)

   - $\color{Green}{\textsf{✓Connected}}$：工具已就绪。
   - $\color{Red}{\textsf{ⓧDisconnected}}$：需要在 Workspace RAG Extension 中先完成准备（`Docker Run` 或 `Vector DB` 初始化步骤）。

## :warning: 系统要求
   - 目前仅在 Linux 环境下的最新版 Cline<sup>SR</sup> VS Code 插件中支持该功能（通过邮件分发）。
   - 需要 **11G 可用磁盘空间**：采用在开发者 PC 上运行 [embedding model](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) 与 [reranker model](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) 的方式
   - ⚠️：PC 上必须安装 Docker，并需要为账户添加 docker 权限
       - [重要] 设置检查：[docker-setup](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Workspace-rag-setup#docker-setup)
   
## Getting Started
 - 下载并安装 **Workspace-RAG Extension**（[链接](https://bart.sec.samsung.net/ui/native/coding-assistant-generic-remote/workspace-rag-0.0.9.vsix)）
    1. 打开项目（Workspace）或在已打开的项目中 -> 左上角 Explorer -> 打开底部的 `Workspace RAG Status` 标签页
    2. 需要在 UI 中点击 **Pull Docker Docker Image** 按钮（首次使用一次）
    3. 在 UI 中点击 **Run Docker Container** 按钮
    4. 点击 Vector Indexing -> 通过 $\color{Green}{\textsf{Indexing All}}$ 按钮执行索引（每个工作区首次使用时需要一次）

 - 之后，在 Cline SR 中确认 $\color{Green}{\textsf{✓Connected}}$ 状态

    ![Peek 2025-12-15 15-49](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/4232240e-9699-48fc-8cd0-64eb970dc190)


 - Component Overview
```mermaid
graph LR
    subgraph "Workspace-RAG-Extension (Developer's Linux PC)"
        A[Search Engine 
localhost:7879]
        C[Control Panel UI]
        FAISS[(Code Indexing
 DB:Vector,..
)]
    end

    subgraph "Cline SR"
        D[③ Enabling Workspace RAG: 
toolname: semantic_code_search]
    end
    A <--HTTP 
         /code_search--> D
    C <--①|Docker Run|-->  A
    C <--②|Init Once|--> FAISS
```

***
 
### [NOTE] Code Indexing 支持的语言
- 基于向量相似度的代码检索支持以下语言。会对具有各语言对应扩展名的源文件进行索引。

   | 序号 | 语言 | 后缀 |
   |-----------|----------|----------|
   | 1 | cpp |.c, .cpp, .h|
   | 2 | java |.java|
   | 3 | python |.py|
   | 4 | js |.js|
   | 5 | ts |.ts, .tsx|
   | 6 | kotlin |.kt|
   | 7 | csharp |.cs|

***

### [NOTE] 支持增量索引
 - 支持仅对发生变更的代码部分快速重新索引（Re-indexing）的功能（详见：[链接](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Workspace-RAG-Extension#incremental-indexing)）

***

### [NOTE] 利用 `.gitignore` 进行代码索引
 **没有 .gitignore 文件的项目**
 - 内部会创建如下默认的 ignore list 并将其排除在索引之外。
```
  "node_modules/",
  "__pycache__/",
  "site-packages/",
  ".cache/",
  "build/",
  "venv/",
  ".venv/",
  ".git/",
  ".workspace_rag/",
```
      
 **有 .gitignore 文件的项目**
 - 会识别工作区根目录下的 .gitignore 文件，并将相应目录或文件排除在索引之外。
 - 即使因 .gitignore 文件被排除在索引对象之外，如果文件是被 git 跟踪（trace）的文件，仍会包含在索引中。
 
