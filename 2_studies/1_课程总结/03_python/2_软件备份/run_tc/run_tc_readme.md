

已全部完成并验证通过（离线自检 57/57）。下面是完整交付说明。

## 一、原代码在做什么

一句话：**从 PC 通过 SSH 驱动一台播放器设备（109.123.92.89）跑 `plusplayer_ut`（gtest）用例，同时并行用 `dlogutil` 抓设备日志，把结果汇总进 `tc_results.json`**。

执行链路：

| 分层 | 函数 | 职责 |
| --- | --- | --- |
| 通道层 | `_ssh_exec` / `_open_ssh_cmd` / `_ProcLines` | 用 `os.openpty()` 造伪终端让 `ssh` 提示输口令，从 pty 里匹配 `password` 后代填；`_ProcLines` 用 `select` 非阻塞读 stdout/stderr 拆行 |
| 操作层 | `_ssh_run_cmd` / `_ssh_upload` / `_ssh_download` / `_run_tc` / `_dlog` / `_pkill` / `_proc_exists` | 远端执行命令、scp 上传下载、跑用例（`--gtest_filter`）、抓日志、杀进程 |
| 业务层 | `_run_tc_and_save` / `_run_all_tc` / `_random_run_tc` | 建目录 → `pkill` 清残留 → 起线程抓 dlog → 跑 gtest 并逐行写 `.txt` → 写 `tc_results.json` → 收 dlog 线程 |
| 安装层 | `_install_rpms` | 扫本地 `*.rpm` → scp 到 `/root` → `rpm -ih --force --nodeps` |
| 入口 | `if __name__ == "__main__": _run_all_tc(CWD)` | 换跑法要改代码注释 |

## 二、发现的主要问题（按严重度）

**安全（P0）**
1. `USER/PASSWD/IP` 明文写在源码里 —— 这个 root 口令已随源码外泄，**请立即去设备上改密**。
2. `_exec`/`_ssh_exec` 全部 `shell=True` + 字符串拼接，`--gtest_filter` 里出现 `;` `$()` 就会被远端 shell 执行。

**正确性（P1）**
3. `_ssh_download` 判断“是不是目录”时 `test -d` 的是**硬编码路径** `/root/run_changesource_aging_test.sh`，与传入的 `remote_path` 无关 —— 目录下载判断恒错。
4. `_write_tc_result` 只 append：用例先 FAILED 后 PASSED 会**同时**留在两个列表；且 `open(...,"w")` 直接覆盖，Ctrl+C/断电会把 `tc_results.json` 写成半截 JSON。
5. `bool(int(last_line))`：末行不是纯数字就 `ValueError`；`&& echo 1 || echo 0` 也丢掉了真实退出码（分不清“用例失败”和“ssh 没连上”）。
6. `_ProcLines` 对 text 模式管道 `set_blocking(False)` 后 `pipe.read()`，`BlockingIOError` 被**裸 `except`** 吞掉 → 日志静默丢失。
7. `pkill -9 <name>` 缺 `-x`，会误杀同前缀进程。

**健壮性（P2）**
8. 口令只在 `os.read(pty,1024)` 里判断**一次**，banner 先到就漏提示；发完口令后**不再读 pty**，pty 缓冲写满可让 ssh 卡死；pty fd 从不关闭（fd 泄漏）；口令被 tty 回显打进日志。
9. **完全没有超时**：远端挂死 = 整条老化流水线永久卡住（原脚本最致命的一点）。
10. 一条用例抛异常就终止整批，无汇总；`select` 无 timeout 空转 CPU。
11. 只有 Linux 能跑（`os.openpty`/`bash`/`select` 管道），Windows 直接不可用。

**可维护性（P3）**：`exit`/`iter` 遮蔽内建、`AnyStr`/`cast` 未用、`_exec` 死代码、手写 RLock 打印、无 CLI、用例清单硬编码。

## 三、重构后的交付物

```
c:\ZhaofTools\99_tmp\
├── run_aging.py              一键入口（也支持 python -m plusplayer_aging）
├── tc_list.txt               用例清单（外置，加用例不用改代码）
├── .env.example / .gitignore 配置模板 / 防泄漏
├── selftest.py               离线自检 57 项（假设备、无需真机）
├── README.md                 使用说明（12 节，含故障排查/安全须知/逐条对照表）
└── plusplayer_aging\
    ├── config.py   命令行>环境变量>.env>默认值；口令不进 str/repr
    ├── process.py  每 fd 一个读线程 + 整体 timeout + 超时 kill + 残余半行兜底
    ├── ssh.py      key/pty/askpass/plink 四种认证；argv 直传 + shlex.quote；fd 必关；口令掩码
    ├── runner.py   用例执行/dlog 流式落盘/结果库(原子写+双向去重)/超时/重试/汇总
    ├── rpm.py      逐包安装+汇总（一个包失败不再中断）
    ├── cli.py      argparse 全参数 + --check/--exec/--upload/--download/--dry-run
    └── log.py      logging 统一输出（可选彩色）
```
目录布局、`tc_results.json` 格式与原脚本一致，**原有报表/Jenkins 采集不用改**。

关键行为变化：退出码 `echo __PP_RC__=$?` 精确取回（区分 255 通道故障）；单条用例超时 `--tc-timeout`（默认 1800s）判 `TIMEOUT` 并 `pkill -9 -x` 收尾后继续下一条；默认跑完全套再汇总（`--fail-fast` 可切回），`Ctrl+C` 也会保存已完成结果。

## 四、怎么用

```bash
cp .env.example .env                                   # 填 PP_SSH_HOST，推荐配密钥免密
python run_aging.py --check                            # 连通性自检
python run_aging.py --list                             # 看要跑哪些用例
python run_aging.py                                    # 跑全部（等价原 _run_all_tc）
python run_aging.py --count 15 --seed 1                # 等价原 _random_run_tc(15, CWD)，且可复现
python run_aging.py --filter "*Playtest*" --retries 2  # 过滤 + 失败重试
python run_aging.py --repeat 20                        # 老化：整套重复 20 轮
python run_aging.py --install-rpms --rpm-dir ./rpms    # 跑前先装包
python run_aging.py --exec "uptime"                    # 顺手在设备上执行命令
```
口令模式：`python run_aging.py --password`（交互输入、关 tty 回显、日志掩码）。Windows 无 `ssh` 时可用 PuTTY 的 `plink/pscp`（`--auth plink`）或直接 WSL。详细参数表、认证方式选型、FAQ、逐条改造对照表都在 `README.md`。

## 五、验证结果

```
selftest: exit=0 :: 通过 57 项, 失败 0 项
import_all: OK        (8 个模块全部编译/导入通过, Python 3.14)
cli --help/--list/--dry-run: exit=0     非法 --count: exit=2
deliverables: OK      no_hardcoded_password: OK
```
覆盖了：子进程读流与超时/残余半行、`.env` 解析与配置校验、**口令不进 repr**、抽样与过滤、`shlex` 转义往返、结果库状态翻转与坏文件恢复与原子写、假设备跑用例的**通过/失败/超时三条路径**（含 dlog 落盘、目录结构、meta.json）、汇总退出码、CLI 各分支。

⚠️ 两点必须提醒：① 源码里那个 root 口令请立刻改掉；② 自检过程中有一次因测试自身的隔离缺陷，误用 `.env` 测试残留的 `10.0.0.9` 发起过 ssh 连接（ssh 认证失败、无任何命令执行成功，rc=255），该缺陷已修复（CLI 用例前清空 `PP_*` 环境变量），产生的临时目录也已删除。