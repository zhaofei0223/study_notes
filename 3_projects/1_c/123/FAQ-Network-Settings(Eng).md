# 网络设置 FAQ

## 基本规则：Cline 必须在不经过代理的情况下连接

Cline 是公司内部系统。为了正常工作，它必须**不经过代理直接连接**。

通过代理的连接可能暂时看似可用，但无法保证正常运行。即使部分请求成功，也不代表你的网络设置是正确的。

> [!IMPORTANT]
> 你必须配置 **No Proxy（代理例外）**，使发往 Cline 服务的流量绕过代理。

## 配置 Cline 之前：先检查网络连通性

由于 Cline 是内部系统，除了代理设置之外，防火墙和网络安全策略也可能阻止访问。请先检查以下各项：

- **尚未授予防火墙访问权限：** 从你的 PC 或服务器到 Cline 服务的所需防火墙访问权限尚未启用。
- **ESCORT 例外已过期：** 此前批准的 ESCORT 例外已过期，导致访问被阻止。
- **GRC（Global Research Center）的网络安全软件：** 本地的网络安全软件可能阻止了访问。

如果这些限制仍然存在，更改 Cline 的连接设置可能无法解决问题。**在配置 Cline 之前，请先确认你的 PC 或服务器能够与 Cline 服务通信。**

## 使用 curl 检查连通性

在将使用 Cline 的 PC 或服务器的终端中运行以下命令。对于 Remote SSH，请在远程服务器的终端中运行。

