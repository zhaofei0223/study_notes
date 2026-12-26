Test 模式是基于用户需求自动生成针对项目优化的测试用例的功能。<br>可通过 `/tests` 斜杠命令从聊天窗口进入，以三步（需求分析 - 测试生成 - 报告生成）工作流更高效地编写测试。

## 主要特性

> [!NOTE]
> - 🎯 **基于需求的测试生成**：根据用户明确提出的 demand 生成测试用例。
> - 📁 **项目适配**：自动分析现有测试风格、框架与项目结构并加以应用
> - 📶 **覆盖率目标设定**：反复生成与改进测试，直至达成目标覆盖率

---

# 使用方法

## 1. 进入 Test 模式

请求生成测试时使用 `/tests` 斜杠命令。

```
/tests 为登录功能编写单元测试（目标覆盖率：90%）
```

## 2. 需求确认

Test 模式按以下步骤进行。

1. **项目分析**：识别语言、框架、现有测试用例风格
2. **需求整理**：确认目标覆盖率、目标模块、优先级等
3. **用户批准**：将分析结果输出给用户并确认是否继续

## 3. 测试生成与验证

以批次（Batch）为单位生成并运行测试。

- 编写测试用例
- 运行测试并测量覆盖率
- 自动修复失败的测试用例
- 反复执行直到达成目标覆盖率

## 4. 生成最终报告

达成目标覆盖率后，会生成包含以下内容的最终报告。

- 已生成的测试用例列表
- 最终覆盖率测量结果
- 已生成测试用例的质量分析
---

# 最佳实践

## 1. 明确需求

Test 模式的需求建议按如下方式描述。

```
/tests 登录功能测试
- 目标覆盖率：90%
- 优先级：正常路径、错误处理
```

## 2. 设置覆盖率目标

- 根据项目的重要程度，建议设置 70~95% 之间的目标
- 核心业务逻辑建议较高的覆盖率（90% 以上）
- 工具类代码可允许相对较低的覆盖率

## 3. 指定目标模块

将范围限定到特定目录或模块，可以更高效地生成测试。

```
/tests @src/auth/login.py # 以登录模块为目标
```
---

> [!TIP]
> 与现有功能配合使用，效果更佳。
>
>#### Rule
>
>如果生成的测试代码与当前项目的测试代码风格不一致，可以通过 Rule 文件进行配置。
>
> [了解更多 Rule 相关内容](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Prompt-Engineering#clinerules)
>#### Codebase Indexing
>在大型项目中，查找所需模块可能耗时较长。启用 Codebase Indexing 工具可以实现更高效的代码检索。
>
> [了解更多 Codebase Indexing 相关内容](https://github.sec.samsung.net/CodingAssistant/cline/wiki/Codebase-Indexing)
>#### Auto Compact
>如果启用了 Auto Compact 功能，超过设定的 threshold 后会自动衔接并继续新的任务。
>

---

# 参考

## `.cline` 测试文件产出物

Test 模式运行时会在 `.cline` 文件夹中保存与测试生成过程相关的信息，用于跟踪测试生成过程，并在需要时据此重新开始。`.cline` 文件夹的结构如下所示。

``` bash
$ tree .cline
.cline
├── test_memory.md
└── test_summary.md
```

### test_memory.md

保存测试生成过程中所需的信息。例如测试生成阶段、目标覆盖率、当前覆盖率状态等。该文件用于跟踪测试生成过程，并在需要时用于重新开始。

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
```
