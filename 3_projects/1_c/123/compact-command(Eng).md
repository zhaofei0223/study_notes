> [!NOTE]
> `/compact` 是 v1.27.0 随底层运行时变更而新引入的斜杠命令。原有的 `/smol` 和 `/newtask` 现已统一为 `/compact` 的别名，行为完全一致。

`/compact` 是 Cline 支持的斜杠命令，用于对对话历史进行摘要和压缩，从而**在同一个任务内**释放上下文窗口空间。

- 当对话变长、上下文窗口空间不足时，`/compact` 会将目前的工作压缩为摘要，使你能够不间断地继续工作。
- 只需输入一条命令或点击 Compact Task 按钮即可立即执行。
- `/smol` 和 `/newtask` 是 `/compact` 的别名；三个命令行为完全一致。
- 压缩后，之前的对话仍会显示在屏幕上 —— 被压缩的只是模型引用的工作上下文。

# 使用方法
## 步骤 1. 在聊天中输入 `/` 并选择 `/compact`
- 在聊天中输入 `/` 后，会出现如下所示的斜杠命令列表。

<img src="images/slash-command/slash-options.png">

- 点击 `/compact`（或直接输入）并**原样发送，不要附加任何其他文本**。选择 `/smol` 或 `/newtask` 效果相同。

<img src="images/slash-command/slashcompact-1.png">

> [!CAUTION]
> **不要在命令后面追加任何文本。**（例如 `/compact summarize what you have done so far`）追加文本会导致它无法被识别为斜杠命令 —— 它会作为普通消息发送给模型，因此不会执行实际的压缩，模型可能只会输出一段临时摘要。

> [!TIP]
> 你也可以不使用斜杠命令，而是使用任务界面上的 **Compact Task 按钮**。点击按钮后会显示"Compact the current task?"确认对话框，点击 `Compact` 即可立即执行压缩。  
> <img src="images/slash-command/slashcompact-2.png">

## 步骤 2. 确认压缩结果
- 发送后压缩会立即执行，聊天中会出现 `Compacting context…` 分隔线。
- 完成后，同一分隔线会更新为 `Context compacted (manual) · N → M messages`，显示压缩前后的消息数量。（失败时显示 `Compaction failed`。）

<img src="images/slash-command/slashcompact-3.png">

## 步骤 3. 请求任务
- 从此刻起，Cline<sup>SR</sup> 将使用压缩后的上下文继续当前任务。

# 触发条件
要使 `/compact`（`/smol`/`newtask`）作为压缩命令生效，必须同时满足以下所有条件。

1. **必须存在活动任务** —— 否则输入的文本会原样作为新任务的提示词发送。
2. **必须精确输入命令** —— 追加任何其他文本都会使其成为普通消息，不会执行实际的压缩。

# 注意事项
## 与 Auto Compact 的关系
- `/compact` 是**手动**压缩，而 [Auto Compact](../wiki/Auto-Compact(Eng)) 会在上下文超过阈值时**自动**压缩。

## 历史记录中的任务也可使用
- 对于从任务历史中打开的、当前未在运行的任务，也可以使用压缩。

## 若要开始新任务
- 压缩会继续当前任务。要开始一个全新的任务，请使用聊天窗口顶部的 **`+`（新建任务）按钮**。

<hr>
<div dir="ltr">
[[:point_left: 新任务|New-Task-Tool(Eng)]]
</div>
<div dir="rtl">
[[压缩对话 :point_right:|smol-command(Eng)]]
</div>