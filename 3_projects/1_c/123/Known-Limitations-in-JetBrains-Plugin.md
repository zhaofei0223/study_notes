## **Cline<super>SR</super> JetBrains 插件不支持的功能**
- **内联代码建议（Inline code suggestion）**

  **Cline<super>SR</super> JetBrains 插件**尚不支持 FIM（Fill in the middle）内联建议。<br>
  内联补全（Inline Completions）仅在 **Cline<super>SR</super> Visual Studio Code 扩展**中受支持

- **右键上下文菜单项** <br>
  像 `Add to Cline` 这样的上下文菜单项尚未在 **Cline<super>SR</super> JetBrains 插件**中实现。


## **已知问题与变通方法**
- **Web View 卡在初始化状态** <br>
  这是 IDE 的 boot runtime JDK 的问题。请按照[修复方法](https://github.sec.samsung.net/CodingAssistant/cline/wiki/FAQ-JetBrains-Plugin#faq-1-jcef-browser-error)操作 <br>

- **Node.js 检测错误** <br>
  插件在 Nodejs >= 20 的 LTS 版本上运行最佳。我们观察到它在最新的非 LTS 版本 v25.x.x 上会崩溃 <br>
   请确保安装的 `node` 版本 >= 20 且为 LTS 版本。[参考](https://github.sec.samsung.net/CodingAssistant/cline/wiki/JetBrains-IDE-Installation%28Eng%29#step-2-nodejs-installation-required) <br>

- **在 Gateway IDE 中使用插件** <br>
  我们观察到，当插件安装在 JetBrains Gateway IDE 的客户端时，插件无法提取并读取远程系统中打开项目的文件系统。<br>
  请按照[此处](https://github.sec.samsung.net/CodingAssistant/cline/wiki/FAQ-JetBrains-Plugin#faq-5-plugin-usage-in-jetbrains-gateway-ide)建议的变通方法操作 <br>

- **代理问题** <br>
  请按照[此处](https://github.sec.samsung.net/CodingAssistant/cline/wiki/FAQ-JetBrains-Plugin#faq-4-proxy-related-errors)的说明操作

<hr>
<div dir="ltr">
[[:point_left: JetBrains 插件安装(Eng)|JetBrains-Plugin-Installation(Eng)]]
</div>
<div dir="rtl">
[[Cline 教程 :point_right:|Cline-Tutorial]]
</div>