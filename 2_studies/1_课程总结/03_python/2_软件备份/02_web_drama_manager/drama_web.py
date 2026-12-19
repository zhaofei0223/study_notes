#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""追剧记录管理器（本地 Web 版）—— 使用说明

仅使用 Python 标准库（http.server + sqlite3 + csv + json），无需第三方依赖。

运行
    python drama_web.py                    # 默认监听 0.0.0.0:8765，并自动打开浏览器
    python drama_web.py --port 9000        # 指定端口（被占用时自动向后顺延并打印提示）
    python drama_web.py --host 127.0.0.1   # 只允许本机访问
    python drama_web.py --no-browser       # 启动时不自动打开浏览器
    python drama_web.py --help             # 查看全部命令行参数

文件构成（前 4 个必须放在同一目录）
    drama_web.py   后端：HTTP 服务 + SQLite 读写 + 静态文件下发（本文件）
    index.html     页面结构：工具栏 / 追剧记录表 / 操作记录表 / 新增修改弹窗
    app.js         前端逻辑：渲染、排序、模糊查询、列宽自适应、请求封装
    style.css      样式：工具栏、表格、弹窗、提示气泡
    drama.db       首次运行自动生成的数据库（与本脚本同目录），备份它即备份全部数据
    使用帮助.md    面向使用者的帮助文档（功能清单、操作步骤、报错对照、FAQ）

功能清单（编号与代码注释中的「功能 N」对应）
    1  新增短剧：名称必填且不可与已有记录重名；观看平台默认「红果短剧」、观看状态默认
       「更新中」、开始/最后观看时间默认当前时间。
    2  修改短剧：单击选中行后点「修改」，或直接双击该行打开弹窗。
    3  删除短剧：选中行后点「删除」，弹出确认框，确认后才删除。
    4  刷新 / 重置：刷新 = 重新读库并恢复默认「最后观看时间升序」，保留查询关键词；
       重置 = 在刷新基础上再清空查询关键词与选中行。
    5  查询：按短剧名称 / 观看平台模糊匹配（LIKE，自动转义 % 与 _），输入后回车即查。
    6  观看状态：更新中 / 已完结；旧库缺列或状态为空时在启动时自动迁移并回填。
    7  统计：工具栏显示「共 N 个短剧（更新中 x 个，已完结 y 个）」，统计跟随当前查询结果。
    8  开始观看时间：仅初次新增时可修改，之后只读（后端也会忽略前端提交的该字段值）。
    9  快捷按钮：「已更新」= 第几季 +1 且最后观看时间置为当前时间；「未更新」= 仅把
       最后观看时间置为当前时间；两者都要点「保存」（或按回车）才写库，Esc 取消。
    10 时间处理：浏览器原生 datetime-local（step=1，精确到秒）+ 内置「当前时间」按钮；
       后端校验开始/最后观看时间必填，且开始时间不得晚于最后观看时间。
    11 排序：点击列头排序，再点切换升/降序；追剧记录默认最后观看时间升序，
       操作记录默认操作时间降序。
    12 操作记录：新增 / 修改 / 删除自动写入 op_log（修改逐项写差异），只保留最新
       OPLOG_KEEP（默认 100）条；点「操作记录」查看，进入后按钮文字变「返回」。
    13 导出：CSV（UTF-8 BOM，Excel 直接打开中文不乱码），列顺序同表格、不含数据库 id，
       跟随当前查询关键词与排序。
    14 界面：字号 12–24 可调并持久化在 config 表（首次启动默认 16）；列宽按内容自动
       适配（非名称列 = 内容宽 + 左右各 2 个空格，名称列吃掉剩余宽度），非名称列可
       拖拽列头右缘临时调宽，刷新/重置/查询后恢复自动适配；表头吸顶、斑马纹、超长省略。
    15 数据安全：所有字段后端二次校验；名称唯一索引兜底；所有读写经 DB_LOCK 串行，
       ThreadingHTTPServer 多线程并发下不会互相踩踏。
    16 网络：默认监听 0.0.0.0，同网段电脑可直接访问，启动时打印全部可用地址。

