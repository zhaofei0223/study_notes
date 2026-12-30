`@mention` 是 Cline<sup>SR</sup> 最强大的功能之一，允许你向对话中添加外部上下文。它让你无需复制粘贴即可轻松、便捷地提供特定内容。`@mention` 支持以下类型：

# `@mention` 支持列表
- URL 提及
- 问题（Problems）提及
- 终端（Terminal）提及
- Git 提及
- 文件夹提及
- 文件提及

# 使用方法
## 步骤 1. 输入 `@`
- 在对话输入框中输入 `@`。

<img src="images/basic-features/mention-1.png">

## 步骤 2. 选择所需的上下文
- 从可用选项中选择一个。
- 按 Enter 确认选择，或按 ESC 返回之前的状态。
- 也可以直接输入所需的上下文。

### 选择 URL
- URL 选项引用特定网页。
- 输入 `@` 后，可以复制并粘贴所需的地址。
- 也可以输入以 `http://` 或 `https://` 开头的完整地址。

<img src="images/basic-features/mention-7.png">

> [!NOTE]
> 使用示例：
> ```
> 我想用这个 API 实现身份验证：@https://api.example.com/docs/auth
> 能帮我根据这些文档编写获取 access token 的代码吗？
> ```

> [!NOTE]
> 对于需要登录的内部 Confluence 和 Jira，需要按如下方式进行 AD SSO 登录。
> <img src="images/basic-features/mention-adsso.png">

### 选择 Problems（问题）
- Problems 选项通过调用 VSCode 内置 API `vscode.languages.getDiagnostics()` 引用所有错误和警告。

<img src="images/basic-features/mention-2.png">

- Problems 的内容与 VSCode 的问题（Problems）面板中的内容一致。

<img src="images/basic-features/mention-problems.png">

> [!NOTE]
> 使用示例：
> ```
> 我遇到了这些 TypeScript 错误，不知道怎么修复：@problems
> 能帮我看看哪里出错了以及如何修复吗？
> ```

### 选择 Terminal（终端）
- Terminal 选项引用当前活动终端最近的输出。
- 包括错误信息、构建日志、命令执行结果等。

<img src="images/basic-features/mention-3.png">

- Terminal 的内容与 VSCode 的终端（Terminal）面板中的内容一致。

<img src="images/basic-features/mention-terminal.png">

> [!NOTE]
> 使用示例：
> ```
> 我运行测试时出现了这个错误：@terminal
> 是什么原因导致的，我该怎么修复？
> ```

### 选择 Git Commits
- Git Commits 选项引用特定提交的相关信息，例如 git status、差异（diff）和提交信息。

<img src="images/basic-features/mention-4.png">

> [!NOTE]
> 使用示例：
> ```
> 我认为是这个提交破坏了我们的身份验证流程：@a1b2c3d
> 能解释一下改了什么，以及它为什么可能导致这个问题吗？
> ```

### 选择 Folder（文件夹）
- Folder 选项引用特定文件夹。
- Cline<sup>SR</sup> 可以分析文件夹结构和所有文件内容，帮助你理解多个文件之间的复杂交互。

<img src="images/basic-features/mention-5.png">

> [!NOTE]
> 使用示例：
> ```
> 我想弄清楚应用中的身份验证流程是如何工作的。
> 能解释一下 @/src/auth/ 中文件的结构和相互关系吗？
> ```

### 选择 File（文件）
- File 选项引用特定文件。
- 与 Terminal 选项结合使用时尤其有用。
- 例如，当某个 API 调用失败时，可以同时引用 Terminal 和 File 选项。

<img src="images/basic-features/mention-6.png">

> [!NOTE]
> 使用示例：
> ```
> 我调用 API 时出现了这个错误：@terminal
> 这是我的 API 客户端代码：@/src/api/client.js
> 这是端点实现：@/src/server/routes/users.js
> 我哪里做错了？
> ```

<hr>
<div dir="ltr">
[[:point_left: Ask 模式|Ask-Mode(Eng)]]
</div>
<div dir="rtl">
[[MCP :point_right:|MCP(Eng)]]
</div>