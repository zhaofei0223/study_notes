Hook 使 Cline<sup>SR</sup> 在执行 Task 的过程中，能够在特定情况下运行相应的 script。通过适合具体情况的 script，可以在以下场景中发挥重要作用。

- Intelligent Code Review
  - 在文件保存之前运行 linter 或自定义 validator，从而阻止未通过检查的提交。
- Security Enforcement
  - 阻止违反安全策略的操作，检测可能导致敏感数据泄露的情况。
- Development Analytics
  - 测量各类任务所花费的时间，据此生成个人生产力报告。
- Integration Hub
  - 当出现特定关键词时连接到 issue tracker，还可更新项目管理工具并在适当的时机与外部 API 同步。


> [!IMPORTANT]
> Hook 功能在 Windows 上不受支持。


# Hook 的种类
支持的 Hook 根据运行时机可分为如下几类，输入的 json payload 格式如下所示。关于其他各类 Hook 的更多内容，请参考 [官方文档](https://docs.cline.bot/features/hooks#hook-types)。

<details>
<summary>支持的 Hook 种类</summary>

## PreToolUse
在 Tool 执行完成之前运行的 Hook。


**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "PreToolUse",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "preToolUse": {
    "toolName": "string",
    "parameters": {}
  }
}
```

## PostToolUse
在 Tool 执行完成之后运行的 Hook。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "PostToolUse",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "postToolUse": {
    "toolName": "string",
    "parameters": {},
    "result": "string",
    "success": boolean,
    "executionTimeMs": number
  }
}
```

## UserPromptSubmit
在用户向 Cline 发送消息时运行的 Hook。用于校验输入、基于提示词注入上下文以及跟踪交互模式。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "UserPromptSubmit",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "userPromptSubmit": {
    "prompt": "string",
    "attachments": ["string"]
  }
}
```

## TaskStart
在新任务开始时运行的 Hook。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "TaskStart",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "taskStart": {
    "taskMetadata": {
      "taskId": "string",
      "ulid": "string",
      "initialTask": "string"
    }
  }
}
```

## TaskResume
在任务中断后恢复时运行的 Hook。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "TaskResume",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "taskResume": {
    "taskMetadata": {
      "taskId": "string",
      "ulid": "string"
    },
    "previousState": {
      "lastMessageTs": "string",
      "messageCount": "string",
      "conversationHistoryDeleted": "string"
    }
  }
}
```

## TaskCancel
在任务被取消时运行的 Hook。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "TaskCancel",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "taskCancel": {
    "taskMetadata": {
      "taskId": "string",
      "ulid": "string",
      "completionStatus": "string"
    }
  }
}
```

## TaskComplete
在任务成功完成时运行的 Hook。

**Input Fields:**
```json
{
  "clineVersion": "string",
  "hookName": "TaskComplete",
  "timestamp": "string",
  "taskId": "string",
  "workspaceRoots": ["string"],
  "userId": "string",
  "taskComplete": {
    "taskMetadata": {
      "taskId": "string",
      "ulid": "string"
    }
  }
}
```

</details>

# JSON 通信
Hooks 通过 stdin 接收 JSON，并通过 stdout 返回 JSON。

**输出结构：**
```json
{
  "cancel": false,
  "contextModification": "WORKSPACE_RULES: Use TypeScript",
  "errorMessage": "Error details if blocking"
}
```
Hook 脚本在运行过程中可以通过 stdout 输出日志或诊断信息，但 JSON 响应必须写在最后。Cline<sup>SR</sup> 只解析 stdout 中最后一个 JSON 对象。

- `cancel` 字段控制是否继续执行。要阻止操作则设为 `true`，要允许则设为 `false`。
- `contextModification` 字段向对话注入文本，会反映在 Hook 运行时刻之后的下一次 API request 中。

例如，可以利用 `cancel` 字段阻止 Cline<sup>SR</sup> 访问特定目录。下面的示例是通过 `PreToolUse` Hook 阻止对 `blocked_files` 目录的访问。

```bash
#!/bin/bash

# Read input JSON
input=$(cat)

# Extract tool name and file path
tool_name=$(echo "$input" | jq -r '.preToolUse.toolName')
file_path=$(echo "$input" | jq -r '.preToolUse.parameters.path // empty')

# Debug output
echo "🔍 Tool: $tool_name, File: $file_path"

# Check only file-related tools
if [[ "$tool_name" =~ (read_file|write_to_file|replace_in_file|list_files|search_files) ]]; then
    if [[ -n "$file_path" ]]; then
        # Check if blocked_files is in path (support various formats)
        if [[ "$file_path" =~ blocked_files ]]; then
            echo "🚫 Access denied: $file_path"
            echo "{\"cancel\": true, \"errorMessage\": \"Access to blocked_files directory is blocked by security policy\"}"
            exit 0
        fi
        
        # Additional system directory blocking
        if [[ "$file_path" == /etc/* || "$file_path" == /var/* ]]; then
            echo "🚫 System directory access denied: $file_path"
            echo "{\"cancel\": true, \"errorMessage\": \"System directory access is blocked\"}"
            exit 0
        fi
    fi
fi

echo "✅ Allowed: $tool_name"
echo '{"cancel": false}'
```

# 使用方法
## 步骤 1. 编写 Hook Script
- 如果想按 workspace 编写 Hook，请在 workspace 根目录下创建 `.clinerules/hooks` 目录，然后按照上文提供的 Hook 名称创建相应的 Hook 文件。
- 如果希望所有 workspace 都统一应用 Hook，请在 `~/Documents/Cline/Hooks` 目录中按照上文提供的 Hook 名称创建相应的 Hook 文件。
  - <img src="images/advanced-features/hooks-1.png">
- 此时，Hook 不带扩展名，只能以 Hook 名称创建，如下所示。
  - <img src="images/advanced-features/hooks-2.png">

## 步骤 2. 启用 Hook
- 通过 `chmod +x {hook file name}` 为 Hook 文件赋予执行权限。
- 例如要启用 `PreToolUse` Hook 时，按如下方式执行。
  - <img src="images/advanced-features/hooks-3.png">
- 然后在设置窗口中启用 Hook。
  - <img src="images/advanced-features/hooks-4.png">

## 步骤 3. 测试 Hook
- 向 Cline<sup>SR</sup> 发起提问，即可确认 Hook 是否被运行。
- 使用上面的示例，当 `PreToolUse` Hook 运行时，若访问 `blocked_files` 目录，则会拦截该访问。
  - 用户提问
  - <img src="images/advanced-features/hooks-5.png">
  - 确认 Hook 运行情况
  - <img src="images/advanced-features/hooks-6.png">

<hr>
<div dir="ltr">
[[:point_left: Multiroot Workspace Support|Multiroot-Workspace-Support]]
</div>
<div dir="rtl">
[[Codebase Indexing :point_right:|Codebase-Indexing]]
</div>