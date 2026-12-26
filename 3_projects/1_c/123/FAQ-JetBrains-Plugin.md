## FAQ 1. JCEF 浏览器错误

### 症状
* chat view 长时间无法初始化，并出现 **JCEF browser** 错误

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/b54b8904-e9a8-4af3-97dd-0a3ebc4bc375)

### 解决方法
* 将 Boot Runtime 选项设置为 JCEF

  * 选择 `Help` - `Find Action (Ctrl+Shift+A)` - `Choose Boot Java Runtime for IDE`

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/70f94611-3876-480e-a7ef-6791703b993b)


  * 从 JCEF 列表中选择一个 Boot Java Runtime 并点击 OK

  ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/a9e523d2-9afd-4df8-a589-1d0682abc5df)

----
## FAQ 1.1 Android Studio Quail 1 | 2026.1.1 及以上版本的 JCEF 浏览器错误

### 症状
* chat view 长时间无法初始化，并出现 **JCEF browser** 错误

原因在于 Jetbrains-Runtime 提供的 JDK25+jcef 与 IDE 可执行文件参数不兼容

### 解决方法

* Windows

  * 从 [C:\Program Files\Android\android-studio\bin\studio64.exe.vmoptions] 中移除 "-Djava.security.manager=allow"（如存在）
  * 删除位于 "C:\Users{user_name}\AppData\Local\Google\AndroidStudoi2026.1.x\jcef_cache" 的 jcef_cache 文件夹
  * 将 Boot Java Runtime 选择为捆绑 JCEF 的 JDK
  * 通过搜索栏执行'Edit Custom VM Option'并添加 -Dide.browser.jcef.out-of-process.enabled=true
  * 重启 IDE
  * 某些 Windows 版本的 bin/studio.bat 中可能含有 -Djava.security.manager=allow 参数，请移除该参数。
  * 通过 bin/studio.bat 启动 Android Studio
  * 对于 2026.1.1，通过 bat 脚本启动约需 5 分钟；建议将 IDE 升级到 2026.1.2，该版本无需修改 bat 脚本，可直接通过 exe 启动

* Ubuntu

  * 从 android-studio/bin/studio.sh 文件中移除 -Djava.security.manager=allow 标志
  * 删除位于 ~/.cache/Google/AndroidStudio2026.1.1 的过期/有问题的 jcef_cache
  * 将 Boot Java Runtime 选择为捆绑 JCEF 的 JDK
  * 使用修改后的 shell 脚本 android-studio/bin/studio.sh 启动 android-studio

----

## FAQ 2. 未安装 Node.js 错误

### 症状

* 安装后出现 Node.js 错误

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/1dc05950-216b-402c-9fd7-c058f53a046f)


### 解决方法

* 参阅[链接](https://github.sec.samsung.net/CodingAssistant/cline/wiki/JetBrains-IDE-%EC%84%A4%EC%B9%98)后安装 Node.js

----

## FAQ 3. run-vs-agent 相关错误

### 症状
* 出现 **RunVSAgent** 相关错误

### 解决方法
* 从以下路径删除 `.run-vs-agent` 文件夹后重新安装
   * Linux(Ubuntu)：`/home/{username}/.run-vs-agent`
   * Windows：`C:\Users\{username}\.run-vs-agent`
   * macOS：`/Users/{username}/.run-vs-agent`

----

## FAQ 4. 代理（proxy）相关错误

### 症状
* 可能出现与 Cline SR VS Code 类似的代理相关错误。

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/efaa2baf-c182-48bc-ad44-1b711d973684)

### 解决方法
* 需要将以下地址添加到 No Proxy 设置中
  * `aicoding.sec.samsung.net`
  * `codei.sec.samsung.net`
  * `bart.sec.samsung.net`
  * `ocean.sec.samsung.net`
* 设置 No Proxy 后，重启 IDE

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/a06da08f-4c9f-419b-9fb8-a620be976b2f)

* 可以通过点击 *Extension Status* 按钮检查代理状态

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/2179ea86-ecde-404f-b7d6-744b588dd1de)

----

## FAQ 5. 在 JetBrains Gateway 中使用插件

### 症状
* **Cline<sup>SR</sup> JetBrains 插件**无法通过 JetBrains Gateway 正常工作

### 解决方法

* 如果插件在客户端和主机两台机器上同时启用，客户端插件将获得优先权，导致 Cline-SR 无法读写主机上的文件。
* 请确保插件仅在主机系统上启用。
![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/4b639235-9fa1-4412-a31e-2c12bb1926f3)

----

## FAQ 6. Windows 下的 Shell 集成 / 终端输出解析问题

### 症状
* Windows 上的 **Cline<sup>SR</sup> JetBrains 插件**无法解析终端输出以执行命令

### 解决方法
由于 Jetbrains 平台的问题，Cline-SR 在 Windows 上无法解析终端输出。
请使用以下变通方法：
* Cline-SR Settings-> Terminal Settings -> Terminal Execution Mode -> 选择 `Jetbrains Terminal`


<hr>
<div dir="ltl">
[[常见问题 - 模型相关(Eng) :point_left:|FAQ-Model-Related(Eng)]]
</div>
<div dir="rtl">
[[术语表(Eng) :point_right:|Terminology(Eng)]]
</div>