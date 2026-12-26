# 目录
- [Proxy 问题](#faq-1-proxy-이슈)
- [防火墙问题](#faq-2-방화벽-이슈)
- [Cline<sup>SR</sup> 修改文件时的注意事项](#faq-3-clinesr이-파일-수정-시-유의점)

--------------

## FAQ 1. Proxy 问题

> [!IMPORTANT]
> 关于网络通信确认以及 Proxy 和 No Proxy 设置的详细指南，请参考 [[网络设置 FAQ|FAQ-Network-Settings]]。

#### 原因

- Cline<sup>SR</sup> 是公司内部系统，必须不经 Proxy 直接连接。即使看起来可以通过 Proxy 暂时通信，也无法保证正常工作。
- 如果在 VS Code 设置或环境变量中设置了 Proxy，则需要配置 No Proxy，使与 Cline 服务的通信绕过 Proxy。
- 如果不经 Proxy 即可完成所需的通信，且 VS Code 设置和环境变量中都没有 Proxy，则无需特意新设 Proxy。

#### 解决方案：在 VS Code 中设置 No Proxy 和 Proxy

- `No Proxy` 设置
  - 打开 `File` > `Preferences` > `Settings` 菜单（快捷键：`Ctrl + ,`），搜索 `Proxy`。
  - 在 `No Proxy` 列表中点击 `Add Item`，添加 `sec.samsung.net`。在 VS Code 中，该值可以绕过以下所有服务域。
  - 如果连接不畅，请逐个添加以下地址后重试。
    - `aicoding.sec.samsung.net`
    - `codei.sec.samsung.net`
    - `ocean.sec.samsung.net`
    - `bart.sec.samsung.net`
    - `skills.sec.samsung.net`
    - `agent.sec.samsung.net`
    - `ipaas-mcp.sec.samsung.net`
  - 每个地址都要点击 `Add Item` 逐条输入。
  - 在 Remote SSH 环境下，不仅要在 `User` 设置中，还需在 `Remote` 标签页中进行相同设置。

  <img src="images/faq/faq-network-settings-1.png" alt="VS Code의 No Proxy 설정">

> [!WARNING]
> 各程序解释 No Proxy 值的方式不同，没有统一标准。在 VS Code 中输入 `*.sec.samsung.net` 不会生效。请务必输入 `sec.samsung.net`。

- `Proxy` 设置（仅在需要 Proxy 的环境中设置）
  - 使用与你所在事业场和位置的网络设置相匹配的地址。
  - 截至 2026 年 10 月的示例：
    - 水原 Digital City：`http://168.219.61.252:8080`
    - 우면（首尔 R&D）：`http://10.112.1.184:8080`
    - 龟尾 Smart City：`http://10.244.254.254:8080`
  - 其他事业场的地址以及查看 Windows 中所设地址的方法，请参考 [[网络设置 FAQ|FAQ-Network-Settings]]。

- 确认设置已生效
  - 按 `Ctrl + Shift + P`，执行 `Cline SR: Check Connection`。
  - 在 `OUTPUT` 窗口中选择 `Cline SR`，查看 VS Code 设置、环境变量及 Ping 结果。

  <img src="images/faq/faq-network-settings-2.png" alt="Cline SR 연결 확인 로그">

> [!NOTE]
> 最新版 VS Code 中内部设置优先于环境变量生效，但具体行为可能因版本而异。请两边设置都调整，并边确认连接状态边找到适合你使用环境的配置。

<details>
<summary>补充信息 1. 按操作系统确认 Proxy 环境变量的方法</summary>

在 Windows 的 PowerShell 中按如下方式确认。

```powershell
$env:HTTP_PROXY
$env:HTTPS_PROXY
$env:NO_PROXY
```

在命令提示符（CMD）中按如下方式确认。

```bat
echo %HTTP_PROXY%
echo %HTTPS_PROXY%
echo %NO_PROXY%
```

在 Linux 中按如下方式确认。请同时检查大写变量。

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
<summary>补充信息 2. 按操作系统设置 No Proxy 环境变量</summary>

#### Windows：设置 NO_PROXY

- 在 `Windows 开始按钮` > `设置` > `系统` > `关于` > `高级系统设置` > `高级` > `环境变量` 中添加或编辑系统环境变量 `NO_PROXY`。
- 输入以下值。如果已有值，请不要清除，而是用逗号分隔后追加。

```text
aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net
```

#### Linux：设置 no_proxy

在保留当前 shell 既有值的前提下添加所需地址。

```sh
export no_proxy="${no_proxy:+${no_proxy},}aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net"
```

如果希望登录后仍然生效，请将上述命令添加到你所使用 shell 读取的启动文件中。在使用 `~/.profile` 的环境中，将其添加到该文件后，用以下命令使当前 shell 也生效。

```sh
source ~/.profile
```

如果 Bash 中使用 `~/.bash_profile` 或 `~/.bash_login`，请确认它们是否会读取 `~/.profile`，或将设置添加到实际被读取的文件中。根据程序不同，可能会引用 `no_proxy` 或 `NO_PROXY`，如果两个变量都在使用，请在保留既有条目的同时，确保所需地址同时包含在两者中。

#### 应用并确认更改

- 如果使用 Remote SSH，还需在连接目标服务器上设置环境变量。
- 更改环境变量后，请完全关闭并重新运行 VS Code 与终端。在 Remote SSH 环境中，还需重启远程 VS Code 服务器进程，使其接收到更改后的值。
- 确认环境变量是否生效时，请在不带强制绕过选项 `--noproxy` 的情况下执行。

Linux:

```sh
curl -v https://aicoding.sec.samsung.net/im/v1/version
```

Windows:

```powershell
curl.exe -v https://aicoding.sec.samsung.net/im/v1/version
```

请确认 `Trying` 后面的地址是否为 Cline 服务地址（而非 Proxy 地址），以及是否返回 `200 OK` 和版本信息。之后在 VS Code 中也执行 `Cline SR: Check Connection`。

</details>

--------

## FAQ 2. 防火墙问题

> [!IMPORTANT]
> 关于检查防火墙及网络安全拦截情况、以及使用 curl 确认通信的方法，请参考 [[网络设置 FAQ|FAQ-Network-Settings]]。

#### 重要

请首先**查看 [FAQ - Network 设置](FAQ-Network-Settings) 页面**

#### 原因

- 在 VDI 或服务器农场（server farm）等环境中，可能会因防火墙而无法访问 Cline 服务。
- ESCORT 例外申请过期，或 GRC（Global Research Center）的自带网络安全程序问题，也可能导致连接被拦截。
- 在更改 Cline 连接设置之前，必须先确认该环境下网络通信是否可用。

#### 通信确认

在使用 Cline 的 PC 或服务器的终端中执行以下命令。Remote SSH 环境下请在连接目标服务器上执行。

```sh
curl -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

在 Windows 的 PowerShell 或 CMD 中，请使用 `curl.exe` 而非 `curl`。

```powershell
curl.exe -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

- 确认 `Trying` 后面的地址是否为 Cline 服务地址（而非 Proxy 地址）。
- 确认证书验证成功，返回 `200 OK` 以及 JSON 格式的版本信息。正常输出示例请参考 [[网络设置 FAQ|FAQ-Network-Settings]]。
- 如需确认外部通信，可执行 `curl https://www.google.com`。Windows 下请使用 `curl.exe https://www.google.com`。
- 如果出现连接失败、超时或证书错误，请查看错误内容，并检查防火墙、ESCORT 例外申请状态以及网络安全程序。不要仅凭请求失败就断定原因是防火墙。

#### 解决方案

- 如果确认是防火墙拦截，请通过 [IT4U 网站](https://it4u.sec.samsung.net/) 申请解除防火墙限制。
  - IP：10.194.7.161、10.194.7.165、10.113.245.35
  - Port：443
- 如果 ESCORT 例外已过期，或网络安全程序正在拦截，请检查相应的例外与安全设置。
- 更改设置后，用 curl 和 `Cline SR: Check Connection` 再次确认。

--------

## FAQ 3. Cline<sup>SR</sup> 修改文件时的注意事项

- 如果在 Cline<sup>SR</sup> 修改某个文件的过程中，用户同时手动修改同一文件，可能无法正常运行。
- 因此，建议在向 Cline<sup>SR</sup> 提出任务请求后，在该任务完成之前不要手动修改文件。

--------

## FAQ 4. Windows 上出现 Shell Integration Unavailable 错误

<img width="800" alt="image" src="images/faq/faq-general-6.png">

- 在 Windows 环境中使用 PowerShell 的情况下，必须使用 7 及以上版本。
- 安装后，重新运行 VS Code，在 `CMD/CTRL + Shift + P` → "Terminal: Select Default Profile" 中确认已设置为 Powershell 7。
> [!NOTE] 
> - https://docs.cline.bot/troubleshooting/terminal-integration-guide#powershell
> - https://docs.cline.bot/troubleshooting/terminal-integration-guide#windows

--------

## FAQ 5. Command 执行过程中一直卡在 Thinking... 的错误

- 当 Cline 使用 VS Code 的 Terminal 执行 command 时，如果卡在 Thinking.. 消息不动，使用 Cline 的内置 Background 执行 terminal 可以缓解该现象。
- 将 Cline 的 Terminal Settings > Terminal Execution Mode 设置为 Background Exec

![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/82/f0cbb6c8-3726-4d61-8dd8-6f975a3a9bbb)

<hr>
<div dir="ltr">
[[:point_left: 深度规划（Deep Planning）|Deep-Planning]]
</div>
<div dir="rtl">
[[FAQ - 模型相关 :point_right:|FAQ-Model-Related]]
</div>
