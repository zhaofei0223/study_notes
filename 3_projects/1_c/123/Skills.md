Skills 是让 Cline<sup>SR</sup> 能够执行特定任务的模块化指令集（instruction set）。它们仅在需要时动态加载，从而高效管理上下文，可在复杂任务或需要领域专业知识的场景中扩展 AI 的能力。

## 概览（Overview）

每个 skill 都包含预定义的 Metadata、Instructions、Resources 等内容，只有在处理用户请求时被判定为需要时才会激活。
通过按需加载必要信息的渐进式披露（Progressive Disclosure）方式，高效利用 LLM 有限的上下文窗口。

## 与现有 Rules/Workflows 的区别

| Feature | When Active | When to use? |
|---------|-------------|--------------|
| Rules |  Always | 需要始终生效时（编码标准、技术栈偏好等） |
| Workflows |  通过 `/` 命令调用 | 自动化重复性工作（创建组件、撰写 Daily report 等） |
| Skills | 需要领域专业知识时按需加载 | 仅在与请求匹配时加载 | 需要复杂指令或独立数据的工作时按需加载 |


***


## Skills 的配置与创建

### 1. 创建 Skill
- 与现有 Rule/Workflows 的创建方式相同，输入 skill 名称后点击 `+` 按钮

![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/b5b4ca94-13f6-4542-b361-3a7f22f3627b)


> [!IMPORTANT] 
> 根据外部 Cline 的政策变更，自 Cline<sup>SR</sup> v1.16.2 版本起，创建 Skills 时的保存位置发生了变化。<br>
> 扫描 Skill 时，会在包含原有创建位置在内的多个目录中进行扫描。因此可以移动/安装到你方便的位置使用。


#### 📁 保存位置
| 分类| OS | Global Location | Project Location |
| ---------|---------|-------------|--------------|
| 原有| 🐧Linux/Mac|  `~/.cline/skills/`  | `.cline/skills/` |
|    | 🪟Windows|  `C:\Users\{username}\.cline\skills\` | `.cline/skills/` |
| 变更后| 🐧Linux/Mac|  `~/.agents/skills/` | `.agents/skills/` |
|    | 🪟Windows|  `C:\Users\{username}\.agents\skills\` | `.agents/skills/` |

#### 📂 扫描位置
| OS | Global Location | Project Location |
| ---------|-------------|--------------|
| 🐧Linux/Mac|  `~/.cline/skills` <br> `~/.agents/skills`  | `.cline/skills` <br> `.agents/skills` |
| 🪟Windows| `C:\Users\{username}\.cline\skills` <br> `C:\Users\{username}\.agents\skills\` | `.cline/skills` <br> `.agents/skills` |


### 2. 编写 SKILL.md 文件
- 更新 description 字段
- 在 instructions 中添加详细内容
- 可选：在 docs/、templates/ 或 scripts/ 子目录中添加文件


***


## Skill 的结构
> [!IMPORTANT] 
> - 每个 skill 作为一个独立目录管理。
> - 目录名必须与 skill 名称相同，且必须包含 `SKILL.md` 文件。

```
skill-name/
├── SKILL.md              # 必需：主指令        <- Metadata + Instructions
├── docs/                 # 可选：补充文档        <- Resources
│   ├── setup.md
│   └── troubleshooting.md
└── scripts/              # 可选：工具脚本 <- Resources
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
- 大体上由 `metadata` 与 `instructions` 两部分组成
- metadata 的内容用作判断该 Skill 是否需要的提示
  - `name`：必须与 Skill 目录名相同
  - `description`：说明 Cline<sup>SR</sup> 应在何种情况下使用此 Skill。最多可写 1024 个字符


> [!NOTE] 
> - 提示词中会加入可用 Skill 的列表，每个 Skill 都包含 `name` 与 `description`。
> - 当模型判断用户的请求与某个 Skill 的 `description` 相符时，会激活（activate）该 Skill。
> - ✅ 含糊的 description 意味着 Skill 可能不会在预期的时机被激活。因此，有效编写 `description` 非常重要。


### 编写有效的 description

#### Good description
```markdown
description: Deploy applications to AWS using CDK. Use when deploying, updating infrastructure, or managing AWS resources.

description: Generate release notes from git commits. Use when preparing releases, writing changelogs, or summarizing recent changes.

description: Analyze CSV and Excel data files. Use when exploring datasets, generating statistics, or creating visualizations from tabular data.
```

#### Weak description
```markdown
description: Helps with AWS stuff.

description: Data analysis helper.

description: Useful for releases.
```


***

## 应用场景

Skills 在以下情况下很有用：

- **详细的多阶段工作流**：发布管理、版本升级、变更日志生成、git 打标签、发布
- **领域专业知识**：团队专属的代码评审清单、质量标准
- **数据库迁移**：安全的 schema 演进与回滚流程
- **API 集成**：包含适当错误处理的第三方服务对接
- **文档编写**：偏好的结构、风格指南、工具
- **调试工作流**：诊断特定类型问题的系统化方法


***

## 示例

 > ※ 以下示例是用于实验 Skills 行为的示例代码。为了在公司内高效使用，从 1.23.0 版本起开始支持 Skills Store。请点击 Cline<sup>SR</sup> 聊天界面右上角的按钮，搜索并安装所需的 Skill。"

### Skill 定义（3 个）

```
.cline/skills
├── data-analysis                            # CSV 文件分析、统计分析、生成洞察
│   ├── scripts
│   │   ├── data_assessment.py
│   │   ├── generate_insights.py
│   │   └── statistical_analysis.py
│   └── SKILL.md
├── data-visualization                       # 数据可视化、生成图表与图形
│   ├── scripts
│   │   └── basic_visualizations.py
│   └── SKILL.md
└── pptx-generator                           # 将分析结果生成为 PowerPoint 演示文稿
    ├── scripts
    │   └── create_presentation.py
    └── SKILL.md
```

※ <a href="https://github.sec.samsung.net/CodingAssistant/cline/blob/main/assets/cline/advanced-features/skills_ex_bundle.zip?raw=true" target="_blank"> 下载 Skills_ex_bundle.zip 文件 </a> 后，安装到 [扫描位置](#-扫描位置) 中任意你希望的位置。

### 确认 Skill 安装（安装到 Workspace location 的情况下）
![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/a623e5c9-4486-4464-8f40-3e59f7778069)


※ <a href="images/advanced-features/iris.csv?raw=true" target="_blank"> 下载 iris.csv 文件 </a> 


### 用户输入 
```
读取并分析 iris.csv 数据，然后进行可视化，并将分析结果整理为 pptx
```


### 运行画面
- 不额外创建 Script，而是利用 Skill 来完成请求。
  
   <details>
   <summary> 制定符合用户请求的 Skill 使用计划并加载 Skill </summary>

   ![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/6122138c-7259-4f0f-8973-fe8a458df9fd)
   </details>
  


### 最终结果

<details>
<summary>iris_analysis_report.pptx </summary>

![image](https://github.sec.samsung.net/hyejin05-lee/cline/assets/404/4434a26c-728d-4470-9409-2755524b3013)
</details>


<hr>
<div dir="ltr">
[[:point_left: Codebase Indexing|Codebase-Indexing]]
</div>
<div dir="rtl">
[[Conditional Rules :point_right:|Conditional-Rules]]
</div>