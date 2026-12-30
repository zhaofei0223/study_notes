# 网络设置 FAQ

## 基本原则：Cline 必须不经 Proxy 直接连接

Cline 是公司内部系统，要正常使用，必须设置为**不经 Proxy 直接连接**。

通过 Proxy 连接虽然看起来可能暂时通信成功，但无法保证正常工作。因此，即使部分请求成功，也不能据此判断网络设置正确。

> [!IMPORTANT]
> 在使用 Cline 的环境中，必须设置 **No Proxy（代理例外）**，使与 Cline 服务的通信绕过 Proxy。

## 接入设置前的确认：先确认网络通信是否可用

Cline 是公司内部系统，除 Proxy 设置外，还可能被防火墙或网络安全策略拦截。请首先确认以下情况。

- **防火墙解除未完成：** 所用 PC 或服务器尚未完成访问 Cline 服务所需的防火墙解除
- **ESCORT 例外申请过期：** 此前批准的 ESCORT 例外申请已过期，导致访问被拦截
- **GRC（Global Research Center）网络安全程序问题：** 因自带网络安全程序导致访问被拦截

如果仍存在上述拦截，即使更改了 Cline 的接入设置也可能无法连接。**在开始 Cline 接入设置之前，必须先确认使用环境中能否与 Cline 服务进行网络通信。**

## 用 curl 确认通信

在将使用 Cline 的 PC 或服务器的终端中执行以下命令。Remote SSH 环境下必须在连接目标服务器的终端中执行。

```sh
curl -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
```

`-v` 用于详细显示连接过程与响应。`--noproxy aicoding.sec.samsung.net` 指定本次请求不经 Proxy 直接连接 Cline 服务。该选项只对当前命令生效，因此使用 Cline 所需的 No Proxy 设置仍需另行配置。

如果通信正常，将显示如下结果。以下是从正常响应中摘取的关键部分示例，中间日志已省略。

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

请确认以下各项。

- **确认实际连接目标：** 同时查看上方的 `Host ... was resolved.`、`IPv4: ...`、`Trying ...` 日志。在上例中，Cline 服务的地址被解析为 `10.194.7.161`，并通过 `Trying 10.194.7.161:443...` 直接尝试连接该地址。
- **直接连接服务器：** 显示 `Connected to aicoding.sec.samsung.net ... port 443`。
- **证书验证成功：** 显示 `SSL certificate verify ok.`。
- **收到正常响应：** 返回 `200 OK` 状态，并以 JSON 格式返回 `inference_manager`、`required`、`latest` 等版本信息。

> [!IMPORTANT]
> **务必确认 `Trying` 后面的地址是 Cline 服务地址。** 如果 curl 命令输入有误等原因导致请求经过 Proxy，`Trying` 后面可能显示的是 **Proxy 的地址和端口**而非 Cline 服务地址。如果正在尝试连接 Proxy 地址，即使有响应也不代表确认了直接连接。请确认上述命令的 `--noproxy aicoding.sec.samsung.net` 选项后重新执行。

IP 地址、版本号、TLS 相关日志等可能因环境和服务更新而与示例不同。该检查用于确认该环境中能否直接与 Cline 服务的版本查询 API 通信。

如果出现连接失败、超时或证书错误，或未收到上述正常响应，请查看错误内容，并首先检查前面所述的防火墙、ESCORT 例外以及网络安全程序是否拦截。

### 通过访问外部网站确认是否被网络安全拦截

要确认是否因 ESCORT 例外过期或其他网络安全问题导致通信被拦截，可在同一环境的终端中尝试访问外部网站，如下所示。

```sh
curl https://www.google.com
```

如果外部网站也无法访问，请检查 ESCORT 例外申请状态及网络安全程序是否拦截。该检查用于确认外部通信状态，与 Cline 服务是否直接通信需用前面介绍的命令另行确认。

### 在 Windows 上确认

在 Windows 上请在 **PowerShell 或命令提示符（CMD）** 中执行以下命令。在 PowerShell 中 `curl` 可能被解释为其他命令，因此请输入 **`curl.exe`**。

- **确认 Cline 直接连接**

  ```powershell
  curl.exe -v --noproxy aicoding.sec.samsung.net https://aicoding.sec.samsung.net/im/v1/version
  ```

  确认 `Trying` 后面的地址是 Cline 服务地址而非 Proxy 地址，并确认返回 `200 OK` 与版本信息。

- **确认外部通信**

  ```powershell
  curl.exe https://www.google.com
  ```

  如果无法访问，请检查 ESCORT 例外申请状态及网络安全程序是否拦截。

