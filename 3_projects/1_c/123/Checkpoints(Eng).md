Cline<sup>SR</sup> 是一个基于多轮对话（Multi-Turn）的编码智能体，会在分阶段处理用户任务请求的过程中自动生成检查点（Checkpoint）。<br>借助该功能，用户可以将工作进度恢复到特定时间点，从而提高开发流程的灵活性。  

> [!NOTE]
> Checkpoint 基于 Git 运行，因此要使用该功能必须已安装 Git。（Windows 上需要先安装 Git Bash，并添加环境变量使其可在 PowerShell 中直接运行。）


# 检查点选项
有两种回退选项：

- **Reset Chat（重置对话）** - 保留文件变更，仅将对话记录回退到该时间点并重新生成
- **Reset Code（重置代码）** - 将对话记录和文件变更都恢复到检查点状态，然后重新生成

# 使用方法
## 步骤 1. 启用 Checkpoints 功能
- 点击 Cline 顶部标题栏中的**设置（⚙️）**图标，然后进入 **Feature Settings** 标签页。
- 在 **Editor** 区域，将 **Checkpoints** 切换为启用。

![image](https://github.sec.samsung.net/user-attachments/assets/3f7c1639-139f-4203-bd95-50bf41096e67)


## 步骤 2. 查看变更
- 当智能体完成一个任务请求后，完成卡片底部的 **View Changes** 按钮将被激活。
- 点击 **View Changes** 可以一目了然地查看自上一个用户消息节点（检查点）以来所有变更文件的多文件差异（Multi-File Diff）。

![image](https://github.sec.samsung.net/user-attachments/assets/4a0cfddd-95e3-4462-931c-c5297a1b1eee)


## 步骤 3. 恢复与重置
- 点击你想回退到的**用户消息框**（或将鼠标悬停在该消息上时点击右上角的编辑图标），切换到内联编辑与恢复模式。
- 修改消息内容（可选）后，根据需要点击 **Reset Chat** 或 **Reset Code** 按钮执行恢复操作。

![image](https://github.sec.samsung.net/user-attachments/assets/e66986d1-17d9-4306-b486-d09c5abdb838)

<hr>
<div dir="ltr">
[[:point_left: 提交信息生成|Automatic-Commit-Message-Generation(Eng)]]
</div>
<div dir="rtl">
[[Memory Bank :point_right:|Memory-Bank(Eng)]]
</div>