## 什么是 LSP（Language Server Protocol）Tool？ ([➡️ English version Guide](https://github.sec.samsung.net/CodingAssistant/cline/wiki/LSP-Tools(Eng)))

利用 `LSP Tool`，可以在 Cline<sup>SR</sup> 中使用语言服务器（language server）提供的代码结构信息。`LSP Tool` 通过符号探索、引用追踪等功能，帮助 Cline<sup>SR</sup> 更好地理解和检索代码结构。在大型项目、重构、调试以及分析不熟悉的代码库时非常有用。
- C/C++、Java、Android 等项目与构建系统关联紧密，如果未完成构建，或者缺少 compile_commands.json、Gradle 索引等，功能可能受限。
- Cline<sup>SR</sup> 的 LSP Tool 需要安装 VS Code 内各编程语言对应的 language server 相关插件。（目前仅支持 VSCode IDE）

```mermaid
flowchart LR
    C[ClineSR<br/>]
        -->|LSP Tool| L[VSCode Language Server Plugin]

    L --> I[Code Structure Information]

    I --> C
```

这是帮助 Cline<sup>SR</sup> 以符号（symbol）为单位更好地检索和理解代码的功能。
- 函数定义在哪里
- 变量在哪里被使用

### 使用示例

#### 示例 1：查找函数定义
```
"processPayment 함수가 어디에 정의되어 있어?"

LSP Tool 검색 결과:
       /src/services/payment-service.ts:42

       function processPayment(userId: string, amount: number) {
         // ...
       }
```

#### 示例 2：查找所有使用位置
```
"oldFunction을 삭제하고 싶은데 어디서 쓰고 있어?"

LSP Tool 검색 결과:
        src/main.ts (라인 10, 15)
        src/handler.ts (라인 8)
        tests/test.ts (라인 5)
```



## LSP Tool 支持的功能


| Category | LSP Operation | Description |
|---|---|---|
| 代码跳转 | `goToDefinition` | 跳转到符号（函数、类、变量等）的定义位置 |
| 代码跳转 | `goToImplementation` | 跳转到接口或抽象类的实际实现位置 |
| 查找 | `findReferences` | 检索特定符号被使用的所有位置 |
| 查找 | `workspaceSymbol` | 在整个项目中检索符号 |
| 信息查看 | `hover` | 查看符号的类型信息与文档 |
| 信息查看 | `documentSymbol` | 查看文件内的函数、类、变量等符号列表 |
| 依赖追踪 | `incomingCalls` | 检索调用特定函数/方法的位置 |
| 依赖追踪 | `outgoingCalls` | 查看特定函数/方法调用的函数列表 |



#### 代码跳转
- **跳转到函数定义**："processPayment 정의를 보여줘"
- **跳转到函数实现**："Shape 인터페이스를 구현한 모든 클래스를 보여줘"

#### 查找 
- **查找所有使用位置**："getUserName이 어디서 쓰이고 있어?"
- **全项目检索**："Handler라는 이름의 모든 클래스를 찾아"

#### 信息查看 
- **查看函数说明**："sqrt 함수가 뭐하는 거야?"
- **查看文件结构**："이 파일에 어떤 함수/클래스가 있어?"

#### 依赖追踪 
- **谁调用了这个函数？**："helper 함수를 호출하는 곳들을 보여줘"
- **这个函数调用了什么？**："main 함수에서 호출되는 모든 함수를 보여줘"



---

### 代码编辑（✨ 2.3.0 新功能）

| 类别 | LSP 功能 | 说明 |
|---|---|---|
| 代码编辑 | `renameSymbol` | 通过一次调用在整个代码库中重命名符号。 |
| 代码编辑 | `deleteSymbol` | 删除符号的声明。如果该符号在其他地方被引用，删除会被阻止。 |

#### 使用示例

- **重命名符号**："프로젝트 전체에서 getUserName을 getUsername으로 변경해 줘."
- **删除符号**："formatOldDate를 참조하는 곳을 찾아 정리한 다음, deleteSymbol을 사용해 해당 함수를 삭제해 줘."

---

## 使用方法
 - Cline<sup>SR</sup>--> Settings (⚙️Icon) --> SR Feature Settings (♥ Looking Icon) --> ✅ Enable LSP Tools in chat

<img src="images/lsp/lsp-1.png" width="60%">

