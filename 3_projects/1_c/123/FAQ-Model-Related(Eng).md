# 目录
- [模型列表加载失败](#faq-1-model-list-loading-failure)
- [超出上下文窗口](#faq-2-context-window-exceeded)

--------------
# FAQ-1 模型列表加载失败
Cline<sup>SR</sup> 从服务器接收模型列表并提供给用户。因此，如果与服务器的通信不顺畅，模型列表可能为空，或显示为 Invalid Model，如下所示。（v1.1.0 以上）

| 显示为 Invalid Model 的情况 | 模型列表为空的情况 |
|----|----|
| <img src="images/faq/faq-invalid-model-1.png"> | <img src="images/faq/faq-invalid-model-2.png">|


## 显示为 Invalid Model 的情况
- 在 VS Code 的 `OUTPUT` 窗口中，将标签页切换为 `Cline SR` 并检查信息。（※ 如果看不到 OUTPUT 窗口，请点击顶部菜单的 View -> Output）

<img src="images/faq/faq-invalid-model-3.png">

  1. `ERROR [refreshSRProxyModels]: Error fetching SRProxy models: AxiosError: Request failed with status code 401`
      - UMS Token 无效时会出现此错误。
      - 访问**[UMS 网站](https://aicoding.sec.samsung.net)**，复制并粘贴正确的 UMS Token。
  2. `ERROR [refreshSRProxyModels]: Error fetching SRProxy models: AxiosError: timeout of 30000ms exceeded`
      - 由于代理或防火墙等问题导致与服务器的通信不顺畅时会出现此错误。
      - 请参考以下 [FAQ 代理问题](../wiki/FAQ-General(Eng)#faq-1-proxy-issues)检查代理设置。

## 模型列表为空的情况
- 即使连接正常，在某些环境中加载模型列表也可能需要较长时间。
- 如果模型列表为空，请等待约 30 秒后再检查模型列表是否仍为空。
- 如果显示为 Invalid Model，请尝试上述方法。

## 备注
- 如果通过上述方法仍无法解决，请按以下步骤生成 LOG 并登记为 [issue](https://github.sec.samsung.net/CodingAssistant/cline/issues)。
  1. 重启 VS Code。
  2. 等待约 1 分钟。
  3. 按 `CTRL + Shift + P` 并选择 `Cline SR: Check Connection`。
  4. 在 `OUTPUT` 窗口中选择 `Cline SR` 标签页，复制全部内容并登记为 [issue](https://github.sec.samsung.net/CodingAssistant/cline/issues)。
      - 此时，应同时出现 `refreshSRProxyModels` 和 `Ping` 的 LOG。
      - <img src="images/faq/faq-invalid-model-4.png">

# FAQ-2 超出上下文窗口
- 上下文窗口（Context Window）指模型可以处理的最大 token 数量。
- 当前支持的模型及其上下文窗口大小如下：
  - GaussO Flash：131,072 token
  - GaussO3.1：200,000 token
  - GaussO5：256,000 token
- 如果 Cline<sup>SR</sup> 读取的文件大于剩余上下文窗口，将显示如下所示的错误信息。
  - <img src="images/faq/context-window-exceeded.png">

- 在这种情况下，即使点击重试按钮也会出现相同的错误。请使用 [Checkpoints](../wiki/Checkpoints(Eng)) 将文件和任务 `Restore Files & Task` 恢复到读取该文件之前的时间点。
- 回退任务后，可以根据文件大小尝试以下两种方法。
  1. 文件大于模型的上下文窗口时
      - 用户必须将文件拆分为更小的单元后重新发起请求。
      - 由于 Cline<sup>SR</sup> 会一次性读取单个文件的全部内容，如果不将文件拆分为更小的单元而直接重试，可能会出现相同的错误。
  2. 文件小于模型的上下文窗口时
      - 这种情况对应于任务进行过程中对话历史变长、上下文窗口被大量消耗的情形。
      - 使用 [smol/压缩对话](../wiki/smol-command(Eng))功能压缩迄今为止的对话历史，以增加剩余上下文窗口大小。
      - 然后再次向 Cline<sup>SR</sup> 请求执行工作。
      - 如果剩余上下文窗口仍然不足，可能会出现相同的错误，此时应尝试方法 1。

<hr>
<div dir="ltr">
[[:point_left: 常见问题 - 通用|FAQ-General(Eng)]]
</div>
<div dir="rtl">
[[术语表 :point_right:|Terminology(Eng)]]
</div>