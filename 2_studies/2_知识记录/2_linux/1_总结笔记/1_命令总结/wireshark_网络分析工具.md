Linux 下 Wireshark 主要有两种使用方式：图形界面 `wireshark` 和命令行版本 `tshark`。它们共享同一套协议解析引擎，`tshark` 适合服务器远程分析、脚本自动化，`wireshark` 适合本地图形化深度排查。

📦 安装与启动

1. Debian/Ubuntu：`sudo apt install wireshark` 
2. CentOS/RHEL：`sudo yum install wireshark wireshark-gnome` 
3. 启动图形界面：`sudo wireshark`，选择网卡后点击开始抓包。
4. 命令行版本：安装 `wireshark` 时自带 `tshark`，无需额外安装。

🎛️ tshark 常用命令

`tshark` 是 Wireshark 的命令行版，功能覆盖图形界面大部分能力，适合批量处理、过滤、统计和定制化输出。

核心参数：

| 参数 | 作用 |
|------|------|
| `-i <网卡>` | 指定抓包接口，如 `eth0`、`any`  |
| `-r <文件>` | 读取 pcap 抓包文件  |
| `-w <文件>` | 将抓包结果写入文件  |
| `-Y <过滤>` | 显示过滤器，使用 Wireshark 语法  |
| `-f <过滤>` | 抓包过滤器，使用 BPF 语法，抓包时生效  |
| `-V` | 显示数据包的完整协议树  |
| `-T fields -e <字段>` | 提取指定字段输出，适合生成结构化日志  |
| `-z <统计>` | 生成各类流量统计报表  |
| `-n` | 禁止反向解析，保持 IP 和端口数字显示  |
| `-c <数量>` | 抓取 N 个包后停止  |

常用示例：

```bash
查看网卡列表
tshark -D

读取文件并按 HTTP 请求过滤，提取域名和 URI
tshark -r cap.pcap -Y "http.request" -T fields -e http.host -e http.request.uri

统计 HTTP 状态码分布
tshark -r web.pcap -qz http,tree

统计 TCP 会话流量 Top10
tshark -r traffic.pcap -qz conv,tcp

实时抓包，只捕获 SSH 端口 SYN/ACK 包
tshark -i eth0 -f "tcp port 22 and (tcp & 0x12 != 0)"

提取字段输出为 CSV 格式
tshark -r api.pcap -Y "http.request" -T fields \
  -e frame.time -e ip.src -e http.host -e http.request.uri \
  -E header=y -E separator=,
```

🖥️ Wireshark 图形界面核心操作

1. 选择网卡：启动后选择要抓包的网络接口（如 `eth0`、`wlan0`），点击开始。
2. 抓包过滤器：抓包前设置，只捕获需要的包，减少数据量。语法为 BPF 格式，如 `tcp port 80`、`host 192.168.1.1`。
3. 显示过滤器：抓包后使用，在过滤栏输入条件即时生效。语法更丰富，如 `ip.addr  192.168.1.1`、`http.request.method  "GET"`。
4. 跟踪 TCP 流：右键数据包 → Follow → TCP Stream，可查看完整请求和响应内容。
5. 统计工具：Statistics 菜单下提供 Flow Graph（连接时序图）、TCP Stream Graph（RTT 和吞吐量分析）等。

常用显示过滤器：

| 过滤条件 | 作用 |
|----------|------|
| `ip.addr == 192.168.1.100` | 筛选某 IP 相关数据包  |
| `tcp.port == 80` | 筛选 80 端口数据包  |
| `http.request.method == "POST"` | 筛选 POST 请求  |
| `tcp.analysis.retransmission` | 筛选重传包，定位网络不稳定  |
| `tcp.flags.reset == 1` | 筛选 RST 包，排查连接被拒  |
| `tls.handshake.type == 1` | 筛选 TLS ClientHello，排查 HTTPS 握手  |

⚠️ 生产环境注意事项

- 抓包占用 CPU 和磁盘，建议加 `-c 1000` 限制包数量，或用 `-a duration:60` 自动停止。
- 服务器上通常用 `tcpdump` 或 `tshark` 抓包生成 pcap 文件，下载到本地用 Wireshark 图形界面分析，避免在服务器上做重活。
- HTTPS 流量无法直接解密内容，但可统计流量大小和时间特征。