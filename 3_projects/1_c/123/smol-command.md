> [!IMPORTANT]
> **行为变更说明（自 v1.27.0 版本起）**：`/smol` 是 `/compact` 的别名（alias）。`/compact`、`/smol`、`/newtask` 都是完全相同的 compaction 命令，输入后立即对当前对话进行摘要与压缩。详细的使用方法与注意事项请参阅 [Compact](../wiki/compact-command) 页面。

`/smol` 是 Cline<sup>SR</sup> 支持的 slash command，用于对到目前为止的对话内容进行摘要与压缩。它是 `/compact` 的别名（alias），两个命令的行为完全一致。

# 使用方法
## 步骤 1. 在对话框输入 `/` 并选择 `/smol`
- 在对话框中输入 `/` 后，会显示如下所示的 slash command 列表。

<img src="images/slash-command/slash-options.png">

- 点击（或直接输入）`/smol` 后，**不附加任何其他文本直接发送**，即可立即执行 compaction。

> [!CAUTION]
> 如果在 `/smol` 后面附加了其他文本，将不会被识别为 slash command，而是作为普通消息发送给模型，导致模型在没有实际压缩的情况下自行生成摘要。

## 步骤 2. 确认 compaction 执行
- 无需额外的确认步骤，立即执行，并在对话框中显示 `Compacting context…` 分隔线（divider）。
- 完成后，同一分隔线会更新为 `Context compacted (manual) · N → M messages` 的形式。

## 步骤 3. 发起任务
- 之后 Cline<sup>SR</sup> 会利用压缩后的上下文来执行任务。

# 参考
- 关于触发条件、Compact Task 按钮、与 Auto Compact 的关系等详细内容，请参阅 [Compact](../wiki/compact-command) 页面。

<hr>
<div dir="ltr">
[[:point_left: 新建任务|New-Task-Tool]]
</div>
<div dir="rtl">
[[新建规则 :point_right:|New-Rule-Command]]
</div>