```sh
curl -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

`-v` 显示连接详情和响应内容。`--noproxy aicoding.sec.samsung.net` 强制此请求不经过代理直接连接到 Cline 服务。该选项仅对这条命令生效；你仍需要为 Cline 本身配置 No Proxy。

连接成功时会产生类似以下的输出。此示例展示了成功响应的关键部分，中间日志已省略。

```text
* Host aicoding.sec.samsung.net:443 was resolved.
* IPv6: (none)
* IPv4: 10.194.7.161
*   Trying 10.194.7.161:443...
* Connected to aicoding.sec.samsung.net (10.194.7.161) port 443
...
* SSL certificate verify ok.
...
> GET /im/v1/version HTTP/1.1
> Host: aicoding.sec.samsung.net
...
< HTTP/1.1 200 OK
< Content-Type: application/json
...
{"inference_manager":"2.6.4","required":{"vscode":"2.2.5","vs":"2.2.5","jetbrains":"2.2.5"},"latest":{"vscode":"2.5.1","vs":"2.3.0","jetbrains":"2.3.0"}}
```

请检查以下各项：

- **实际连接目标：** 综合阅读 `Host ... was resolved.`、`IPv4: ...` 和 `Trying ...` 这几行。在此示例中，Cline 服务解析为 `10.194.7.161`，`Trying 10.194.7.161:443...` 表示正在尝试直接连接到该地址。
- **与服务器直接连接：** 查找 `Connected to aicoding.sec.samsung.net ... port 443`。
- **证书验证成功：** 查找 `SSL certificate verify ok.`。
- **响应成功：** 响应包含 `200 OK` 以及带有 `inference_manager`、`required`、`latest` 等字段的 JSON 版本信息。

> [!IMPORTANT]
> **务必检查 `Trying` 后面的地址是否属于 Cline 服务。** 如果请求经过了代理（例如 curl 命令输入有误），这一行可能显示的是**代理的地址和端口**。通过代理收到的响应不能证明直接连接是通的。请检查上面命令中的 `--noproxy aicoding.sec.samsung.net` 选项后重试。

IP 地址、版本号和 TLS 日志可能因你的环境和服务更新而不同。此流程检查的是你的环境能否与 Cline 服务的版本 API 直接通信。

如果连接失败、超时、报告证书错误或未返回预期响应，请查看错误信息，并首先检查防火墙限制、过期的 ESCORT 例外或网络安全软件的拦截。

### 检查对外部网站的访问

要确认是否因 ESCORT 例外过期或其他网络安全问题导致通信被阻止，可在同一环境的终端中尝试访问一个外部网站：

```sh
curl https://www.google.com
```

如果外部网站也无法访问，请检查你的 ESCORT 例外状态和网络安全软件。此项检查的是外部连通性；请与前面的命令分开使用，后者用于验证与 Cline 服务的直接连通性。

### 在 Windows 上检查连通性

在 Windows 上，请在 **PowerShell 或命令提示符 (CMD)** 中运行以下命令。请使用 **`curl.exe`**，因为 PowerShell 可能把 `curl` 解释为其他命令。

- **检查与 Cline 的直接连通性**

  ```powershell
  curl.exe -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
  ```

  确认 `Trying` 后面的地址属于 Cline 服务而不是代理，且响应包含 `200 OK` 和版本信息。

- **检查外部连通性**

  ```powershell
  curl.exe https://www.google.com
  ```

  如果访问失败，请检查你的 ESCORT 例外状态以及网络安全软件是否阻止了连接。

## 在 VS Code 中配置 No Proxy 以绕过代理

Cline 需要访问以下域：

- `aicoding.sec.samsung.net`
- `codei.sec.samsung.net`
- `ocean.sec.samsung.net`
- `bart.sec.samsung.net`
- `skills.sec.samsung.net`
- `agent.sec.samsung.net`
- `ipaas-mcp.sec.samsung.net`

**对于 VS Code 中的 Cline，只需将 `sec.samsung.net` 加入 No Proxy，上述所有域即可绕过代理。** 如果连接不正常，请将这些域逐一加入 No Proxy 后重试。

> [!NOTE]
> 在较新版本的 VS Code 中，其内部设置优先于环境变量，但该行为可能因版本而异。请在 VS Code 设置和环境变量中同时调整 No Proxy 值，并边调整边检查连通性，以找到适合你环境的配置。

### 使用 VS Code 设置

> [!NOTE]
> 如果你的环境无需代理即可进行所需的网络访问，且 VS Code 设置和环境变量中均未配置代理，则无需配置代理。

请将 Cline 服务地址添加到 VS Code 设置的 **No Proxy** 列表中。

1. 打开 `File` > `Preferences` > `Settings`，或按 `Ctrl + ,`。
2. 搜索 `Proxy`。
3. 在 **No Proxy** 下，点击 `Add Item` 逐一添加以下每个地址：
   - `sec.samsung.net`
   - `aicoding.sec.samsung.net`
   - `codei.sec.samsung.net`
   - `ocean.sec.samsung.net`
   - `bart.sec.samsung.net`
   - `skills.sec.samsung.net`
   - `agent.sec.samsung.net`
   - `ipaas-mcp.sec.samsung.net`

> [!IMPORTANT]
> **对每个地址分别点击 `Add Item`**，不要把多个地址输入到一个条目中。
> 对于 Remote SSH，请在 **`User` 和 `Remote` 两个标签页**中都应用相同的设置。

> [!WARNING]
> **各应用对 No Proxy 值的解释不同，没有统一标准。**
> 在 VS Code 中，`*.sec.samsung.net` 不起作用。请改为输入 **`sec.samsung.net`**。

<img src="images/faq/faq-network-settings-1.png" alt="No Proxy settings in VS Code">

配置完成后，检查 Cline 的连接：

1. 按 `Ctrl + Shift + P` 打开命令面板。
2. 运行 `Cline SR: Check Connection`。
3. 在 `OUTPUT` 面板中选择 `Cline SR`，查看连接日志。

<img src="images/faq/faq-network-settings-2.png" alt="Cline SR connection logs">

### 使用环境变量

你也可以在 `NO_PROXY` 或 `no_proxy` 环境变量中指定应绕过代理的地址。**多个地址之间用逗号（`,`）分隔。** 如果已有值，请保留原值并追加所需地址。

#### Windows

1. 打开 `Start` > `Settings` > `System` > `About` > `Advanced system settings` > `Advanced` > `Environment Variables`。
2. 在系统变量中找到并编辑 `NO_PROXY`。如果不存在则新建。
3. 输入以下值。如果已有值，请以逗号分隔追加这些地址。

   ```text
   aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net
   ```

4. 保存更改后，完全关闭 VS Code 和终端，再重新打开。

在新打开的终端中检查该值：

- PowerShell:

  ```powershell
  $env:NO_PROXY
  ```

- 命令提示符 (CMD):

  ```bat
  echo %NO_PROXY%
  ```

#### Linux

在终端中运行以下命令，将地址追加到当前 shell 已有的 `no_proxy` 值中：

```sh
export no_proxy="${no_proxy:+${no_proxy},}aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net"
```

该命令仅对当前 shell 及其后启动的程序生效，不会立即更新已在运行的 VS Code 进程。

要在登录后保持该设置，请将其添加到 shell 读取的启动文件中。例如，如果你的环境使用 `~/.profile`，请将上面的 `export` 命令添加到该文件，然后使其在当前 shell 生效：

```sh
source ~/.profile
```

如果 Bash 使用的是 `~/.bash_profile` 或 `~/.bash_login`，请检查该文件是否加载了 `~/.profile`，或将设置添加到实际被读取的文件中。

检查配置的值：

```sh
echo "$no_proxy"
```

> [!NOTE]
> 应用程序可能读取 `no_proxy` 或 `NO_PROXY`。如果在 Linux 上两者都使用，请保留已有条目，并确保两个值都包含所需的地址。

#### Remote SSH 与验证设置

对于 Remote SSH，**还需要在远程服务器上配置环境变量**。在本地 PC 上设置的变量不会自动应用到服务器。

更改环境变量后，请完全关闭并重新打开 VS Code。对于 Remote SSH，还需要重启远程的 VS Code Server 进程，使其接收到更新后的变量。

要验证环境变量是否已生效，请运行以下命令，**不要带 `--noproxy`**。该选项会无视环境变量强制绕过代理，因此无法用于验证变量是否配置正确。

- Linux:

  ```sh
  curl -v https://aicoding.sec.samsung.net/im/v1/version
  ```

- Windows:

  ```powershell
  curl.exe -v https://aicoding.sec.samsung.net/im/v1/version
  ```

如前所述，请检查 `Trying` 后面的地址属于 Cline 服务而不是代理，且响应包含 `200 OK` 和版本信息。这验证的是 curl 所使用的环境变量。同时在 VS Code 中运行 `Cline SR: Check Connection` 检查其连通性。

> [!IMPORTANT]
> 在较新版本的 VS Code 中，其内部设置优先于环境变量，但该行为可能因版本而异。请在 VS Code 设置和环境变量中同时调整 No Proxy 值，并边调整边检查连通性，以找到适合你环境的配置。

## 使用 Check Connection 验证连通性

配置 No Proxy 之后，**请验证 Cline 能否真正从 VS Code 连接**。即使终端中的 curl 成功，VS Code 也可能使用不同的设置，因此请用 `Check Connection` 检查连通性。

1. 在 VS Code 中按 `Ctrl + Shift + P` 打开命令面板。
2. 选择并运行 `Cline SR: Check Connection`。
3. 在 `OUTPUT` 面板中选择 `Cline SR`。
4. 查看日志中的连接结果和任何错误信息。

<img src="images/faq/faq-network-settings-2.png" alt="Connection logs after running Cline SR Check Connection">

### 从日志中读取当前连接设置

阅读从 `INFO VS Code setting 'Proxy'` 到 `INFO Environment variable 'NO_PROXY'` 的每一行，检查 **Cline 当前可用的连接设置**。

| 日志条目 | 含义及检查要点 |
| --- | --- |
| `INFO VS Code setting 'Proxy'` | VS Code 内部设置中的代理地址。截图中以 `http://10.112.1.184:8080` 为例。请根据你所在工作地点和场所的网络配置设置代理地址。如果配置了代理，请检查 Cline 服务地址是否被下方的 No Proxy 覆盖。 |
| `INFO VS Code setting 'No Proxy'` | VS Code 内部设置中的代理例外列表。截图中包含 `sec.samsung.net` 以及 `aicoding.sec.samsung.net`、`codei.sec.samsung.net` 等单独地址。请检查是否包含 `sec.samsung.net`。如果连接失败，请将前面列出的服务域逐一添加。不要输入 `*.sec.samsung.net`。 |
| `INFO Environment variable 'http_proxy'` | 小写的 `http_proxy` 环境变量。截图显示为 `http://10.112.1.184:8080`。请检查 HTTP 流量的代理地址是否与你的工作环境一致。 |
| `INFO Environment variable 'https_proxy'` | 小写的 `https_proxy` 环境变量。截图显示为 `http://10.112.1.184:8080`。请检查 HTTPS 流量的代理地址是否与你的工作环境一致。 |
| `INFO Environment variable 'no_proxy'` | 小写的 `no_proxy` 环境变量。截图显示为以逗号分隔的列表，包含 `localhost`、`sec.samsung.net` 以及所有所需的 Cline 服务域。如果你通过环境变量配置代理例外，请检查是否包含所需的 Cline 服务域。 |
| `INFO Environment variable 'HTTP_PROXY'` | 大写的 `HTTP_PROXY` 环境变量。截图中为 `undefined`。请与小写的 `http_proxy` 一起检查，确认设置了哪些值。 |
| `INFO Environment variable 'HTTPS_PROXY'` | 大写的 `HTTPS_PROXY` 环境变量。截图中为 `undefined`。请与小写的 `https_proxy` 一起检查，确认设置了哪些值。 |
| `INFO Environment variable 'NO_PROXY'` | 大写的 `NO_PROXY` 环境变量。截图中为 `undefined`。如果你通过环境变量配置代理例外，请检查是否包含所需的 Cline 服务域，并同时检查小写的 `no_proxy`。 |