网络访问
    本机用 http://127.0.0.1:8765/ 访问；同网段其他电脑用 http://<本机IP>:8765/ 访问，
    启动时自动枚举并打印全部可用地址（识别不到时打印 http://<本机IP>:8765/ 占位提示）。
    若只想本机访问：启动时加 --host 127.0.0.1，或把 main() 中 --host 的默认值
    "0.0.0.0" 改为 "127.0.0.1"。
    注意：程序没有登录鉴权，局域网内任何人都能查看和修改数据，
    请勿在不可信网络或公网上开放该端口（Windows 防火墙默认会拦截入站端口）。

接口一览（同源、无鉴权；响应统一为 JSON：成功 {"ok":true,...}，
失败 {"ok":false,"error":"..."} 且状态码为 4xx/5xx）
    GET  /                          index.html（另可访问 /app.js、/style.css）
    GET  /api/list?q=&sort=&order=  短剧列表 + 统计（total/updating/finished/other）
    GET  /api/oplog?sort=&order=    操作记录（items/total/keep）
    GET  /api/config                读取 config 表全部键值（当前仅 font_size）
    POST /api/config                写入 config，请求体如 {"font_size":"16"}
    GET  /api/export?q=&sort=&order=导出 CSV（UTF-8 BOM，带下载文件名）
    POST /api/add                   新增，请求体见 DRAMA_FIELDS
    POST /api/update                修改，请求体同上并附带 id
    POST /api/delete                删除，请求体 {"id":123}
    排序参数：sort 取列 key，order 取 asc/desc；非法值自动回退默认排序。

数据表结构
    drama(id, name UNIQUE, season, platform, start_time, last_time, status)
    op_log(id, op_time, op_info)               上限 OPLOG_KEEP 条
    config(key PRIMARY KEY, value)             目前使用 key='font_size'

与桌面版（Tkinter）的差异
    - 浏览器窗口大小位置由浏览器自身管理，网页无法读写；改为在 config 表中持久化
      工具栏字号（换浏览器/重开均生效）。列宽始终自动适配，手动拖拽的结果只在本次
      浏览期间有效，不写库。
    - 时间选择用浏览器原生 datetime-local（step=1，精确到秒），并内置「当前时间」按钮；
      其显示格式（12/24 小时、日期顺序）由浏览器/系统区域设置决定，存储与导出始终为
      "YYYY-MM-DD HH:MM:SS"。
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import socket
import sqlite3
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))   # 脚本所在目录（静态文件与数据库都放这里）
DB_PATH = os.path.join(BASE_DIR, "drama.db")            # SQLite 数据库文件路径，可在测试中改写

# 允许下发的静态文件白名单：URL 路径 -> (磁盘文件名, Content-Type)。
# 只按固定文件名读取，不做路径拼接，因此不存在目录穿越风险。
STATIC_FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}

STATUS_VALUES = ("更新中", "已完结")   # 观看状态允许的取值（校验、统计均以此为准）
DEFAULT_STATUS = "更新中"             # 新增 / 旧数据回填时的默认观看状态
DEFAULT_PLATFORM = "红果短剧"         # 新增 / 旧数据回填时的默认观看平台
DEFAULT_FONT_SIZE = "16"              # 首次建库写入 config 的默认字号（与前端 app.js 一致）
OPLOG_KEEP = 100                      # 操作记录最多保留的条数（超出自动删最旧）
DB_LOCK = threading.RLock()           # SQLite 写串行锁：多线程服务下避免互相踩踏

# 短剧表字段顺序（同时决定 CSV 列顺序、差异比较顺序与 INSERT/UPDATE 的参数顺序）
DRAMA_FIELDS = (
    ("name", "短剧名称"),
    ("season", "第几季"),
    ("platform", "观看平台"),
    ("start_time", "开始观看时间"),
    ("last_time", "最后观看时间"),
    ("status", "观看状态"),
)
DRAMA_SORTABLE = {key for key, _ in DRAMA_FIELDS}   # 允许作为 sort 参数的列（白名单防注入）
CSV_HEADERS = [label for _, label in DRAMA_FIELDS]  # CSV 首行的中文列标题