## 在 VS Code 中设置 No Proxy 以绕过 Proxy

使用 Cline 需要访问以下域。

- `aicoding.sec.samsung.net`
- `codei.sec.samsung.net`
- `ocean.sec.samsung.net`
- `bart.sec.samsung.net`
- `skills.sec.samsung.net`
- `agent.sec.samsung.net`
- `ipaas-mcp.sec.samsung.net`

**使用 VS Code 版 Cline 时，只要在 No Proxy 中添加 `sec.samsung.net`，上述所有域都会绕过 Proxy。** 如果连接不正常，请将上述域直接逐个添加到 No Proxy 后重试。

> [!NOTE]
> 最新版 VS Code 中 VS Code 的内部设置优先生效，环境变量其次，但该行为可能因版本而异。建议同时调整 VS Code 设置和环境变量中的 No Proxy 值，并边确认连接状态边找到适合使用环境的配置。

### 在 VS Code 中设置

> [!NOTE]
> 如果使用环境中不经 Proxy 即可完成所需的网络通信，且 VS Code 设置和环境变量中都没有设置 Proxy，则无需特意新设 Proxy。

在 VS Code 的设置中，将 Cline 服务地址添加到 **No Proxy** 列表。

1. 打开 `File` > `Preferences` > `Settings` 菜单。快捷键为 `Ctrl + ,`。
2. 在设置搜索框中输入 `Proxy`。
3. 在 **No Proxy** 列表中点击 `Add Item` 按钮，逐个添加以下地址。
   - `sec.samsung.net`
   - `aicoding.sec.samsung.net`
   - `codei.sec.samsung.net`
   - `ocean.sec.samsung.net`
   - `bart.sec.samsung.net`
   - `skills.sec.samsung.net`
   - `agent.sec.samsung.net`
   - `ipaas-mcp.sec.samsung.net`

> [!IMPORTANT]
> 不要把多个地址输入到一个条目中，**每个地址都要点击 `Add Item` 逐条添加**。
> 在 Remote SSH 环境下，**不仅要在 `User` 设置中，还需在 `Remote` 标签页中进行相同设置**。

> [!WARNING]
> **各程序解释 No Proxy 值的方式不同，没有统一标准。**
> 在 VS Code 中输入 `*.sec.samsung.net` 不会生效。请务必输入 **`sec.samsung.net`**。

<img src="images/faq/faq-network-settings-1.png" alt="VS Code의 No Proxy 설정">

设置完成后，用以下方法确认 Cline 的连接状态。

1. 按 `Ctrl + Shift + P` 打开命令面板。
2. 执行 `Cline SR: Check Connection`。
3. 在 `OUTPUT` 窗口中选择 `Cline SR`，查看连接确认日志。

<img src="images/faq/faq-network-settings-2.png" alt="Cline SR 연결 확인 로그">

### 用环境变量设置

也可以在环境变量 `NO_PROXY` 或 `no_proxy` 中指定不经 Proxy 的地址。多个地址用**逗号（`,`）分隔**；如果已有值，请不要清除，而是在其后追加所需地址。

#### Windows

1. 打开 `Windows 开始按钮` > `设置` > `系统` > `关于` > `高级系统设置` > `高级` > `环境变量`。
2. 在系统环境变量中找到 `NO_PROXY` 并编辑；没有则新建。
3. 输入以下值。如果已有值，请用逗号分隔后追加。

   ```text
   aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net
   ```

4. 保存更改后，完全关闭并重新运行 VS Code 与终端。

在新建的终端中确认已设置的值。

- PowerShell:

  ```powershell
  $env:NO_PROXY
  ```

- 命令提示符（CMD）:

  ```bat
  echo %NO_PROXY%
  ```

#### Linux

在终端中执行以下命令，即可在当前 shell 的既有 `no_proxy` 值基础上追加地址。

```sh
export no_proxy="${no_proxy:+${no_proxy},}aicoding.sec.samsung.net,codei.sec.samsung.net,ocean.sec.samsung.net,bart.sec.samsung.net,skills.sec.samsung.net,agent.sec.samsung.net,ipaas-mcp.sec.samsung.net,sec.samsung.net"
```

上述命令只对当前 shell 以及在其中新启动的程序生效，不会立即反映到已经运行的 VS Code。

如果希望登录后仍然生效，请将设置添加到所用 shell 读取的启动文件中。例如在使用 `~/.profile` 的环境中，将上述 `export` 命令添加到该文件后，用以下命令使当前 shell 也生效。

```sh
source ~/.profile
```

如果 Bash 中使用 `~/.bash_profile` 或 `~/.bash_login`，请确认这些文件是否读取 `~/.profile`，或将设置添加到实际被读取的文件中。

