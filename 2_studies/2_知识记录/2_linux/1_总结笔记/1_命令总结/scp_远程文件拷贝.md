scp（Secure Copy Protocol）是基于 SSH 的安全远程文件拷贝命令，用于在本地与远程主机之间，或两个远程主机之间加密传输文件和目录，默认使用 TCP 22 端口，需密码或密钥认证。

📦 基本语法

```bash
scp [选项] 源文件 目标地址
```

远程地址格式为 `用户名@主机IP:路径`，冒号不能省略，用于区分本地和远程路径。

🔄 三种传输方向

1. 本地 → 远程：上传文件或目录。
   ```bash
   scp local_file user@remote_ip:/remote/path/
   scp -r local_dir/ user@remote_ip:/remote/path/
   ```
   不指定远程文件名则保留原名，也可指定新文件名。

2. 远程 → 本地：下载文件或目录，调换后两个参数位置即可。
   ```bash
   scp user@remote_ip:/remote/file./local_path/
   scp -r user@remote_ip:/remote/dir/ /local/path/
   ```

3. 远程 → 远程：在两台远程服务器间直接传输，数据不经本地中转，适合服务器迁移或数据同步。
   ```bash
   scp user1@host1:/file user2@host2:/path/
   ```
   若两台远程机之间网络不通但本地都能连，加 `-3` 参数让数据经本地中转。

⚙️ 常用参数

| 参数 | 作用 |
|------|------|
| `-r` | 递归复制整个目录，传文件夹必加  |
| `-P port` | 指定远程 SSH 端口（大写 P，默认 22） |
| `-p` | 保留修改时间、访问时间和权限（小写 p） |
| `-C` | 启用压缩传输，大文件或文本数据更快  |
| `-i key_file` | 指定私钥文件做密钥认证  |
| `-l limit` | 限制带宽，单位 Kbit/s，避免打满带宽  |
| `-v` | 详细输出，显示传输全过程，方便调试  |
| `-q` | 静默模式，不显示进度和警告  |
| `-c cipher` | 指定加密算法，默认 AES-128  |
| `-F ssh_config` | 指定自定义 SSH 配置文件  |
| `-4` / `-6` | 强制使用 IPv4 或 IPv6  |

💡 实用示例

```bash
指定端口 2222 上传
scp -P 2222 file.txt root@192.168.1.100:/opt/

使用私钥免密传输
scp -i my_key.pem -r Downloads/ root@remote:/root/

限速 500 Kbit/s 传输
scp -l 500 big_file.tar.gz root@remote:/var/

保留属性 + 压缩 + 静默
scp -prq dir/ root@remote:/backup/

一次传多个文件
scp file1.txt file2.txt user@remote:/path/
```

⚠️ 注意事项

- 依赖 SSH：使用前确保远程主机已启动 SSH 服务，且当前用户对源文件有读权限、目标目录有写权限。
- 不支持断点续传：传输中断后必须从头重新传，超大文件建议先 `split` 分块再合并，或用 `rsync`。
- 同名文件会被覆盖：scp 写入前不检查目标位置，同名文件直接覆盖且不提示。
- 输入密码时屏幕无显示：这是正常现象，输完按回车即可。
- 远程路径含通配符要加引号：如 `scp 'user@host:/var/log/2025-*/app.log'./`，否则本地 Shell 会错误展开。

> 补充：OpenSSH 官方已认为 scp 协议过时，建议新项目优先用 `sftp` 或 `rsync`；但 scp 用法简单、资源占用小，日常小文件传输仍很常用。