# 可接受的时间输入格式（前端 datetime-local 用 T 分隔，手工/旧数据可能是空格分隔）
TIME_FORMATS = (
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%d %H:%M",
    "%Y-%m-%dT%H:%M",
    "%Y-%m-%d",
)


# --------------------------------------------------------------------------
# 数据库
# --------------------------------------------------------------------------
def connect() -> sqlite3.Connection:
    """打开数据库连接；row_factory=Row 使查询结果可按列名取值。"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """建表 + 旧库迁移 + 写入默认配置（幂等，每次启动都会调用）。

    - drama：缺 season / status 列时自动 ALTER 补列，空状态、空平台、非法季数回填
      默认值；建 name 唯一索引（功能 1 的重名拦截最终由它兜底）。
    - op_log：操作记录表 + 按时间倒序的索引（功能 12）。
    - config：键值配置表，首次写入 font_size（功能 14）。
    """
    with DB_LOCK, connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS drama (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT    NOT NULL UNIQUE,
                season     INTEGER NOT NULL DEFAULT 1,
                platform   TEXT    NOT NULL DEFAULT '红果短剧',
                start_time TEXT    NOT NULL DEFAULT '',
                last_time  TEXT    NOT NULL DEFAULT '',
                status     TEXT    NOT NULL DEFAULT '更新中'
            )
            """
        )
        cols = {row["name"] for row in conn.execute("PRAGMA table_info(drama)")}
        if "status" not in cols:
            # 旧库无状态列：补列（功能 6 的旧数据自动迁移）
            conn.execute(
                "ALTER TABLE drama ADD COLUMN status TEXT NOT NULL DEFAULT '更新中'"
            )
        if "season" not in cols:
            # 更早的库无季数列：同样补列，默认第 1 季
            conn.execute(
                "ALTER TABLE drama ADD COLUMN season INTEGER NOT NULL DEFAULT 1"
            )

        # 空值回填（旧数据的空状态/空平台/异常季数在启动时自动纠正）
        conn.execute(
            "UPDATE drama SET status=? WHERE status IS NULL OR TRIM(status)=''",
            (DEFAULT_STATUS,),
        )
        conn.execute(
            "UPDATE drama SET platform=? WHERE platform IS NULL OR TRIM(platform)=''",
            (DEFAULT_PLATFORM,),
        )
        conn.execute("UPDATE drama SET season=1 WHERE season IS NULL OR season<1")

        # 名称唯一索引：新增/改名重名时由 sqlite 抛 IntegrityError，接口返回友好提示
        try:
            conn.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_drama_name ON drama(name)"
            )
        except sqlite3.IntegrityError:
            print("[警告] 库中已有同名短剧，名称唯一索引未能建立，请先修正重名记录。")

        # 操作记录表（功能 12）：只存时间 + 文本，不参与业务查询
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS op_log (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                op_time TEXT    NOT NULL,
                op_info TEXT    NOT NULL
            )
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_oplog_time ON op_log(op_time DESC, id DESC)"
        )
        # 键值配置表（功能 14）：目前仅使用 font_size，后续可平滑扩展其他偏好项
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS config (
                key   TEXT PRIMARY KEY,
                value TEXT NOT NULL DEFAULT ''
            )
            """
        )
        # 首次建库写入默认字号（已有设置不覆盖）
        conn.execute(
            "INSERT OR IGNORE INTO config(key, value) VALUES('font_size', ?)",
            (DEFAULT_FONT_SIZE,),
        )
        conn.commit()


def now_str() -> str:
    """当前时间字符串 'YYYY-MM-DD HH:MM:SS'（数据库与操作记录统一用该格式）。"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def norm_time(value) -> str | None:
    """把前端时间字符串规范成 'YYYY-MM-DD HH:MM:SS'。

    返回值：规范化后的时间；空值 -> ""（表示未填写）；无法解析 -> None（表示非法，
    调用方据此给出错误提示。缺秒的输入自动补 :00，见 TIME_FORMATS）。
    """
    text = str(value or "").strip()
    if not text:
        return ""
    for fmt in TIME_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
    return None


