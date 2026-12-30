Debug Mode 是 Cline<Sup>SR</Sup> 中的一个专门用于系统性调试和排障的模式。它通过 Debug Agent 提供强大的调试工具，支持设置断点、检查变量和逐行执行代码的实时调试会话。你可以通过聊天窗口使用 `/debug` 斜杠命令访问它。

## 核心功能

> [!NOTE] 
> - **实时调试**- 基于实际运行时行为实时调试代码 
> - **断点管理**- 策略性地设置、移除和列出断点 
> - **变量检查**- 检查局部、全局或所有作用域的变量 
> - **表达式求值**- 通过求值任意有效表达式来验证假设 
> - **步进导航**- 系统性地跳过、进入或跳出函数 
> - **根因分析** - 识别问题的根本原因，而不仅是表面症状

---


## 快速开始

### 前置条件 📒

使用 Debug Mode 之前，需要确保调试环境已正确设置：

#### 1. 安装对应语言的调试扩展

Debug Mode 需要适用于你所使用编程语言的调试器扩展。请为你的语言安装推荐的扩展：

>**对于 JavaScript/TypeScript：**
>- ✅ 安装内置的 **JavaScript Debugger**（VS Code 自带）
>-  无需额外安装

>**对于 Python：**
>-  从 VS Code Marketplace 安装 **Python 扩展**
>-  其中包含 Python 调试器（debugpy）

>**对于其他语言：**
>-  安装提供调试支持的相应语言扩展
>-  示例：Java (Red Hat)、C# (Microsoft)、Go (Google) 等

---

#### 2. ⚙️ 确保存在用于执行配置的 launch.json _(或者直接让 cline 生成它😁)_

在项目根目录创建或更新 `.vscode/launch.json` 文件，以定义调试期间代码的执行方式：

**JS/TS 语言的 launch.json 示例：**

**JavaScript/TypeScript：**
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "node",
      "request": "launch",
      "name": "Debug JavaScript/TypeScript",
      "program": "${workspaceFolder}/index.js",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal"
    }
  ]
}
```

---

#### 3. ✅ 验证调试环境

开始调试会话之前：

1. **确认所有依赖均已安装**

2. **测试你的 launch 配置是否可用**
   - 按 `F5` 或进入 Run and Debug 面板
   - 选择你的配置并运行一次

3. **确保要调试的文件存在且可访问**


---

### 进入 Debug Mode

要进入 Debug Mode，请在聊天中使用 `/debug` 斜杠命令并附上具体的调试场景：

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/404/38ddfb5b-49ae-43bb-b2c6-7b1f7b08d1c9)


**示例 1：调试测试失败**
```
/debug I get a test failure like this; can you debug it?

