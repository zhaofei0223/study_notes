Skills 是模块化的指令集，使 Cline<sup>SR</sup> 能够执行特定任务。它们只在需要时动态加载，高效管理上下文，同时扩展 AI 在复杂任务或需要领域特定知识的场景中的能力。

## 概述

每个 skill 都包含预定义的元数据（Metadata）、指令（Instructions）和资源（Resources），并且只有在被判定有必要处理用户请求时才会激活。这种方式通过渐进式披露（progressive disclosure）方法只加载必要的信息，高效利用 LLM 有限的上下文窗口。

## 与现有 Rules/Workflows 的区别

| 特性 | 何时生效 | 何时使用？ |
|---------|-------------|--------------|
| Rules | 始终生效 | 用于强制一致的行为（编码规范、技术栈偏好等） |
| Workflows | 通过 `/` 命令调用 | 重复性任务的自动化（组件创建、日报生成等） |
| Skills | 仅在与请求匹配时加载 | 处理需要复杂指令或独立数据的任务时按需加载 |


***


## 创建 Skill

### 1. 打开 Skills 菜单并创建新 skill
- 输入 skill 名称并点击 `+` 按钮，与创建现有 Rules/Workflows 相同。

![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/b5b4ca94-13f6-4542-b361-3a7f22f3627b)


> [!IMPORTANT] 
根据外部 Cline 的策略变更，从 Cline<sup>SR</sup> v1.16.2 开始，Skills 的存储位置已变更。<br>
扫描 Skills 时会扫描多个目录，包括之前的创建位置。因此，你可以将 Skills 移动或安装到方便的位置使用。


#### 📁 存储位置
| 分类 | 操作系统 | 全局位置 | 项目位置 |
| ---------|---------|-------------|--------------|
| 原位置| 🐧Linux/Mac|  `~/.cline/skills/`  | `.cline/skills/` |
|    | 🪟Windows|  `C:\Users\{username}\.cline\skills\` | `.cline/skills/` |
| 变更后| 🐧Linux/Mac|  `~/.agents/skills/` | `.agents/skills/` |
|    | 🪟Windows|  `C:\Users\{username}\.agents\skills\` | `.agents/skills/` |

#### 📂 扫描位置
| 操作系统 | 全局位置 | 项目位置 |
| ---------|-------------|--------------|
| 🐧Linux/Mac|  `~/.cline/skills` <br> `~/.agents/skills`  | `.cline/skills` <br> `.agents/skills` |
| 🪟Windows| `C:\Users\{username}\.cline\skills` <br> `C:\Users\{username}\.agents\skills\` | `.cline/skills` <br> `.agents/skills` |


### 2. 编辑 SKILL.md 文件
- 更新 description 字段，指定该 skill 何时触发
- 在正文中添加详细指令
- 可选：在 docs/、templates/ 或 scripts/ 子目录中添加辅助文件



***


## Skill 结构
> [!IMPORTANT] 
> - 每个 skill 都是一个包含 `SKILL.md` 文件的目录。
> - 目录名必须与 skill 名称相同。

```
skill-name/
├── SKILL.md              # Required: main instructions         <- Metadata + Instructions
├── docs/                 # Optional: additional documentation  <- Resources
│   ├── setup.md
│   └── troubleshooting.md
└── scripts/              # Optional: utility scripts           <- Resources
    └── validate.py
```


***



## SKILL.md 格式

```markdown
---
name: my-skill
description: Brief description of what this skill does and when to use it.
---

# My Skill

Detailed instructions for Cline to follow when this skill is activated.

## Steps

1. First, do this
2. Then do that
```
- SKILL.md 文件由两部分组成：`metadata` 和 `instructions`
- `metadata` 决定 Cline<sup>SR</sup> 何时激活该 skill。
  - `name`：必须与目录名完全一致
  - `description`：告知 Cline<sup>SR</sup> 何时使用该 skill（最多 1024 个字符）


> [!NOTE] 
> - 提示词中会包含可用 Skills 的列表。每个 Skill 都含有一个 description。
> - 如果模型判断用户的请求与某个特定 Skill 的 description 匹配，就会激活该 Skill。
> - ✅ 模糊的 description 会导致 skill 在你预期时不触发。有效编写 `description` 非常重要。

### 编写高效的描述

#### 好的描述
```markdown
description: Deploy applications to AWS using CDK. Use when deploying, updating infrastructure, or managing AWS resources.

description: Generate release notes from git commits. Use when preparing releases, writing changelogs, or summarizing recent changes.

description: Analyze CSV and Excel data files. Use when exploring datasets, generating statistics, or creating visualizations from tabular data.
```

#### 弱的描述
```markdown
description: Helps with AWS stuff.

description: Data analysis helper.

description: Useful for releases.
```


***

## 使用场景

Skills 在以下情况下非常有用：

- **详细的多步骤工作流**：发布管理、版本控制、changelog 生成、git 打标签、发布
- **领域特定知识**：团队专属的代码审查清单、质量标准
- **数据库迁移**：安全的 schema 演进与回滚流程
- **API 集成**：连接第三方服务并正确处理错误
- **文档**：首选结构、风格指南、工具
- **调试工作流**：诊断特定类型问题的系统化方法


***

## 示例

 > ※ 以下示例是用于测试 Skills 功能的示例代码。Skill Store 自 1.23.0 版本起可用，便于高效使用。点击 Cline<sup>SR</sup> 聊天窗口右上角的按钮，即可搜索并安装所需的 skill。



### Skill 定义（3 种类型）

```
.cline/skills
├── data-analysis                            # CSV File Analysis, Statistical Analysis, Insight Generation
│   ├── scripts
│   │   ├── data_assessment.py
│   │   ├── generate_insights.py
│   │   └── statistical_analysis.py
│   └── SKILL.md
├── data-visualization                       # Data visualization, chart and graph creation
│   ├── scripts
│   │   └── basic_visualizations.py
│   └── SKILL.md
└── pptx-generator                           # Generate PowerPoint presentations from analysis results
    ├── scripts
    │   └── create_presentation.py
    └── SKILL.md
```


※ <a href="https://github.sec.samsung.net/CodingAssistant/cline/blob/main/assets/cline/advanced-features/skills_ex_bundle.zip?raw=true" target="_blank"> 下载 Skills_ex_bundle.zip 文件 </a>，并将其安装到[扫描位置](#-scan-location)中你希望的位置。

### Skill 安装验证（安装在 Workspace 位置时）
![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/a623e5c9-4486-4464-8f40-3e59f7778069)


※ <a href="images/advanced-features/iris.csv?raw=true" target="_blank"> 下载 iris.csv 文件 </a> 


### 用户输入
```
Read, analyze, and visualize the iris.csv data, then compile the analysis results into a pptx
```


### 执行画面
- 利用 Skill 执行请求，而无需生成额外的脚本。
  
   <details>
   <summary>建立符合用户请求的 Skill 使用计划与路线图 </summary>

   ![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/6122138c-7259-4f0f-8973-fe8a458df9fd)
   </details>
  


### 最终结果

<details>
<summary>iris_analysis_report.pptx </summary>

![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/4434a26c-728d-4470-9409-2755524b3013)
</details>
