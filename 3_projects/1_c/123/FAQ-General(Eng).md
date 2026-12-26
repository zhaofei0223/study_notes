# 目录
- [代理（Proxy）问题](#faq-1-proxy-issues)
- [防火墙问题](#faq-2-firewall-issues)
- [Cline<sup>SR</sup> 修改文件时的注意事项](#faq-3-precautions-when-clinesr-modifies-files)

--------------

## FAQ 1. 代理（Proxy）问题

> [!IMPORTANT]
> 有关检查网络连通性以及配置 Proxy 和 No Proxy 设置的详细说明，请参阅[[网络设置 FAQ|FAQ-Network-Settings(Eng)]]。

#### 原因

- Cline<sup>SR</sup> 是企业内部系统，必须在不经过代理的情况下直连。通过代理的连接可能暂时看起来正常，但无法保证正确运行。
- 如果在 VS Code 设置或环境变量中配置了代理，请配置 No Proxy，使 Cline 服务的流量绕过代理。
- 如果所需的网络访问在不使用代理时可以正常工作，且 VS Code 设置或环境变量中未配置代理，则无需进行配置。

#### 解决方法：在 VS Code 中设置 No Proxy 和 Proxy

- `No Proxy` 设置
  - 打开 `File` > `Preferences` > `Settings`（快捷键：`Ctrl + ,`）并搜索 `Proxy`。
  - 在 `No Proxy` 下点击 `Add Item` 并输入 `sec.samsung.net`。在 VS Code 中，该值涵盖下面列出的所有服务域名。
  - 如果连接失败，请将以下每个地址单独添加后重试：
    - `aicoding.sec.samsung.net`
    - `codei.sec.samsung.net`
    - `ocean.sec.samsung.net`
    - `bart.sec.samsung.net`
    - `skills.sec.samsung.net`
    - `agent.sec.samsung.net`
    - `ipaas-mcp.sec.samsung.net`
  - 每个地址都点击 `Add Item` 添加。
  - 对于 Remote SSH，请在 `User` 和 `Remote` 两个标签页中都应用相同的设置。

  <img src="images/faq/faq-network-settings-1.png" alt="VS Code 中的 No Proxy 设置">

> [!WARNING]
> 不同应用程序对 No Proxy 值的解释不同；没有统一标准。在 VS Code 中，`*.sec.samsung.net` 不生效。请输入 `sec.samsung.net`。

- `Proxy` 设置（仅在环境需要代理时）
  - 使用适合你工作地点和位置网络配置的地址。
  - 截至 2026 年 10 月的示例：
    - Suwon Digital City：`http://168.219.61.252:8080`
    - Umyeon（首尔研发中心）：`http://10.112.1.184:8080`
    - Gumi Smart City：`http://10.244.254.254:8080`
  - 其他站点的地址以及检查 Windows 中已配置地址的方法，请参阅[[网络设置 FAQ|FAQ-Network-Settings(Eng)]]。

- 验证设置
  - 按 `Ctrl + Shift + P` 并运行 `Cline SR: Check Connection`。
  - 在 `OUTPUT` 面板中选择 `Cline SR`，查看 VS Code 设置、环境变量和 Ping 结果。

  <img src="images/faq/faq-network-settings-2.png" alt="Cline SR 连接日志">

> [!NOTE]
> 在较新版本的 VS Code 中，内部设置的优先级高于环境变量，但行为可能因版本而异。请同时调整两处设置并检查连通性，找到适合你环境的配置。

<details>
<summary>补充信息 1：按操作系统检查代理环境变量</summary>

在 Windows 的 PowerShell 中：

```powershell
$env:HTTP_PROXY
$env:HTTPS_PROXY
$env:NO_PROXY
```

在命令提示符（CMD）中：

```bat
echo %HTTP_PROXY%
echo %HTTPS_PROXY%
echo %NO_PROXY%
```

在 Linux 上，请同时检查小写和大写的变量：

```sh
echo "$http_proxy"
echo "$https_proxy"
echo "$no_proxy"
echo "$HTTP_PROXY"
echo "$HTTPS_PROXY"
echo "$NO_PROXY"
```

</details>

<details>
<summary>补充信息 2：按操作系统设置 No Proxy 环境变量</summary>

#### Windows：设置 NO_PROXY

- 打开 `Start` > `Settings` > `System` > `About` > `Advanced system settings` > `Advanced` > `Environment Variables`，添加或编辑 `NO_PROXY` 系统变量。
- 输入以下值。如果已有值，请保留原值并用逗号追加上述地址。

```text
aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net
```

#### Linux：设置 no_proxy

在保留当前 shell 已有值的同时追加所需的地址：

```sh
export no_proxy="${no_proxy:+${no_proxy},}aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net"
```

要让设置在登录后持续生效，请将该命令添加到 shell 读取的启动文件中。如果你的环境使用 `~/.profile`，请将其添加到该文件并在当前 shell 中应用：

```sh
source ~/.profile
```

如果 Bash 使用 `~/.bash_profile` 或 `~/.bash_login`，请检查它是否加载 `~/.profile`，或将设置添加到实际被读取的文件中。应用程序可能读取 `no_proxy` 或 `NO_PROXY` 中的任意一个；如果两者都使用，请保留已有条目，并在两个值中都包含所需的地址。

#### 应用并检查变更

- 对于 Remote SSH，还请在远程服务器上配置环境变量。
- 更改环境变量后，请完全关闭并重新打开 VS Code 和终端。对于 Remote SSH，请重启远程 VS Code 服务器进程，使其接收更新后的值。
- 要验证环境变量，请在不带强制绕过选项 `--noproxy` 的情况下运行以下命令。

Linux：

```sh
curl -v https://aicoding.sec.samsung.net/im/v1/version
```

Windows：

```powershell
curl.exe -v https://aicoding.sec.samsung.net/im/v1/version
```

确认 `Trying` 后面的地址属于 Cline 服务而不是代理，且响应中包含 `200 OK` 和版本信息。然后也在 VS Code 中运行 `Cline SR: Check Connection`。

</details>

--------

## FAQ 2. 防火墙问题

> [!IMPORTANT]
> 有关检查防火墙和网络安全限制以及使用 curl 验证连通性的说明，请参阅[[网络设置 FAQ|FAQ-Network-Settings(Eng)]]。

#### 原因

- 在 VDI 和服务器集群等环境中，防火墙可能会阻止对 Cline 服务的访问。
- 过期的 ESCORT 例外或 GRC（Global Research Center）本地的网络安全软件也可能阻止访问。
- 在更改 Cline 的连接设置之前，请先确认该环境中是否可以进行网络通信。

#### 检查连通性

在你使用 Cline 的 PC 或服务器上的终端中运行以下命令。对于 Remote SSH，请在远程服务器上运行。

```sh
curl -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

在 Windows 的 PowerShell 或 CMD 中，请使用 `curl.exe` 而不是 `curl`：

```powershell
curl.exe -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

- 确认 `Trying` 后面的地址属于 Cline 服务而不是代理。
- 确认证书验证成功、`200 OK` 以及 JSON 格式的版本信息。成功的输出示例请参阅[[网络设置 FAQ|FAQ-Network-Settings(Eng)]]。
- 如果还要检查外部连通性，请运行 `curl https://www.google.com`。在 Windows 上使用 `curl.exe https://www.google.com`。
- 如果连接失败、超时或报告证书错误，请查看错误信息并检查防火墙、ESCORT 例外状态和网络安全软件。仅凭一次请求失败并不能确定防火墙就是原因。

#### 解决方法

- 如果确认存在防火墙阻止，请通过 [IT4U 网站](https://it4u.sec.samsung.net/)申请访问权限。
  - IP：10.194.7.161、10.194.7.165、10.113.245.35
  - 端口：443
- 如果 ESCORT 例外已过期或网络安全软件阻止了访问，请检查相关的例外和安全设置。
- 更改设置后，请再次使用 curl 和 `Cline SR: Check Connection` 验证连通性。

--------

## FAQ 3. Cline<sup>SR</sup> 修改文件时的注意事项

- 如果在 Cline<sup>SR</sup> 修改特定文件的同时，用户也同时修改同一个文件，可能导致运行异常。
- 因此，向 Cline<sup>SR</sup> 请求任务后，建议在任务完成前不要手动修改该文件。

--------

## FAQ 4. Windows 上无法使用 Shell 集成

<img width="800" alt="image" src="images/faq/faq-general-6.png">

- 如果你在 Windows 环境中使用 PowerShell，必须使用 7 或更高版本。
- 安装后，重启 VS CODE。按 `CMD/CTRL + Shift + P`，然后选择 "Terminal: Select Default Profile"，确保 PowerShell 7 已被设为默认。
> [!NOTE] 
> - https://docs.cline.bot/troubleshooting/terminal-integration-guide#powershell
> - https://docs.cline.bot/troubleshooting/terminal-integration-guide#windows


--------

## FAQ 5. Cline 在命令执行期间卡在 Thinking...

- 当 Cline 尝试通过 VS CODE 的终端执行命令时，有时会卡在 Thinking.. 状态。建议使用 Cline 的内部终端来解决该问题。
- 在 Terminal Settings > Terminal Execution Mode 中选择 **Background Exec**

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/f0cbb6c8-3726-4d61-8dd8-6f975a3a9bbb)

--------

<hr>
<div dir="ltr">
[[:point_left: 深度规划|Deep-Planning(Eng)]]
</div>
<div dir="rtl">
[[常见问题 - 模型相关 :point_right:|FAQ-Model-Related(Eng)]]
</div>
