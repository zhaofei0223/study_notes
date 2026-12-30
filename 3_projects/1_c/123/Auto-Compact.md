# Auto Compact（自动压缩）
当上下文接近上限时，Cline<sup>SR</sup> 会自动对全部内容进行摘要，以保留所有技术决策与代码变更。
当当前 chat history 超过阈值时触发。（GaussO Flash：104,857 token，GaussO3.1：160,000 token，GaussO5：216,000 token）

https://github.sec.samsung.net/hyukin-kwon/Cline-SR/assets/13112/d76bf93c-234d-498d-94e6-3b968fb597e4


# 使用方法
## 步骤 1. 启用 Auto Compact
- 设置 > Features > 勾选 Enable Auto Compact

<img src="images/advanced-features/auto-compact-1.png">


## 步骤 2. 发起任务
- 向 Cline<sup>SR</sup> 请求执行任务。
- 当 Cline<sup>SR</sup> 执行任务导致上下文变长时，会自动对当前上下文进行压缩。

<hr>
<div dir="ltr">
[[:point_left: 焦点链|Focus-Chain]]
</div>
<div dir="rtl">
[[YOLO 模式 :point_right:|YOLO]]
</div>