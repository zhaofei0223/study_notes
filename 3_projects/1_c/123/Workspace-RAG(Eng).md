## Workspace RAG
 - Workspace RAG 为 Cline<sup>SR</sup> 提供 `hybrid_code_search` 工具，同时利用向量检索和关键词检索的优势。

 ### 在 Cline<sup>SR</sup> 中启用该工具：
 - Cline<sup>SR</sup> --> Settings（⚙️ 图标）--> ✅ Enable Workspace RAG Tools

  ![feature_cline](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/6dbe86ca-4078-4ab4-a93d-17667a0db92e)
   - $\color{Green}{\textsf{✓Connected}}$ ：可以使用工具。
   - $\color{Red}{\textsf{ⓧDisconnected}}$ ：缺少 Workspace-rag 扩展的初始化（`Docker Run` 或 `Vector DB` 初始化步骤）


 ### 安装 Workspace RAG 扩展
 - 要使用该工具，请从 Ocean 安装 [Workspace RAG 扩展](..)（目前在 bart 中）

 - 概览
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
        D[Tool Name: 
hybrid_code_search]
    end
    A <--HTTP 
         /code_search--> D
    C <--①|Docker Run|-->  A
    C <--②|Init Once|--> FAISS
```


## 警告：限制
   - 目前，仅支持 VS Code Linux 系统上的 Cline SR 使用该工具功能。
   - 该工具会在本地同时启动一个[嵌入模型](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)和一个[重排序模型](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)，因此需要 **11G 可用磁盘空间**。


## 快速开始
  1. 从 Ocean 安装 [VS Code 扩展](..)（目前在 bart 中）
  2. 在 Linux 上准备好 `docker`
  3. 在扩展中运行 Docker 并初始化 Vector DB：
    - 打开 Workspace -> 打开文件资源管理器 -> Workspace RAG Status
    - 启动搜索引擎（`docker run`）并初始化代码索引

 
## 混合检索（Hybrid Search）
  * 向量检索在大代码库中搜索代码数据时非常高效。
  * 重排序模型会从关键词检索和向量检索的结果中筛选出相关条目。
  * 支持增量索引
