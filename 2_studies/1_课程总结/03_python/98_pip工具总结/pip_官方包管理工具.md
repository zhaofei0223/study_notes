pip 是 Python 的官方包管理工具，用于安装、卸载、升级和管理第三方库，Python 3.4 及以上版本通常自带 pip。 下面从核心功能、常用命令和本地安装三个层面介绍。

📦 pip 是什么
pip 全称“Pip Installs Packages”，负责从 PyPI{id="entity_1"}（Python 官方软件仓库）下载并安装包，同时自动处理依赖关系，就像手机应用商店的“下载器”。 它绑定在具体 Python 解释器上，每个 Python 环境都有自己独立的 pip，因此装包时建议用 `python -m pip` 代替裸 `pip`，避免装错环境。

🛠️ 常用命令速览
1. 安装包：`pip install requests` 安装最新版；`pip install requests==2.31.0` 指定版本；`pip install "requests>=2.28,<3.0"` 指定范围（Windows CMD 下版本范围要加引号）。
2. 卸载包：`pip uninstall requests`，加 `-y` 可跳过确认。
3. 查看已装包：`pip list` 列出所有包；`pip show requests` 查看指定包详细信息（版本、安装位置、依赖等）。
4. 升级包：`pip install --upgrade requests`，简写为 `-U`。
5. 导出/导入依赖：`pip freeze > requirements.txt` 导出当前环境依赖清单；`pip install -r requirements.txt` 批量安装。
6. 检查依赖冲突：`pip check` 验证已安装包的依赖兼容性。
7. 查看包可用版本：`pip index versions requests` 列出所有可安装版本。

📥 本地安装的几种方式
本地安装适用于内网部署、网络不佳或安装自己开发的包，核心思路是让 pip 从本地文件而不是在线源获取包。

1. 安装本地 wheel 文件：先 `cd` 到 wheel 文件所在目录，然后执行 `pip install 包名.whl`，pip 会自动处理依赖。 注意 wheel 文件名需匹配当前 Python 版本和系统架构，否则会报“不支持当前平台”。
2. 安装本地源码包（.tar.gz / setup.py）：切换到包含 `setup.py` 的目录，执行 `pip install.`（注意末尾的点表示当前目录）。
3. 完全离线安装（内网场景）：在联网机器上先用 `pip download -r requirements.txt -d./wheelhouse` 把包和所有依赖下载到本地目录，然后拷贝到离线机器，执行 `pip install --no-index --find-links=./wheelhouse -r requirements.txt` 完成安装。 `--no-index` 表示不访问在线源，`--find-links` 指定本地包目录。
4. 跨平台下载：在 Mac 上为 Linux 服务器准备包时，需指定平台参数，例如 `pip download --platform manylinux2014_x86_64 --only-binary=:all: -d./offline_packages requests`，否则下载的二进制包可能不兼容。

⚠️ 避坑提醒
- 装完 import 报错：绝大多数是 pip 和运行脚本的 Python 不是同一个，用 `python -m pip install 包名` 强制对齐解释器。
- 权限不足：系统级 Python 上装包可能报 PermissionError，优先使用虚拟环境（`python -m venv myenv`）隔离，而不是硬加 `--user` 或管理员权限。
- 下载慢或超时：可临时指定国内镜像源，如 `pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple`，或永久写入 pip 配置文件。

---

✅ **PyQt5 已在您的 Windows 开发电脑上安装并验证成功。**

## 安装结果

| 项目 | 版本 |
|------|------|
| PyQt5 | 5.15.13 |
| Qt | 5.15.2 |
| PyQt5-sip | 12.20.2 |
| Python 环境 | 3.14.10（系统全局） |

验证结果：`PyQt5` 模块可正常导入，`QApplication`、`QLabel` 等 GUI 组件可正常实例化。

## 过程说明

1. **网络问题**：您的电脑无法直连 pypi.org 和国内镜像源（均超时）。
2. **原因**：系统配置的是 PAC 自动代理（`http://109.123.111.146:8080/SRC_NJ.pac`），而 `pip` 不会读取 PAC 脚本。
3. **解决方案**：从 PAC 中解析出默认代理服务器 `109.123.97.12:9090`，使用 `pip install pyqt5 --proxy http://109.123.97.12:9090` 完成安装。

## 后续提示

- 以后用 pip 安装其他包如果也超时，同样加上 `--proxy http://109.123.97.12:9090` 即可。
- 如果不想每次加参数，可以设置环境变量（PowerShell，仅当前会话生效）：
  ```powershell
  $env:HTTPS_PROXY = "http://109.123.97.12:9090"
  ```
- 快速测试 GUI 窗口的示例：
  ```python
  from PyQt5.QtWidgets import QApplication, QLabel
  app = QApplication([])
  label = QLabel("Hello PyQt5!")
  label.show()
  app.exec_()
  ```
  
