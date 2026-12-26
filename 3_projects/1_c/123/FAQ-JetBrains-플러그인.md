## FAQ 1. JCEF 浏览器错误

### 现象
* 聊天视图长时间无法加载，或出现 **JCEF Browser** 错误

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/b54b8904-e9a8-4af3-97dd-0a3ebc4bc375)

### 解决方法
* 将 Boot Runtime 选项改为 JCEF。

  * 选择 `Help` - `Find Action (Ctrl+Shift+A)` - `Choose Boot Java Runtime for IDE` 菜单

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/70f94611-3876-480e-a7ef-6791703b993b)


  * 选择包含 JCEF 的 Runtime。

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/a9e523d2-9afd-4df8-a589-1d0682abc5df)

----
## FAQ 1.1 Android Studio Quail 1 | 2026.1.1 及以上版本中的 JCEF browser 错误

### 现象
* 聊天视图长时间无法初始化，并出现 **JCEF browser** 错误

原因是 Jetbrains-Runtime 提供的 JDK25+jcef 与 IDE 启动参数之间存在兼容性问题


### 解决方法

* Windows

  * 如果 [C:\Program Files\Android\android-studio\bin\studio64.exe.vmoptions] 中含有 "-Djava.security.manager=allow"，则将其移除
  * 删除位于 "C:\Users{user_name}\AppData\Local\Google\AndroidStudoi2026.1.x\jcef_cache" 路径的 jcef_cache 文件夹
  * 将 Boot Java runtime 选择为包含 JCEF 的 JDK
  * 在搜索框中执行'Edit Custom VM Option'操作，然后添加 -Dide.browser.jcef.out-of-process.enabled=true
  * 重启 IDE
  * 某些 Windows 版本的 bin/studio.bat 中可能包含 -Djava.security.manager=allow 参数，请移除该参数
  * 通过 bin/studio.bat 启动 Android Studio
  * 2026.1.1 版本通过 bat 脚本启动约需 5 分钟，建议将 IDE 升级到 2026.1.2。该版本无需修改 bat 脚本，可直接通过 exe 启动

* Ubuntu

  * 从 android-studio/bin/studio.sh 文件中移除 -Djava.security.manager=allow 标志
  * 删除 ~/.cache/Google/AndroidStudio2026.1.1 路径下过期/有问题的 jcef_cache
  * 将 Boot Java runtime 选择为包含 JCEF 的 JDK
  * 使用修改后的 shell 脚本 android-studio/bin/studio.sh 启动 android-studio

----

## FAQ 2. 未安装 Node.js 错误

### 现象

* 安装后出现 Node.js 错误。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/1dc05950-216b-402c-9fd7-c058f53a046f)


### 解决方法

* 参考[链接](https://github.sec.samsung.net/CodingAssistant/cline/wiki/JetBrains-IDE-%EC%84%A4%EC%B9%98)安装 Node.js。

***

## FAQ 3. run-vs-agent 相关错误

### 现象
* 出现 **RunVSAgent** 相关错误。

### 解决方法
* 删除 **Cline<sup>SR</sup> JetBrains 插件**，并删除下方路径中的 `.run-vs-agent` 文件夹后重新安装。
   * Linux（以 Ubuntu 为例）：`/home/{username}/.run-vs-agent`
   * Windows：`C:\Users\{username}\.run-vs-agent`
   * macOS：`/Users/{username}/.run-vs-agent`

----

## FAQ 4. 代理（proxy）相关错误

### 现象
* 出现如下所示的代理相关问题

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/efaa2baf-c182-48bc-ad44-1b711d973684)

### 解决方法
* 要使用 **Cline<sup>SR</sup> JetBrains 插件**，必须在 No Proxy 中填入以下地址。
  * `aicoding.sec.samsung.net`
  * `codei.sec.samsung.net`
  * `bart.sec.samsung.net`
  * `ocean.sec.samsung.net`
* 将上述地址添加到 No Proxy 项后，重启 IDE。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/a06da08f-4c9f-419b-9fb8-a620be976b2f)

* 可通过 *Extension Status* 按钮检查代理设置状态。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/2179ea86-ecde-404f-b7d6-744b588dd1de)

----

## FAQ 5. 在 JetBrains Gateway 中使用插件

### 现象
* 使用 JetBrains Gateway 时，**Cline<sup>SR</sup> JetBrains 插件**无法正常工作

### 解决方法

* 如果 **Cline<sup>SR</sup> JetBrains 插件**被安装到 JetBrains Gateway IDE 的客户端一侧，会出现无法读取远端文件的问题。
* 请确认 **Cline<sup>SR</sup> JetBrains 插件**仅安装在 Host 系统上。
![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/4b639235-9fa1-4412-a31e-2c12bb1926f3)

<hr>
<div dir="ltr">
[[:point_left: 常见问题 - 模型相关|FAQ-Model-Related]]
</div>
<div dir="rtl">
[[术语表 :point_right:|Terminology]]
</div>