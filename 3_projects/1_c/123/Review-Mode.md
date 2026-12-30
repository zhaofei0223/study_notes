`/review` 是让 Cline<sup>SR</sup> 分析代码、发现问题并生成结构化报告的模式。
它不直接修改源代码，以**只读**方式仅执行审查。

### 主要特性
> [!NOTE]
> - 👁️ **只读分析** - 不直接修改源代码，仅执行审查，不影响现有代码
> - 🗂️ **9 大检查类别** - 对安全、边界情况、性能、结构质量、逻辑 Bug、代码风格、文档等进行系统化检查
> - 🔄 **6 步工作流** - 按范围确认 → 理解代码库 → 加载检查器 → 代码审查 → 呈现结果 → 结束的步骤依次进行
> - 🚦 **严重程度分级** - 🔴CRITICAL / 🟡MAJOR / 🔵MINOR 三级，明确区分问题优先级
> - 📄 **结构化报告** - 将审查结果以 Markdown 格式保存到 `.cline/review_report.md`，并通过 Preview 即时展示
> - 🎯 **灵活的审查对象** - 支持自动检测变更、指定特定文件/文件夹、全量代码审查等多种方式

---

## 1. 使用方法

### 进入审查模式

请求审查时使用 `/review` 斜杠命令。

<img src="images/slash-command/review-mode-1.png">

> [!TIP]
> **使用方法**
> - `/review`
>   自动检测变更并审查
> - `/review [文件或文件夹路径]`
>   审查特定文件或文件夹
> - `/review 帮我做整体审查`
>   全量代码审查


## 2. 六步工作流（6-Step）

审查模式按 6 个步骤依次进行。

### 步骤 1：确认代码范围（Discover Code Scope）

识别所有已变更的文件或用户指定要审查的文件。

- 掌握文件列表与 LOC（代码行数）
- 决定审查优先级

 **需要用户确认**：确认范围后询问是否继续

<img src="images/slash-command/review-mode-2.png">

### 步骤 2：理解代码库（Understand Codebase）

把握项目上下文。

- 项目目的与架构
- 使用的语言与框架
- 主要模块与依赖

**需要用户确认**：确认理解内容后询问是否继续

<img src="images/slash-command/review-mode-3.png">

### 步骤 3：读取检查器定义（Read Checker Definitions）

加载 9 个检查类别的定义。

| # | 类别 | 说明 |
|---|------|------|
| 1 | code-style | 命名规范、格式化、可读性、缩进 |
| 2 | structural-quality | DRY 原则、死代码、圈复杂度 |
| 3 | logic-bug | 条件语句、null 处理、状态管理、控制流 |
| 4 | documentation | 文档缺失、错误注释 |
| 5 | accidental-commit | 调试代码、临时值、合并冲突标记、密钥 |
| 6 | security | 注入、认证/授权、数据暴露 |
| 7 | edge-case | 空集合、边界条件、并发、资源泄漏 |
| 8 | performance | 算法复杂度、N+1 查询、内存泄漏 |
| 9 | general | 兼容性、已弃用 API、可访问性 |


### 步骤 4：代码审查（Review Code）

将 9 个检查器应用于所有变更文件。

- 以变更行为中心进行分析
- 严重程度分级（CRITICAL/MAJOR/MINOR）
- 撰写具体的修复建议代码片段

**严重程度定义：**

| 严重程度 | 说明 |
|----------|------|
| 🔴 CRITICAL | 会导致崩溃、数据丢失、安全入侵。必须修复 |
| 🟡 MAJOR | 重要问题或错误行为。建议修复 |
| 🔵 MINOR | 风格、可读性、微小改进。可选修复 |


### 步骤 5：呈现发现结果（Present Findings）

生成结构化的 Markdown 报告。
审查结果通过 `review_report.md` 直接以 Preview 形式提供。

- 审查结果保存到 `.cline/review_report.md`（主要产出物）
- 进度记录到 `.cline/review_memory.md`

**报告示例**

<img src="images/slash-command/review-mode-4.png">

### 步骤 6：结束报告（Close Report）

收尾审查并指引后续步骤。

- 汇总发现的问题
- 说明修复优先级


## 3. 修复方法

审查模式为**只读**模式，会开启新任务来进行修复。
<img src="images/slash-command/review-mode-5.png">

在新任务中，请求修复审查报告中列出的 issue。

> [!TIP]
> **请求方式**
> - 请修复 @review_report.md 中列出的所有 issue
> - 请修复 review report 中列出的所有 issue
> - 请从最严重的问题开始，修复 review report 中列出的 issue
> - 请修复 review report 中的第 1、3、5 号 issue
> - 请只修复 review report 中 logic-bug 类别的 issue

<img src="images/slash-command/review-mode-6.png">
