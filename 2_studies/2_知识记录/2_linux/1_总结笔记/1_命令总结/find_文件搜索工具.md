`find` 是 Linux 中最常用的文件搜索工具，用于在指定目录下递归查找文件和目录，支持按名称、类型、大小、时间、权限等多种条件组合搜索，还能对结果执行批量操作。

💻 常用命令

```bash
find . -type f -exec 你的命令 {} \;
```

🔍 基本语法

```bash
find [起始目录] [匹配条件] [动作]
```

- 起始目录：指定从哪里开始搜索，如 `.` 表示当前目录，`/` 表示根目录，不写则默认当前目录。
- 匹配条件：筛选文件的条件，如名称、类型、大小等。
- 动作：对找到的文件做什么，默认是 `-print` 打印结果。

📋 常用匹配条件

1. 按名称搜索：`-name` 区分大小写，`-iname` 忽略大小写，支持通配符 `*` 和 `?`。

```bash
find /etc -name "*.conf"      查找 /etc 下所有.conf 文件
find /home -iname "*.txt"     忽略大小写查找.txt 文件
```

2. 按类型搜索：`-type` 后跟类型代码，`f` 普通文件、`d` 目录、`l` 符号链接。

```bash
find . -type d -name "projects"   查找目录
find /tmp -type f -size +10M      查找大于 10MB 的普通文件
```

3. 按大小搜索：`-size` 支持 `c`（字节）、`k`（KB）、`M`（MB）、`G`（GB），`+` 大于、`-` 小于。

```bash
find / -size +1G                查找大于 1GB 的文件
find . -size +1M -size -5M      查找 1MB 到 5MB 之间的文件
```

4. 按时间搜索：`-mtime`（修改时间）、`-atime`（访问时间）、`-ctime`（状态变更时间），单位是天；`-mmin`、`-amin`、`-cmin` 单位是分钟。

```bash
find /logs -mtime +7            查找 7 天前修改的文件
find /backup -mtime -1          查找最近 1 天内修改的文件
```

5. 按权限/所有者搜索：`-perm` 按权限匹配，`-user` 按属主，`-group` 按属组。

```bash
find . -perm 644                查找权限为 644 的文件
find /home -user john           查找属于 john 的文件
```

6. 按路径搜索：`-path` 匹配完整路径，`-regex` 支持正则表达式。

```bash
find /usr -path "*/src/*.txt"   查找路径中包含 /src/ 的.txt 文件
```

🔗 组合条件

多个条件默认是逻辑与（`-a`），可用 `-o` 表示或，`!` 表示非，用括号 `()` 改变优先级。

```bash
查找.txt 或.pdf 文件
find . \( -name "*.txt" -o -name "*.pdf" \)

查找大于 1MB 的日志文件，排除 backup 目录
find / \( -path "/backup" -prune \) -o \( -name "*.log" -size +1M \) -print
```

> ⚠️ 括号在 Shell 中有特殊含义，使用时需要加单引号或转义。

⚡ 执行动作

1. 删除文件：`-delete` 直接删除匹配的文件。

```bash
find /tmp -type f -mtime +7 -delete    删除 7 天前的临时文件
```

2. 执行命令：`-exec` 对每个结果执行指定命令，`{}` 是文件占位符，`\;` 表示命令结束；用 `+` 代替 `\;` 可以批量传参，效率更高。

```bash
find . -name "*.tmp" -exec rm {} \;             删除所有.tmp 文件
find ~ -name "*.jpg" -exec cp {} /backup/ \;    复制图片到备份目录
find ~ -name "*.jpg" -exec cp {} /backup/ \+    批量复制，性能更好
```

3. 交互式确认：`-ok` 和 `-exec` 类似，但执行前会询问确认。

```bash
find . -name "*.old" -ok rm {} \;
```

4. 显示详细信息：`-ls` 以长格式列出文件信息。

```bash
find / -size +1G -ls    列出所有大于 1GB 文件的详细信息
```

🛠️ 实用技巧

- 限制搜索深度：`-maxdepth` 避免遍历过深。

```bash
find . -maxdepth 2 -name "config.*"
```

- 排除目录：`-prune` 跳过指定目录。

```bash
find . -path "./.git" -prune -o -name "*.js" -print
```

- 查找大文件 Top 10：配合 `du` 和 `sort`。

```bash
find / -type f -size +100M -exec du -h {} + | sort -rh | head -10
```

- 处理特殊文件名：用 `-print0` 和 `xargs -0` 安全处理含空格的文件名。

```bash
find . -print0 | xargs -0 rm
```

- 查找并统计行数：配合 `wc -l`。

```bash
find src/ -name "*.py" -exec wc -l {} \;
```

⚠️ 注意事项

- `-delete` 操作不可逆，建议先不加 `-delete` 预览结果，确认无误后再执行。
- `-exec` 中 `{}` 和 `\;` 之间要有空格，分号需转义或加引号。
- 从根目录 `/` 搜索时，建议排除 `/proc`、`/sys` 等虚拟文件系统，否则会产生大量无意义结果和权限报错。