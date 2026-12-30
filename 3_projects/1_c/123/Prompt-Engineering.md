Cline<sup>SR</sup> 按不同情境提供如下多种可用的 Prompt Engineering 选项。<br>

- [.clinerules](#clinerules)
- [Workflows](#workflows)


# .clinerules
## 功能
`.clinerules` 是可以按单个项目为单位或对 Cline<sup>SR</sup> 全局通用的提示词，可以以文件或文件夹的形式管理。每条 `.clinerules` 都可以启用/禁用，在以下情况下可以有效利用。

- 项目标准化：在团队成员之间保持一致的开发标准
- 强化开发规范：应用各项目专属的编码规则与最佳实践
- 文档管理：定义各项目的文档编写要求
- 分析环境配置：设置项目专属的分析框架
- 自定义行为：定义各项目专属的行为规则

`.clinerules` 根据情况与适用范围，可以以文件或文件夹的形式注册。

- [Workspace Rules](#workspace-rules)
  - [使用单个文件](#使用方法---使用单个文件)
  - [使用多个文件](#使用方法---使用多个文件)
- [Global Rules](#global-rules)
  - [创建文件](#使用方法---创建文件)
  - [管理文件](#使用方法---管理文件)


## 示例文件
```text
# Project Guidelines

## Documentation Requirements

-   Update relevant documentation in /docs when modifying features
-   Keep README.md in sync with new capabilities
-   Maintain changelog entries in CHANGELOG.md

## Architecture Decision Records

Create ADRs in /docs/adr for:

-   Major dependency changes
-   Architectural pattern changes
-   New integration patterns
-   Database schema changes
    Follow template in /docs/adr/template.md

## Code Style & Patterns

-   Generate API clients using OpenAPI Generator
-   Use TypeScript axios template
-   Place generated code in /src/generated
-   Prefer composition over inheritance
-   Use repository pattern for data access
-   Follow error handling pattern in /src/utils/errors.ts

## Testing Standards

-   Unit tests required for business logic
-   Integration tests for API endpoints
-   E2E tests for critical user flows
```

## Workspace Rules
Workspace Rules 可以为当前正在进行工作的项目定义专属的 `.clinerules`。Workspace Rules 可以使用单个文件或多个文件，使用方法如下。

### 使用方法 - 使用单个文件
#### 步骤 1. 创建 .clinerules 文件
- 在项目根目录下创建 `.clinerules` 文件，并编写所需的规则。

<img src="images/basic-features/clinerules-single-1.png">


#### 步骤 2. 确认 .clinerules 是否已启用
- 点击底部模型名旁边的天平图标按钮，可以查看当前正在应用的规则，<br>并通过各文件的开关（toggle）单独启用/禁用

<img src="images/basic-features/clinerules-single-2.png">

### 使用方法 - 使用多个文件
#### 步骤 1. 创建 .clinerules 目录
- 在项目根目录下创建 `.clinerules` 目录，并以 md 文件的形式编写所需的规则。

<img src="images/basic-features/clinerules-multi-1.png">


#### 步骤 2. 确认 .clinerules 是否已启用
- 点击底部模型名旁边的天平图标按钮，可以查看当前正在应用的规则，<br>并通过各文件的开关（toggle）单独启用/禁用

<img src="images/basic-features/clinerules-multi-2.png">


## Global Rules
Global Rules 可以定义为对 Cline<sup>SR</sup> 全局通用的 `.clinerules`。创建和删除 Global Rules 的方法如下。

### 使用方法 - 创建文件
#### 步骤 1. 点击模型名旁边的天平图标
- 点击模型名旁边的天平图标，打开 Rules 标签页。

<img src="images/basic-features/clinerules-global-1.png">


#### 步骤 2. 创建 Global Rules 文件
- 填写要创建的规则名称，然后点击 `+` 按钮。

<img src="images/basic-features/clinerules-global-2.png">

- 在编辑器窗口中编写规则并保存。
- 可以看到实际文件保存的位置与项目目录不同（红框）。

<img src="images/basic-features/clinerules-global-3.png">

- 可以看到新创建的规则已处于启用状态。

<img src="images/basic-features/clinerules-global-4.png">


### 使用方法 - 管理文件
- 已创建的 Global Rules 可以启用/禁用 / 修改 / 删除。
  - 绿色 toggle 按钮：决定规则是否启用
  - 铅笔图标：修改规则
  - 垃圾桶图标：删除规则

<img src="images/basic-features/clinerules-global-5.png">


# Workflows
通过 Workflows，可以向 Cline<sup>SR</sup> 定义服务部署或创建 PR 等重复性工作。要调用 Workflow，请在聊天中输入 `/workflow-name.md`。

## 使用方法
### 步骤 1. 创建 .clinerules 目录及 workflows 目录
- 在项目根目录下创建 `.clinerules` 目录，并在其中创建 `workflows` 目录。
- 在 `workflows` 目录中创建定义 Workflows 的 `.md` 文件。

<img src="images/basic-features/workflows-1.png">

- 可以通过下面的示例文件创建 `unit-test.md` 文件。

<pre>
<code>Please write unit test and related code in accordance to the steps outlined below

# General instructions
- Use `NSubstitute` when mocks or stubs are needed.
- Use xUnit. Use xUnit's assertions (and not a library like fluent assertions).

## Test object builders

When unit tests need to use, for example, a value object, create a test object builder to help keep the tests devoid of unnecessary details.

For example, for a class like this:
```csharp
public readonly record class PersonName(string FirstName, string LastName);
```
The following test object builder should be generated:
```csharp
public class PersonNameBuilder {
  private string _firstName = "John";
  private string _lastName = "Doe";

  public PersonNameBuilder WithFirstName(string firstName)
  {
    _firstName = firstName;
    return this;
  }

  public PersonNameBuilder WithLastName(string lastName)
  {
    _lastName = lastName;
    return this;
  }

  public PersonName Build()
  {
    return new PersonName(_firstName, _lastName);
  }
}
```


# 1. Analyze the code to be tested.

User should have provided you pointers to what code should be reviewed. Go ahead and read these files.

# 2. Consider creating test object object builders

# 2.1 Check if builders already exist

For code that you think Test object builders should exist, look if these already exist. You can expect these files to be named `[class_under_test]Builder.cs`, for example if class under test is `PersonName`, then the test object builder should exist in a file called `PersonNameBuilder.cs`. It should reside in a test project.

# 2.2 Create missing test object builders

If a test object builder does not yet exist, create it.

# 3. Write tests

Write the tests, create new unit test files where necessary

# 4. Run tests

To ensure tests pass, run
```bash
dotnet test
```

If some tests fail, fix them or the code under test, and run tests again.
</code>
</pre>

### 步骤 2. 确认 workflows 是否已启用
- 点击底部模型名旁边的天平图标按钮，可以查看可用的 Workflows，<br>并通过各文件的开关（toggle）单独启用/禁用

<img src="images/basic-features/workflows-2.png">

### 步骤 3. 调用 Workflows
- 以 `/workflow-name.md` 的形式调用 Workflows。

<img src="images/basic-features/workflows-3.png">

<hr>
<div dir="ltr">
[[:point_left: MCP|MCP]]
</div>
<div dir="rtl">
[[VSCode lightbulb with Cline SR :point_right:|VSCode-lightbulb-with-Cline-SR]]
</div>