用以下命令确认已设置的值。

```sh
echo "$no_proxy"
```

> [!NOTE]
> 不同程序引用的环境变量可能是 `no_proxy` 或 `NO_PROXY`。在 Linux 上同时使用两个变量时，请在保留既有条目的前提下，确保所需地址同时包含在两个值中。

#### Remote SSH 及设置生效确认

如果使用 Remote SSH，**还需在连接目标服务器上设置环境变量**。本地 PC 上设置的值不会自动应用到服务器。

更改环境变量后，请完全关闭 VS Code 后重新运行。在 Remote SSH 环境下，还需重启远程的 VS Code 服务器进程，使其接收到更改后的环境变量。

确认环境变量是否生效时，请执行**不带 `--noproxy` 选项**的以下命令。指定该选项时会无视环境变量设置而强制绕过，因此无法确认环境变量是否正确生效。

- Linux:

  ```sh
  curl -v https://aicoding.sec.samsung.net/im/v1/version
  ```

- Windows:

  ```powershell
  curl.exe -v https://aicoding.sec.samsung.net/im/v1/version
  ```

如前所述，请确认 `Trying` 后面显示的是 Cline 服务地址而非 Proxy 地址，并确认返回 `200 OK` 与版本信息。该结果只确认了 curl 是否应用了环境变量，因此还需在 VS Code 中执行 `Cline SR: Check Connection` 确认连接状态。

> [!IMPORTANT]
> 最新版 VS Code 中 VS Code 的内部设置优先生效，环境变量其次，但该行为可能因版本而异。建议同时调整 VS Code 设置和环境变量中的 No Proxy 值，并边确认连接状态边找到适合使用环境的配置。

## 用 Check Connection 确认连接

完成 No Proxy 设置后，需确认 **VS Code 中的 Cline 是否实际连接成功**。即使终端中 curl 请求成功，VS Code 应用到的设置也可能不同，因此必须用 `Check Connection` 确认连接状态。

1. 在 VS Code 中按 `Ctrl + Shift + P` 打开命令面板。
2. 选择并执行 `Cline SR: Check Connection`。
3. 在 `OUTPUT` 窗口中选择 `Cline SR`。
4. 在输出日志中查看连接确认结果和错误信息。

<img src="images/faq/faq-network-settings-2.png" alt="Cline SR Check Connection 실행 후 연결 확인 로그">

### 从日志确认当前通信设置

请逐行阅读从 `INFO VS Code setting 'Proxy'` 到 `INFO Environment variable 'NO_PROXY'` 的各行，检查**当前 Cline 运行环境中确认到的通信设置**。

| 日志项 | 含义与确认要点 |
| --- | --- |
| `INFO VS Code setting 'Proxy'` | VS Code 内部设置中指定的 Proxy 地址。图中的 `http://10.112.1.184:8080` 仅为示例。Proxy 地址应与你所在事业场和位置的网络设置相匹配。如果设置了 Proxy，请确认 Cline 服务地址包含在下方的 No Proxy 项中。 |
| `INFO VS Code setting 'No Proxy'` | VS Code 内部设置中指定的 Proxy 例外列表。图中同时设置了 `sec.samsung.net` 以及 `aicoding.sec.samsung.net`、`codei.sec.samsung.net` 等单个地址。请确认包含 `sec.samsung.net`；如果连接不畅，请逐个添加前面介绍的服务域。注意不要输入 `*.sec.samsung.net`。 |
| `INFO Environment variable 'http_proxy'` | 小写 `http_proxy` 环境变量。图中设置了 `http://10.112.1.184:8080`。请确认 HTTP 通信使用的 Proxy 地址是否符合你的工作环境。 |
| `INFO Environment variable 'https_proxy'` | 小写 `https_proxy` 环境变量。图中设置了 `http://10.112.1.184:8080`。请确认 HTTPS 通信使用的 Proxy 地址是否符合你的工作环境。 |
| `INFO Environment variable 'no_proxy'` | 小写 `no_proxy` 环境变量。图中设置了以逗号分隔的列表，包含 `localhost`、`sec.samsung.net` 及所有所需的 Cline 服务域。如果通过环境变量设置了 Proxy 例外，请确认包含所需的 Cline 服务域。 |
| `INFO Environment variable 'HTTP_PROXY'` | 大写 `HTTP_PROXY` 环境变量。图中显示为 `undefined`。请与小写 `http_proxy` 一起检查，确认指定了什么值。 |
| `INFO Environment variable 'HTTPS_PROXY'` | 大写 `HTTPS_PROXY` 环境变量。图中显示为 `undefined`。请与小写 `https_proxy` 一起检查，确认指定了什么值。 |
| `INFO Environment variable 'NO_PROXY'` | 大写 `NO_PROXY` 环境变量。图中显示为 `undefined`。如果通过环境变量设置了 Proxy 例外，请确认包含所需的 Cline 服务域，并同时检查小写 `no_proxy` 的值。 |

