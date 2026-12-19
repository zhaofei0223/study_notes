aria2c 是 Linux 下的一款轻量级、支持多协议和多线程的命令行下载工具，可同时从 HTTP/HTTPS、FTP、SFTP、BitTorrent 和 Metalink 等来源下载文件，并支持断点续传、分块并行下载和限速等功能。

🛠️ 安装方式

1. Debian/Ubuntu 系：`sudo apt update && sudo apt install -y aria2`，装完用 `aria2c --version` 验证。
2. CentOS/RHEL/Fedora 系：`sudo yum install aria2` 或 `sudo dnf install aria2`，CentOS 7 可能需要先装 EPEL 源：`sudo yum install epel-release`。
3. Arch Linux：`sudo pacman -S aria2`。
4. 静态二进制安装：包管理器版本可能偏旧，想要新版本（如 1.37.0）可下载静态编译包手动安装，解压后执行 `sudo make install` 即可，装到 `/usr/local/bin/`。

> 包管理器版本在 Debian 12+/Ubuntu 22.04 上一般是 1.36，CentOS 7 的 yum 源里只有 1.18，连 `rpc-secret` 都不支持，需要 WebUI 或较新功能的话建议用静态二进制。

⌨️ 基础使用

aria2 的命令格式是 `aria2c [选项] [URL]`，最常用的场景就这几个：

1. 单文件下载：`aria2c "http://example.com/file.zip"`，默认存到当前目录。
2. 多线程加速：`aria2c -x 16 -s 16 "http://example.com/bigfile.iso"`，`-x` 是每服务器最大连接数，`-s` 是文件分片数，两个一起用能明显提速。
3. 断点续传：`aria2c -c "http://example.com/file.zip"`，中断后重新执行可接着下。
4. 指定保存位置：`aria2c -d /path/to/dir -o filename.zip "URL"`，`-d` 指定目录，`-o` 指定文件名。
5. 批量下载：把多个链接写进 txt 文件（每行一个），然后 `aria2c -i list.txt`。
6. 限制速度：`aria2c --max-download-limit=1M "URL"`，不想占满带宽时有用。

⚙️ 进阶配置

配置文件：默认读取 `~/.config/aria2/aria2.conf`，也可用 `--conf-path` 指定。核心参数包括下载目录、线程数、断点续传、RPC 开关等。

RPC + WebUI：这是 aria2 最舒服的用法，开启 RPC 后可用浏览器图形界面管理任务。

1. 开启 RPC：配置文件中加入 `enable-rpc=true`、`rpc-listen-all=true`、`rpc-allow-origin-all=true`、`rpc-listen-port=6800`，可选 `rpc-secret=你的密钥` 增加安全性。
2. 启动服务：`aria2c --conf-path=/path/to/aria2.conf -D`，`-D` 让它在后台运行。
3. 挂载前端：用 AriaNg{id="entity_1"} 或 YAAW{id="entity_2"} 这类 Web 界面，浏览器打开后填上 RPC 地址和密钥就能连上，之后点着添加任务即可。

> 直接装好 aria2c 并不等于能用 Web 界面，必须同时满足：开启 RPC 服务、配好权限、挂上前端，三者缺一不可。

BT/磁力下载：aria2 也支持 BT 协议，下载种子或磁力链速度慢时，可在配置里加 `bt-tracker` 地址列表，tracker 列表可从 GitHub 上的 trackerslist 项目获取最新地址。

开机自启：用 systemd 创建服务文件，指向 `aria2c --conf-path=...`，然后 `systemctl enable` 即可。注意现代 systemd 系统里 `/etc/rc.local` 默认不执行，别用老办法。

⚙️ 常用参数

1. 下载控制：
   - `-d, --dir=<DIR>`：指定保存目录，默认当前目录。
   - `-o, --out=<FILE>`：指定保存文件名。
   - `-c, --continue`：断点续传，适用于 HTTP/HTTPS/FTP。
   - `-j, --max-concurrent-downloads=<N>`：最大并行下载任务数，默认 5。

2. 多线程加速：
   - `-x, --max-connection-per-server=<N>`：单服务器最大连接数，默认 1。
   - `-s, --split=<N>`：将文件拆成 N 块并行下载，默认 5。
   - `-k, --min-split-size=<SIZE>`：最小分块大小，默认 20M。

3. 超时与重试：
   - `-t, --timeout=<SEC>`：超时秒数，默认 60。
   - `-m, --max-tries=<N>`：最大重试次数，0 为不限，默认 5。
   - `--retry-wait=<SEC>`：重试前等待秒数。

4. 限速：
   - `--max-download-limit=<SPEED>`：单文件下载速度上限。
   - `--max-overall-download-limit=<SPEED>`：整体下载速度上限。

5. 其他实用选项：
   - `-i, --input-file=<FILE>`：从文件批量读取下载链接。
   - `-V, --check-integrity`：下载后校验文件完整性。
   - `-D, --daemon`：后台运行。
   - `--enable-rpc`：启用 RPC 接口，支持远程控制。

🚀 实战示例

```bash
5 线程下载并断点续传
aria2c -x 5 -s 5 -c -d /data/downloads https://example.com/bigfile.zip

限速下载
aria2c --max-download-limit=300K -s10 -x10 'http://xx.com/xx'

批量下载
aria2c -i urls.txt -j 5 -d /data/downloads

下载种子文件
aria2c file.torrent

后台运行并记录日志
aria2c -D -l /var/log/aria2.log https://example.com/file.zip
```

💡 实用建议

- 大文件（>1GB）建议 `-s8` 左右，小文件用默认值即可，避免分块过多增加开销。
- 中断后重新执行相同命令，会自动读取 `.aria2` 状态文件从断点继续。
- 下载重要文件时可加 `--checksum=sha256=...` 自动校验完整性。
- 配合配置文件（如 `~/.aria2/aria2.conf`）或 RPC 接口，可实现更复杂的自动化下载管理。



