## Document RAG ([➡️ English version Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Document-RAG(Eng)))

Document RAG 是一个 AI 驱动的知识检索库，它将文档和代码进行`向量化`存储，并支持检索与用户查询`语义`相似的信息。在 Cline<sup>SR</sup> 中，可以基于用户的提问检索相关文档与代码信息，用于 AI Coding 及知识利用。

- **支持对各类文档/代码构建 Vector Store**  
  借助 DoXA 引擎，可以将 PDF、DOCX、PPTX 等多种格式的文档以及源代码进行嵌入（embedding）并注册到 Vector Store 中。

- **支持利用应用 DRM 的文档**  
  即使是应用了公司内部 DRM 的文档，也可以通过创建 Vector Store，在 Cline 中持续用于 AI Coding 和知识检索。

- **云端运行环境**  
  Vector Store 保存在云端环境中，只要使用相同账号，就可以在 Windows、Linux 等各种开发环境和多个 Workspace 之间共享并使用同一个 Vector Store。从而提高文档与代码知识的复用性，并无论开发环境如何变化都能提供一致的 AI 检索环境。

---


## Cline<sup>SR</sup>에서 Vector Store 생성하기

<table>
    <thead>
        <tr>
            <th>创建 Vector Store</th>
            <th>通过网页浏览器管理（文件上传与状态查询）</th>
            <th>在 Cline<sup>SR</sup> 中也可简要查看状态</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <a href="images/document-rag/document-rag-1.png">
                    <img src="images/document-rag/document-rag-1.png"
                         alt="图片1"
                         width="670"/>
                </a>
            </td>
            <td>
                <a href="images/document-rag/document-rag-2.png">
                    <img src="images/document-rag/document-rag-2.png"
                         alt="图片2"
                         width="670"/>
                </a>
            </td>
            <td>
                <a href="images/document-rag/document-rag-3.png">
                    <img src="images/document-rag/document-rag-3.png"
                         alt="图片3"
                         width="650"/>
                </a>
            </td>
        </tr>
    </tbody>
</table>

1. **Vector Store 管理**  
   在 Cline<sup>SR</sup> → Settings → Document RAG Settings 中可以添加/修改/删除 Vector Store。

2. **新建 Vector Store**  
   输入要添加的 Vector Store 的名称和 Description，然后点击 **Create Vector Store** 按钮。

3. **文件上传**  
   选择已创建的 Vector Store 后，通过 **Open Management Page** 按钮 ![image](images/document-rag/document-rag-4.png) 即可添加文件。

4. **文件上传限制**  
   可以通过单独的网页浏览器上传文件。一次最多可上传 5 个文件，并且可以继续追加上传。

5. **查看文件处理状态**  
   在 Management Page 中可以查看已上传文件的处理状态（`in_progress` / `complete`/ `fail` 等），处理完成后即可用于检索（在 Cline<sup>SR</sup> 中也可以确认是否完成）

---

## 在 Cline<sup>SR</sup> 中将 Vector Store 检索结果用作 Context

通过 `Add Context(@)` --> `Add Document RAG` 可以选择一个用于 AI Coding 的 Vector Store，Cline<sup>SR</sup> 会在所选的 Vector Store 中检索与用户提问相关的信息，并将该结果用作 Context。

<table>
    <thead>
        <tr>
            <th> 在 Add Context(@) / Add Document RAG 中选择 Vector Store</th>
            <th>执行基于提问的相似度检索后，将检索结果用于生成回答</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="images/document-rag/document-rag-5.png" alt="图片1" width="600"/></td>
            <td><img src="images/document-rag/document-rag-6.png" alt="图片2" width="650"/></td>
        </tr>
    </tbody>
</table>

---

## Vector Store 的组成与管理

- 对于 Vector Store，不建议将所有文档存入同一个存储库，而是建议考虑**检索质量·管理便利性·复用性**，按业务领域或项目为单位划分构建。

- 当文档之间关联性较低，或只有特定文档被独立使用时，也可以**按文档为单位构建单独的 Vector Store**。

- 当由于文档变更而需要反映新信息时，需要采用删除既有 Vector Store 后重新上传变更后文档的方式进行管理。

<table>
    <thead>
        <tr>
            <th>Vector Store 组成示例</th>
            <th>示例（Cline<sup>SR</sup>）</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
