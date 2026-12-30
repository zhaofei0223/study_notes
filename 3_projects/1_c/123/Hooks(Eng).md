Hooks（钩子）让 Cline<sup>SR</sup> 能够在任务生命周期中定义明确的节点上运行自定义脚本。通过提供与各个节点匹配的脚本，你可以将 Hooks 应用于以下用例：

- 智能代码审查
  - 在文件保存前运行 linter 或自定义校验器。阻止未通过检查的提交。长期跟踪代码质量指标。
- 安全策略执行
  - 阻止违反安全策略的操作。检测敏感数据可能被暴露的情况。审计所有文件访问以符合合规要求。
- 开发分析
  - 衡量不同操作的耗时。识别 AI 的工作模式。基于 hook 数据生成生产力报告。
- 集成枢纽
  - 当出现特定关键词时连接到问题跟踪系统。更新项目管理工具。在合适的时机与外部 API 同步。

> [!IMPORTANT]
> Windows 不支持 Hooks。


# Hook 类型
支持的 hooks 按执行时机分类如下，输入 JSON 载荷的格式如下所示。更多类型的 hooks 请参阅[官方文档](https://docs.cline.bot/features/hooks#hook-types)。

<details>
<summary>支持的 Hook 类型</summary>

## PreToolUse
在任何工具执行之前运行。用于在变更发生前阻止无效操作、校验参数并执行项目策略。

**输入字段：**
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
在工具完成后运行。用于从结果中学习、跟踪性能指标，并基于已执行的操作积累项目知识。

**输入字段：**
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
在用户向 Cline 发送消息时运行。用于校验输入、基于提示词注入上下文并跟踪交互模式。

**输入字段：**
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
在新任务开始时运行。用于检测项目类型、初始化跟踪，并注入影响 Cline 处理方式的初始上下文。

**输入字段：**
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
在任务中断后恢复时运行。用于恢复状态、刷新上下文，并记录恢复事件以供分析或通知外部系统。

**输入字段：**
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
在任务被取消时运行。用于清理资源、记录取消详情，并通知外部系统被中断的工作。

**输入字段：**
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
在任务成功完成时运行。用于最终清理、跟踪指标、生成报告以及触发任务后工作流。

**输入字段：**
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
Hook 脚本可以在执行期间向 stdout 输出日志或诊断信息，但 JSON 响应必须最后输出。Cline<sup>SR</sup> 只解析 stdout 中最后一个 JSON 对象。

- `cancel` 字段控制是否继续执行。设为 `true` 可阻止操作，设为 `false` 则允许继续。
- `contextModification` 字段将文本注入对话。它会在 hook 执行点之后立即反映到 API 请求中。

例如，你可以使用 `cancel` 字段阻止 Cline<sup>SR</sup> 访问特定目录。下面的示例展示了如何通过 `PreToolUse` Hook 阻止对 `blocked_files` 目录的访问。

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
## 步骤 1. 编写 Hook 脚本
- 如果想为每个工作区编写 hooks，请在该工作区根目录下创建 `.clinerules/hooks` 目录。然后，针对上述提供的 hooks 创建相应的 hook 文件。
- 如果想将 hooks 通用应用于所有工作区，请在 `~/Documents/Cline/Hooks` 目录中针对上述提供的 hooks 创建相应的 hook 文件。
  - <img src="images/advanced-features/hooks-1.png">
- 注意，hook 文件必须只使用 hook 名称命名，不带扩展名。
  - <img src="images/advanced-features/hooks-2.png">

## 步骤 2. 启用 Hook
- 使用 `chmod +x {hook 文件名}` 为 hook 文件授予执行权限。
- 例如，如果有一个名为 `PreToolUse` 的 hook，请运行 `chmod +x PreToolUse`。
  - <img src="images/advanced-features/hooks-3.png">
- 然后在设置窗口中启用 hooks。
  - <img src="images/advanced-features/hooks-4.png">

## 步骤 3. 执行 Hook
- 你可以看到，当你向 Cline<sup>SR</sup> 提问时，hooks 会被执行。
- 使用上面的示例，当 `PreToolUse` Hook 执行时，尝试访问 `blocked_files` 目录时会被阻止。
  - 发起一个 API 请求
  - <img src="images/advanced-features/hooks-5.png">
  - 访问 `blocked_files` 目录时会发生阻止。
  - <img src="images/advanced-features/hooks-6.png">

<hr>
<div dir="ltr">
[[:point_left: 多根工作区支持|Multiroot-Workspace-Support(Eng)]]
</div>
<div dir="rtl">
[[新任务 :point_right:|New-Task-Tool(Eng)]]
</div>