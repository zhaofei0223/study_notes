SSH（Secure Shell）是Linux下用于安全远程登录和命令执行的标准工具，它通过加密通道连接远程服务器，替代了不安全的Telnet。基本命令格式为 `ssh [选项] [用户@]主机名 [命令]`。

🔑 常用参数

- `-p`：指定远程端口，默认22。如 `ssh -p 2222 user@host`。
- `-i`：指定私钥文件。如 `ssh -i ~/.ssh/id_rsa user@host`。
- `-l`：指定登录用户名，等价于 `user@host` 写法。如 `ssh -l admin 192.168.1.5`。
- `-v`：详细模式，显示连接调试信息，排查问题时用 `-vvv` 更详细。
- `-C`：压缩所有数据，适合低速网络。
- `-t`：强制分配伪终端，执行需要交互的远程命令时使用。如 `ssh -t user@host "sudo systemctl restart nginx"`。
- `-N`：不执行远程命令，仅用于端口转发。
- `-f`：连接成功后转入后台执行，常与 `-N` 搭配。
- `-L`：本地端口转发，将本地端口映射到远程服务。如 `ssh -L 8080:localhost:80 user@host`。
- `-R`：远程端口转发，将远程端口映射回本地，常用于内网穿透。
- `-D`：动态端口转发，创建SOCKS代理。如 `ssh -D 1080 user@host`。
- `-J`：通过跳板机连接目标主机。如 `ssh -J jumpuser@jump-host internal-user@internal-host`。
- `-o`：指定配置选项，如 `ssh -o ConnectTimeout=10 user@host`。

🚀 常见用法

1. 基础登录
```bash
ssh user@192.168.1.100
```
首次连接会提示确认主机指纹，输入 `yes` 后输入密码即可。

2. 指定端口和用户
```bash
ssh -p 2222 root@example.com
```

3. 执行远程命令
```bash
ssh user@host "free -m"
ssh user@host "cd /var/www && ls -lah"
```
执行完单条命令后自动断开。

4. 免密登录（密钥认证）
```bash
生成密钥对（一路回车即可）
ssh-keygen -t rsa -b 4096

将公钥复制到服务器
ssh-copy-id user@host

之后直接登录，无需密码
ssh user@host
```
密钥默认保存在 `~/.ssh/id_rsa`（私钥）和 `~/.ssh/id_rsa.pub`（公钥），公钥会追加到服务器 `~/.ssh/authorized_keys` 文件中。

5. 端口转发（SSH隧道）
```bash
本地端口转发：访问本地8080等于访问远程80端口
ssh -L 8080:localhost:80 user@host

动态SOCKS代理：浏览器设置代理127.0.0.1:1080
ssh -D 1080 -N user@proxy-host
```
端口转发常用于访问内网数据库、Jupyter Notebook等服务，无需直接暴露端口。

6. 跳板机连接
```bash
ssh -J jumpuser@jump-host internal-user@internal-host
```
当目标主机不在公网、需经堡垒机中转时使用。

⚙️ 配置文件与别名

编辑 `~/.ssh/config`，可给常用服务器设别名，之后直接 `ssh myserver` 即可连接：
```
Host myserver
    HostName 192.168.1.100
    User root
    Port 2222
    IdentityFile ~/.ssh/id_rsa
```

🛠️ 服务端配置

服务端配置文件位于 `/etc/ssh/sshd_config`，常见安全加固项：

- `Port 2222`：修改默认端口，减少暴力扫描。
- `PermitRootLogin no`：禁止root直接登录。
- `PasswordAuthentication no`：禁用密码登录，只允许密钥认证。
- `AllowUsers user1 user2`：限制可登录用户。

修改后需重启服务：`sudo systemctl restart ssh`（Ubuntu/Debian）或 `sudo systemctl restart sshd`（CentOS/RHEL）。

⚠️ 常见问题排查

- 连接超时：检查安全组/防火墙是否放行22端口，确认IP正确、服务器已开机。
- Permission denied：核对用户名密码，确认密钥权限（私钥需 `chmod 600`，`~/.ssh` 目录需 `chmod 700`）。
- Host key verification failed：服务器重装后指纹变化，删除 `~/.ssh/known_hosts` 中对应行再连。
- 输入密码没反应：密码输入默认不显示字符，输完直接回车即可。

> 生产环境建议优先配置密钥登录并禁用密码认证，修改SSH配置前先保持一个已连接的会话，避免将自己锁在门外。