def add_log(conn: sqlite3.Connection, info: str) -> None:
    """在给定连接上追加一条操作记录，并只保留最新 OPLOG_KEEP 条。

    不自行 commit：与业务写操作共用同一事务，保证「改数据」和「记日志」同时生效。
    """
    conn.execute(
        "INSERT INTO op_log(op_time, op_info) VALUES(?,?)", (now_str(), info)
    )
    conn.execute(
        "DELETE FROM op_log WHERE id NOT IN "
        "(SELECT id FROM op_log ORDER BY id DESC LIMIT ?)",
        (OPLOG_KEEP,),
    )


def diff_text(old: sqlite3.Row, new: dict) -> str:
    """逐字段比较新旧记录，生成差异描述，如：第几季 由 1 改为 2；观看状态 由 空 改为 已完结。

    无差异时返回空串（调用方据此决定是否写操作记录）。
    """
    parts = []
    for key, label in DRAMA_FIELDS:
        old_val = "" if old[key] is None else str(old[key])
        new_val = "" if new[key] is None else str(new[key])
        if old_val != new_val:
            parts.append(
                "%s 由 %s 改为 %s"
                % (label, old_val if old_val else "空", new_val if new_val else "空")
            )
    return "；".join(parts)


def build_payload(body: dict, existing: sqlite3.Row | None = None):
    """校验并规范化请求体，返回 (record, error)；error 非空时 record 为 None。

    参数 existing：None 表示新增；传入数据库原行表示修改（见下）。
    字段校验规则（功能 1 / 8 / 10）：
        name        必填，去空格后不能为空（是否重名由名称唯一索引兜底）
        season      必须是大于等于 1 的整数
        platform    留空时回填 DEFAULT_PLATFORM
        start_time  必须能解析且非空；修改时沿用库中原值，忽略前端提交
        last_time   必须能解析且非空
        status      只能是 STATUS_VALUES 之一，留空时回填 DEFAULT_STATUS
        两时间比较：开始观看时间不得晚于最后观看时间（字符串同格式可直接比较）
    """
    name = str(body.get("name") or "").strip()
    if not name:
        return None, "短剧名称不能为空"
    try:
        season = int(body.get("season", 1))
    except (TypeError, ValueError):
        return None, "第几季必须是整数"
    if season < 1:
        return None, "第几季必须是大于等于 1 的整数"
    platform = str(body.get("platform") or "").strip() or DEFAULT_PLATFORM
    start_time = norm_time(body.get("start_time"))
    last_time = norm_time(body.get("last_time"))
    if start_time is None:
        return None, "开始观看时间格式不正确（应为 年-月-日 时:分:秒）"
    if last_time is None:
        return None, "最后观看时间格式不正确（应为 年-月-日 时:分:秒）"
    status = str(body.get("status") or "").strip() or DEFAULT_STATUS
    if status not in STATUS_VALUES:
        return None, "观看状态只能是：更新中 / 已完结"
    if not last_time:
        return None, "请选择最后观看时间"

    record = {
        "name": name,
        "season": season,
        "platform": platform,
        "start_time": start_time,
        "last_time": last_time,
        "status": status,
    }
    if existing is not None and (existing["start_time"] or ""):
        # 功能 8：开始观看时间仅初次新增时可修改，之后一律以库中原值为准。
        # 例外：旧库里该字段本就为空的记录，允许在修改时补填一次（否则永远无法保存）。
        record["start_time"] = existing["start_time"]
    if not record["start_time"]:
        return None, "请选择开始观看时间"
    if record["start_time"] > record["last_time"]:
        return None, "开始观看时间不能晚于最后观看时间"
    return record, None


def like_param(keyword: str) -> str:
    """把关键词转成 LIKE 的匹配模式，并转义 \\ % _，避免关键词被当成通配符。"""
    escaped = keyword.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return "%" + escaped + "%"


