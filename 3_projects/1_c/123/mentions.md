`@mention` 是 Cline<sup>SR</sup> 最强大的功能之一，允许向对话中添加外部上下文。它帮助用户无需复制粘贴特定内容，即可轻松便捷地提供信息。`@mention` 支持以下类型。

# `@mention` 支持列表
- URL mentions（URL 引用）
- Problem mentions（问题引用）
- Terminal mentions（终端引用）
- Git mentions（Git 引用）
- Folder mentions（文件夹引用）
- File mentions（文件引用）

# 使用方法
## 步骤 1. 输入 `@`
- 在对话输入框中输入 `@`。

<img src="images/basic-features/mention-1.png">

## 步骤 2. 选择所需的上下文
- 从多个选项中选择其一。
- 按回车键即可选定；如需返回上一步，按 ESC。
- 也可以直接输入所需的上下文内容来使用。

### 选择 URL
- URL 选项用于引用特定网页。
- 在 `@` 之后复制粘贴所需地址即可使用。
- 也可以直接输入以 `http://` 或 `https://` 开头的完整地址。

<img src="images/basic-features/mention-7.png">

> [!NOTE]
> 使用示例
> ```
> I'm trying to implement authentication with this API: @https://api.example.com/docs/auth
> Can you help me write the code to get an access token based on these docs?
> ```

> [!NOTE]
> 对于需要登录的内部 confluence、jira，需要像下图那样进行 AD SSO 登录。
> <img src="images/basic-features/mention-adsso.png">

### 选择 Problems
- Problems 选项会调用 VSCode 的内置 API `vscode.languages.getDiagnostics()`，引用所有的 error 与 warning。

<img src="images/basic-features/mention-2.png">

- Problems 的内容与 VSCode 的 Problems 面板一致。

<img src="images/basic-features/mention-problems.png">

> [!NOTE]
> 使用示例
> ```
> I'm getting these TypeScript errors and I'm not sure how to fix them: @problems
> Can you help me understand what's wrong and how to fix it?
> ```

### 选择 Terminal
- Terminal 选项会引用当前活动终端的最近输出。
- 包括错误信息、构建日志、命令执行结果等。

<img src="images/basic-features/mention-3.png">

- Terminal 的内容与 VSCode 的 Terminal 面板一致。

<img src="images/basic-features/mention-terminal.png">

> [!NOTE]
> 使用示例
> ```
> I'm getting this error when running my tests: @terminal
> What's causing this and how can I fix it?
> ```

### 选择 Git Commits
- Git Commits 选项会引用特定 commit 的 git status、diffs、commit messages 等相关信息。

<img src="images/basic-features/mention-4.png">

> [!NOTE]
> 使用示例
> ```
> I think this commit broke our authentication flow: @a1b2c3d
> Can you explain what changed and why it might be causing the issue?
> ```

### 选择 Folder
- Folder 选项用于引用特定文件夹。
- 借助它，Cline<sup>SR</sup> 可以查看文件夹的结构与所有文件内容，从而理解多个文件之间复杂的相互关系。

<img src="images/basic-features/mention-5.png">

> [!NOTE]
> 使用示例
> ```
> I'm trying to understand how the authentication flow works in my app.
> Can you explain the structure and relationships between the files in @/src/auth/?
> ```

### 选择 File
- File 选项用于引用特定文件。
- 与 Terminal 选项结合使用时尤其有用。
- 如下例所示，当 API 调用失败时，可以同时引用 Terminal 选项与 File 选项。

<img src="images/basic-features/mention-6.png">

> [!NOTE]
> 使用示例
> ```
> I'm getting this error when calling my API: @terminal
> Here's my API client code: @/src/api/client.js
> And the endpoint implementation: @/src/server/routes/users.js
> What am I doing wrong?
> ```

<hr>
<div dir="ltr">
[[:point_left: 询问模式|Ask-Mode]]
</div>
<div dir="rtl">
[[MCP :point_right:|MCP]]
</div>