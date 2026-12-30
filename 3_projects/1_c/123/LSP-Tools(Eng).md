## 什么是 LSP（Language Server Protocol）工具？([➡️ 中文版指南](https://github.sec.samsung.net/CodingAssistant/cline/wiki/LSP-Tools))
 
通过 `LSP Tool`，你可以在 Cline<sup>SR</sup> 中利用语言服务器提供的代码结构信息。LSP Tool 的符号搜索、引用跟踪等功能帮助 Cline<sup>SR</sup> 更好地理解和检索代码结构。它对大型项目、重构、调试以及分析陌生代码库尤其有用。
 - 对于 C/C++、Java、Android 等与构建系统强耦合的项目，如果构建未完成或缺少 compile_commands.json、Gradle 索引等，功能可能受限。
 - Cline<sup>SR</sup> 的 LSP Tool 需要在 VSCode 中安装各编程语言的语言服务器相关插件。（目前仅支持 VSCode IDE）
 
```mermaid
flowchart LR
    C[ClineSR<br/>]
        -->|LSP Tool| L[VSCode Language Server Plugin]
 
    L --> I[Code Structure Information]
 
    I --> C
```
 
这是一项帮助 Cline 在符号级别搜索和理解代码的功能。
- 某个函数定义在哪里？
- 某个变量在哪里被使用？
### 使用示例
 
#### 示例 1：查找函数定义
```
"Where is the processPayment function defined?"
 
LSP Tool Search Result:
       /src/services/payment-service.ts:42
 
       function processPayment(userId: string, amount: number) {
         // ...
       }
```
 
#### 示例 2：查找所有使用位置
```
"I want to delete oldFunction, but where is it being used?"
 
LSP Tool Search Result:
        src/main.ts (lines 10, 15)
        src/handler.ts (line 8)
        tests/test.ts (line 5)
```
 
 
 
## LSP Tool 支持的功能
 
 
| 类别 | LSP 操作 | 说明 |
|---|---|---|
| 代码导航 | `goToDefinition` | 跳转到符号（函数、类、变量等）的定义位置 |
| 代码导航 | `goToImplementation` | 跳转到接口或抽象类的实际实现 |
| 搜索 | `findReferences` | 搜索特定符号被使用的所有位置 |
| 搜索 | `workspaceSymbol` | 在整个项目中搜索符号 |
| 查看信息 | `hover` | 查看符号的类型信息和文档 |
| 查看信息 | `documentSymbol` | 查看文件中的符号列表（函数、类、变量等） |
| 依赖跟踪 | `incomingCalls` | 搜索调用特定函数/方法的位置 |
| 依赖跟踪 | `outgoingCalls` | 查看特定函数/方法调用的函数列表 |
 
 
 
#### 代码导航
- **跳转到函数定义**："显示 processPayment 的定义"
- **跳转到函数实现**："显示实现 Shape 接口的所有类"
#### 搜索
- **查找所有使用位置**："getUserName 在哪里被使用？"
- **搜索整个项目**："查找所有名为 Handler 的类"
#### 查看信息
- **查看函数说明**："sqrt 函数是做什么的？"
- **查看文件结构**："这个文件里有哪些函数/类？"
#### 依赖跟踪
- **谁调用了这个函数？**："显示调用 helper 函数的地方"
- **这个函数调用了什么？**："显示 main 函数中调用的所有函数"
---
### 代码编辑（✨2.3.0 新功能）

| 类别 | LSP 操作 | 说明 |
|---|---|---|
| 代码编辑 | `renameSymbol` | 一次调用即可在整个代码库中重命名符号 |
| 代码编辑 | `deleteSymbol` | 删除符号声明；如果其他位置仍存在引用则会被阻止 |

#### 使用示例

- **重命名符号**："把项目中所有地方的 getUserName 重命名为 getUsername。"
- **删除符号**："查找并清理对 formatOldDate 的引用，然后使用 deleteSymbol 删除该函数。"
---
## 使用方法
 - ClineSR → Settings（⚙️ 图标）→ SR Feature Settings（♥ 爱心图标）→ ✅ Enable LSP Tools in chat
<img src="images/lsp/lsp-1.png" width="60%">

