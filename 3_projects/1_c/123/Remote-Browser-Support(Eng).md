Cline<sup>SR</sup> 通过与 Google Chrome 浏览器集成，可以直接与 Web 内容进行交互。<br>主要功能包括：

- 访问网站并查看内容
- 测试本地 Web 应用
- 填写表单并点击元素
- 屏幕截图功能
- 滚动页面查看更多内容

> [!NOTE]
> 该功能需要在调试模式下运行 Google Chrome 浏览器，因此在 Windows 上不受支持。

# 基本命令
- 打开网站："使用浏览器查看 https://example.com 网站"
- 点击元素："点击登录按钮"
- 输入文本："在搜索框中输入 'Hello world'"
- 滚动页面："向下滚动查看更多内容"
- 关闭浏览器："现在关闭浏览器"

# 使用方法
## 步骤 1. 打开设置窗口
- 点击右上角的齿轮形设置按钮。

<img src="images/advanced-features/remote-browser-1.png">

## 步骤 2. 配置浏览器设置
- 在浏览器设置（Browser Settings）中勾选"Use remote browser connection"选项。
- 由于该功能通过 Chrome 运行，必须预先安装 Google Chrome。

<img src="images/advanced-features/remote-browser-2.png">

- 点击"Launch Browser with Debug Mode"以启动执行。

<img src="images/advanced-features/remote-browser-3.png">

- 显示"connected"状态即表示连接成功。

<img src="images/advanced-features/remote-browser-4.png">

<hr>
<div dir="ltr">
[[:point_left: Memory Bank|Memory-Bank(Eng)]]
</div>
<div dir="rtl">
[[新任务工具 :point_right:|New-Task-Tool(Eng)]]
</div>