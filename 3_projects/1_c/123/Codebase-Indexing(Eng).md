# 目录 - 代码库索引指南
 - [初始包安装](#-installing-the-workspace-rag-npm-package)
 - [模块更新方法](#module-update-notification-and-installation-method)
 - [使用方法：需要初始索引](#how-to-use-initial-indexing-required)
   - [[NOTE] 增量索引支持](#note-incremental-indexing-support)
 - [如何验证工具使用](#how-to-verify-tool-usage)
 - [支持的语言和文档](#note-code-indexing-supported-languages)
 - [[Note] 如何仅索引特定文件/文件夹或将其排除在索引之外](#note)
 - [故障排除：与代理相关的问题](#troubleshooting-when-clinesr-works-but-indexing-doesnt-such-as-in-windows-environments)


---


### 代码库索引（Beta 服务）([➡️ 中文版指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing))
 * 在 SR Feature 设置中启用 Codebase Indexing，即可使用 `semantic_code_search` 工具。
 * `semantic_code_search` 工具利用基于向量索引的相似度搜索，在项目级别实现更高效的代码搜索。
 * 通过相似度搜索检索到的条目会再使用 Reranker 模型进行一次精确的重排序和过滤。
   - 传统上，Cline<sup>SR</sup> 通过以下方式搜索与项目问题相关的代码：
     - 打开目录 --> 估算相关文件 --> 反复读取文件
     - 从问题中生成关键词 --> 反复进行关键词匹配
   - 使用 Codebase Indexing 工具时：
     - 基于预先建好的索引数据库，可以一次性搜索项目内的多个文件夹，并立即获取函数、类等信息。
     - 在查找特定概念或模式时更有优势，对关键词搜索也有帮助。
     - 缺点：对于大型项目，初始索引过程可能耗时较长。

 > ※ 目前 Codebase Indexing 为 Beta 服务。我们将持续改进 Cline<sup>SR</sup> 中工具使用的性能优化、支持的项目索引文档范围的扩展、索引速度以及易用性。

---

## 支持的环境与要求
- **操作系统**：
  - Linux 和 Windows
- **要求**：
  - 需要安装 Node.js（版本 12.22.9 或更高（[Download Node.js®](https://nodejs.org/en/download)）
  - 通过 Bart 预先安装 `workspace-rag` npm 模块（参见下文的安装章节）

<br>

## 如何启用该功能

* Cline<sup>SR</sup> --> Settings（⚙️ 图标）--> SR Feature Settings（♥ 图标）--> ✅ Enable Codebase Indexing Tools

    ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/b318a670-f3fe-47f7-ac7e-5b44d83c09c3)

* 根据 `workspace-rag` npm 包的状态，你可能会看到以下消息：

    - __Module Status:__ ✅ Available (version: x.x.x) — 可以使用。
    - __Module Status:__ ❌ Unavailable (Please install module first) — 需要先安装模块。



* 功能启用后，聊天窗口下方会出现 Codebase Indexing 的图标，如下所示。

    ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/5d70de13-172f-4fa7-81ad-42aca65f8b08)


---

## 📦 安装 `workspace-rag` npm 包

- 如果包未安装，会显示 "Not Installed" 错误消息。

  ![chat installation](https://github.sec.samsung.net/user-attachments/assets/8287149e-7bb6-41b1-9bfc-6963b539febb)

- ✨[新功能] 通过 Cline 聊天安装 npm 模块
  - 点击 `Install with Cline` 按钮 ![image](https://github.sec.samsung.net/user-attachments/assets/a4489afb-4495-483d-86e8-49e7c9e74c32) 即可通过聊天启动安装


- 按照以下步骤安装 `workspace-rag` 包。

  1. **配置 npm**
      ```bash
      npm config set strict-ssl false -g
      ```

  2. **配置 Node**
      ```bash
      set NODE_TLS_REJECT_UNAUTHORIZED=0
      ```

  3. **安装 `workspace-rag` npm 包**
      ```
      npm install -g workspace-rag --registry https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/ --verbose
      ```

- **Windows 用户注意事项**
  建议在命令提示符（`cmd.exe`）中运行安装命令。

<br>

## 模块更新通知与更新方法
([➡️ 中文版指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing#%EB%AA%A8%EB%93%88-%EC%97%85%EB%8D%B0%EC%9D%B4%ED%8A%B8-%EC%95%8C%EB%A6%BC-%EB%B0%8F-%EC%97%85%EB%8D%B0%EC%9D%B4%ED%8A%B8-%EB%B0%A9%EB%B2%95)) 
  - 当出现 `Update Available` 通知时，你可以更新 `workspace-rag` npm 包。
    ![image](https://github.sec.samsung.net/user-attachments/assets/8ea25529-abc8-4674-9fed-86b3bfd7e482)

 ### 通过聊天更新
  - `Update with Cline` 按钮 ![image](https://github.sec.samsung.net/user-attachments/assets/45078ba5-3749-4b5c-807c-176ba368d691) 会通过 Cline 的聊天启动模块更新

 ### 手动更新
  1. **卸载并重新安装 workspace-rag 包：**（在 Windows 上请先关闭 VS Code）
     ```
     npm cache clean --force
     npm uninstall -g workspace-rag
     ```

     ```
     npm config set strict-ssl false -g
     set NODE_TLS_REJECT_UNAUTHORIZED=0
     npm install -g workspace-rag --registry https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/ --verbose
     ```

  2. **验证安装：** 重新安装后，使用以下命令检查已安装的版本：
     ```
     npm list -g
     ```

  3. **重启 VS Code：**
     - 重启 Visual Studio Code，或
     - 使用命令面板（`Ctrl+Shift+P`）运行 "Developer: Reload Window"


  4. **使用 Codebase Indexing 功能：**
     - 重启后，再次点击索引图标即可使用 Codebase Indexing 功能。


<br>

## 模块版本不匹配

- 可能出现如下图所示的 **Version Mismatch** 消息。

  ![Screenshot 2026-05-11 172204](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/04201f0e-b4cd-437c-a540-b0416c80da1f)

- 出现此消息是因为 Cline 导入的 `workspace-rag` 包版本与用户 PC 上安装的版本不一致。

   - 重启 VS Code 或
   - 使用命令面板（`Ctrl+Shift+P`）运行 "Developer: Reload Window"


<br>

## Failed to Find Global Module Root

- 可能出现如下错误。

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/33a53dc0-8df3-420d-bb78-e5c4ec4586b3)

- **产生原因**
  - 可能是在启动 VS Code 之后才安装 `npm` 导致的。
  - 或者 `PATH` 环境变量中找不到 `npm` 命令。

- **日志检查**

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/9c1b56be-5fce-4039-a692-7a7fd22ff9a5)

- **解决步骤**
  - 将 `npm` 路径添加到 `PATH` 环境变量。
  - 非 Remote SSH 用户：
    - 重启 VS Code。

  - Remote SSH 用户：
    - 在命令面板（`Ctrl+Shift+P`）中运行 "Remote SSH: Kill VS Code Server on Host" 命令。
    - 通过 Remote SSH 连接的所有 VS Code 窗口可能会被关闭。

     ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/44aae466-d18d-4cb5-8831-c66274b49383)

---

## 使用方法：需要初始索引

* 启用后，需要点击 Cline<sup>SR</sup> 底部的索引图标 ⛁ 来执行初始索引
* ⚠️ 如果索引长时间停留在 0
   * [VS Code 和操作系统所需的代理设置](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing(Eng)#troubleshooting-when-clinesr-works-but-indexing-doesnt-such-as-in-windows-environments)
 <table>
    <thead>
        <tr>
            <th>初始状态：需要索引</th>
            <th>开始索引（加载与分块）</th>
            <th>索引进行中与已完成</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/e05b57a3-c9bc-4556-8075-fc82c3efb125" alt="image1" width="670"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/d50d5098-2332-4c47-aa7d-eb5ee53f63ce" alt="image2" width="600"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/ebd04042-adc2-43d6-906c-3e6f87175083" alt="image3" width="650"/></td>
        </tr>
    </tbody>
</table>

* 分块文档越多、用户请求越多，嵌入（embedding）所需的时间可能越长。

***



### [NOTE] 增量索引支持
 * 支持只对发生变化的代码部分快速重新索引
    * 每小时检测一次文件变化，并自动执行增量重新索引。
    * 或者，如果有变更的文件，可以在 Indexing UI 中查看变更文件的数量，并手动立即执行重新索引。

     ![reindexing](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/5846d360-ba2e-4e6a-ad85-50c80ce7e9ae)

***

## 如何验证工具使用
 * Cline<sup>SR</sup> 会根据情况在需要时自动调用 `semantic_code_search` 工具来执行代码搜索。
 * 它会返回与问题相关的函数或类的内容，以及文件和行号信息列表。

 <table>
    <thead>
        <tr>
            <th>工具调用示例</th>
            <th>搜索示例（✨workspace-rag 1.0.10 起支持工具 UI）</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/7de73ae2-c14b-4ec7-8228-c36e028ee03d" alt="image1" width="600"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/dc3f5cfc-bf2d-41b7-a05f-0a47cc59604f" alt="image2" width="600"/></td>
        </tr>
    </tbody>
</table>


<details>
<summary>📋 semantic_code_search 参数（✨路径过滤功能）</summary>

| 参数 | 必填/可选 | 说明 |
|----------|-----------|------|
| `n_results` | **必填** | 要返回的搜索结果数量 |
| `vector_query` | **必填** | 用于向量搜索的英文查询（以自然语言编写） |
| `vector_search_paths` | 可选 | 要搜索的目录路径列表（未指定时搜索整个工作区） |

</details>

### 实用场景

| 使用场景 | 说明 | 示例 |
|----------|------|------|
| 初次探索阶段 | 不知道某个功能在哪里实现时 | "How does user authentication work in Django?" |
| 按概念搜索 | 查找特定概念或模式时 | "Where is error handling for API requests done?" |
| 广泛搜索 | 跨多个文件查找相关代码时 | "What functions handle user authentication?" |
| 探索无文档代码 | 知道功能但不知道函数名时 | "Where is the code that validates email addresses?" |

***

## [NOTE] 代码索引支持的语言
- 基于向量的相似度代码搜索支持以下语言。扩展名与各语言匹配的源文件会被索引。

   | 编号 | 语言 |后缀|
   |-----------|----------|----------|
   | 1 | cpp |.c, .cpp, .h|
   | 2 | java |.java|
   | 3 | python |.py|
   | 4 | js |.js|
   | 5 | ts |.ts, .tsx|
   | 6 | kotlin |.kt|
   | 7 | csharp |.cs|
   | (new)⭐ 8 | go |.go|
   | (new)⭐ 9 | rust |.rs|

### [NOTE] 🚀 索引的文档
- 基于向量的相似度代码搜索支持以下文档类型。扩展名与各文档类型匹配的文件会被索引。
   | 编号 | 文档类型 |后缀|
   |-----------|----------|----------|
   | 1 | Markdown|.md, .markdown|
   | 2 | Text Document|.txt|
   | 3 | YAML|.yaml, .yml|
   | 4 | JSON|.json|
   | 5 | HTML |.html, .htm|
   | 6 | XML |.xml|

***

## NOTE 




### [NOTE] 使用 `.gitignore` 进行代码索引 
([➡️ 中文版指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing#%EC%B0%B8%EA%B3%A0)) 

 * 内部会创建以下基本忽略列表，用于将文件排除在索引之外：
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
      
 * ⚠️ **[重要]** 使用 **.gitignore 文件**设置索引范围
   * 会识别工作区根目录下的 .gitignore 文件，并将其中的目录或文件排除在索引之外。
   * 请在 .gitignore 中正确输入需要排除在索引之外的文件模式。

***

### [NOTE] 如何仅索引特定文件/文件夹或将其排除在索引之外（需要 `1.0.11` 或更高版本） 

* `.clineindexingpriority` 和 `.clineindexingignore` 文件是配置文件，用于控制在索引过程中**索引哪些文件/文件夹**以及**排除哪些文件/文件夹**。

* 这些文件位于项目根目录（工作区根目录），使用与 `.gitignore` 类似的格式。

* **如何只索引特定文件/文件夹（.clineindexingpriority）**
  * 指定**优先索引**的文件/目录。只有该文件中指定的路径中的文件会被索引，并按优先级顺序索引（文件中位置越靠前优先级越高）。

* **如何将特定文件/文件夹排除在索引之外（.clineindexingignore）**
  * 指定**明确排除**在索引之外的文件/目录。可与 `.clineindexingpriority` 一起使用，也可单独使用。

#### 文件位置

```
<workspace-root>/.clineindexingpriority
<workspace-root>/.clineindexingignore
```

##### 文件格式

* 遵循与 `.gitignore` 类似的格式：
  * **空行**：忽略
  * **注释**：以 `#` 开头的行视为注释
  * **相对路径**：以工作区根目录为基准的相对路径
  * **目录写法**：在路径末尾追加 `/` 表示目录（可选）
  * **Glob 模式**：支持 `*`、`?`、`**` 模式

##### 配置示例

```
# Core directories to index first (.clineindexingpriority)
src/core/
src/api/
lib/main/

# Matching directories at specific depths (.clineindexingpriority)
src/**/models/
src/**/services/

# Files matching specific patterns (.clineindexingpriority)
*.service.ts
*.controller.py
main.*

# Build artifacts (.clineindexingignore)
dist/
build/
out/
*.pyc
*.class

# Test files (.clineindexingignore)
*.test.ts
*.spec.ts
**/tests/
**/__tests__/
```

#### 使用场景

##### 场景 1：仅索引核心模块
在大型项目中，仅索引核心业务逻辑，以提高搜索质量并缩短索引时间。

##### 场景 2：仅索引匹配特定模式的文件
仅索引 service 和 controller 层。

##### 场景 3：排除测试/生成代码
仅索引实际业务代码。

#### 重要注意事项

###### 1. 路径引用
- 所有路径都是**以工作区根目录为基准的相对路径**。
- 绝对路径或使用 `../` 的父目录引用无效。

##### 2. 优先级冲突
- 即使在 `.clineindexingpriority` 中指定了，匹配 `.clineindexingignore` 的文件仍会被排除。
- 排除规则始终优先于优先级规则。

##### 3. 行为验证与使用的重要注意事项

- 要使更新后的文件在索引中生效，请重启 VS Code 或运行 `Developer: Reload Window`（`Ctrl+Shift+P`）
- 在 VSCode → Output → Cline SR 的日志中验证应用情况

![image](https://github.sec.samsung.net/user-attachments/assets/93c8748b-3685-41a9-a645-72069cac7f8b)


***


### 故障排除（Cline<sup>SR</sup> 可用但索引不工作的情况，例如 Windows 环境）
 * 在 VS Code 中按 shift+ctrl+P 键，选择 Cline SR: Check Connection。
 * 检查代理设置是否已正确完成，即出现如下所示的 '[Ping] Status : 200' 消息。
   <img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/b3d00b74-038e-46a0-91f3-881d3a88b1f9" width="820">

 如果 Check Connection 失败（Status 不是 200）：
 ### 1. 检查 VS Code 中的 No Proxy 和 Proxy
  *  [Cline<sup>SR</sup> FAQ：VS Code 中的 No Proxy/Proxy 设置](https://github.sec.samsung.net/CodingAssistant/cline/wiki/FAQ-General(Eng)#solution-setting-no-proxy-and-proxy-in-vs-code)
 ### 2. 按操作系统设置代理环境变量
  * **[重要]** 按操作系统区分：Windows 需要在环境变量 `NO_PROXY` 中添加 ``aicoding.sec.samsung.net,codei.sec.samsung.net,sec.samsung.net``；Linux 则添加到环境变量 `no_proxy` 中。
  * 对于各操作系统，每个业务站点的代理地址也必须添加到环境变量 `HTTPS_PROXY` 和 `HTTP_PROXY` 中。
  * 详情请参考以下信息。

<details>
<summary>补充信息 1. 如何按操作系统检查代理</summary>

#### 如何检查代理设置
- **Windows** 情况（在环境变量中指定了 HTTPS_PROXY、HTTP_PROXY 或 NO_PROXY 时）

    ```sh
    C:\Users>echo %HTTP_PROXY%
    http://10.112.1.184:8080  # Example: Seoul R&D proxy (different from Suwon)

    C:\Users>echo %HTTPS_PROXY%
    http://10.112.1.184:8080  # Example: Seoul R&D proxy (different from Suwon)
    ```

    <img src="images/faq/faq-general-1.png" width="480">

    ※ `Windows Start Button` > `Settings` > `System` > `About` > `Advanced System Settings` > `Advanced` > `Environment Variables`

- **Linux** 情况（在环境变量中指定了 https_proxy、http_proxy 或 no_proxy 时）

    ```sh
    $ echo $http_proxy
    http://10.112.1.184:8080  # Example: Seoul R&D proxy (different from Suwon)

    $ echo $https_proxy
    http://10.112.1.184:8080  # Example: Seoul R&D proxy (different from Suwon)
    ```
</details>

<details>
<summary>补充信息 2. 按操作系统设置 NO Proxy 环境变量</summary>

#### Windows：指定环境变量 NO_PROXY
- 在系统环境变量中指定 `NO_PROXY`，以便不使用代理直接通信。
  - 变量名：`NO_PROXY`
  - 值：`aicoding.sec.samsung.net,codei.sec.samsung.net,sec.samsung.net`
  - 如果变量已存在，用逗号（,）连接追加。

  ※ `Windows Start Button` > `Settings` > `System` > `About` > `Advanced System Settings` > `Advanced` > `Environment Variables`

#### Linux：指定环境变量 no_proxy
- 在系统环境变量中指定 `no_proxy`，以便不使用代理直接通信。
  - 变量名：`no_proxy`
  - 值：`aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net`
  - 如果变量已存在，用逗号（,）连接追加。

- 临时设置示例：

    ```sh
    export no_proxy=$no_proxy,aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

- 永久设置请添加到 `~/.profile` 等文件中。

    ```sh
    export no_proxy=$no_proxy,aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

  如果已有内容，请将其追加到末尾。

    ```sh
    export no_proxy=(existing items),aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

  运行以下命令使更改生效。

    ```sh
    source ~/.profile
    ```

  如果存在 `~/.bash_profile` 或 `~/.bash_login` 文件，建议也在这些文件中做类似设置。

- 使用 Remote SSH 时，还必须在服务器上执行相同的操作。

- 由于更改后的环境变量可能不会立即反映到 VS Code 进程，请完全退出 VS Code 并重新启动。

    ```sh
    ps -ef | grep {USER_ACCOUNT} | grep vscode | awk '{print $2}' | xargs kill -9
    ```
</details>

*** 


--------