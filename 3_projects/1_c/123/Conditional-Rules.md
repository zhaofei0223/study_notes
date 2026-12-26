Conditional Rules 是一种可以将 [`.clinerules`](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/Prompt-Engineering#clinerules) 文件中的规则仅应用于代码库特定部分的功能。<br>只有当处理的文件符合指定条件时，规则才会被激活，从而更有效地使用上下文。

## 概览（Overview）

| Rules | Conditional Rules |
|---------|------------------|
| 所有已启用的规则都会应用于**所有**请求 | 已启用的规则中，**仅在符合条件时**应用 |

### 主要优势

- **保持任务专注**：只提供与任务类型和文件相匹配的规则，减少干扰因素。
- **节省上下文 token**：仅在需要时加载规则，最大限度减少 token 消耗。

## 工作原理

Cline 在处理请求时会执行以下步骤。

1. 收集当前任务上下文
    - 打开的文件、可见的标签页、用户消息中提及的路径、正在编辑的文件等
2. 评估每条规则的条件
3. 应用符合条件的规则


## 使用方法

在要应用规则的 Rule 文件顶部添加 YAML frontmatter。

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

- 在以 `---` 开始·结束的 YAML front-matter 中放入 paths 数组。
- paths 使用 Glob 模式指定应用对象文件·目录。

条件符合时，可以通过单独的 UI 确认 Conditional Rule 已被应用。

<img src="images/advanced-features/conditional-rules-1.png">

### 支持的条件

目前仅支持 `paths` 条件。可使用 Glob 模式数组指定文件路径。

| 键 | 说明 | 示例 |
| -- | -- | -- |
| paths | 以 Glob 模式指定文件·目录路径 | `src/**/*.ts`, `*.config.js`, `packages/*/src/` |


> [!TIP]
> <details><summary>Glob 模式语法</summary>
>
> | 模式 | 说明 |
> |-----|------|
> | `*` | 匹配除 `/` 以外的所有字符 |
> | `**` | 匹配包含 `/` 在内的所有字符（递归） |
> | `?` | 匹配单个字符 |
> | `[abc]` | 匹配方括号内的任意一个字符 |
> | `{a,b}` | 匹配模式 a 或 b |
>
> 示例
>
> | 模式 | 匹配的文件 |
> |-----|-------------|
> | `src/**/*.ts` | `src/` 下所有 TypeScript 文件 |
> | `*.md` | 仅根目录下的 Markdown 文件 |
> | `**/*.test.ts` | 项目中的所有测试文件 |
> | `packages/{web,api}/**` | `web` 或 `api` 包中的文件 |
> | `src/components/*.tsx` | `components` 目录直属的 TSX 文件（不含嵌套） |
>
> </details>

### 评估上下文的依据

Cline 根据以下标准评估规则

1. **用户消息**：提示词中提及的文件路径（例如 "update src/App.tsx"）
2. **打开的标签页**：当前编辑器中打开的文件
3. **可见的文件**：活动编辑器面板中显示的文件
4. **编辑过的文件**：任务进行过程中 Cline 创建、修改或删除的文件
5. **待处理的操作**：Cline 计划编辑的文件


### 行为细节

#### 使用多个模式

只要多个模式中有任意一个与上下文中的文件匹配，规则即被应用。

```yaml
---
paths:
  - "frontend/**"
  - "mobile/**"
---

# 此规则在 frontend 或 mobile 中工作时激活
```

#### 空的 paths 数组

设置为 `paths: []` 时，规则**不会被应用**。可用于临时禁用该 Rule。

#### 错误的 YAML 格式

如果 frontmatter 解析失败，Cline 会**原样应用**原始 rule 文件，不进行路径规则验证。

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


## 最佳实践（Best Practices）

### 1. Start Broad, Then Narrow（先宽后窄）

先从宽泛的模式开始，确认可用后再具体化

```yaml
# 从这里开始
paths:
  - "src/**"

# 再逐步缩小
paths:
  - "src/features/auth/**"
```

### 2. Use Descriptive Filenames（使用描述性文件名）

使用能体现规则应用范围的名称

```
.clinerules/
├── api-endpoints.md      # API 代码规则
├── database-models.md    # 数据库层规则
└── react-components.md   # React 规则
```

### 3. Keep Universal Rules Separate（通用规则单独管理）

始终需要应用的规则（编码规范、项目规则）以不带 frontmatter 的单独 Rule 文件进行管理

### 4. Test Your Patterns（测试你的模式）

如果不确定模式是否匹配，先用简单的规则进行测试

```yaml
---
paths:
  - "your/pattern/here/**"
---
TEST: 此规则应在 your/pattern/here 文件中激活。
```

## 故障排查（Troubleshooting）

### 路径规则未生效的情况

**可能原因**

1. **文件路径不匹配**：确认上下文中的文件路径是否与 glob 模式匹配
2. **开关状态**：确认规则面板中规则是否已启用
3. **frontmatter 解析错误**：确认 frontmatter 是否带有正确的 `---` 分隔符

**解决方法**

```yaml
# 正确格式
---
paths:
  - "src/**"
---

# 错误格式（缺少分隔符）
paths:
  - "src/**"
```

### 路径规则被意外应用的情况

**可能原因**

1. **过度匹配**：`**` 是递归的，可能匹配到超出预期的更多文件
2. **打开的文件**：检查是否有与模式匹配的打开文件
3. **消息提及**：消息中提及的文件路径也会计入上下文

**解决方法**

```yaml
# 过于宽泛的模式
paths:
  - "src/**"

# 更具体的模式
paths:
  - "src/components/**/*.tsx"
```


## 相关文档

- [Cline Rules](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/Prompt-Engineering#clinerules)
- [New Rule Command](https://github.sec.samsung.net/AIPP/Cline-SR/wiki/New-Rule-Command)


<hr>
<div dir="ltr">
[[:point_left: 技能（Skills）| Skills]]
</div>
<div dir="rtl">
[[新建任务 :point_right:|New-Task-Tool]]
</div>