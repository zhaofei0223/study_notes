`ps` 是 Linux 中查看当前进程状态的核心命令，它显示系统进程的快照信息，如 PID、CPU/内存占用、运行状态、启动命令等，相当于命令行版的任务管理器。

📋 常用命令组合

- `ps aux`：BSD 风格，查看所有进程及资源占用，最常用。输出包括 USER、PID、%CPU、%MEM、VSZ、RSS、TTY、STAT、START、TIME、COMMAND。
- `ps -ef`：UNIX 风格，全格式显示所有进程，输出包括 UID、PID、PPID、C、STIME、TTY、TIME、CMD。
- `ps -ef \| grep 进程名`：按名称查找特定进程，最常用的过滤方式。
- `ps -p PID`：查看指定 PID 的进程。
- `ps -u username`：查看某个用户的进程。
- `ps aux --sort=-%cpu`：按 CPU 使用率降序排列，找最耗资源的进程。
- `ps aux --sort=-%mem`：按内存使用率降序排列。
- `ps -eLf`：查看线程信息，含 LWP（线程 ID）和 NLWP（线程数）。
- `ps -ef --forest`：树状结构显示进程父子关系。

📊 关键输出字段

- PID：进程 ID，用于后续 kill、查看等操作。
- PPID：父进程 ID。
- STAT：进程状态，常见取值见下表。
- %CPU：CPU 使用率，进程生命周期平均值，多核下可能超 100%。
- %MEM：内存占用率。
- VSZ / RSS：虚拟内存大小 / 常驻物理内存大小（单位 KB）。
- TTY：关联终端，`?` 表示无终端（如守护进程）。
- COMMAND / CMD：启动命令及参数。

🔄 进程状态说明

| 状态 | 含义 |
|------|------|
| R | 运行中或可运行 |
| S | 可中断睡眠（等待事件） |
| D | 不可中断睡眠（通常等待 I/O） |
| T | 已停止 |
| Z | 僵尸进程（已终止但未被父进程回收） |

STAT 列还可能附加 `<`（高优先级）、`N`（低优先级）、`s`（包含子进程）、`l`（多线程）等标志。

⚠️ 几个注意点

- `ps` 显示的是瞬间快照，实时动态监控用 `top` 或 `htop`。
- `ps aux` 与 `ps -ef` 输出格式不同，但都能看到所有进程；前者侧重资源占用，后者侧重完整命令行。
- 不同发行版或 `ps` 版本（GNU ps、BSD ps）选项可能有细微差异，以本地 `man ps` 为准。
- `ps aux | grep xxx` 会包含 grep 自身，可加 `| grep -v grep` 排除。