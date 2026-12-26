--------------
# 目录
- [模型列表加载失败](#faq-1-模型列表加载失败)
- [Context Window 超限](#faq-2-context-window-超限)

--------------
# FAQ-1 模型列表加载失败
Cline<sup>SR</sup> 会从服务器获取模型列表并提供给用户。因此，当与服务器的通信不顺畅时，模型列表可能为空，或像下面这样显示为 Invalid Model。（v1.1.0 以上）

| 显示为 Invalid Model 的情况 | 模型列表为空的情况 |
|----|----|
| <img src="images/faq/faq-invalid-model-1.png"> | <img src="images/faq/faq-invalid-model-2.png">|


## 显示为 Invalid Model 的情况
- 在 VS Code 的 `OUTPUT` 窗口中将标签切换为 `Cline SR`，然后查看消息。（※ 如果看不到 OUTPUT 窗口，点击顶部菜单 View -> Output）

<img src="images/faq/faq-invalid-model-3.png">

  1. `ERROR [refreshSRProxyModels]: Error fetching SRProxy models: AxiosError: Request failed with status code 401`
      - 发生于 UMS Token 无效的情况。
      - 访问 **[UMS 网站](https://aicoding.sec.samsung.net)**，重新复制并粘贴正确的 UMS Token。
  2. `ERROR [refreshSRProxyModels]: Error fetching SRProxy models: AxiosError: timeout of 30000ms exceeded`
      - 因 Proxy 或防火墙等问题导致与服务器通信不顺畅时发生。
      - 参考下方 [FAQ Proxy 问题](../wiki/FAQ-General#faq-1-proxy-이슈)检查 proxy 设置。

## 模型列表为空的情况
- 即使连接正常，某些环境下加载模型列表也可能耗时较长。
- 如果模型列表为空，等待约 30 秒后确认是否仍为空。
- 如果显示为 Invalid Model，请尝试上面提供的方法。

## 参考
- 如果通过上述方法仍未解决问题，请按以下步骤生成 LOG 并登记为 [issue](https://github.sec.samsung.net/CodingAssistant/cline/issues)。
  1. 重启 VS Code。
  2. 等待约 1 分钟。
  3. 按 `CTRL + Shift + P` 并选择 `Cline SR: Check Connection`。
  4. 在 `OUTPUT` 窗口选择 `Cline SR` 标签，复制全部内容并登记到 [issue](https://github.sec.samsung.net/CodingAssistant/cline/issues)。
      - 此时，`refreshSRProxyModels` 与 `Ping` 的 LOG 都必须出现。
      - <img src="images/faq/faq-invalid-model-4.png">

# FAQ-2 Context Window 超限
- Context Window 指模型能够处理的最大 token 数量。
- 当前支持的模型及其 Context Window 如下。
  - GaussO Flash: 131,072 tokens
  - GaussO3.1: 200,000 tokens
  - GaussO5: 256,000 tokens
- 如果一次读取过大的文件，Cline<sup>SR</sup> 中会出现如下错误消息。
  - <img src="images/faq/context-window-exceeded.png">

- 此时，即使点击 retry 按钮也会出现同样的错误，应通过 [Checkpoints](../wiki/Checkpoints) 执行 `Restore Files & Task`，将文件恢复到读取之前的时间点。
- 回退任务后，可根据文件大小尝试两种做法。
  1. 文件大小超过模型 Context Window 的情况
      - 用户需要先将文件拆分为更小的单元，然后重新发起请求。
      - 由于 Cline<sup>SR</sup> 采用按文件读取的方式，如果用户不将文件拆分为更小单元而直接重试，可能再次出现同样的错误。
  2. 文件大小小于模型 Context Window 的情况
      - 此时属于任务进行中、对话内容变长导致大量消耗 Context Window 的情况。
      - 通过 [smol/压缩对话](../wiki/smol-command) 功能压缩目前的对话内容，扩大剩余的 Context Window 大小。
      - 然后再次向 Cline<sup>SR</sup> 请求执行任务。
      - 如果剩余的 Context Window 仍不足，可能出现同样的错误，此时尝试第 1 种方法。

<hr>
<div dir="ltr">
[[:point_left: 常见问题 - 通用|FAQ-General]]
</div>
<div dir="rtl">
[[术语表 :point_right:|Terminology]]
</div>