FAILED tests/test_timer.py::TestTimerStop::test_stop_when_running_succeeds - assert False == True
```

**示例 2：调试空值问题**
```
/debug Can you find the point in this code where the userData variable becomes null?
```

**示例 3：调试函数返回意外结果**
```
/debug The calculateTotal() function returns 0 when it should return 100. Can you debug this?
```

**示例 4：调试性能问题**
```
/debug This API endpoint is taking 5 seconds to respond. Can you debug where the bottleneck is?
```

**示例 5：调试特定错误**
```
/debug I'm getting a TypeError: Cannot read property 'name' of undefined at line 45 in userController.js. Can you debug this?
```

- 这将激活 Debug Mode，并使 Cline<sup>SR</sup> Debug Agent 提供的所有调试工具可用。
- Debug Agent 服务器在设置中启用调试模式时启动，运行在 localhost 上，使用 30441–30460 端口（根据可用性自动选择）。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/404/8769ddf6-0cd9-4605-8ce8-7fba3874e535)



---
### 演示视频


https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/b5a8b855-bcbc-4fc6-a8c2-5b9c607897b9


视频演示了 is_valid() 函数中一个条件语句错误的小 bug 的调试过程。它首先添加断点，然后启动调试会话来调试代码中的问题。它使用 step_over、eval_expression、continue_execution 等导航工具来定位根本原因。找到根因后，它停止调试并询问用户是否让 Cline<sup>SR</sup> 应用修复。它应用了修复并完成了任务。



### 工具参考
Debug Mode 中可用调试工具的列表。

| 工具 | 说明 | 关键参数 |
|------|-------------|---------------|
| `start_debugging` | 为特定文件启动调试会话 | `fileFullPath`, `workingDirectory` |
| `stop_debugging` | 停止当前调试会话 | - |
| `add_breakpoint` | 在特定行设置断点 | `fileFullPath`, `lineContent` |
| `remove_breakpoint` | 移除特定断点 | `fileFullPath`, `lineContent` |
| `clear_all_breakpoints` | 一次性清除所有断点 | - |
| `list_breakpoints` | 查看当前设置的所有断点 | - |
| `step_over` | 执行当前行但不进入函数内部 | - |
| `step_into` | 进入当前行调用的函数内部 | - |
| `step_out` | 跳出当前函数 | - |
| `continue_execution` | 继续运行直到下一个断点或执行完成 | - |
| `restart_debugging` | 使用相同配置从头重启会话 | - |
| `get_variables_values` | 在当前执行点检查变量值 | `scope`（"local"、"global" 或 "all"） |
| `evaluate_expression` | 求值任意有效表达式 | `expression` |



---

## 六步调试工作流

- `/debug` 命令会将整个聊天的模式从 ask/plan/act 切换到 Debug 模式。
- 用户可以点击 '+' 图标新建聊天会话来退出 Debug 模式。

![Mode_change](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/62c90e34-9bcf-419b-9d8e-a223bebd945f)

### 步骤 1：设置初始断点

使用 `add_breakpoint` 在报告问题的入口点设置断点。选择在问题流程中一定会执行的行。

![Breakpoint](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/3b8d2c7c-ba01-4eea-b2ca-3d4bb311999e)

---

### 步骤 2：设置策略性断点（可选）

在以下位置添加额外断点：
- 函数入口点，用于检查参数
- 关键决策点（if 语句、循环）
- 发生数据转换的区域
- 可疑操作的前后

---

### 步骤 3：启动调试会话

- 使用 `start_debugging` 启动调试会话。需提供正确的 `fileFullPath` 和 `workingDirectory`。
- 当用户在弹窗中选择 _**Default Configuration**_ 时，调试会话即开始，如图所示。
- 调试会话启动后，用户界面可能会切换到 "Run and Debug" 标签页，请返回 Cline<sup>SR</sup> 聊天窗口查看调试过程。

![start_debugging](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/09557b8d-ff88-4068-b76f-227c41a5eff4)



执行将自动在初始断点处暂停。
> [!NOTE]
> - _Cline<sup>SR</sup> 可以在无需用户干预的情况下自动使用"调试工具栏"中的工具。_
> - _它可以根据调试需要自动单步跳过、继续或暂停执行。_

![Navigation1](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/9c196924-608f-4473-af1f-154bdb8d97f1)



---

### 步骤 4：导航与检查

使用以下工具在代码中移动：

| 操作 | 工具 | 用途 |
|--------|------|---------|
| 执行当前行但不进入函数内部 | `step_over` | 移动到当前作用域的下一行 |
| 进入函数调用 | `step_into` | 深入函数内部 |
| 退出当前函数 | `step_out` | 返回调用方 |
| 继续执行 | `continue_execution` | 运行到下一个断点 |
| 检查变量值 | `get_variables_values` | 检查局部、全局或所有变量 |
| 验证假设 | `evaluate_expression` | 求值任意有效表达式 |

![Navigation2](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/0d043bbf-4ae7-4083-b122-c6f9cfd08ef4)


![eavl_expression](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/011c5ee5-1de9-472b-ba5b-b08fb2d0ca70)


---

### 步骤 5：定位根本原因

持续单步执行和检查，直到到达出现问题的行。然后应用**根因分析框架**（见下文）。

![Root_cause](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/6c9793da-587e-48ad-9323-b347acf06e8b)


---

### 步骤 6：提出修复建议并清理

会提出修复建议，并请求用户批准后才应用。完成后，清理流程将开始并移除所有断点，从而结束对话。

![fixes](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/8ba5e555-b655-4fc0-8a27-3bd65863ac52)
![cleanup](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/75daec6e-4018-4911-95c8-779e9ac6811d)


## 根因分析框架

### 表面症状与根本原因

| 概念 | 定义 | 示例 |
|---------|------------|---------|
| **症状（Symptom）** | 你观察到的异常现象 | "变量 X 在第 45 行为 null" |
| **根本原因（Root Cause）** | 症状为什么会出现 | "变量 X 为 null，是因为函数 Y 由于连接字符串错误导致数据库查询失败而返回了 null" |

### 排查流程

1. **识别症状**：具体是什么不对？
2. **追问"为什么？"**：为什么会发生这种情况？
3. **向上追溯**：在症状处设置断点，重新运行，逐步执行
4. **找到源头**：持续追问"为什么"，直到找到数据入口点或基本假设失效之处
5. **验证根因**：解释从源头到症状的完整因果链


### 排查示例

**场景**：函数意外返回 null

| 步骤 | 发现 | 操作 |
|------|---------|--------|
| 1 | 发现 user 对象为 null | 在 `getUserById()` 中设置断点 |
| 2 | 发现 `getUserById()` 返回 null | 在函数内部设置断点 |
| 3 | 发现数据库查询失败 | 检查连接参数 |
| 4 | 发现连接字符串错误 | 找到根本原因 |


---
## 最佳实践

1. 明确指出需要调试的具体问题/函数/文件。示例：
```
/debug the function `is_enabled()` which returns null instead of boolean.
```
2. 如有需要，可以要求显示函数/变量的输出。示例：
```
/debug fetch the variable `board` value at each iteration of the `fill_board()` function.
```

> 注：Debug Mode 目前仅在 Cline<Sup>SR</Sup> 的 VSCode 版本中可用。
