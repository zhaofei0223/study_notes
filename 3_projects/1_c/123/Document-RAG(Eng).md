## Document RAG ([➡️ 中文版指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Document-RAG))

Document RAG 是一个 AI 驱动的知识检索仓库，它将文档和代码`向量化`并存储，从而能够检索与用户查询`语义`相近的信息。Cline<sup>SR</sup> 可以基于用户问题检索相关的文档和代码信息，并将其用于 AI Coding 和知识利用。

- **支持用各种文档/代码构建向量库（Vector Store）**  
  借助 DoXA 引擎，你可以对 PDF、DOCX、PPTX 等多种格式的文档以及源代码进行嵌入（embedding），并注册到向量库中。

- **支持 DRM 保护的文档**  
  受内部 DRM 保护的文档也可以通过创建向量库，在 Cline 中持续用于 AI Coding 和知识检索。

- **基于云的运行环境**  
  由于向量库存储在云环境中，使用相同账号时，同一个向量库可以在各种开发环境（Windows、Linux 等）和多个工作区（Workspace）之间共享使用。这提升了文档和代码知识的可复用性，并提供不随开发环境变化而改变的一致的 AI 检索体验。

---


## 在 Cline<sup>SR</sup> 中创建向量库

<table>
    <thead>
        <tr>
            <th>创建向量库</th>
            <th>通过网页浏览器管理（文件上传与状态检查）</th>
            <th>也可以在 Cline<sup>SR</sup> 中简要查看状态</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <a href="images/document-rag/document-rag-1.png">
                    <img src="images/document-rag/document-rag-1.png"
                         alt="图 1"
                         width="670"/>
                </a>
            </td>
            <td>
                <a href="images/document-rag/document-rag-2.png">
                    <img src="images/document-rag/document-rag-2.png"
                         alt="图 2"
                         width="670"/>
                </a>
            </td>
            <td>
                <a href="images/document-rag/document-rag-3.png">
                    <img src="images/document-rag/document-rag-3.png"
                         alt="图 3"
                         width="650"/>
                </a>
            </td>
        </tr>
    </tbody>
</table>

1. **向量库管理**  
   你可以在 Cline<sup>SR</sup> → Settings → Document RAG Settings 中添加、修改和删除向量库。

2. **创建新的向量库**  
   输入要添加的向量库的名称和描述，然后点击 **Create Vector Store** 按钮。

3. **文件上传**  
   选择已创建的向量库，然后点击 **Open Management Page** 按钮 ![image](images/document-rag/document-rag-4.png) 添加文件。

4. **文件上传限制**  
   你可以通过单独的网页浏览器上传文件。一次最多可上传 5 个文件，并且可以进行多次上传。

5. **检查文件处理状态**  
   你可以在管理页面查看已上传文件的处理状态（`in_progress` / `complete` / `fail` 等），处理完成后即可用于检索（也可以在 Cline<sup>SR</sup> 中确认完成状态）。

---

## 在 Cline<sup>SR</sup> 中将向量库检索结果用作上下文

你可以通过 `Add Context(@)` → `Add Document RAG` 选择一个用于 AI Coding 的向量库。Cline<sup>SR</sup> 会在所选向量库中检索与用户问题相关的信息，并将检索结果用作上下文。

<table>
    <thead>
        <tr>
            <th>从 Add Context(@) / Add Document RAG 中选择向量库</th>
            <th>基于问题进行相似度检索，并将检索结果用于答案生成</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><img src="images/document-rag/document-rag-5.png" alt="图 1" width="600"/></td>
            <td><img src="images/document-rag/document-rag-6.png" alt="图 2" width="650"/></td>
        </tr>
    </tbody>
</table>

---

## 向量库的配置与管理

- 建议不要将所有文档存储在单一仓库中，而是综合考虑**检索质量、管理便捷性和可复用性**，按业务领域或项目为单位组织向量库。

- 如果文档之间关联性较低，或只有特定文档被独立使用，也可以**按文档级别配置单独的向量库**。

- 当文档发生变更需要反映新信息时，需要删除现有向量库并重新上传更新后的文档来管理向量库。

<table>
    <thead>
        <tr>
            <th>向量库配置示例</th>
            <th>示例（Cline<sup>SR</sup>）</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
<pre>

├── Project A Development API Documentation
│   │
│   ├── Project A API Specification.pdf
│   ├── Project A Interface Definition.docx
│   ├── Project A Development Guide.pdf
│   └── Project A Sample Code.docx
│
├── Seoul R&D Campus Development Environment Setup Guide
│   │
│   ├── Samsung Seoul R&D Campus Proxy Setup and Removal Guide.pdf
│   └── VS Code Setup Guide.pdf
│
├── Project B Requirements and Design Documents
│   │
│   ├── Project B Requirements Definition.docx
│   ├── Project B Functional Design.pdf
│   ├── Project B Architecture Document.pptx
│   └── Project B Test Specification.xlsx
│
└── Project B Product/Service Operation Guide
    │
    ├── Project B User Manual.pdf
    ├── Project B Operation Procedures.docx
    ├── Project B Incident Handling Guide.pdf
    └── Project B FAQ.docx
</pre>
            </td>
            <td>
                <img src="images/document-rag/document-rag-7.png" 
                     alt="Image 2" 
                     width="600"/>
            </td>
        </tr>
    </tbody>
</table>



---

## 支持的文档示例

| 文档类型          | 支持的文件格式                                      |
| ---------------------- | ----------------------------------------------------------- |
| 文档               | PDF、DOCX 等（可处理包含图片的文档） |
| 演示文稿           | PPTX 等（可处理包含图片的文档）    |
| 电子表格            | XLSX、CSV                                                    |
| 源代码            | Java、Python、C/C++、JavaScript、SQL                        |
| 网页与文本             | HTML、JSON、TXT                                              |
| 图片                  | PNG、JPG、JPEG、BMP、GIF、TIF、TIFF、JFIF 等（可直接处理图片） |

---

## 向量库共享

对于已创建的向量库，你可以与特定团队/用户共享以便协作使用。

- **前往权限管理页面**  
   在 Cline<sup>SR</sup> 中选择一个向量库，然后点击 **Open Management Page** 按钮 ![image](images/document-rag/document-rag-4.png)，通过浏览器打开**管理页面**。

   然后导航到最右侧的**权限（Permission）标签页**来管理权限。


- **注意（如果要共享的用户尚未注册）：** 要将用户添加到向量库，该用户必须**至少注册过一次 Document RAG**。  

   如果该用户未出现在列表中并显示 **"Not Registered users"**，请让该用户在 Cline<sup>SR</sup> 中至少打开一次 **Document RAG** 页面。这将触发注册 API，并自动注册该用户。  

   该用户无需创建向量库。只需打开 Document RAG 页面即可。

<table>
    <thead>
        <tr>
            <th>创建群组并添加用户</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <img src="images/document-rag/document-rag-8.png"
                     alt="图 1"
                     width="800"/>
            </td>
        </tr>
        <tr>
            <th>为每个用户设置权限</th>
        </tr>
        <tr>
            <td>
                <img src="images/document-rag/document-rag-9.png"
                     alt="图 2"
                     width="800"/>
            </td>
        </tr>
    </tbody>
</table>

共享的向量库会添加到其他用户的列表中，共享的向量库也可以在 Cline<sup>SR</sup> 中使用。
