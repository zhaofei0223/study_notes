Python 打包成可执行程序，最常用的是 **PyInstaller**。整个流程很简单：
## 方法一：PyInstaller（最常用，跨平台）

```bash
# 1. 安装
pip install pyinstaller

# 2. 进入脚本所在目录，打包
pyinstaller -F -w main.py

# 3. 生成的 exe 在 dist/ 文件夹里
```

**常用参数：**

| 参数 | 作用 |
|------|------|
| `-F` / `--onefile` | 打包成单个 exe（默认是一个文件夹） |
| `-D` / `--onedir` | 生成文件夹形式，启动更快 |
| `-w` / `--windowed` | 不显示黑色控制台窗口（适合 GUI 程序） |
| `-c` / `--console` | 保留控制台（默认，适合命令行程序） |
| `-i icon.ico` | 设置 exe 图标 |
| `--add-data "data;data"` | 附带资源文件（Windows 用分号，Mac/Linux 用冒号） |
| `--hidden-import xxx` | 手动补充漏掉的依赖 |

## 方法二：Nuitka（编译成 C，体积更小、更难反编译）

```bash
pip install nuitka
python -m nuitka --onefile --windows-disable-console main.py
```

## 方法三：auto-py-to-exe（图形界面，不想敲命令）

```bash
pip install auto-py-to-exe
auto-py-to-exe
```
底层还是 PyInstaller，在网页界面里点选参数即可。

## 几个常见的坑

- **资源文件路径失效**：打包后不要用相对路径读图片/配置，用 `sys._MEIPASS` 定位资源目录。
- **文件体积大**：在虚拟环境里只装必要依赖再打包，或用 UPX 压缩。
- **杀毒软件误报**：PyInstaller 打包的程序常被误报，正式发布建议加代码签名。
- **隐性依赖缺失**：用了动态导入（`__import__`、插件式加载）时，用 `--hidden-import` 手动加上。

如果你把具体的脚本和功能说一下（比如是命令行工具还是带界面的、用了哪些库），我可以直接给你一条能用的打包命令，甚至帮你写好 `.spec` 配置文件。