图中的地址列表还包含该用户环境所需的其他地址。与其原样复制整个列表，不如在保留既有设置的同时，添加前面介绍的 Cline 服务域。

**Proxy 地址应与你所在事业场和位置的网络设置相匹配。** 在 VS Code 设置和环境变量中输入 Proxy 地址时，都必须使用与该环境相匹配的地址。

下面整理了各事业场已知的 Proxy 地址。以 **2026 年 10 月为基准**，请先确认是否为你当前工作位置网络环境所对应的地址，再行使用。

| 事业场 | Proxy 地址 |
| --- | --- |
| 水原（Digital City） | `http://168.219.61.252:8080` |
| 우면（首尔 R&D） | `http://10.112.1.184:8080` |
| 龟尾（Smart City） | `http://10.244.254.254:8080` |
| 光州 | `http://168.219.164.10:9090` |
| 首尔大学共同研究所 | `http://10.114.1.180:8080` |
| 韩国总括 | `http://10.235.122.17:9090` |
| 江东 | `http://10.50.5.21:9090` |

如需参考 Windows 中指定的 Proxy 信息，请按以下步骤确认。

1. 按 `Win + R` 打开运行窗口，输入 `inetcpl.cpl` 后按 Enter。
2. 在 Internet 选项窗口中选择**连接（Connections）**标签页。
3. 打开**局域网设置（LAN settings）**。
4. 如果勾选了**为 LAN 使用代理服务器**，请确认所设置的**地址**与**端口**。当地址为 `10.112.1.184`、端口为 `8080` 时，Proxy 地址即为 `http://10.112.1.184:8080`。

此处确认到的值是 Windows LAN 设置中指定的 Proxy 信息。也请与 VS Code 设置或环境变量中输入的值进行比较。

> [!IMPORTANT]
> 如果更换了工作事业场，Proxy 设置也必须更改为与新位置相匹配。请**同时确认 No Proxy 设置**，确保 Cline 服务不经 Proxy。

图中大写环境变量 `HTTP_PROXY`、`HTTPS_PROXY`、`NO_PROXY` 显示的 `undefined` 表示**该运行环境中未设置该环境变量**。本示例中小写 `http_proxy`、`https_proxy`、`no_proxy` 设置了值。这并不意味着所有项都必须填值，而应同时检查程序所引用的变量和 VS Code 设置。

如果设置了环境变量但仍显示 `undefined` 或更改前的值，请确认 VS Code 是否接收到了更改后的环境变量。在 Remote SSH 环境下，还需确认连接目标服务器上的设置以及远程 VS Code 服务器进程是否已重启。

该日志用于确认各设置中填有什么值。仅凭值有显示，不要判定实际通信会绕过 Proxy，还应同时查看连接确认结果。

### 查看 Ping 结果

图下方显示了如下连接确认结果。

```text
INFO [Ping] Status : 200
INFO [Ping] Data : I'm alive!
```

`Status : 200` 与 `Data : I'm alive!` 表示 Ping 请求收到了正常响应。确认设置值之后，请再确认到这一结果。但仅凭该结果不能保证可以访问所有服务域或所有请求都会绕过 Proxy，因此仍需一并检查前面介绍的 No Proxy 设置。

如果连接失败，请查看日志中显示的错误，并重新检查前面介绍的网络通信状态以及 VS Code 和环境变量中的 No Proxy 设置。更改设置后，请再次执行 `Cline SR: Check Connection` 确认结果。

### 日志中出现 Update failure 错误的情况

偶尔会在连接确认日志中看到如下 `Update failure` 错误。

```text
[info] INFO Update failure Error: Unable to install extension 'cline-sr.cline-sr' as it is not compatible with VS Code '<version>'
```

该错误发生在当前 VS Code 版本低于 Cline<sup>SR</sup> 扩展要求的最低版本，导致无法安装或更新扩展时。

1. 在 `Help` > `About` 中确认当前 VS Code 版本。
2. 与 [[VSCode IDE 安装|VSCode-IDE-설치]] 页面中介绍的最低版本进行比较。
3. 如果当前版本低于最低版本，请将 VS Code 更新到最低版本以上，然后再次执行 `Cline SR: Check Connection` 查看日志。


