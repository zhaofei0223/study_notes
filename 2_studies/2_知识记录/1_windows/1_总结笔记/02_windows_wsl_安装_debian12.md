可以，而且不会动到你现在的 Debian 13。WSL 支持同时安装多个相互隔离的发行版（各自独立的 `/`、apt 软件包和配置），用 `wsl -d <名称>` 切换即可。

**注意一点**：`wsl --install -d Debian` 现在装的是商店当前提供的版本（Debian 13 trixie），没法直接指定 12。要装 Debian 12 bookworm，需要导入 Debian 12 的 rootfs 镜像。

## 在 PowerShell 里执行（普通权限即可）

**1. 下载 Debian 12 rootfs**（约 98 MB，基于 Linux Containers 官方构建，2026-12-31 最新）：

```powershell
$tar = "$env:USERPROFILE\Downloads\debian12-rootfs.tar.xz"
Invoke-WebRequest "https://images.linuxcontainers.org/images/debian/bookworm/amd64/default/20261231_05:24/rootfs.tar.xz" -OutFile $tar
Get-FileHash $tar -Algorithm SHA256
```

校验值应为：`233d72212609e8a18c910c82ac3a4ff4e237b4fc33161d43a1149138cc89bee9`

**2. 导入为新的 WSL 发行版**：

```powershell
$dir = "$env:USERPROFILE\WSL\Debian12"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
wsl --import Debian12 $dir $tar --version 2
wsl -l -v
```

**3. 启动并做基础配置**（`--import` 默认以 root 登录）：

```powershell
wsl -d Debian12
```

进入后创建普通用户、启用 systemd：

```bash
apt update && apt upgrade -y
adduser zhaof
usermod -aG sudo zhaof
cat > /etc/wsl.conf <<'EOF'
[user]
default=zhaof
[boot]
systemd=true
EOF
exit
```

回到 PowerShell 重启该实例使其生效：

```powershell
wsl --shutdown -d Debian12
wsl -d Debian12
cat /etc/os-release   # 应显示 12 (bookworm)
```

## 常用管理

| 操作 | 命令 |
|---|---|
| 列出所有发行版 | `wsl -l -v` |
| 进入 Debian 13 / 12 | `wsl -d Debian` / `wsl -d Debian12` |
| 改默认发行版 | `wsl --set-default Debian`（或 Debian12） |
| 彻底删除 Debian 12 | `wsl --unregister Debian12`（会永久删除数据） |

如果你说的不是 WSL，而是物理机双系统或 VMware/VirtualBox 里再装一个 Debian 12，告诉我具体环境，我给你对应的分区/虚拟机步骤。