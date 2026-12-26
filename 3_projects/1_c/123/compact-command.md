> [!NOTE]
> `/compact` 是自 v1.27.0 起随基础运行时变更而新增的 slash command。原有的 `/smol`、`/newtask` 已作为 `/compact` 的别名（alias）合并，行为一致。

`/compact` 是 Cline 支持的 slash command，用于对到目前为止的对话内容进行摘要与压缩，从而**在同一个任务内**为上下文窗口腾出空间。

- 当对话变长、上下文窗口不足时，可将目前为止的工作内容压缩为摘要并无中断地继续工作。
- 输入命令或点击 Compact Task 按钮一次即可立即执行。
- `/smol`、`/newtask` 是 `/compact` 的别名（alias），三个命令的行为完全一致。
- compaction 之后，原有对话内容仍原样保留在屏幕上，仅压缩模型所引用的工作上下文。

# 使用方法
## 步骤 1. 在对话框输入 `/` 并选择 `/compact`
- 在对话框中输入 `/` 后，会显示如下所示的 slash command 列表。

<img src="images/slash-command/slash-options.png">

- 点击（或直接输入）`/compact` 后，**不附加任何其他文本直接发送**。选择 `/smol` 或 `/newtask` 也同样有效。

<img src="images/slash-command/slashcompact-1.png">

> [!CAUTION]
> 请**不要在命令后面附加其他文本**（例如：`/compact 帮我总结一下目前做过的事`）。如果附加了文本，将不会被识别为 slash command，而是作为普通消息发送给模型，导致实际压缩不会发生，模型反而可能自行生成摘要。

> [!TIP]
> 也可以使用 Task 界面中的 **Compact Task 按钮**代替 slash command。点击按钮后会显示"Compact the current task?"确认对话框，点击 `Compact` 即立即执行 compaction。  
> <img src="images/slash-command/slashcompact-2.png">

## 步骤 2. 确认 compaction 执行
- 发送命令后立即执行 compaction，并在对话框中显示 `Compacting context…` 分隔线（divider）。
- 完成后，同一分隔线会更新为 `Context compacted (manual) · N → M messages` 的形式，可查看压缩前后的消息数量。（失败时显示 `Compaction failed`。）

<img src="images/slash-command/slashcompact-3.png">

## 步骤 3. 发起任务
- 之后 Cline<sup>SR</sup> 会利用压缩后的上下文继续执行当前任务。

# 触发条件
`/compact`（/`smol`/`newtask`）要以 compaction 方式运行，必须同时满足以下条件。

1. **必须存在活动中的任务** — 否则输入的文本会被原样作为新任务的 prompt 发送。
2. **必须只输入命令本身** — 如果在后面附加了其他文本，将被作为普通消息处理，不会发生实际压缩。

# 参考
## 与 Auto Compact 的关系
- `/compact` 是**手动**压缩，而 [Auto Compact](../wiki/Auto-Compact) 是当上下文超过阈值时**自动**进行压缩的功能。

## 历史任务中也可使用
- 在任务历史（task history）中打开的、当前未在运行的任务中也可以使用 compaction。

## 若要开始新任务
- compaction 是用于延续当前任务的功能。若要开始全新的任务，请使用对话框顶部的 **`+` (New Task) 按钮**。

<hr>
<div dir="ltr">
[[:point_left: 新建任务|New-Task-Tool]]
</div>
<div dir="rtl">
[[压缩对话 :point_right:|smol-command]]
</div>