def order_clause(sort: str, order: str, allowed: set, default: str) -> str:
    """拼 ORDER BY 子句；sort 只接受 allowed 白名单中的列名，order 只认 asc/desc。

    末尾追加 `id 同方向` 作为同值时的稳定次序，避免翻页/刷新时行序跳动。
    """
    col = sort if sort in allowed else default
    direction = "DESC" if str(order).lower() in ("desc", "descending", "-") else "ASC"
    return "%s %s, id %s" % (col, direction, direction)


def query_dramas(keyword: str, sort: str, order: str) -> list[dict]:
    """按关键词（名称/平台模糊匹配）查询短剧列表，keyword 为空表示查全部。"""
    sql = "SELECT * FROM drama"
    args: list = []
    keyword = (keyword or "").strip()
    if keyword:
        sql += " WHERE (name LIKE ? ESCAPE '\\' OR platform LIKE ? ESCAPE '\\')"
        pattern = like_param(keyword)
        args += [pattern, pattern]
    sql += " ORDER BY " + order_clause(sort, order, DRAMA_SORTABLE, "last_time")
    with DB_LOCK, connect() as conn:
        return [dict(row) for row in conn.execute(sql, args)]


def query_oplog(sort: str, order: str) -> list[dict]:
    """查询操作记录（功能 12），默认按操作时间降序，最多返回 OPLOG_KEEP 条。"""
    sql = "SELECT id, op_time, op_info FROM op_log ORDER BY " + order_clause(
        sort, order, {"op_time", "op_info"}, "op_time"
    )
    with DB_LOCK, connect() as conn:
        return [dict(row) for row in conn.execute(sql)]


def stats_of(items: list[dict]) -> dict:
    """按观看状态汇总数量（功能 7）。

    other 用于兜住历史遗留的非法状态值，保证 total = updating + finished + other。
    """
    updating = sum(1 for it in items if it.get("status") == STATUS_VALUES[0])   # 更新中
    finished = sum(1 for it in items if it.get("status") == STATUS_VALUES[1])   # 已完结
    return {
        "total": len(items),
        "updating": updating,
        "finished": finished,
        "other": len(items) - updating - finished,
    }


def build_csv(items: list[dict]) -> bytes:
    """生成 UTF-8 BOM 的 CSV 字节串（功能 13）。

    首行为中文列标题，列顺序同 DRAMA_FIELDS，不含数据库自增 id；
    带 BOM 是为了让 Excel 直接双击打开时中文不乱码。
    """
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\r\n")
    writer.writerow(CSV_HEADERS)
    for item in items:
        writer.writerow([item.get(key, "") for key, _ in DRAMA_FIELDS])
    return buf.getvalue().encode("utf-8-sig")


