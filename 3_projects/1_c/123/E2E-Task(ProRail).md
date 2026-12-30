# ProRail

ProRail 是一个帮助按照既定工作流执行开发任务的工具。

- 严格遵循用户自定义的工作方式与顺序。
  - 用户可以自行编写并共享工作流。
- 重要决策会询问人类。
- 在 Agent 执行任务期间，可查看进度与结果。
- 任务中断后，可从停止处重新开始。

> 详细内容请参阅 [ProRail 用户指南](https://pages.github.sec.samsung.net/SWAX/pro-rail-support/)。

## 快速开始

请在 VS Code 中打开要操作项目的根文件夹后开始。

### 1. 安装 Extension

点击 Cline 输入框中的 **E2E Task** 按钮，安装 ProRail Extension。

<img src="images/cline-entry-point.png" alt="Cline 输入框中的 E2E Task 按钮" width="360">

### 2. 入门引导（Onboarding）

按照 VS Code 下方 `ProRail` 标签页中的指引完成入门引导。

![ProRail 标签页的引导界面](images/onboarding-tools-ko.png)

### 3. 启动工作流

在 Cline 聊天框中输入 `/pro-rail.md` 和需求内容。

```text
/pro-rail.md 帮我做一个待办事项 Web 应用。要能添加待办、标记完成和删除。
```

执行进度可在 VS Code 下方的 `ProRail` 标签页中查看。

<img src="images/status-progress.png" alt="ProRail 标签页的进度界面" width="480">
