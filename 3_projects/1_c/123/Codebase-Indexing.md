## 目录

- [初始安装包](#-workspace-rag-npm-패키지-설치)
- [模块更新通知及更新方法](#모듈-업데이트-알림-및-업데이트-방법)
- [索引方法](#사용-방법-초기-인덱싱-필요)
  - [支持增量索引](#note-증분-인덱싱-지원)
- [实用场景](#유용한-활용-사례)
- [支持的代码与文档](#지원-코드-및-문서)
- [参考：如何只索引特定文件/文件夹或将其排除](#참고)
- [故障排查：Proxy 相关问题](#트러블슈팅-윈도우-환경-등에서-clinesr-은-동작하나-indexing이-되지-않을-때)

---


## Codebase Indexing (Beta Service) ([➡️ English version Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing(Eng)))
 * 在 SR Feature Settings 中启用 Codebase Indexing 功能后，即可使用 `semantic_code_search` 工具。
 * `semantic_code_search` 工具基于 vector indexing 的相似度检索，可在项目级别实现更高效的代码检索。
 * 基于相似度检索出的 items 会使用 Reranker 模型再次进行更精细的重排序与过滤。
   - 原有的 Cline<sup>SR</sup> 在检索项目内与提问相关的代码时，
     - 打开目录 --> 推测相关文件 --> 通过反复读取文件来探索
     - 从提问生成关键词 --> 反复进行关键词匹配。
   - 利用 Codebase Indexing 工具时，
     - 基于预先索引好的 DB，可一次性检索项目内多个文件夹，并直接提供函数、类等数据。
     - 在查找特定概念或模式时更有优势，也可辅助关键词检索。
     - 缺点：当项目规模较大时，初始索引过程可能耗时较长。

 > ※ 目前 Codebase Indexing 是 Beta 服务，我们将持续改进 Cline<sup>SR</sup> 中的工具使用等性能优化、项目内索引支持文档的扩充、索引速度、使用便利性、最大索引文件规模扩展等。

---

## 💡 支持环境与要求
 - **操作系统**：
   - Linux 及 Windows。
 - **要求**：
   - 需要安装 Node.js。（v12.22.9 or higher（[Node.js® 下载](https://nodejs.org/en/download)并安装）
   - 需要通过 Bart 预先安装 `workspace-rag` npm 模块。（参考下方的安装相关部分）

<br>

## 功能启用

* Cline<sup>SR</sup> --> Settings (⚙️Icon) --> SR Feature Settings (♥ Looking Icon) --> ✅ Enable Codebase Indexing Tools

    ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/b318a670-f3fe-47f7-ac7e-5b44d83c09c3)

* 根据 `workspace-rag` npm package 的状态，可以看到如下消息。

    - **Module Status:** ✅ Available (version: x.x.x) — 已准备好使用工具
    - **Module Status:** ❌ Unavailable (Please install module first) — 需要安装模块

* 启用该功能后，聊天窗口下方会生成如下用于 Codebase Indexing 的图标。

    ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/5d70de13-172f-4fa7-81ad-42aca65f8b08)


---

## 📦 `workspace-rag` npm 包安装

- 如果尚未安装该包，会输出 "Not Installed" 的错误消息。

  ![chat installation](https://github.sec.samsung.net/user-attachments/assets/8287149e-7bb6-41b1-9bfc-6963b539febb)

- ✨新功能✨ [自动安装] 利用 Cline 聊天功能安装 npm 模块
  - 点击 `Install with Cline` 按钮 ![image](https://github.sec.samsung.net/user-attachments/assets/a4489afb-4495-483d-86e8-49e7c9e74c32)，Cline 会通过聊天完成模块安装


- [手动安装] 按照以下步骤安装 `workspace-rag` 包。

  1. **npm 设置**
      ```bash
      npm config set strict-ssl false -g
      ```
  
  2. **Node 设置**
      ```bash
      set NODE_TLS_REJECT_UNAUTHORIZED=0
     ```

  3. **安装 `workspace-rag` npm 包**
      ```
      npm install -g workspace-rag --registry https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/ --verbose
      ```

  
-  **Windows 用户注意事项**  
  建议在**命令提示符 (`cmd.exe`)** 中执行安装命令。


<br>

## 模块更新通知及更新方法 
([➡️ English version Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing(Eng)#module-update-notification-and-installation-method))
 - 如下图所示，如果出现 `Update Available` 通知，则可以升级 `workspace-rag` 包的版本。

    ![image](https://github.sec.samsung.net/user-attachments/assets/e3e30e04-cb87-4033-972c-3f66ff5092e3)

 ### 基于 Chat 的更新
  - 点击 `Update with Cline` 按钮 ![image](https://github.sec.samsung.net/user-attachments/assets/45078ba5-3749-4b5c-807c-176ba368d691)，Cline 会通过聊天完成模块更新

 
 ### 手动重装
  1. **删除并重装 `workspace-rag` npm 包** （Windows 的情况下需先关闭 VS Code）

     ```
     npm cache clean --force
     npm uninstall -g workspace-rag
     ```

     ```
     npm config set strict-ssl false -g
     set NODE_TLS_REJECT_UNAUTHORIZED=0
     npm install -g workspace-rag --registry https://bart.sec.samsung.net/artifactory/api/npm/coding-assistant-npm-remote/ --verbose
     ```

  2. **确认安装**：安装后确认已安装的版本
     ```
     npm list -g
     ```

  3. **重启 VS Code**
     - 重启 VS Code 或
     - 建议在命令面板（`ctrl+shift+p`）中执行 "Developer: Reload Window" 命令

  4. **使用 Codebase Indexing 功能**
     - 重启 VS Code 后点击索引图标，即可使用 Codebase Indexing 功能


<br>

### 模块 Version Mismatch

- 可能会出现如下图所示的 **Version Mismatch** 消息。
  
  ![스크린샷 2026-05-11 172204](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/04201f0e-b4cd-437c-a540-b0416c80da1f)


- 此消息是由于当前 Cline 中 import 的 `workspace-rag` 包版本与用户 PC 上安装的包版本不一致导致的。  

   - 重启 VS Code，或
   - 建议在命令面板（`ctrl+shift+p`）中执行 "Developer: Reload Window" 命令


<br>

### Failed to find global module root

- 可能会出现如下错误。   

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/33a53dc0-8df3-420d-bb78-e5c4ec4586b3)

- 发生原因
  - 可能在运行 VS Code 之后才安装 `npm` 的情况下发生。
  - 或者可能在 `PATH` 环境变量中找不到 `npm` 命令的情况下发生。

- 查看日志

  
  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/9c1b56be-5fce-4039-a692-7a7fd22ff9a5)


- 处理方法
  - 将 `npm` 路径添加到 `PATH` 环境变量
  - 非 Remote SSH 用户：
    - 重启 VS Code

  - Remote SSH 用户：
    - 在命令面板（`ctrl+shift+p`）中执行 "Remote SSH: Kill VS Code Server on Host"
    - 这可能会关闭所有通过 Remote SSH 连接的 VS Code 窗口。

     ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/10916/44aae466-d18d-4cb5-8831-c66274b49383)



---



## 使用方法：需要初始索引

* 之后需要点击 Cline<sup>SR</sup> 底部的 indexing icon ⛁ 来执行初始索引
* ⚠️ 如果 Indexing 长时间停留在 0 没有进展：
   * [需要在 VS Code 及操作系统 Proxy 环境变量中进行设置](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing#%ED%8A%B8%EB%9F%AC%EB%B8%94%EC%8A%88%ED%8C%85-%EC%9C%88%EB%8F%84%EC%9A%B0-%ED%99%98%EA%B2%BD-%EB%93%B1%EC%97%90%EC%84%9C-clinesr-%EC%9D%80-%EB%8F%99%EC%9E%91%ED%95%98%EB%82%98-indexing%EC%9D%B4-%EB%90%98%EC%A7%80-%EC%95%8A%EC%9D%84-%EB%95%8C)
 <table>
    <thead>
        <tr>
            <th>初始状态：需要索引</th>
            <th>执行 Start Indexing（加载&分块）</th>
            <th>索引执行及完成 </th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/e05b57a3-c9bc-4556-8075-fc82c3efb125" alt="图片1" width="670"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/d50d5098-2332-4c47-aa7d-eb5ee53f63ce" alt="图片2" width="600"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/ebd04042-adc2-43d6-906c-3e6f87175083" alt="图片3" width="650"/></td>
        </tr>
    </tbody>
</table>

* 分块后的文档越多、用户请求越多，嵌入（embedding）所需的时间就可能越长。


***
 
### [NOTE] 支持增量索引
 * 支持只对变更的代码部分进行快速 Re-indexing 的功能
    * 每小时检测一次文件变化，自动执行 incremental re-indexing。
    * 或者，在 UI 中如果存在变更的文件，可以在 Indexing UI 中查看变更文件数量，并可手动立即执行 reindexing。

     ![reindexing](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/5846d360-ba2e-4e6a-ad85-50c80ce7e9ae)


***

### 确认工具使用的方法
 * Cline<sup>SR</sup> 会根据情况在需要时自动调用 `semantic_code_search` 工具来执行代码检索。
 * 会一并提供与提问相关的函数或类的内容，以及文件与行号信息列表。
 <table>
    <thead>
        <tr>
            <th>Tool call example</th>
            <th>Search example (✨Tool UI support from workspace-rag 1.0.10) </th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/7de73ae2-c14b-4ec7-8228-c36e028ee03d" alt="image1" width="600"/></td>
            <td><img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/dc3f5cfc-bf2d-41b7-a05f-0a47cc59604f" alt="image2" width="600"/></td>
        </tr>
    </tbody>
</table>

---

<details>
<summary>📋 semantic_code_search 参数说明（✨支持路径 Filtering 功能） </summary>

| 参数 | 必填/可选 | 说明 |
|----------|-----------|------|
| `n_results` | **必填** | 要返回的检索结果数量 |
| `vector_query` | **必填** | 用于向量检索的英文查询（以自然语言编写） |
| `vector_search_paths` | 可选 | 要检索的目录路径列表（未指定时检索整个工作区） |

</details>

## 实用场景

| 使用场景 | 说明 | 示例 |
|----------|------|------|
| 初始探索阶段 | 不知道特定功能在哪里实现时 | "Django에서 사용자 인증은 어떻게 동작하나요?" |
| 基于概念的检索 | 查找特定概念或模式时 | "API 요청에 대한 에러 처리는 어디서 이루어지나요?" |
| 大范围检索 | 跨多个文件查找相关代码时 | "사용자 인증을 처리하는 함수들은 무엇인가요?" |
| 查找未经 docstring 等文档化的代码 | 知道功能但不知道函数名时 | "이메일 주소를 검증하는 코드는 어디에 있나요?" |


***
## 支持的代码与文档
 
### [NOTE] Code Indexing 支持的代码
- 基于向量的相似度代码检索支持以下语言。以具有各语言对应扩展名的源文件为对象进行索引。

   | Number | Languages |suffix|
   |-----------|----------|----------|
   | 1 | cpp |.c, .cpp, .h|
   | 2 | java |.java|
   | 3 | python |.py|
   | 4 | js |.js, .jsx, .cjs, .mjs|
   | 5 | ts |.ts, .tsx, .mts, .cts|
   | 6 | kotlin |.kt|
   | 7 | csharp |.cs|
   | (new)⭐ 8 | go |.go|
   | (new)⭐ 9 | rust |.rs|

### [NOTE] 🚀 Code Indexing 支持的文档
- 基于向量的相似度代码检索支持以下文档。以具有各文档对应扩展名的文件为对象，处理完成后进行索引。
   | Number | Documents |suffix|
   |-----------|----------|----------|
   | 1 | Markdown|.md, .markdown|
   | 2 | 文本文档（Text）|.txt|
   | 3 | YAML|.yaml, .yml|
   | 4 | JSON|.json|
   | 5 | HTML |.html, .htm|
   | 6 | XML |.xml|

***

---
## 参考


### [NOTE] 利用 `.gitignore` 进行代码索引
  
 ([➡️ English version Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing(Eng)#note))

 * 内部会先创建如下基础 ignore list，将其从索引中排除。（`.workspace_rag/` 是索引时保存 DATABASE 的文件夹，会被排除在索引对象之外）
```
 ".workspace_rag/",
  "node_modules/",
  "__pycache__/",
  "site-packages/",
  ".cache/",
  "build/",
  "venv/",
  ".venv/",
  ".git/",
```
      
 * ⚠️ **[重要]** 使用 **.gitignore 文件** 设置索引对象
   * 识别 workspace 根目录下的 .gitignore 文件，将相应目录或文件从索引中排除。
   * 请在 .gitignore 中正确填写要排除索引的文件的模式。



***

### [NOTE] 如何只索引特定文件/文件夹或将其从索引中排除（需要安装 `1.0.11` 及以上版本）

  * `.clineindexingpriority` 和 `.clineindexingignore` 文件是用于在索引过程中控制**只索引哪些文件/文件夹**、**排除哪些文件/文件夹**的配置文件。

  * 这些文件位于项目根目录（workspace root）下，使用与 `.gitignore` 类似的格式。


  * 只索引特定文件/文件夹的方法（.clineindexingpriority）
    * 指定索引文件中**优先级较高的文件/目录**。只有此文件中指定路径的文件会被索引，并按优先级从高到低（越靠上优先级越高）依次索引。

  * 将特定文件/文件夹排除出索引的方法（.clineindexingignore）
    * 指定**明确排除在索引之外**的文件/目录。可与 `.clineindexingpriority` 一起使用，也可单独使用。

#### 文件位置
```
<workspace-root>/.clineindexingpriority
<workspace-root>/.clineindexingignore
```

##### 文件格式
  * 遵循与 `.gitignore` 类似的格式：
    * **空行**：被忽略
    * **注释**：以 `#` 开头的行被视为注释
    * **相对路径**：以 workspace root 为基准的相对路径书写
    * **目录表示**：路径末尾带 `/` 表示目录（可选）
    * **glob 模式**：支持 `*`、`?`、`**` 模式

##### 编写示例
```
# 优先索引的核心目录 (.clineindexingpriority)
src/core/
src/api/
lib/main/

# 特定深度的目录匹配 (.clineindexingpriority)
src/**/models/
src/**/services/

# 特定模式的文件 (.clineindexingpriority)
*.service.ts
*.controller.py
main.*

# 构建产物 (.clineindexingignore)
dist/
build/
out/
*.pyc
*.class

# 测试文件 (.clineindexingignore)
*.test.ts
*.spec.ts
**/tests/
**/__tests__/

```


#### 使用场景

###### 场景 1：只索引核心模块
在大型项目中只索引核心业务逻辑，以提高检索质量并缩短索引时间：

###### 场景 2：只索引特定模式的文件
只索引服务层和控制器层：

###### 场景 3：排除测试/生成代码
只索引实际业务代码：

#### 注意事项

###### 1. 路径基准
- 所有路径均为**以 workspace root 为基准的相对路径**。
- 绝对路径或使用 `../` 的上级目录引用不会生效。

###### 2. 优先级冲突
- 即使在 `.clineindexingpriority` 中指定，只要与 `.clineindexingignore` 匹配就会被排除。
- 排除规则始终优先于优先级规则。

##### 3. 确认运行情况及使用时的注意事项

- 为了在索引时反映更新后的文件，需要重启 VS Code 或执行 `Developer: Reload Window`（`ctrl+shift+p`）
- 可在 VSCode --> Output --> Cline SR 的日志中确认应用情况

  ![image](https://github.sec.samsung.net/user-attachments/assets/93c8748b-3685-41a9-a645-72069cac7f8b)



***

## 故障排查（在 Windows 环境等情况下 Cline<sup>SR</sup> 可以运行，但 Indexing 无法进行时）
 * 在 VS Code 中按 shift+ctrl+P 键，选择 Cline SR: Check Connection。
 * 确认是否出现 '[Ping] Status : 200' 消息，以检查 proxy 设置是否正确完成。 
  <img src="https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/b3d00b74-038e-46a0-91f3-881d3a88b1f9" width="820">

 如果 Check Connection 失败（Status 不为 200），
 ### 1. 在 VS Code 中确认 No Proxy 和 Proxy
  *  [Cline<sup>SR</sup> FAQ：在 VS Code 中设置 No Proxy/Proxy](https://github.sec.samsung.net/codingAssistant/cline/wiki/FAQ-General#%ED%95%B4%EA%B2%B0-%EB%B0%A9%EC%95%88-vs-code%EC%97%90%EC%84%9C-no-proxy-%EB%B0%8F-proxy-%EC%84%A4%EC%A0%95)
 ### 2. 按操作系统设置 Proxy 环境变量
   * **[重要]** 按操作系统：Windows 需要在环境变量 `NO_PROXY` 中，Linux 需要在环境变量 `no_proxy` 中添加 ``aicoding.sec.samsung.net,codei.sec.samsung.net,sec.samsung.net``。 
   * 各操作系统还需要将所在事业场的 proxy 地址添加到环境变量 `HTTPS_PROXY`、`HTTP_PROXY` 中。
   * 详细内容请参考下文。

<details>
<summary>补充信息 1. 按操作系统确认 proxy 的方法</summary>

#### 确认 proxy 设置的方法
- **Windows** 的情况（环境变量中指定了 HTTPS_PROXY、HTTP_PROXY 或 NO_PROXY 时）

    ```sh
    C:\Users>echo %HTTP_PROXY%
    http://10.112.1.184:8080  # 예: 서울 R&D 프록시 (수원과 다름)

    C:\Users>echo %HTTPS_PROXY%
    http://10.112.1.184:8080  # 예: 서울 R&D 프록시 (수원과 다름)
    ```

    <img src="images/faq/faq-general-1.png" width="480">

    ※ `Windows 开始按钮` > `设置` > `系统` > `关于` > `高级系统设置` > `高级` > `环境变量`

- **Linux** 的情况（环境变量中指定了 https_proxy、http_proxy 或 no_proxy 时）

    ```sh
    $ echo $http_proxy
    http://10.112.1.184:8080  # 예: 서울 R&D 프록시 (수원과 다름)

    $ echo $https_proxy
    http://10.112.1.184:8080  # 예: 서울 R&D 프록시 (수원과 다름)
    ```
</details>

<details>
<summary>补充信息 2. 按操作系统设置 NO Proxy 环境变量</summary>

#### Windows：设置环境变量 NO_PROXY
- 在系统环境变量中指定 `NO_PROXY`，设置为不使用 proxy 而直接通信。
  - 变量名：`NO_PROXY`
  - 值：`aicoding.sec.samsung.net,codei.sec.samsung.net,sec.samsung.net`
  - 如果已有该变量，则使用逗号(,)连接。

  ※ `Windows 开始按钮` > `设置` > `系统` > `关于` > `高级系统设置` > `高级` > `环境变量`

#### Linux：设置环境变量 no_proxy
- 在系统环境变量中指定 `no_proxy`，设置为不使用 proxy 而直接通信。
  - 变量名：`no_proxy`
  - 值：`aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net`
  - 如果已有该变量，则使用逗号(,)连接。

- 临时设置的示例：

    ```sh
    export no_proxy=$no_proxy,aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

- 如需永久设置，请添加到 `~/.profile` 等文件中。

    ```sh
    export no_proxy=$no_proxy,aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

  如果已有内容，请追加到后面。

    ```sh
    export no_proxy=(기존항목),aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net
    ```

  要应用更改，请执行以下命令。

    ```sh
    source ~/.profile
    ```

  如果存在 `~/.bash_profile` 或 `~/.bash_login` 文件，建议在其中进行相同设置。

- 使用 Remote SSH 的情况下，在服务器端也需要执行相同的操作。

- 变更后的环境变量可能不会立即反映到 VS Code 进程中，因此请完全关闭 VS Code 后重新运行。

    ```sh
    ps -ef | grep {USER_ACCOUNT} | grep vscode | awk '{print $2}' | xargs kill -9
    ```
</details>


<hr>
<div dir="ltr">
[[:point_left: Hooks| Hooks]]
</div>
<div dir="rtl">
[[Skills :point_right:|Skills]]
</div>
