# Deep Planning（深度规划）

将计划制定与执行阶段分离（两阶段工作流）来处理用户指令。

运行 Deep Planning 模式时，会先生成**实现计划（implementation_plan.md）**，再通过新任务执行该计划，
从而避免用户的实现意图在反复的探索与假设中被扭曲。

1. 调研代码库 → 2. 通过提问加以具体化 → 3. 制定全面的实现计划 → 4. 创建用于执行的新任务

https://github.sec.samsung.net/hyukin-kwon/Cline-SR/assets/13112/d2a1bae5-c0eb-4a8b-aa46-82af44ed6461


# 使用方法
## 步骤 1. 解除 Strict plan mode
- 设置 > Features > 取消勾选 Enable strict plan mode

<img src="images/slash-command/deep-planning-1.png">

## 步骤 2. 在对话框输入 `/` 并选择 `/deep-planning`
- 在对话框中输入 `/` 后会显示 slash command 列表。
- 点击 `/deep-planning`，并在后面接续写下想要执行的任务。

<img src="images/slash-command/deep-planning-2.png">


## 步骤 3. deep-planning 制定计划
- Cline<sup>SR</sup> 会分析仓库并与用户交互，从而生成计划。
- 生成的计划会以 `implementation_plan.md` 文件形式保存在项目根目录（root）下。

<img src="images/slash-command/deep-planning-3.png">

## 步骤 4. 执行 deep-planning
- 计划制定完成后，切换到 ACT mode 执行。
- 基于已编写的计划创建 [`NewTask`](../Cline-SR.wiki/New-Task-Tool)，并开始实现。

<img src="images/slash-command/deep-planning-4.png">

<hr>
<div dir="ltr">
[[:point_left: 报告 Bug|Report-Bug]]
</div>
<div dir="rtl">
[[常见问题 - 通用 :point_right:|FAQ-General]]
</div>