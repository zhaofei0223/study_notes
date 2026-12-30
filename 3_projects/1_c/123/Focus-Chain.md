# Focus Chain（焦点链）

Focus Chain 会为任务执行生成 **TO-DO list**（待办清单），并持续更新以维持上下文。

在执行复杂任务时，它通过周期性地把握上下文，防止复杂工作中产生的上下文噪音，从而高效运作。

<img src="images/advanced-features/focus-chain-0.png">

# 使用方法
## 步骤 1. 启用 Focus Chain
- 设置 > Features > 勾选 Enable Focus Chain
- （参考）Focus Chain Reminder Interval 表示向 Cline<sup>SR</sup> 传递 Focus Chain 相关消息的周期，默认值为 6，即每间隔 6 条消息传递一次 reminder。如果 Cline<sup>SR</sup> 未能顺利更新 Focus Chain，可以调低该值使用。

<img src="images/advanced-features/focus-chain-1.png">


## 步骤 2. 发起任务
- 向 Cline<sup>SR</sup> 请求执行任务。
- 如果 Focus Chain 已启用，Cline<sup>SR</sup> 在执行任务的同时会生成 TO-DO list，并在每个阶段结束时更新该列表。

<img src="images/advanced-features/focus-chain-2.png">


## 步骤 3.（可选）修改 Focus Chain TO-DO list
- 用户可以手动修改 TO-DO list。要修改 TO-DO list，点击右上角的笔形图标（红框）。

> [!WARNING]
> 在 TO-DO list 条目执行过程中更新 list 时，可能无法正常生效，请注意。

<img src="images/advanced-features/focus-chain-3.png">

- 修改并保存后，Focus Chain 的状态即被更新。

<img src="images/advanced-features/focus-chain-4.png">

- 可以基于修改后的 Focus Chain，再次请求 Cline<sup>SR</sup> 执行未完成的 TO-DO list 条目。

<img src="images/advanced-features/focus-chain-5.png">

- 修改后的 Focus Chain 全部完成的状态。

<img src="images/advanced-features/focus-chain-6.png">

<hr>
<div dir="ltr">
[[:point_left: 记忆库|Memory-Bank]]
</div>
<div dir="rtl">
[[Auto Compact :point_right:|Auto-Compact]]
</div>