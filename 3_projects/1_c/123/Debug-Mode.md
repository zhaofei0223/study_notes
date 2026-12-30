Debug 模式专为系统化的调试与问题解决而设计。它提供支持断点、变量检查、单步代码执行等功能的调试会话。可通过 Chat 窗口中的 `/debug` 斜杠命令进入。

## 主要功能

> [!NOTE] 
> - **实时调试（Live Debugging）** - 通过实际运行时行为进行实时代码调试
> - **断点管理** - 策略性地设置、移除断点并查看列表
> - **变量检查** - 检查局部、全局或所有作用域的变量
> - **表达式求值** - 对任意有效表达式求值以验证假设
> - **单步导航** - 逐行跳过、进入或退出函数
> - **根因分析** - 识别问题的根本原因而非表面症状

---


## 开始使用

### 前置条件 📒

使用 Debug 模式之前，需要确认调试环境已正确设置：

#### 1. 按语言安装调试扩展

需要与所使用编程语言匹配的调试器扩展。请安装适合你所使用语言的推荐扩展：

>**JavaScript/TypeScript：**
>- ✅ 使用内置的 **JavaScript Debugger**（VS Code 自带）
>- 无需额外安装

>**Python：**
>- 在 VS Code 市场安装 **Python Extension**
>- 已包含 Python 调试器（debugpy）

>**其他语言：**
>- 安装提供调试支持的相应语言扩展
>- 例如：Java（Red Hat）、C#（Microsoft）、Go（Google）等

---

#### 2. ⚙️ 确认存在用于运行配置的 launch.json _（或者让 Cline 为你生成😁）_

在项目根目录下创建或更新 `.vscode/launch.json` 文件，以定义调试期间代码的运行方式：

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

#### 3. ✅ 确认调试环境

开始调试会话之前：

1. **确认所有依赖已安装**

2. **测试 launch 配置是否可用**
   - 按 `F5` 或进入 Run and Debug 面板
   - 选择配置并运行一次

3. **确认要调试的文件存在且可访问**


---

### 进入 Debug 模式

要进入 Debug 模式，请在聊天中使用 `/debug` 斜杠命令并附上特定的调试场景：

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/404/38ddfb5b-49ae-43bb-b2c6-7b1f7b08d1c9)



**示例 1：调试测试失败**
```
/debug 다음과 같은 테스트 실패가 발생해. 디버깅해줘

FAILED tests/test_timer.py::TestTimerStop::test_stop_when_running_succeeds - assert False == True
```

**示例 2：调试 null 值问题**
```
/debug userData 변수가 null이 되는 지점을 찾아줘
```

**示例 3：调试返回意外结果的函数**
```
/debug calculateTotal() 함수가 100을 반환해야 하는데 0을 반환해. 디버깅해줘.
```

**示例 4：调试性能问题**
```
/debug API 엔드포인트가 응답하는 데 5초가 걸려. 병목 지점을 찾아줘.
```

**示例 5：调试特定错误**
```
/debug TypeError: Cannot read property 'name' of undefined at line 45 in userController.js 가 발생해.
```

- 该命令会启用 Debug 模式，使你可以使用 Cline<sup>SR</sup> Debug Agent 提供的所有调试工具。
- Debug Agent 服务器会在设置中启用 Debug 模式时启动，根据可用性使用 30441–30460 端口在 `localhost` 上运行。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/404/8769ddf6-0cd9-4605-8ce8-7fba3874e535)



---
### 演示视频

https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/b5a8b855-bcbc-4fc6-a8c2-5b9c607897b9


该视频展示了调试 is_valid() 函数中一个小 bug 的过程。其中有一个条件语句写错了。首先添加断点，然后启动调试会话来调试代码问题。通过 step_over、eval_expression、continue_execution 等工具找到了根本原因。发现根本原因后，停止调试并询问用户是否应用修复。应用修复并完成任务。



### 工具参考
以下是 Debug 模式中可用的工具列表。

| 工具 | 说明 | 主要参数 |
|------|-------------|---------------|
| `start_debugging` | 针对特定文件启动调试会话 | `fileFullPath`、`workingDirectory` |
| `stop_debugging` | 停止当前调试会话 | - |
| `add_breakpoint` | 在特定行设置断点 | `fileFullPath`、`lineContent` |
| `remove_breakpoint` | 移除特定断点 | `fileFullPath`、`lineContent` |
| `clear_all_breakpoints` | 一次性移除所有断点 | - |
| `list_breakpoints` | 查看当前已设置的所有断点 | - |
| `step_over` | 不进入函数直接执行当前行 | - |
| `step_into` | 进入当前行的函数调用内部 | - |
| `step_out` | 从当前函数中退出 | - |
| `continue_execution` | 恢复执行直到下一个断点或完成 | - |
| `restart_debugging` | 以相同配置从头重启会话 | - |
| `get_variables_values` | 检查当前执行位置的变量值 | `scope`（"local"、"global" 或 "all"） |
| `evaluate_expression` | 对任意有效表达式求值 | `expression` |



