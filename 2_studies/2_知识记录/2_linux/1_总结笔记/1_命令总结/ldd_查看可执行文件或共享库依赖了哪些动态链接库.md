ldd 是 Linux 下用来查看可执行文件或共享库依赖了哪些动态链接库（.so 文件）的命令，基本用法是 `ldd [选项] 文件名`。

🔍 输出怎么看

执行 `ldd /bin/ls` 会得到类似这样：

```
libselinux.so.1 => /lib/x86_64-linux-gnu/libselinux.so.1 (0x00007f2c0f2a0000)
libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6 (0x00007f2c0f0d0000)
```

每行三部分：`=>` 左边是依赖库名称，右边是系统实际找到的路径，括号里是加载到内存的地址。如果某行显示 `not found`，说明缺库，程序很可能跑不起来。

⚙️ 常用选项

1. `-v`：显示详细信息，包括库的版本符号信息，排查版本冲突时很有用。
2. `-r`：执行数据和函数重定位，报告所有缺失的对象和函数，比 `-d` 更严格，适合全面检查。
3. `-d`：执行数据重定位，报告缺失的数据对象。
4. `-u`：列出被链接但实际未使用的直接依赖，优化镜像体积时能派上用场。
5. `--version`：查看 ldd 自身版本。

🧠 工作原理

ldd 其实是个 shell 脚本，不是真正的可执行程序。它通过设置 `LD_TRACE_LOADED_OBJECTS` 等环境变量，让动态链接器（`ld-linux.so`）输出依赖信息而不真正运行程序。

⚠️ 安全提醒

不要对来源不可信的二进制文件使用 ldd。因为它底层会加载目标程序来解析依赖，恶意构造的文件可能趁机执行代码。

更安全的替代方案是用静态分析工具，不运行目标程序：

```
objdump -p /path/to/bin | grep NEEDED
readelf -d /path/to/bin | grep NEEDED
```

这两条命令直接读取 ELF 文件里声明的依赖，不受环境变量干扰，也不会执行目标代码。

🛠️ 排查缺库的套路

遇到 `error while loading shared libraries` 报错时，可以按这个顺序查：

1. 用 `ldd` 确认具体缺哪个库。
2. 用 `find / -name "libxxx*"` 检查系统里是否存在该库。
3. 用 `file` 命令确认库的架构是否匹配（比如 32 位程序在纯 64 位系统上会全部 not found）。
4. 检查 `LD_LIBRARY_PATH` 是否包含正确路径，或者把库路径加入 `/etc/ld.so.conf` 后执行 `ldconfig` 刷新缓存。

> 注意：ldd 的结果受 `LD_LIBRARY_PATH` 和 RPATH 影响，有时本地显示正常，部署到线上却报缺库。用 `LD_LIBRARY_PATH= ldd myapp` 模拟裸环境，或者用 `readelf -d` 看真实声明，能提前暴露这个问题。
