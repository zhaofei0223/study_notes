# 深度规划（Deep Planning）

一种两阶段工作流，将杂乱的探索过程与干净的执行过程分离开来。
- 阶段 1：Cline 调研你的代码库，并制定完善的**实施方案（implementation_plan.md）**。
- 阶段 2：全新的智能体仅基于该方案启动 —— 不受探索过程中的上下文污染。

1. 静默调研 → 2. 讨论 → 3. 实施方案 → 4. 任务创建

https://github.sec.samsung.net/hyukin-kwon/Cline-SR/assets/13112/d2a1bae5-c0eb-4a8b-aa46-82af44ed6461


# 使用方法
## 步骤 1. 关闭严格计划模式
- 在 Settings > Features > Enable strict plan mode 中取消勾选复选框

<img src="images/slash-command/deep-planning-1.png">

## 步骤 2. 在聊天窗口输入 `/` 并选择 `/deep-planning`
- 在聊天窗口中输入 `/` 后会显示斜杠命令列表。
- 点击 `/deep-planning` 并追加你想要执行的任务。

<img src="images/slash-command/deep-planning-2.png">

## 步骤 3. 深度规划 - 规划
- Cline<sup>SR</sup> 会分析仓库、与用户交互并生成方案。
- 生成的方案会以 implementation_plan.md 文件的形式保存在项目根目录中。

<img src="images/slash-command/deep-planning-3.png">

## 步骤 4. 深度规划 - 执行
- 规划完成后，切换到 ACT 模式执行该方案。
- 基于已制定的方案，将创建一个新任务。

<img src="images/slash-command/deep-planning-4.png">

<hr>
<div dir="ltr">
[[:point_left: 报告 Bug|Report-Bug(Eng)]]
</div>
<div dir="rtl">
[[常见问题 - 通用 :point_right:|FAQ-General(Eng)]]
</div>