---

## 六步调试工作流

- `/debug` 命令会将整个会话从 ask/plan/act 模式切换到 Debug 模式。
- 用户可以点击 '+' 图标开始新的聊天会话，从而退出 Debug 模式。

![Mode_change](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/62c90e34-9bcf-419b-9d8e-a223bebd945f)


### 第 1 步：设置初始断点

使用 `add_breakpoint` 在报告问题的入口处设置断点。选择在问题发生流程中一定会执行的行。

![Breakpoint](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/3b8d2c7c-ba01-4eea-b2ca-3d4bb311999e)


---

### 第 2 步：策略性设置断点（可选）

在以下位置设置额外的断点：
- 用于检查参数的函数入口
- 关键决策点（if 语句、循环）
- 发生数据转换的区域
- 可疑操作的前后

---

### 第 3 步：启动调试会话

- 使用 `start_debugging` 启动调试会话。请提供正确的 `fileFullPath` 和 `workingDirectory`。
- 如果用户在弹窗中选择 ***Default Configuration***，调试会话即会启动。
- 调试会话启动后，用户可以进入 "Run and Debug" 标签页。要查看调试情况，请回到 Cline<sup>SR</sup> Chat 窗口。

![start_debugging](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/09557b8d-ff88-4068-b76f-227c41a5eff4)


执行会自动在初始断点处暂停。
> [!NOTE]
> - _Cline<sup>SR</sup> 无需用户干预即可自动使用 "Debug toolbar" 中的工具。_
> - _可根据调试需要自动执行 stepover、continue、pause execution。_

![Navigation1](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/9c196924-608f-4473-af1f-154bdb8d97f1)


---

### 第 4 步：导航与检查

使用以下工具在代码中导航：

| 操作 | 工具 | 目的 |
|--------|------|---------|
| 不进入函数直接执行行 | `step_over` | 移动到当前作用域的下一行 |
| 进入函数调用内部 | `step_into` | 深入函数内部 |
| 从当前函数退出 | `step_out` | 返回调用者 |
| 恢复执行 | `continue_execution` | 执行到下一个断点 |
| 查看变量值 | `get_variables_values` | 检查局部、全局或所有变量 |
| 验证假设 | `evaluate_expression` | 对任意有效表达式求值 |

![Navigation2](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/0d043bbf-4ae7-4083-b122-c6f9cfd08ef4)

![eavl_expression](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/011c5ee5-1de9-472b-ba5b-b08fb2d0ca70)


---

### 第 5 步：识别根本原因

继续单步执行和检查，直到到达问题所在的行。然后应用**根因分析框架**（见下文）。

![Root_cause](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/6c9793da-587e-48ad-9323-b347acf06e8b)


---

### 第 6 步：提出修复建议与清理

系统会提出修复建议，并请求用户批准后应用。完成后会启动清理流程，移除所有断点并结束对话。


![fixes](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/8ba5e555-b655-4fc0-8a27-3bd65863ac52)
![cleanup](https://github.sec.samsung.net/CodingAssistant/cline/assets/66535/75daec6e-4018-4911-95c8-779e9ac6811d)


## 根因分析框架

### 症状 vs 根本原因

| 概念 | 定义 | 示例 |
|---------|------------|---------|
| **症状** | 观察到的异常现象 | "第 45 行的变量 X 为 null" |
| **根本原因** | 症状出现的原因 | "变量 X 为 null 是因为函数 Y 返回了 null，而这是由于错误的连接字符串导致数据库查询失败" |

### 调查流程

1. **识别症状**：具体是什么地方出错了？
2. **问 "为什么？"**：为什么会发生这种情况？
3. **回溯**：在症状处设置断点，重启并单步执行
4. **找到源头**：持续问 "为什么"，直到到达数据入口点或根本性假设失败之处
5. **验证根本原因**：解释从源头到症状的完整链条


### 调查示例

**场景**：函数意外返回 null

| 步骤 | 发现 | 措施 |
|------|---------|--------|
| 1 | 发现 user 对象为 null | 在 `getUserById()` 设置断点 |
| 2 | 发现 `getUserById()` 返回 null | 在函数内部设置断点 |
| 3 | 发现数据库查询失败 | 检查连接参数 |
| 4 | 发现错误的连接字符串 | 根本原因识别完成 |


---
## 最佳实践

1. 请指定需要调试的确切问题/函数/文件。
```
/debug the function `is_enabled()` which returns null instead of boolean.
```
2. 必要时可以请求显示函数/变量的输出。
```
/debug fetch the variable `board` value at each iteration of the `fill_board()` function.
```

> 注意：Debug 模式目前仅可在 Cline<Sup>SR</Sup> 的 VSCode 中使用。