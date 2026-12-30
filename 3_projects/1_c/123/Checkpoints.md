Cline<sup>SR</sup> 是一个基于多轮对话（Multi-Turn）的编码智能体，会在分阶段处理用户任务请求的过程中自动生成检查点（Checkpoint）。<br>借助该功能，用户可以将任务进度恢复到特定时间点，从而提高开发流程的灵活性。

> [!NOTE]
> Checkpoint 基于 Git 运行，因此要使用该功能必须已安装 Git。（Windows 上需要先安装 Git Bash，并在 PowerShell 中添加环境变量使其可直接运行。）


# Checkpoint 的种类
共提供 2 种 Reset 选项，各选项的含义如下。

- **Reset Chat** - 保留文件的变更内容，仅将对话日志回退到该时间点后重新生成
- **Reset Code** - 将对话日志与文件变更内容一并恢复到该检查点的时间点后重新生成

# 使用方法
## 步骤 1. 启用 Checkpoints 功能
- 点击 Cline 顶部标题栏的 **Settings(⚙️)** 图标，进入 **Feature Settings** 标签页。
- 在 **Editor** 项中打开 **Checkpoints** 开关以启用。

![image](https://github.sec.samsung.net/user-attachments/assets/3f7c1639-139f-4203-bd95-50bf41096e67)


## 步骤 2. 查看变更（View Changes）
- Agent 完成任务请求后，完成卡片底部会激活 **View Changes** 按钮。
- 点击 **View Changes** 按钮，可以一眼查看自上一次用户消息时间点（检查点）以来发生变更的文件的 Multi-File Diff。

![image](https://github.sec.samsung.net/user-attachments/assets/df4ecc2c-1a5d-4dda-8b4a-5bc8c27348d5)


## 步骤 3. 执行恢复与重置（Reset）
- 点击想要回退到的时间点的**用户消息框**（或将鼠标悬停后点击右上角的编辑图标），即可进入内联编辑与恢复模式。
- 修改消息内容（可选）后，根据目的点击 **Reset Chat** 或 **Reset Code** 按钮执行恢复。

![image](https://github.sec.samsung.net/user-attachments/assets/e66986d1-17d9-4306-b486-d09c5abdb838)

<hr>
<div dir="ltr">
[[:point_left: 提交信息生成|Automatic-Commit-Message-Generation]]
</div>
<div dir="rtl">
[[记忆库 :point_right:|Memory-Bank]]
</div>