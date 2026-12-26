> [!IMPORTANT]
> **行为变更（自 v1.27.0 起）**：`/newtask` 不再创建新任务。`/smol` 也一样 —— `/newtask`、`/smol` 和 `/compact` 都是同一个压缩（compaction）命令的别名，用于对当前对话的上下文进行摘要和压缩，以便你**在同一个任务中**继续工作。要开始新任务，请使用聊天窗口顶部的 **+** 按钮，或任务完成后出现的**开始新任务按钮**。

# 触发条件
要使 `/newtask` 作为压缩命令生效，必须同时满足以下所有条件。

1. **必须存在活动任务** —— 否则文本 `/newtask` 会作为普通消息发送给模型。
2. **必须精确输入 `/newtask`** —— 追加任何其他文本都会使其成为普通消息，不会执行实际的压缩。

如果满足条件，将立即执行压缩，对当前对话进行摘要和压缩。有关执行画面和注意事项的详细信息，请参阅 [Compact](../wiki/compact-command(Eng)) 页面。

> [!NOTE]
> 如果你想**开始一个新任务**，请使用聊天窗口顶部的 **`+`（新建任务）按钮**或任务头部的关闭按钮，而不是斜杠命令。

# 注意事项
- 使用任务完成后出现的**开始新任务按钮**时，现有任务会被关闭，并开始一个新的聊天会话来执行任务。在这种情况下，Cline<sup>SR</sup> 会在不了解上一个任务历史的情况下执行新任务。

<img src="images/advanced-features/start-new-task-button.png">

<hr>
<div dir="ltr">
[[:point_left: Hooks|Hooks(Eng)]]
</div>
<div dir="rtl">
[[压缩对话 :point_right:|smol-command(Eng)]]
</div>