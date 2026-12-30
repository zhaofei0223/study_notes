Cline<sup>SR</sup> 提供了多种提示词工程（Prompt Engineering）选项，可以根据实际情况使用，如下所述。<br>

- [.clinerules](#clinerules)
- [Workflows（工作流）](#workflows)


# .clinerules  
## 特性  
`.clinerules` 是一种提示词，既可以应用于单个项目，也可以在 Cline<sup>SR</sup> 中全局应用，并且可以以文件或文件夹的形式进行管理。每个 `.clinerules` 都可以单独启用或停用，并可在以下场景中有效使用：

- **项目标准化**：在团队成员之间保持一致的开发标准。  
- **落实开发规范**：应用项目特定的编码规则和最佳实践。  
- **文档管理**：定义项目特定的文档要求。  
- **分析环境配置**：设置项目特定的分析框架。  
- **自定义行为**：为单个项目定义定制的行为规则。  

`.clinerules` 可以根据情况和适用范围以文件或文件夹格式注册。  
- [工作区规则（Workspace Rules）](#workspace-rules)
  - [单文件](#how-to-use---single-file)  
  - [多文件](#how-to-use---multiple-files)  
- [全局规则（Global Rules）](#global-rules)
  - [创建文件](#how-to-use---file-creation)  
  - [管理文件](#how-to-use---file-management)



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

## 工作区规则  
工作区规则允许你定义针对当前进行中项目的 `.clinerules`。工作区规则可以通过单个文件或多个文件应用，使用方法如下：

### 使用方法 - 单文件  
#### 步骤 1. 创建 .clinerules 文件  
- 在项目根目录中创建 `.clinerules` 文件并编写所需的规则。  

<img src="images/basic-features/clinerules-single-1.png">  


#### 步骤 2. 检查激活状态  
- 点击底部模型名称旁边的天平图标按钮，查看当前已应用的规则。  
- 可以通过开关单独启用或禁用各个文件。  

<img src="images/basic-features/clinerules-single-2.png">  

### 使用方法 - 多文件  
#### 步骤 1. 创建 .clinerules 目录  
- 在项目根目录中创建 `.clinerules` 目录，并以 markdown（.md）文件的形式编写所需的规则。  

<img src="images/basic-features/clinerules-multi-1.png">  

#### 步骤 2. 检查激活状态  
- 点击底部模型名称旁边的天平图标按钮，查看当前已应用的规则。  
- 可以通过开关单独启用或禁用各个文件。  

<img src="images/basic-features/clinerules-multi-2.png">

## 全局规则  
全局规则允许你定义在 Cline<sup>SR</sup> 中全局应用的 `.clinerules`。以下是创建和删除全局规则的方法。  

### 使用方法 - 创建文件  
#### 步骤 1. 点击模型名称旁边的天平图标  
- 点击模型名称旁边的天平图标，打开 Rules 标签页。  

<img src="images/basic-features/clinerules-global-1.png">  


#### 步骤 2. 创建全局规则文件  
- 输入你想创建的规则名称，然后点击 `+` 按钮。  

<img src="images/basic-features/clinerules-global-2.png">  

- 在编辑器窗口中编写规则并保存。  
- 请注意，实际文件保存的位置与项目目录不同。（红框）  

<img src="images/basic-features/clinerules-global-3.png">  

- 可以看到新创建的规则已处于激活状态。  

<img src="images/basic-features/clinerules-global-4.png">  


### 使用方法 - 管理文件  
- 已创建的全局规则可以启用/禁用、修改或删除。  
  - 绿色开关按钮：启用/禁用规则  
  - 钢笔图标：修改规则  
  - 垃圾桶图标：删除规则  

<img src="images/basic-features/clinerules-global-5.png">


# Workflows（工作流）
工作流允许你定义一系列步骤，引导 Cline<sup>SR</sup> 完成一组重复性任务，例如部署服务或提交 PR。要调用工作流，请在聊天中输入 `/workflow-name.md`。

## 使用方法
### 步骤 1. 创建 `.clinerules` 和 `workflows` 目录
- 在项目根目录中创建 `.clinerules` 目录，并在其中创建 `workflows` 目录。
- 在 `workflows` 目录中创建 `.md` 文件来定义工作流。

<img src="images/basic-features/workflows-1.png">

- 你可以使用下面的示例文件创建 `unit-test.md` 文件。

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

### 步骤 2. 检查工作流激活状态  
- 点击底部模型名称旁边的天平图标按钮，查看可用的工作流。  
- 可以通过开关单独激活或停用各个文件。  

<img src="images/basic-features/workflows-2.png">  

### 步骤 3. 调用工作流  
- 使用 `/workflow-name.md` 格式调用工作流。  

<img src="images/basic-features/workflows-3.png">

<hr>
<div dir="ltr">
[[:point_left: MCP|MCP(Eng)]]
</div>
<div dir="rtl">
[[VSCode 灯泡提示与 Cline SR :point_right:|VSCode-lightbulb-with-Cline-SR(Eng)]]
</div>