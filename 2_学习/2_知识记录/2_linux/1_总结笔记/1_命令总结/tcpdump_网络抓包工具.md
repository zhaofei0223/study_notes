tcpdump 是 Linux 下最常用的命令行网络抓包工具，可捕获网卡上的数据包并按条件过滤，用于排查网络故障、分析协议和监控流量。

📦 安装与基本用法

多数发行版默认未安装，需手动装：

- CentOS/RHEL：`yum install tcpdump` 或 `dnf install tcpdump`
- Debian/Ubuntu：`apt-get install tcpdump`

基本命令格式：

```
tcpdump [选项] [表达式]
```

不带参数直接运行，默认抓第一个非 loopback 网卡的所有流量，按 `Ctrl+C` 停止。

🔧 常用参数

1. -i：指定监听网卡，如 `-i eth0`、`-i lo`（回环）、`-i any`（所有网卡）。
2. -c：抓够指定数量后自动停止，如 `-c 10`。
3. -n：不把 IP 解析成域名，-nn 同时不解析端口名，输出更清晰、抓包更快。
4. -s：抓取每个包的字节数，`-s 0` 表示抓完整包（默认只抓前 96 字节，可能截断）。
5. -w：保存原始包到文件，常用后缀 `.pcap`，配合 Wireshark 图形化分析。
6. -r：从保存的文件读取包。
7. -v / -vv / -vvv：输出越来越详细的报文信息。
8. -e：显示数据链路层头信息，包括源和目的 MAC 地址。
9. -A：以 ASCII 格式打印包内容，适合看 HTTP 等文本协议。
10. -X / -XX：以十六进制和 ASCII 混合格式输出包内容。
11. -D：列出所有可抓包的网卡接口。

🎯 过滤器表达式

核心能力——精确筛选：

- 按主机：`host 192.168.1.1`（源或目的），`src host 192.168.1.1`（源），`dst host 192.168.1.1`（目的）
- 按网段：`net 192.168.1.0/24`，可加 `src` 或 `dst` 限定方向
- 按端口：`port 80`，`src port 80`，`dst port 80`，端口范围用 `portrange 8000-8080`
- 按协议：`tcp`、`udp`、`icmp`、`arp` 等直接写协议名
- 组合条件：用 `and`（&&）、`or`（||）、`not`（!）连接，复杂条件用单引号包裹防止 shell 解析

💡 实用命令示例

```bash
抓取指定网卡全部流量
tcpdump -i eth0

抓取与某主机的通信，不解析域名和端口
tcpdump -i any -nn host 192.168.1.100

抓取 80 端口的 HTTP 请求内容，以 ASCII 显示
tcpdump -i any -A port 80

抓取 ping 包（ICMP），只抓 5 个
tcpdump -i any -c 5 -nn icmp

抓取 1000 个包保存到文件，供 Wireshark 分析
tcpdump -i any -c 1000 -w packet_capture.pcap

读取保存的包文件
tcpdump -r packet_capture.pcap

抓取指定主机、指定端口的组合条件
tcpdump -i eth0 host 192.168.1.1 and port 443

抓取源 IP 是 192.168.1.5 且目的端口不是 22 的包
tcpdump -i any src host 192.168.1.5 and not dst port 22
```

📖 输出信息解读

典型 TCP 包输出：

```
21:50:12.847509 IP 192.168.1.10.54321 > 192.168.1.1.80: Flags [S], seq 123456789, win 64240, length 0
```

依次为：时间戳、协议、源地址.源端口 > 目的地址.目的端口、TCP 标志位、序列号、窗口大小、数据长度。

Flags 标志位：[S] SYN 握手、[.] ACK 确认、[P.] PUSH 推送数据、[F.] FIN 断开、[R.] RST 重置。

> ⚠️ 抓包需 root 权限，因要把网卡设为混杂模式才能捕获非本机流量。

> 生产环境慎用 `-A` 或 `-X` 抓明文内容，可能包含密码等敏感信息。