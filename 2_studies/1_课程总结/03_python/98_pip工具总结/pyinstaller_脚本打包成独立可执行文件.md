PyInstaller 是一个把 Python 脚本打包成独立可执行文件的工具，支持 Windows、Linux、macOS 等系统，打包后程序可在没有 Python 环境的电脑上直接运行，适合分发小工具、GUI 应用或脚本给非技术用户。

📦 安装与快速上手
安装很简单，用 pip 一行命令搞定，建议在虚拟环境中安装，避免污染全局环境。

```bash
pip install pyinstaller
```

安装后验证一下：`pyinstaller --version`，能看到版本号就说明成功了。

最基础的打包命令是：

```bash
pyinstaller your_script.py
```

执行后会在当前目录生成 `dist` 和 `build` 两个文件夹，以及一个 `.spec` 配置文件。可执行文件在 `dist` 里，`build` 里是临时文件，可以删掉。

⚙️ 常用参数
PyInstaller 的参数很多，日常用的就这几个：

| 参数 | 作用 |
|---|---|
| `-F, --onefile` | 打包成单个文件，方便分发 |
| `-D, --onedir` | 打包成文件夹（默认），启动更快 |
| `-w, --windowed` | 隐藏命令行窗口，GUI 程序用 |
| `-c, --console` | 显示命令行窗口（默认） |
| `-i, --icon` | 指定图标，Windows 用.ico |
| `-n, --name` | 自定义可执行文件名 |
| `--add-data` | 打包图片、配置等资源文件 |
| `--hidden-import` | 手动指定动态导入的模块 |
| `--exclude-module` | 排除不需要的模块，减小体积 |
| `--upx-dir` | 指定 UPX 压缩工具路径 |

几个典型用法：

```bash
打包成单文件，隐藏控制台，自定义图标
pyinstaller -F -w -i app.ico app.py

添加资源文件（Windows 用分号，Linux/macOS 用冒号）
pyinstaller -F --add-data "config.ini;." app.py

解决动态导入模块找不到的问题
pyinstaller -F --hidden-import pandas app.py
```

📁 资源文件路径问题
打包后程序会解压到临时目录，直接用相对路径读图片、配置文件会失败。需要用 `sys._MEIPASS` 获取临时目录路径：

```python
import sys, os

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

用这个函数读取资源文件
config_path = resource_path("config.ini")
```

🐛 常见问题
- 启动闪退：可能是缺依赖，用 `--debug all` 查看日志，或用 `--hidden-import` 手动添加模块。
- 单文件启动慢：单文件模式每次运行都要解压到临时目录，介意的话改用目录模式 `-D`。
- 文件体积过大：用 `--exclude-module` 排除无用库，或用 UPX 压缩，能减小 30%-50% 体积。
- 被杀毒软件误报：PyInstaller 生成的启动器可能被误判，可以加代码签名证书，或让用户添加信任。

> ⚠️ PyInstaller 只是打包，不加密代码，用反编译工具能看到源码。要防反编译，需配合 PyArmor 等工具加密后再打包。

🔧.spec 文件高级配置
复杂项目可编辑 `.spec` 文件做精细控制，比如多文件打包、排除模块、配置运行时钩子等。

生成 spec 文件后，用 `pyinstaller app.spec` 打包。关键配置项包括 `Analysis` 里的 `datas`（数据文件）、`hiddenimports`（隐藏导入）、`excludes`（排除模块），以及 `EXE` 里的 `console`（是否显示控制台）、`icon`（图标）等。

💡 小技巧
- 打包前先在虚拟环境里装好依赖，避免把无关库打进去。
- 控制台程序一闪而过，可以在代码末尾加 `input()` 或 `os.system("pause")`。
- 多进程程序在 Windows 上可能崩溃，记得在入口加 `multiprocessing.freeze_support()`。