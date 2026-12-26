
条件规则（Conditional Rules）是一项允许 [`.clinerules`](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/Prompt-Engineering(Eng)#clinerules) 文件中的规则仅应用于代码库特定部分的功能。<br>
只有在处理满足指定条件的文件时，规则才会被激活，从而更有效地利用上下文。

## 概览

| 普通规则 | 条件规则 |
|---------|------------------|
| 所有已激活的规则适用于**每一个**请求 | 只有**满足条件的**已激活规则才被应用 |

### 主要优点
- **保持专注**：仅呈现与任务类型和文件相关的规则，最大限度减少干扰。
- **减少上下文 token**：仅在需要时加载规则，最大限度减少 token 使用。

## 工作原理

Cline 处理请求时，会遵循以下步骤：

1. 收集当前任务上下文
    - 打开的文件、可见的标签页、用户消息中提到的路径、正在编辑的文件等。
2. 评估每条规则的条件
3. 应用满足条件的规则


## 使用方法

在你想应用条件的 Rule 文件顶部添加 YAML frontmatter。


**基本格式**
```yaml
---
paths:
  - "src/components/**"
  - "src/hooks/**"
---

# React Component Guidelines

When creating or modifying React components:
- Use functional components with React hooks
- Extract reusable logic into custom React hooks
- Keep components focused on a single responsibility
```

- 将 paths 数组插入以 `---` 开始和结束的 YAML front matter 中。
- 在 paths 中使用 Glob 模式指定目标文件或目录。


如果条件满足，可以通过单独的 UI 确认条件规则已被应用。

<img src="images/advanced-features/conditional-rules-1.png">

### 支持的条件

目前仅支持 `paths` 条件。你可以使用 Glob 模式数组指定文件路径。

| 键 | 说明 | 示例 |
| -- | -- | -- |
| paths | 使用 Glob 模式指定文件/目录路径 | `src/**/*.ts`、`*.config.js`、`packages/*/src/` |



> [!TIP]
> <details><summary>Glob 模式语法</summary>
> 
> | 模式 | 说明 |
> |-----|------|
> | `*` | 匹配除 `/` 以外的任意字符 |
> | `**` | 匹配包括 `/` 在内的任意字符（递归） |
> | `?` | 匹配单个字符 |
> | `[abc]` | 匹配方括号内任意一个字符 |
> | `{a,b}` | 匹配模式 a 或 b |
> 
> 示例
> 
> | 模式 | 匹配的文件 |
> |-----|-------------|
> | `src/**/*.ts` | `src/` 下的所有 TypeScript 文件 |
> | `*.md` | 仅根目录下的 Markdown 文件 |
> | `**/*.test.ts` | 项目中的所有测试文件 |
> | `packages/{web,api}/**` | `web` 或 `api` 包中的文件 |
> | `src/components/*.tsx` | `components` 目录中直接的 TSX 文件（不包括嵌套文件） |
> 
> </details>


### 上下文应用依据
Cline 基于以下依据评估规则：

1. **用户消息**：提示词中提到的文件路径（例如"更新 src/App.tsx"）
2. **打开的标签页**：当前在编辑器中打开的文件
3. **可见文件**：活动编辑器面板中显示的文件
4. **已编辑的文件**：Cline 在会话期间创建、修改或删除的文件
5. **待处理的任务**：Cline 计划编辑的文件


### 详细行为

#### 使用多个模式

只要任何一个模式匹配到上下文中的文件，规则就会被激活。

```yaml
---
paths:
  - "frontend/**"
  - "mobile/**"
---

# This rule activates when working on frontend or mobile projects  
```

#### 空的 paths 数组

设置 `paths: []` 会**停用**该规则。可用于临时禁用某条规则。


#### 无效的 YAML 格式

如果 front matter 解析失败，Cline 将**按原样应用原始规则文件**，而不执行规则校验。


## 示例

### 1. 前端组件专用规则

```yaml
---
paths:
  - "src/components/**/*.tsx"
  - "src/components/**/*.ts"
---

# Frontend Component Guidelines

When working on React components:
- Use TypeScript strict mode
- Implement proper prop types
- Add accessibility attributes
- Include unit tests for each component
```

### 2. 测试文件专用规则

```yaml
---
paths:
  - "**/*.test.ts"
  - "**/*.spec.ts"
---

# Testing Guidelines

When writing tests:
- Use descriptive test names
- Follow AAA pattern (Arrange, Act, Assert)
- Mock external dependencies
- Keep tests isolated and independent
```


## 最佳实践

### 1. 先从宽泛模式开始，再逐步收窄

先使用宽泛的模式，确认其生效后再进行细化。


```yaml
# Start here
paths:
  - "src/**"

# Then narrow down
paths:
  - "src/features/auth/**"
```

### 2. 使用描述性文件名

使用能表明规则所适用文件范围的名称。

```
.clinerules/
├── api-endpoints.md      # API Code Guidelines
├── database-models.md    # Database Layer Guidelines
└── react-components.md   # React Guidelines
```

### 3. 将通用规则分开存放

将始终生效的规则（编码规范、项目约定）保存在不带 frontmatter 的单独 Rule 文件中。

### 4. 测试你的模式

如果不确定某个模式是否匹配，先用一个简单的规则进行测试。

```yaml
---
paths:
  - "your/pattern/here/**"
---
TEST: This rule should be active in your/pattern/here files.  
```

## 故障排查

### 路径规则未生效时

**可能原因**

1. **文件路径不匹配**：确保上下文中的文件路径与 glob 模式匹配。
2. **开关状态**：检查该规则是否已在规则面板中启用。
3. **frontmatter 解析错误**：确认 frontmatter 具有正确的 `---` 分隔符。

**解决方法**

```yaml
# Correct format  
---  
paths:  
  - "src/**"  
---  

# Incorrect format (missing delimiters)  
paths:  
  - "src/**" 
```

### 路径规则被意外应用时

**可能原因**

1. **过度匹配**：`**` 是递归匹配，匹配的文件可能比预期更多。
2. **打开的文件**：检查是否有与模式匹配的已打开文件。
3. **消息中提及**：消息中提到的文件路径也会被计入上下文。

**解决方法**

```yaml
# Too broad pattern  
paths:  
  - "src/**"  

# More specific pattern  
paths:  
  - "src/components/**/*.tsx"
```

## 相关文档

- [Cline 规则](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/Prompt-Engineering(Eng)#clinerules)
- [新建规则命令](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/New-Rule-Command(Eng))

<hr>
<div dir="ltr">
[[:point_left: Hooks| Hooks(Eng)]]
</div>
<div dir="rtl">
[[新任务 :point_right:|New-Task-Tool(Eng)]]
</div>