<pre>

├── 项目 A 开发 API 文档
│   │
│   ├── 项目 A API Specification.pdf
│   ├── 项目 A Interface 定义书.docx
│   ├── 项目 A 开发指南.pdf
│   └── 项目 A Sample Code.docx
│
├── 首尔R&D园区开发环境配置指南
│   │
│   ├── 三星首尔R&D园区 Proxy 设置与解除指南.pdf
│   └── VS Code 配置指南.pdf
│
├── 项目 B 需求与设计文档
│   │
│   ├── 项目 B 需求定义书.docx
│   ├── 项目 B 功能设计书.pdf
│   ├── 项目 B Architecture 文档.pptx
│   └── 项目 B Test Specification.xlsx
│
└── 项目 B 产品/服务运营指南
    │
    ├── 项目 B 用户手册.pdf
    ├── 项目 B 运营流程书.docx
    ├── 项目 B 故障处理指南.pdf
    └── 项目 B FAQ.docx
</pre>
            </td>
            <td>
                <img src="images/document-rag/document-rag-7.png" 
                     alt="이미지2" 
                     width="600"/>
            </td>
        </tr>
    </tbody>
</table>



---

## 支持的文档示例

| 文档类型                | 支持的文件格式                                                   |
| -------------------- | ---------------------------------------------------------- |
| 文档（Document）         | PDF、DOCX 等（可处理包含图片的文档）                            |
| 演示文稿（Presentation） | PPTX 等（可处理包含图片的文档）                                 |
| 电子表格（Spreadsheet）  | XLSX、CSV                                                  |
| 源代码（Source Code）   | Java、Python、C/C++、JavaScript、SQL                       |
| 网页/文本（Web & Text）    | HTML、JSON、TXT                                            |
| 图片（Image）           | PNG、JPG、JPEG、BMP、GIF、TIF、TIFF、JFIF 等（可处理图片本身） |

---

## Vector Store 共享

 对于已创建的 Vector Store，可以共享给特定团队/用户使用。

- **进入 Permission 管理页面**  
  在 Cline<sup>SR</sup> 中选择 Vector Store 后，点击 **Open Management Page** 按钮 ![image](images/document-rag/document-rag-4.png)，通过浏览器打开 **Management Page**

  然后转到最右侧的 **Permission 标签页**，即可进行权限管理。

- **注意（当要共享的用户尚未注册时）：** 要将用户添加到 Vector Store，该用户必须在 **Document RAG 中至少注册过一次。**

  如果用户未出现在列表中并显示 "Not Registered users"，请引导该用户在 Cline<sup>SR</sup> 中至少打开一次 **Document RAG** 页面。页面被访问时将调用注册 API，用户会被自动注册。

  用户无需单独创建 Vector Store。**只需访问一次 Document RAG 页面即可。**

<table>
    <thead>
        <tr>
            <th>创建 Group 并添加用户</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <img src="images/document-rag/document-rag-8.png"
                     alt="图片1"
                     width="800"/>
            </td>
        </tr>
        <tr>
            <th>按用户设置权限</th>
        </tr>
        <tr>
            <td>
                <img src="images/document-rag/document-rag-9.png"
                     alt="图片2"
                     width="800"/>
            </td>
        </tr>
    </tbody>
</table>

被共享的 Vector Store 会添加到其他用户的列表中，在 Cline<sup>SR</sup> 中也可以使用被共享的 Vector Store。

---

## Trouble Shooting（Error: Failed to establish a socket connection）

Document RAG 会使用 `agent.sec.samsung.net` 域名。当打开 Document RAG 页面时出现如下错误

```
Error: Failed to establish a socket connection to proxies: ...
```


需要将 `agent.sec.samsung.net` 添加到 Linux 的 no_proxy（Linux）/ NO_PROXY（Windows）以及 VS Code 等插件的设置中。


[参考--解决方案：在 VS Code 中设置 No Proxy 和 Proxy](https://github.sec.samsung.net/CodingAssistant/cline/wiki/FAQ-General#%ED%95%B4%EA%B2%B0-%EB%B0%A9%EC%95%88-vs-code%EC%97%90%EC%84%9C-no-proxy-%EB%B0%8F-proxy-%EC%84%A4%EC%A0%95)


