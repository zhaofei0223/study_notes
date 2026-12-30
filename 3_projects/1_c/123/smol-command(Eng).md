> [!IMPORTANT]
> **行为变更（自 v1.27.0 起）**：`/smol` 是 `/compact` 的别名。`/compact`、`/smol` 和 `/newtask` 都是同一个压缩（compaction）命令，输入后会立即对当前对话进行摘要和压缩。有关详细用法和注意事项，请参阅 [Compact](../wiki/compact-command(Eng)) 页面。

`/smol` 命令是 Cline<sup>SR</sup> 支持的斜杠命令，用于对截至当前节点的对话历史进行摘要和压缩。它是 `/compact` 的别名，两者行为完全一致。

# 使用方法
## 步骤 1. 在聊天中输入 `/` 并选择 `/smol`
- 在聊天中输入 `/` 后，会出现如下所示的斜杠命令列表。

<img src="images/slash-command/slash-options.png">

- 点击 `/smol`（或直接输入），然后**原样发送，不要附加任何其他文本**，压缩将立即执行。

> [!CAUTION]
> 在 `/smol` 后面追加文本会导致它无法被识别为斜杠命令 —— 它会作为普通消息发送给模型，因此模型可能会输出一段临时摘要，而不会执行任何实际压缩。

## 步骤 2. 确认压缩结果
- 无需单独的确认步骤即可立即执行，聊天中会出现 `Compacting context…` 分隔线。
- 完成后，同一分隔线会更新为 `Context compacted (manual) · N → M messages`。

## 步骤 3. 请求任务
- 从此刻起，Cline<sup>SR</sup> 将使用压缩后的上下文执行任务。

# 注意事项
- 有关触发条件、Compact Task 按钮以及与 Auto Compact 的关系，请参阅 [Compact](../wiki/compact-command(Eng)) 页面。

<hr>
<div dir="ltr">
[[:point_left: 新任务|New-Task-Tool(Eng)]]
</div>
<div dir="rtl">
[[新建规则 :point_right:|New-Rule-Command(Eng)]]
</div>