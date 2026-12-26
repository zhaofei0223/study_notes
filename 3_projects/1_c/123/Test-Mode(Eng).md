测试模式（Test Mode）是一项根据用户需求自动创建针对项目优化的测试用例的功能。你可以通过聊天窗口使用 `/tests` 斜杠命令进入该模式，它通过三步（需求分析 - 测试生成 - 报告生成）工作流实现更高效的测试编写。

## 主要特性

> [!NOTE] 
> - 🎯 **基于需求的测试生成**：根据用户明确说明的需求创建测试用例。
> - 📁 **项目适配**：自动分析并应用现有的测试风格、框架和项目结构
> - 📶 **覆盖率目标设定**：迭代生成并改进测试，直到达到目标覆盖率

---

# 使用方法

## 1. 进入测试模式

请求生成测试时使用 `/tests` 斜杠命令。

```
/tests 为登录功能编写单元测试（目标覆盖率：90%）
```

## 2. 确认需求

测试模式按以下步骤进行：

1. **项目分析**：了解语言、框架和现有测试用例风格
2. **需求梳理**：确认目标覆盖率、目标模块、优先级等
3. **用户批准**：向用户输出分析结果并确认是否继续

## 3. 测试生成与验证

分批生成并执行测试。

- 编写测试用例
- 运行测试并测量覆盖率
- 自动修复失败的测试用例
- 重复以上步骤直到达到目标覆盖率

## 4. 生成最终报告

达到目标覆盖率后，将生成包含以下内容的最终报告：

- 已生成测试用例的列表
- 最终覆盖率测量结果
- 已生成测试用例的质量分析
---

# 最佳实践

## 1. 明确需求

建议按如下方式为测试模式指定需求：

```
/tests 测试登录功能
- 目标覆盖率：90%
- 优先级：正常路径、错误处理
```

## 2. 设定覆盖率目标

- 建议根据项目重要性设置 70-95% 之间的目标
- 核心业务逻辑建议采用高覆盖率（90% 以上）
- 工具类代码可以接受相对较低的覆盖率

## 3. 指定目标模块

将范围限定在特定目录或模块，可以更高效地生成测试。

```
/tests @src/auth/login.py # 目标为登录模块
```
---
> [!TIP]
>与现有功能结合使用可以获得更好的效果。
>
>#### Rule（规则）
>
>如果生成的测试代码与当前项目的测试代码风格不符，可以通过 Rule 文件进行配置。
>
>[更多关于 Rule 的内容](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Prompt-Engineering#clinerules)
>#### Codebase Indexing（代码库索引）
>在大型项目中，查找所需模块可能耗时。启用代码库索引工具可以实现更高效的代码搜索。
>
>[更多关于 Codebase Indexing 的内容](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing)
>#### Auto Compact（自动压缩）
>如果启用了 Auto Compact 功能，当超过设定阈值时会开始一个新任务。

---

# 参考

## .cline 测试文件输出

测试模式在运行期间会将测试生成过程的相关信息保存在 `.cline` 文件夹中。这用于跟踪测试生成过程并在需要时重新启动。`.cline` 文件夹的结构如下：

``` bash
$ tree .cline
.cline
├── test_memory.md
└── test_summary.md
```

### test_memory.md

存储测试生成过程中需要的所有信息。例如，包括测试生成阶段、目标覆盖率、当前覆盖率状态等。该文件用于跟踪测试生成过程并在需要时重新启动。

```md
# Cline Test Mode Memory

## Background Information
- Language: Python
- Project Test Path(If exists): path/to/workspace/tests
- Framework: Django, Pytest
- User Intention: Edge Case Tests
- Current Line Coverage (for target modules): 82% (**MUST BE SPECIFIED** before writing memory file if measuring coverage is possible, otherwise set to 'Unknown')
- Coverage Threshold(When to Stop): 90%
- Current Step: 2

## Notes
- Test execution: python3 -m pytest .
- Coverage measurement: python3 -m pytest . --cov=.
- Use python3 instead of python.
- Test Setup/Teardown Pattern: per-suite setup
- Test Naming Pattern: method_condition_expected style (e.g., )
- Mocking Methods: unittest.mock.MagicMock

## Target Source Information
### A ("path/to/file/A.py", 2 functions, 210 LoC, status done)
| Function | Coverage | Status | Achieved |
| --- | --- | --- | --- |
| A.a | 99% | done | O |
| A.b | 89% | done | X |

### B ("path/to/file/B.py", 2 functions, 164 LoC, status pending)
| Function | Coverage | Status | Achieved |
| --- | --- | --- | --- |
| B.a | 0% | pending | X |
| B.b | 0% | pending | X |

### C ("path/to/file/C.py", 2 functions, 278 LoC, status pending)
| Function | Coverage | Status | Achieved |
| --- | --- | --- | --- |
| C.a | 0% | pending | X |
| C.b | 0% | pending | X |