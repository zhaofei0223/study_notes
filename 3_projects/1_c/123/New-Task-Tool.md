> [!IMPORTANT]
> **行为变更说明（自 v1.27.0 版本起）**：`/newtask` 不再用于创建新任务。`/smol` 同样如此。
> `/newtask`、`/smol`、`/compact` 都是完全相同的 compaction 命令的别名（alias），会对当前对话的上下文进行摘要与压缩，从而**在同一个任务内**继续工作。若要开始新任务，请使用对话框顶部的 **+** 按钮或任务结束时出现的 **Start New Task 按钮**。

# 触发条件
`/newtask` 要以 compaction 方式运行，必须同时满足以下条件。

1. **必须存在活动中的任务** — 否则 `/newtask` 文本会被原样作为普通消息发送给模型。
2. **必须只输入 `/newtask` 本身** — 如果在后面附加了其他文本，将被作为普通消息处理，不会发生实际压缩。

条件满足时，compaction 会立即执行，对当前对话进行摘要与压缩。详细的执行界面与注意事项请参阅 [Compact](../wiki/compact-command) 页面。

> [!NOTE]
> 如果想**开始新任务**，请使用对话框顶部的 **`+` (New Task) 按钮**或任务标题栏的关闭按钮，而不是 slash command。

# 参考
- 如果使用任务结束时出现的 **Start New Task 按钮**，原有任务会被关闭，并开启新的 chat session 来执行任务。也就是说，Cline<sup>SR</sup> 会在不了解过往任务执行历史的情况下开始新任务。

<img src="images/advanced-features/start-new-task-button.png">

<hr>
<div dir="ltr">
[[:point_left: Hooks|Hooks]]
</div>
<div dir="rtl">
[[压缩对话 :point_right:|smol-command]]
</div>