截图中的地址列表还包含该用户环境所需的其他条目。请保留你的现有设置，仅添加前面列出的 Cline 服务域，而不要照抄整个列表。

**请根据你所在工作地点和场所的网络配置设置代理地址。** 这适用于在 VS Code 设置和环境变量中输入的地址。

各站点的已知代理地址如下所示，**截至 2026 年 10 月**。使用前请确认地址与你当前位置的网络环境一致。

| 站点 | 代理地址 |
| --- | --- |
| 水原（Digital City） | `http://168.219.61.252:8080` |
| 瑞草（Seoul R&D） | `http://10.112.1.184:8080` |
| 龟尾（Smart City） | `http://10.244.254.254:8080` |
| 光州 | `http://168.219.164.10:9090` |
| 首尔大学联合研究中心 | `http://10.114.1.180:8080` |
| Korea Sales | `http://10.235.122.17:9090` |
| 江东 | `http://10.50.5.21:9090` |

查找 Windows 中配置的代理信息的方法：

1. 按 `Win + R`，输入 `inetcpl.cpl`，按回车。
2. 在 Internet 属性中选择 **Connections** 标签页。
3. 打开 **LAN settings**。
4. 如果勾选了 **Use a proxy server for your LAN**，请查看 **Address** 和 **Port** 字段。例如，地址 `10.112.1.184`、端口 `8080` 对应 `http://10.112.1.184:8080`。