- **LSP Tools** 功能勾选完成后，Cline<sup>SR</sup> 会识别 [LSP Tools](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/LSP-Tools#lsp-tool-%EC%A7%80%EC%9B%90-%EA%B8%B0%EB%8A%A5) 功能。

---

## 5 种支持语言及所需条件（在 VS Code 中安装包含 lsp-server 功能的插件）
每种语言都需要相应的 VSCode 扩展。支持的语言将持续扩充。

| 语言 | LSP 服务器 | Extension Marketplace 搜索结果 |
| -- | -- |  -- |
| Python | [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) |  <img src="images/lsp/lsp-2.png" width="80%"> |
| C/C++ | [Clangd - 适合大型项目](https://marketplace.visualstudio.com/items?itemName=llvm-vs-code-extensions.vscode-clangd) |  <img src="images/lsp/lsp-3.png" width="80%"> |
| | [C/C++ Language Server](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools-extension-pack) | <img src="images/lsp/lsp-4.png" width="80%"> |
| Java | [Language Support for JAVA](https://marketplace.visualstudio.com/items?itemName=redhat.java) |   <img src="images/lsp/lsp-5.png" width="80%"> |
| Kotlin | [Kotlin Language](https://marketplace.visualstudio.com/items?itemName=mathiasfrohlich.Kotlin) |   <img src="images/lsp/lsp-6.png" width="80%"> |
| Typescript | [TS server](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-typescript-next) |   <img src="images/lsp/lsp-7.png" width="80%"> |


#### 确认方法
1. 点击 VSCode 左侧的 Extensions（扩展）
2. 在下方列表中确认是否已安装


#### 安装扩展
1. 在 Extensions 中搜索上述名称
2. 点击 "Install" 按钮
3. 重启 VSCode

## 各语言的其他必要条件

### Python / TypeScript 
- 无需特殊构建
- 保存文件时自动索引

### C/C++
**前置条件：**
1. **需要构建配置**
- 必须使用 CMake 或 Make 构建项目。
  - 例如：cmake build/ && cmake --build build/

2. **必须提供 compile_commands.json**
- C/C++ 项目需要 compile_commands.json 文件。
  - CMake：使用 -DCMAKE_EXPORT_COMPILE_COMMANDS=ON 标志生成
  - Make：使用 bear 工具生成（bear make）

3. **索引时间**
- 大型项目可能需要 **10~30 分钟** 以上
- 使用 LSP Tool 之前，请等待 VS Code 底部的 Clangd 索引完成。


### Java / Kotlin 
**前置条件：**
1. **安装 JDK**
- 需要 JDK 11 及以上


2. **需要构建工具**
- 需要使用 Maven 或 Gradle 构建项目
- Maven：mvn clean install
- Gradle：gradle build

3. **索引时间**
- 可能需要 **10~30 分钟** 以上（取决于项目规模）
- 首次使用 LSP 时需要等待索引完成
  - 点击 VSCode 右下角，确认 'Intellisense : ready'

<img src="images/lsp/lsp-8.png" width="40%">



---


## 实际使用效果
 - 当需要使用 LSP Tool 时，Cline<sup>SR</sup> 会自动调用 LSP Tool。
  - "이 함수의 정의를 보여줘" → 自动使用 LSP
  - "getUserName을 모두 찾아" → 自动使用 LSP
  - "이 파일을 정리해줘" → 自动使用 LSP 分析代码
 - 如果希望确保使用 LSP Tool，请明确说明 "LSP 툴을 사용해"。
<img src="images/lsp/lsp-9.png" width="70%">


---

## 与现有 Search_Tool（ripgrep）和 Codebase_Indexing 的区别

### LSP 工具更优的场景

#### 1. 需要精确的结构分析时

- 支持 **基于 AST 的分析**，可以准确把握代码的语义
- 当需要**精确理解代码结构**时，如函数定义、类结构、类型关系等
- **示例：**
  - "찾아 AuthService 클래스의 모든 메서드"
  - "변수가 어디서 정의되고 사용되는지 추적"

#### 2. 需要大量检索结果时

- 提供不受限制的精确检索结果
- 遇到 Ripgrep 的 **超过 300 条即丢弃的限制** 时
- Semantic search 的 **10~20 条限制** 不够用时
- **示例：**
  - "Payment 함수의 모든 참조 위치 파악"
  - "영향도 분석"

#### 3. 实时反映代码变更很重要时

- **立即反映**代码变更，保持最新状态
- 在 IDE 中修改代码后可以**立即检索**
- **示例：**
  - "리팩토링 중 변수명 변경 후 즉시 영향 범위 확인"


#### 各工具优缺点对比

| 基准 | Search_Tool| LSP | Codebase_Indexing |
|-----|---------|-----|----------------------|
| 基于 AST 的结构分析 | | O | |
| 语义检索 | | | O |
| 实时反映代码变更 | O | O | 需要周期性 reindexing |


---

## FAQ

### Q1. 可以关闭 LSP 功能吗？
**A.** 可以，在设置中关闭。
- Cline<sup>SR</sup> 设置 → SR-Features → 取消勾选 LSP Tool

### Q2. LSP 功能完全无法运行

**A.** 请尝试以下方法。
1. 打开设置 
2. 检查 SR-Features → LSP Tool 是否已勾选
3. 取消勾选后重新勾选
4. 重启 VSCode

### Q3. 只在特定语言下无法使用（**例如 "Python 文件中 LSP 无法使用"**）

**A.** 请尝试以下方法。目前 Cline<sup>SR</sup> 官方支持 [5 种语言](#5종-지원-언어-및-필요-사항-vs-code-에서-lsp-server-기능이-포함된-플러그인-설치)，并将逐步扩充。
1. VSCode Extensions（左侧菜单）
2. 搜索 "Pylance"
3. 点击 "Install"
4. 重启 VSCode
5. 重新打开 Python 文件

---