- 勾选 **LSP Tools** 功能后，Cline 将识别 [LSP Tools](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/LSP-Tools#lsp-tool-%EC%A7%80%EC%9B%90-%EA%B8%B0%EB%8A%A5) 功能。
---
 
## 各语言支持情况与前置条件（在 VS Code 中安装具备 lsp-server 功能的插件）
每种语言都需要安装对应的 VSCode 扩展。支持的语言列表将持续扩展。
 
| Language | LSP Server | Extension Marketplace Search Result |
| -- | -- |  -- |
| Python | [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) |  <img src="images/lsp/lsp-2.png" width="80%"> |
| C/C++ | [Clangd - Suitable for large-scale projects](https://marketplace.visualstudio.com/items?itemName=llvm-vs-code-extensions.vscode-clangd) |  <img src="images/lsp/lsp-3.png" width="80%"> |
| | [C/C++ Language Server](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools-extension-pack) | <img src="images/lsp/lsp-4.png" width="80%"> |
| Java | [Language Support for JAVA](https://marketplace.visualstudio.com/items?itemName=redhat.java) |   <img src="images/lsp/lsp-5.png" width="80%"> |
| Kotlin | [Kotlin Language](https://marketplace.visualstudio.com/items?itemName=mathiasfrohlich.Kotlin) |   <img src="images/lsp/lsp-6.png" width="80%"> |
| Typescript | [TS server](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-typescript-next) |   <img src="images/lsp/lsp-7.png" width="80%"> |
 
 
#### 如何验证
1. 点击 VSCode 左侧的 Extensions（扩展）
2. 从下方列表确认安装情况
#### 安装扩展
1. 在 Extensions 中搜索上述名称
2. 点击 "Install" 按钮
3. 重启 VSCode
## 各语言的附加要求
 
### Python / TypeScript 
- 无需特殊构建
- 保存文件时自动建立索引
### C/C++
**前置条件：**
1. **需要构建配置**
- 项目必须使用 CMake 或 Make 构建。
  - 示例：cmake build/ && cmake --build build/
2. **compile_commands.json 至关重要**
- C/C++ 项目需要 compile_commands.json 文件。
  - CMake：使用 -DCMAKE_EXPORT_COMPILE_COMMANDS=ON 标志生成
  - Make：使用 bear 工具生成（bear make）
3. **索引耗时**
- 大型项目可能需要 **10-30 分钟或更久**
- 请等待 VS Code 底部 Clangd 索引完成后，再使用 LSP Tool。
### Java / Kotlin 
**前置条件：**
1. **JDK 安装**
- 需要 JDK 11 或更高版本
2. **需要构建工具**
- 项目必须使用 Maven 或 Gradle 构建
- Maven：mvn clean install
- Gradle：gradle build
3. **索引耗时**
- 可能需要 **10-30 分钟或更久**（取决于项目规模）
- 首次使用 LSP 需等待索引完成
  - 点击 VScode 右下角，确认显示 'Intellisense : ready'
<img src="images/lsp/lsp-8.png" width="40%">
 
---
 
 
## 实际使用效果
 - 当需要使用时，Cline-SR 会自动调用 LSP Tool。
  - "显示这个函数的定义" → 自动使用 LSP
  - "查找所有 getUserName" → 自动使用 LSP
  - "帮我清理这个文件" → 使用 LSP 自动分析代码
 - 如果希望确保使用 LSP Tool，请明确说明 `Use the LSP tool`。
<img src="images/lsp/lsp-9.png" width="70%">

---
## LSP Tool 与其他搜索工具（ripgrep 和 Codebase_Indexing）的区别

### LSP Tool 最适合的场景

#### 1. 需要精确的结构分析时

- 支持**基于 AST 的分析**，能够准确理解代码语义
- 需要精确理解**函数定义、类结构、类型关系**等代码结构时
- **示例：**
  - "查找 AuthService 类中的所有方法"
  - "跟踪一个变量在哪里定义和使用"

#### 2. 需要大量搜索结果时

- 提供**无限制且精确的搜索结果**
- 当触发 Ripgrep 的 **300+ 结果上限和截断**时
- 当语义搜索的 **10~20 条结果上限**不够用时
- **示例：**
  - "识别 Payment 函数的所有引用位置"
  - "影响范围分析"

#### 3. 需要实时反映代码变化时

- **立即反映**代码变更，保持最新状态
- 在 IDE 中修改代码后可进行**即时搜索**
- **示例：**
  - "重构期间重命名变量后立即确认影响范围"


#### 工具对比：优点与缺点

| 维度 | Search_Tool | LSP | Codebase_Indexing |
|-----|---------|-----|----------------------|
| 基于 AST 的结构分析 | | O | |
| 语义搜索 | | | O |
| 实时反映代码变化 | O | O | 需要定期重建索引 |


---
 
## FAQ
 
### Q1. 可以关闭 LSP 功能吗？
**答：** 可以，可以在设置中禁用。
- Cline Settings → SR-Features → 取消勾选 LSP Tool
### Q2. LSP 功能完全不工作
 
**答：** 请尝试以下方法。
1. 打开 Settings
2. 检查 SR-Features → LSP Tool 是否已勾选
3. 取消勾选后再重新勾选
4. 重启 VSCode
### Q3. 只有特定语言不工作（**例如："LSP 对 Python 文件不工作"**）
 
**答：** 请尝试以下方法。目前 Cline 官方支持 [5 种语言](#各语言支持情况与前置条件在-vs-code-中安装具备-lsp-server-功能的插件)，列表将持续扩展。
1. VSCode Extensions（左侧菜单）
2. 搜索 "Pylance"
3. 点击 "Install"
4. 重启 VSCode
5. 重新打开 Python 文件
---