这些值是 Windows LAN 设置中配置的代理设置。请将它们与 VS Code 设置和环境变量中输入的值进行对比。

> [!IMPORTANT]
> 如果你更换了工作地点，请为新位置更新代理设置。同时**检查 No Proxy**，确保 Cline 服务的流量继续绕过代理。

在截图中，大写的 `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY` 显示为 `undefined`，表示**这些环境变量在该进程的环境中未设置**。在此示例中，小写的 `http_proxy`、`https_proxy` 和 `no_proxy` 变量是有值的。你不需要填满每一个条目；请结合 VS Code 设置，检查应用程序实际读取的变量。

如果你已配置环境变量但日志仍显示 `undefined` 或旧值，请检查 VS Code 是否接收到了更新后的变量。对于 Remote SSH，还应检查远程服务器的设置以及远程 VS Code Server 进程是否已重启。

这些日志显示的是各项设置的值。仅凭显示的值并不能证明流量绕过了代理；请同时查看连接结果。

### 查看 Ping 结果

截图底部显示了以下连接结果：

```text
INFO [Ping] Status : 200
INFO [Ping] Data : I'm alive!
```

`Status : 200` 和 `Data : I'm alive!` 表示 Ping 请求收到了成功响应。请在检查设置之后查看这些结果。仅凭这一点并不能保证可以访问每个服务域或每个请求都绕过了代理，因此还请检查前述的 No Proxy 设置。

如果连接失败，请查看日志中的错误信息，并重新检查网络连通性以及 VS Code 和环境变量中的 No Proxy 设置。更改设置后，请再次运行 `Cline SR: Check Connection` 验证结果。

### 当日志显示 Update failure 错误时

在少数情况下，连接日志可能显示以下 `Update failure` 错误：

```text
[info] INFO Update failure Error: Unable to install extension 'cline-sr.cline-sr' as it is not compatible with VS Code '<version>'
```

此错误是由于当前使用的 VS Code 版本低于 Cline<sup>SR</sup> 扩展要求的最低版本，导致扩展无法安装或更新。

1. 在 `Help` > `About` 中查看当前的 VS Code 版本。
2. 将其与 [[VSCode IDE Installation|VSCode-IDE-Installation(Eng)]] 页面中描述的最低版本进行比较。
3. 如果你的版本低于最低要求，请将 VS Code 更新到最低版本或更高版本，然后再次运行 `Cline SR: Check Connection` 并查看日志。