# --------------------------------------------------------------------------
# HTTP 处理
# --------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    """HTTP 路由与业务处理：GET 走查询/导出/配置读取，POST 走增删改与配置写入。

    所有数据库访问都在 DB_LOCK 内完成；响应统一为 JSON（静态文件除外），
    错误统一为 {"ok": false, "error": "..."} 加 4xx/5xx 状态码。
    """

    server_version = "DramaWeb/1.0"        # 响应头 Server 字段
    protocol_version = "HTTP/1.1"          # 配合 Content-Length 使用长连接

    # ---------------- 基础工具 ----------------
    def log_message(self, fmt, *args):
        """覆盖 BaseHTTPRequestHandler 的默认实现：不打印逐请求访问日志（保持控制台干净）。"""
        pass

    def _send_bytes(self, data: bytes, content_type: str, extra=None, status=200):
        """发送二进制响应体；extra 为附加响应头；客户端提前断开时静默忽略。"""
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")   # 改完前端文件刷新即生效
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        try:
            self.wfile.write(data)
        except (ConnectionAbortedError, BrokenPipeError):
            pass

    def _send_json(self, payload, status=200):
        """把 dict 序列化为 UTF-8 JSON 发送（中文不转义，便于排查问题）。"""
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self._send_bytes(data, "application/json; charset=utf-8", status=status)

    def _send_static(self, path: str):
        """按 STATIC_FILES 白名单下发前端文件；文件缺失时返回可读的 404 提示。"""
        entry = STATIC_FILES.get(path)
        if not entry:
            return self._send_json({"ok": False, "error": "未找到页面"}, 404)
        filename, content_type = entry
        full = os.path.join(BASE_DIR, filename)  # 仅白名单固定文件名，无路径穿越风险
        try:
            with open(full, "rb") as fh:
                data = fh.read()
        except OSError:
            return self._send_json(
                {"ok": False, "error": "缺少文件 %s，请与 drama_web.py 放在同一目录" % filename},
                404,
            )
        self._send_bytes(data, content_type)

    def _read_json(self) -> dict:
        """读取请求体 JSON；无体、超限（1MB）、非 JSON 或非对象时统一返回 {}。"""
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0:
            return {}
        raw = self.rfile.read(min(length, 1024 * 1024))
        try:
            loaded = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return {}
        return loaded if isinstance(loaded, dict) else {}

    @staticmethod
    def _param(qs: dict, key: str, default: str = "") -> str:
        """取查询字符串参数的第一个值，缺省时返回 default。"""
        values = qs.get(key)
        return values[0] if values else default

    # ---------------- 路由 ----------------
    def do_GET(self):  # noqa: N802
        """GET 路由：静态页面、/api/list、/api/oplog、/api/config、/api/export。"""
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)
        try:
            if path in STATIC_FILES:                       # 首页与前端静态文件
                return self._send_static(path)
            if path == "/api/list":                        # 列表 + 统计（功能 5 / 7 / 11）
                items = query_dramas(
                    self._param(qs, "q"),
                    self._param(qs, "sort", "last_time"),
                    self._param(qs, "order", "asc"),
                )
                payload = {"ok": True, "items": items}
                payload.update(stats_of(items))
                return self._send_json(payload)
            if path == "/api/oplog":                       # 操作记录（功能 12）
                items = query_oplog(
                    self._param(qs, "sort", "op_time"),
                    self._param(qs, "order", "desc"),
                )
                return self._send_json(
                    {"ok": True, "items": items, "total": len(items), "keep": OPLOG_KEEP}
                )
            if path == "/api/config":                      # 读取偏好设置（功能 14）
                with DB_LOCK, connect() as conn:
                    values = {
                        row["key"]: row["value"]
                        for row in conn.execute("SELECT key, value FROM config")
                    }
                return self._send_json({"ok": True, "values": values})
            if path == "/api/export":                      # 导出 CSV，跟随当前查询与排序（功能 13）
                items = query_dramas(
                    self._param(qs, "q"),
                    self._param(qs, "sort", "last_time"),
                    self._param(qs, "order", "asc"),
                )
                data = build_csv(items)
                filename = "追剧记录_%s.csv" % datetime.now().strftime("%Y%m%d_%H%M%S")
                # RFC 5987 的 filename* 写法，保证中文文件名在各浏览器都不乱码
                disposition = "attachment; filename*=UTF-8''%s" % quote(filename)
                return self._send_bytes(
                    data,
                    "text/csv; charset=utf-8",
                    {"Content-Disposition": disposition},
                )
            return self._send_json({"ok": False, "error": "未知接口：%s" % path}, 404)
        except sqlite3.Error as exc:
            return self._send_json({"ok": False, "error": "数据库错误：%s" % exc}, 500)

    def do_POST(self):  # noqa: N802
        """POST 路由：/api/add、/api/update、/api/delete、/api/config。

        统一把 sqlite 异常翻译成友好提示：唯一索引冲突 -> 409 名称已存在。
        """
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()
        try:
            if path == "/api/add":
                return self._add(body)
            if path == "/api/update":
                return self._update(body)
            if path == "/api/delete":
                return self._delete(body)
            if path == "/api/config":
                return self._set_config(body)
            return self._send_json({"ok": False, "error": "未知接口：%s" % path}, 404)
        except sqlite3.IntegrityError:
            return self._send_json({"ok": False, "error": "短剧名称已存在，请更换名称"}, 409)
        except sqlite3.Error as exc:
            return self._send_json({"ok": False, "error": "数据库错误：%s" % exc}, 500)

    # ---------------- 业务接口 ----------------
    def _add(self, body: dict):
        """新增短剧（功能 1）：校验通过后插入一行，并写一条完整信息的操作记录。

        成功后返回新行 id，前端据此选中新记录。
        """
        record, error = build_payload(body)
        if error:
            return self._send_json({"ok": False, "error": error}, 400)
        with DB_LOCK, connect() as conn:
            cur = conn.execute(
                "INSERT INTO drama(name, season, platform, start_time, last_time, status) "
                "VALUES(?,?,?,?,?,?)",
                tuple(record[key] for key, _ in DRAMA_FIELDS),   # 顺序与 DRAMA_FIELDS 一致
            )
            add_log(
                conn,
                "新增短剧《%s》：第几季 %s，观看平台 %s，开始观看时间 %s，"
                "最后观看时间 %s，观看状态 %s"
                % (
                    record["name"],
                    record["season"],
                    record["platform"],
                    record["start_time"],
                    record["last_time"],
                    record["status"],
                ),
            )
            conn.commit()
            new_id = cur.lastrowid
        return self._send_json({"ok": True, "id": new_id})

    def _update(self, body: dict):
        """修改短剧（功能 2 / 8）：先取原行做差异比较，开始观看时间以库中原值为准。

        返回 changes（差异文本），无变化时为空串且不会写操作记录。
        """
        try:
            row_id = int(body.get("id"))
        except (TypeError, ValueError):
            return self._send_json({"ok": False, "error": "缺少有效的记录 id"}, 400)
        with DB_LOCK, connect() as conn:
            existing = conn.execute(
                "SELECT * FROM drama WHERE id=?", (row_id,)
            ).fetchone()
            if existing is None:
                return self._send_json({"ok": False, "error": "记录不存在或已被删除"}, 404)
            record, error = build_payload(body, existing)
            if error:
                return self._send_json({"ok": False, "error": error}, 400)
            changes = diff_text(existing, record)      # 功能 12：逐项差异写入操作记录
            conn.execute(
                "UPDATE drama SET name=?, season=?, platform=?, start_time=?, last_time=?, "
                "status=? WHERE id=?",
                tuple(record[key] for key, _ in DRAMA_FIELDS) + (row_id,),
            )
            if changes:
                add_log(conn, "修改短剧《%s》：%s" % (record["name"], changes))
            conn.commit()
        return self._send_json({"ok": True, "changes": changes})

    def _delete(self, body: dict):
        """删除短剧（功能 3）：确认记录存在后删除，并把被删记录的关键信息写入操作记录。"""
        try:
            row_id = int(body.get("id"))
        except (TypeError, ValueError):
            return self._send_json({"ok": False, "error": "缺少有效的记录 id"}, 400)
        with DB_LOCK, connect() as conn:
            existing = conn.execute(
                "SELECT * FROM drama WHERE id=?", (row_id,)
            ).fetchone()
            if existing is None:
                return self._send_json({"ok": False, "error": "记录不存在或已被删除"}, 404)
            conn.execute("DELETE FROM drama WHERE id=?", (row_id,))
            add_log(
                conn,
                "删除短剧《%s》：第几季 %s，观看平台 %s，观看状态 %s"
                % (
                    existing["name"],
                    existing["season"],
                    existing["platform"],
                    existing["status"],
                ),
            )
            conn.commit()
        return self._send_json({"ok": True})

    def _set_config(self, body: dict):
        """写入配置项（功能 14）：请求体是 {键: 值} 字典，存在则更新、不存在则插入。

        目前只用到 font_size（由前端在切换字号时提交），值统一按字符串存储。
        """
        with DB_LOCK, connect() as conn:
            for key, value in body.items():
                conn.execute(
                    "INSERT INTO config(key, value) VALUES(?,?) "
                    "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                    (str(key), str(value)),
                )
            conn.commit()
        return self._send_json({"ok": True})


# --------------------------------------------------------------------------
# 启动
# --------------------------------------------------------------------------
def lan_addresses() -> list[str]:
    """枚举本机可被同网段访问的 IPv4 地址（去重、排除 127.* 回环地址）。

    两种途径互补：UDP connect 取默认出口网卡地址（不会真正发包），
    getaddrinfo(主机名) 补齐多网卡场景；都失败时返回空列表，由调用方打印占位提示。
    """
    ips: list[str] = []
    try:  # 默认出口网卡地址（UDP connect 不会真正发包）
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("8.8.8.8", 80))
            ips.append(probe.getsockname()[0])
    except OSError:
        pass
    try:  # 主机名解析，覆盖多网卡场景
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip not in ips:
                ips.append(ip)
    except OSError:
        pass
    return [ip for ip in ips if ip and not ip.startswith("127.")]


def _port_busy(host: str, port: int) -> bool:
    """能否 TCP 连上该端口：连上说明已有进程在监听该端口。

    Windows 上 SO_REUSEADDR 允许多个进程绑定同一端口（后绑定者抢走连接），
    所以只靠 bind 探测检测不出「另一个实例已经在跑」，必须再加一次连接探测。
    """
    target = "127.0.0.1" if host in ("0.0.0.0", "::", "") else host
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            probe.settimeout(0.25)
            return probe.connect_ex((target, port)) == 0
    except OSError:
        return False


def find_available_port(start_port: int, host: str = "0.0.0.0", tries: int = 50) -> int:
    """从 start_port 起依次探测可用端口，最多尝试 tries 个，全被占用则抛 OSError。

    两道检测：先 TCP 连接探测（发现已在监听的进程，避免两个实例抢同一端口），
    再 bind 探测（发现其它方式占用该端口的程序）。
    """
    for offset in range(tries):
        port = start_port + offset
        if _port_busy(host, port):
            continue
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                probe.bind((host, port))
            except OSError:
                continue
        return port
    raise OSError("端口 %d 起连续 %d 个都被占用" % (start_port, tries))


def main() -> int:
    """解析命令行参数 -> 初始化数据库 -> 选择可用端口 -> 启动服务并打印访问地址。

    返回值即进程退出码：正常停止返回 0，端口全部被占用返回 1。
    """
    parser = argparse.ArgumentParser(description="追剧记录管理器（本地 Web 版）")
    parser.add_argument("--port", type=int, default=8765, help="监听端口，默认 8765")
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help='监听地址，默认 0.0.0.0（同网段可访问）；只想本机访问填 "127.0.0.1"',
    )
    parser.add_argument("--no-browser", action="store_true", help="启动时不自动打开浏览器")
    args = parser.parse_args()

    init_db()
    print("数据库：%s" % DB_PATH)
    try:
        port = find_available_port(args.port, args.host)
    except OSError as exc:
        print("[错误] %s" % exc)
        return 1

    server = ThreadingHTTPServer((args.host, port), Handler)
    url = "http://127.0.0.1:%d/" % port          # 自动打开浏览器时始终用本机地址
    print("追剧记录管理器已启动，可用以下地址访问：")
    print("  本机访问：     %s" % url)
    if args.host in ("0.0.0.0", "::", ""):        # 功能 16：监听全部网卡时列出局域网地址
        addresses = lan_addresses()
        if addresses:
            for index, ip in enumerate(addresses):
                tag = "（默认出口网卡）" if index == 0 else ""
                print("  局域网访问：   http://%s:%d/%s" % (ip, port, tag))
            print("  （同网段其他电脑用上面地址即可打开；打不开时请在防火墙放行端口 %d）" % port)
        else:
            print("  局域网访问：   http://<本机IP>:%d/  （未能自动识别本机 IP）" % port)
        print('  仅本机访问：   把 main() 里的默认监听地址 "0.0.0.0" 改为 "127.0.0.1"，'
              "或启动时加 --host 127.0.0.1")
    else:
        print("  监听地址：     %s（仅该地址可访问）" % args.host)
    if port != args.port:
        print("  （端口 %d 被占用，已改用 %d）" % (args.port, port))
    print("按 Ctrl+C 停止服务")
    if not args.no_browser:
        # 延迟 0.6 秒打开浏览器，确保服务已开始监听，首次访问不会连不上
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        server.server_close()                  # 释放端口，便于立即重启
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
