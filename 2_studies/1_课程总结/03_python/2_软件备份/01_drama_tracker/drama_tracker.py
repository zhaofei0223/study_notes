# -*- coding: utf-8 -*-
"""追剧记录管理器

功能：
1. 表格记录追剧记录（短剧名称/第几季/观看平台/开始观看时间/最后观看时间/观看状态）
2. 数据存储到本地 SQLite 数据库（drama.db，与脚本同目录）
3. 点击列头排序（再次点击切换升/降序），打开时默认按"最后观看时间"升序；
   点击「刷新/重置」按钮重新加载数据并恢复该默认排序
4. 新增/修改弹出独立窗口（双击表格行也可直接修改）；删除带确认；弹窗底部提供快捷按钮：
   「已更新」= 第几季自动加 1 且最后观看时间改为当前时间；
   「未更新」= 仅把最后观看时间改为当前时间（点保存后才入库）；
   弹窗内回车=保存/确定，Esc=取消
5. 刷新按钮后同一行放置查询框（输入后回车即查询），支持按名称/平台模糊查询；
   工具栏右侧（字号区前面）显示"共 N 个短剧（更新中 X 个，已完结 Y 个）"及当前查询关键词，
   统计数量跟随查询结果，旧数据的空状态启动时自动回填
6. 观看状态为下拉选择（更新中/已完结，默认更新中），旧数据自动迁移
7. 观看平台为自由输入框，默认"红果短剧"
8. 开始观看时间仅在初次新增时可修改，之后只读
9. 记录并恢复：窗口大小位置、字体大小（表格列宽为自动适配，无需记忆）
   （工具栏字号下拉框实时调整）
10. 时间通过弹出选择框选择，精确到年月日时分秒；
    选择框内置"当前时间"按钮，一键填入当前系统时间后可再微调
11. 表格横线竖线全部绘制显示，各列内容按配置对齐（短剧名称左对齐，其余居中）；行底色斑马纹，选中行高亮；
    单元格文字过长自动截断并显示省略号
12. 短剧名称唯一（弹窗内校验 + 数据库唯一索引兜底）
13. 第几季/观看平台/开始观看时间/最后观看时间/状态 列宽按内容自动适配，内容左右各留 2 个空格宽度；短剧名称列宽 = 画布剩余宽度，随窗口拉伸/压缩自动伸缩，右侧各列始终贴表格右边缘对齐（窗口过窄时名称列保最小宽并横向滚动）；非名称列边界拖拽调宽时显示左右箭头光标提示；表格支持滚轮与横竖滚动条；
    数字微调框（第几季/时间各字段）为经典样式，上下箭头均分控件高度
14. 仅使用 Python 标准库（tkinter + sqlite3），无需安装第三方依赖
15. 新增/修改/删除自动写入操作记录（op_log 表：操作时间+操作信息），修改记录逐项写明差异
    （如"修改短剧《X》：第几季 由 1 改为 2"），仅保留最新 100 条；默认按操作时间降序，
    点列头可切换排序；工具栏「操作记录」按钮切换页面，页内按钮变「返回」切回追剧记录
16. 工具栏「导出」按钮把当前显示的追剧记录（跟随查询过滤与排序）导出为 CSV 文件
    （UTF-8-BOM 编码，Excel 直接打开中文不乱码；首行为列标题，不含数据库 id）
"""
import os        # 路径处理：获取脚本所在目录，拼接数据库文件路径
import re        # 正则表达式：解析恢复的窗口几何字符串"宽x高+X+Y"
import csv       # CSV 写入：导出追剧记录为 .csv 文件
import sqlite3   # SQLite 数据库驱动：持久化追剧记录与应用配置
import calendar  # 日历工具：monthrange 查某年某月天数，修正非法日期（如2月30日）
import datetime  # 日期时间类型：时间选择框取值/格式化/合法性校验
import traceback # 堆栈信息：弹窗创建失败时输出完整错误堆栈便于排查
import tkinter as tk          # GUI 框架主模块：窗口/画布/变量等基础控件
import tkinter.font as tkfont # 字体模块：创建表格正文字体和表头加粗字体并动态调字号
from tkinter import ttk, messagebox, filedialog  # ttk: 主题化控件(按钮/输入框/下拉框)；messagebox: 提示/确认/错误弹窗；filedialog: 导出 CSV 的保存路径选择框

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # 脚本所在目录
DB_PATH = os.path.join(BASE_DIR, 'drama.db')           # SQLite 数据库文件路径
TIME_FMT = '%Y-%m-%d %H:%M:%S'                          # 时间显示/存储格式
DEFAULT_PLATFORM = '红果短剧'                            # 观看平台默认值
FONT_SIZES = (12, 13, 14, 16, 18, 20)                   # 工具栏字号下拉框可选项

# 列定义: key(数据库字段/排序键) / title(表头标题) / width(默认宽度像素) / anchor(对齐: w=左, center=中)
COLS = [
    dict(key='name',       title='短剧名称',     width=200, anchor='w'),       # 第1列：短剧名称，左对齐
    dict(key='season',     title='第几季',       width=80,  anchor='center'),  # 第2列：季数，居中
    dict(key='platform',   title='观看平台',     width=120, anchor='center'),  # 第3列：观看平台，居中
    dict(key='start_time', title='开始观看时间', width=160, anchor='center'),  # 第4列：开始观看时间，居中
    dict(key='last_time',  title='最后观看时间', width=160, anchor='center'),  # 第5列：最后观看时间，居中（默认排序列）
    dict(key='status',     title='状态',         width=90,  anchor='center'),  # 第6列：观看状态（更新中/已完结），居中
]
SORT_SQL = {c['key']: c['key'] for c in COLS}  # 排序字段白名单（列key->合法列名），ORDER BY 拼接前校验，防 SQL 注入

# 操作记录页列定义：操作时间居中，操作信息为伸缩列（占满剩余宽度，左对齐）
OP_COLS = [
    dict(key='op_time', title='操作时间', width=160, anchor='center'),  # 第1列：操作时间，居中
    dict(key='op_info', title='操作信息', width=500, anchor='w'),       # 第2列：操作信息，左对齐随窗伸缩
]
OP_SORT = ('op_time', 'op_info')  # 操作记录排序字段白名单，防 SQL 注入
OP_KEEP = 100  # 操作记录仅保留的最新条数，超出自动删除最旧记录


# ---------------------------------------------------------------- 数据库
def db_init():
    """初始化数据库：建表（dramas/app_config/op_log）/补列/迁移旧值/建唯一索引，程序启动时调用一次"""
    con = sqlite3.connect(DB_PATH)  # 连接 drama.db（文件不存在则自动创建）
    # 建追剧记录主表 dramas（已存在则跳过）
    con.execute("""
        CREATE TABLE IF NOT EXISTS dramas (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,  -- 自增主键
            name       TEXT NOT NULL,                      -- 短剧名称（非空）
            season     INTEGER DEFAULT 1,                  -- 第几季，默认第 1 季
            platform   TEXT DEFAULT '红果短剧',             -- 观看平台，默认红果短剧
            start_time TEXT,                               -- 开始观看时间
            last_time  TEXT,                               -- 最后观看时间
            status     TEXT DEFAULT '更新中'                -- 观看状态，默认更新中
        )""")
    # 建键值配置表 app_config：持久化窗口几何/字号等配置（列宽自动适配，无需持久化）
    con.execute("CREATE TABLE IF NOT EXISTS app_config (k TEXT PRIMARY KEY, v TEXT)")
    # 建操作记录表 op_log：新增/修改/删除短剧时自动写入，供"操作记录"页查看
    con.execute("""
        CREATE TABLE IF NOT EXISTS op_log (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,  -- 自增主键
            op_time TEXT NOT NULL,                      -- 操作时间
            op_info TEXT NOT NULL                       -- 操作信息
        )""")
    # 状态列(已完结/更新中)：老库补列
    try:
        # 老版本库无 status 列时补上，已有记录自动填默认值「更新中」
        con.execute("ALTER TABLE dramas ADD COLUMN status TEXT DEFAULT '更新中'")
    except sqlite3.OperationalError:
        pass  # 列已存在（新库建表时已含 status），属正常情况，忽略
    try:
        # 旧值「完结」迁移为「已完结」；空状态回填默认值，保证统计不遗漏
        con.execute("UPDATE dramas SET status='已完结' WHERE status='完结'")  # 旧版状态值统一改为「已完结」
        con.execute("UPDATE dramas SET status='更新中' WHERE status IS NULL OR status=''")  # 空状态回填「更新中」，确保统计完整
    except sqlite3.Error:
        pass  # 迁移失败不阻塞程序启动
    # 名称唯一约束兜底（若库中已有重复数据则建索引失败，由程序层校验保证）
    try:
        # 数据库层面建唯一索引，防止名称重复插入
        con.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_dramas_name ON dramas(name)")
    except sqlite3.Error:
        pass  # 库中已有重复数据时索引创建失败，仅靠弹窗校验兜底
    con.commit()  # 提交以上所有建表/迁移/索引变更
    con.close()   # 关闭连接，释放数据库句柄


def get_config(key, default=None):
    """读取应用配置（app_config 表中 k 对应的 v），无值时返回 default"""
    try:
        con = sqlite3.connect(DB_PATH)  # 打开数据库连接
        # 按键查配置值（参数化查询防注入），只取一行
        row = con.execute("SELECT v FROM app_config WHERE k=?", (key,)).fetchone()
        con.close()  # 用完即关，避免长期占用连接
        return row[0] if row else default  # 查到返回值，否则返回默认值
    except sqlite3.Error:
        return default  # 数据库异常（如表不存在）时也返回默认值，不阻塞启动


def set_config(key, value):
    """写入/更新应用配置（app_config 表中 k -> v），如窗口几何、字号"""
    con = sqlite3.connect(DB_PATH)  # 打开数据库连接
    # INSERT ... ON CONFLICT：键已存在则更新，不存在则插入（upsert 语义）
    con.execute(
        "INSERT INTO app_config(k, v) VALUES(?, ?) "
        "ON CONFLICT(k) DO UPDATE SET v=excluded.v",
        (key, str(value)))  # 值统一转字符串存储
    con.commit()  # 提交写入
    con.close()   # 关闭连接


def log_op(info):
    """写入一条操作记录（op_log 表）并裁剪为最新 OP_KEEP 条；失败静默，不影响主操作"""
    try:
        con = sqlite3.connect(DB_PATH)  # 打开数据库连接
        con.execute("INSERT INTO op_log(op_time, op_info) VALUES(?,?)",
                    (datetime.datetime.now().strftime(TIME_FMT), info))  # 时间统一格式化
        # 只保留最新 OP_KEEP 条：id 自增即时间序，删除编号不在最新 100 个之内的记录
        con.execute(
            "DELETE FROM op_log WHERE id NOT IN "
            "(SELECT id FROM op_log ORDER BY id DESC LIMIT ?)", (OP_KEEP,))
        con.commit()  # 提交日志写入
        con.close()   # 关闭连接
    except sqlite3.Error:
        pass  # 日志写入失败不阻塞增删改主流程


# 修改差异对比用：弹窗 values 下标 -> (表格行 row 下标, 中文标签)；row 首列为 id 故整体偏移 1；
# 开始观看时间不可改（values 下标 3 / row 下标 4），不在对比之列
EDIT_FIELDS = ((0, 1, '短剧名称'), (1, 2, '第几季'), (2, 3, '观看平台'),
               (4, 5, '最后观看时间'), (5, 6, '状态'))


def describe_changes(row, values):
    """对比修改前表格行 row 与弹窗提交 values，返回逐项"字段 由 X 改为 Y"差异描述；无差异返回空串"""
    diffs = []
    for vi, ri, label in EDIT_FIELDS:
        old, new = row[ri], values[vi]  # 旧值取自表格行，新值取自弹窗
        if str(old) != str(new):  # 统一转字符串比较，避免 int/str 类型误判
            diffs.append('%s 由 %s 改为 %s' % (label, old, new))
    return '；'.join(diffs)


def record_brief(values):
    """把 (名称, 第几季, 平台, 开始时间, 最后时间, 状态) 六元组拼成一句关键信息描述，用于新增/删除日志"""
    return ('《%s》（第几季: %s；观看平台: %s；开始观看时间: %s；最后观看时间: %s；状态: %s）'
            % values)


def safe_grab(win):
    """等待窗口可见后再设置模态，避免窗口未映射时 grab_set 抛 TclError"""
    try:
        if not win.winfo_viewable():  # 窗口尚未显示
            win.wait_visibility()     # 等待窗口真正映射到屏幕
        win.grab_set()                # 设置模态：拦截其他窗口的输入事件
    except tk.TclError:
        pass  # 窗口已被销毁等极端情况，静默忽略


# ---------------------------------------------------------------- 时间选择器
class DateTimePicker(tk.Toplevel):
    """年月日时分秒选择框"""

    def __init__(self, master, title='选择时间', initial=None, on_ok=None):
        super().__init__(master)          # 继承 Toplevel：独立弹窗，附属于主窗口
        self.title(title)                 # 弹窗标题（如"选择开始观看时间"）
        self.resizable(False, False)      # 禁止拖拽改变弹窗大小
        self.transient(master)            # 声明为 master 的临时窗口（最小化跟随、不单独出现在任务栏）
        self.on_ok = on_ok                # 确定回调：点击确定时把选中的 datetime 传回给调用方
        dt = initial or datetime.datetime.now()  # 初始时间：未传则用当前时间

        frm = ttk.Frame(self, padding=12)         # 内容容器，四周留白 12px
        frm.pack(fill='both', expand=True)        # 填满弹窗
        self.vars = []                            # 6 个 Spinbox 绑定的 IntVar，按 年/月/日/时/分/秒 顺序
        specs = [('年', 1900, 2100), ('月', 1, 12), ('日', 1, 31),   # 各字段标签与合法范围
                 ('时', 0, 23), ('分', 0, 59), ('秒', 0, 59)]
        values = [dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second]  # 初始值逐项填入
        for i, (label, lo, hi) in enumerate(specs):  # 循环生成 6 组"标签+SpinBox"
            var = tk.IntVar(value=values[i])   # 该字段当前值（整数）
            self.vars.append(var)              # 记录下来，确定时统一读取
            ttk.Label(frm, text=label).grid(row=0, column=i * 2, padx=3)  # 标签放第 0 行，间隔 1 列
            tk.Spinbox(frm, from_=lo, to=hi, width=5, textvariable=var,   # 经典版数字框：上下箭头均分高度、更好点击
                       justify='center',
                       buttonbackground='#E4E6EA').grid(row=1, column=i * 2, padx=3)  # 数字居中显示，放第 1 行
        btns = ttk.Frame(self, padding=(12, 0, 12, 12))  # 底部按钮容器
        btns.pack(fill='x')  # 按钮排成一行
        ttk.Button(btns, text='当前时间', command=self._on_now).pack(side='left')  # 一键填入当前时间
        ttk.Button(btns, text='确定', command=self._on_confirm).pack(side='right', padx=4)  # 确定按钮
        ttk.Button(btns, text='取消', command=self.destroy).pack(side='right')              # 取消按钮：直接关窗
        self.bind('<Return>', lambda e: self._on_confirm())  # 回车 = 确定
        self.bind('<Escape>', lambda e: self.destroy())      # Esc = 取消
        # 居中于父窗口
        self.update_idletasks()  # 强制完成布局，才能取到弹窗实际尺寸
        x = master.winfo_rootx() + (master.winfo_width() - self.winfo_width()) // 2  # 父窗口中心 x
        y = master.winfo_rooty() + (master.winfo_height() - self.winfo_height()) // 2  # 父窗口中心 y
        self.geometry('+%d+%d' % (max(x, 0), max(y, 0)))  # 移动到父窗口居中位置（不出屏幕）
        safe_grab(self)  # 设置模态（等待窗口可见后再 grab，避免 TclError）

    def _on_now(self):
        """「当前时间」按钮：把年月日时分秒立即刷新为当前系统时间"""
        dt = datetime.datetime.now()  # 取当前时间
        for var, val in zip(self.vars, (dt.year, dt.month, dt.day,
                                        dt.hour, dt.minute, dt.second)):
            var.set(val)  # 逐项写回 6 个 Spinbox 的绑定变量

    def _on_confirm(self):
        """确定：读取 6 个字段组装成合法 datetime 回调调用方并关窗；非法值弹提示不关闭"""
        try:
            y, mo, d, h, mi, s = [v.get() for v in self.vars]  # 读取 6 个字段的当前值
            d = min(d, calendar.monthrange(y, mo)[1])  # 修正非法日(如2月30日→2月28/29日)
            dt = datetime.datetime(y, mo, d, h, mi, s)  # 组装 datetime（非法会抛 ValueError）
        except (tk.TclError, ValueError):
            messagebox.showerror('错误', '时间数值不合法', parent=self)  # 数值越界/变量异常时提示
            return  # 不关闭弹窗，让用户修正
        if self.on_ok:
            self.on_ok(dt)  # 回调：把合法的 datetime 交给调用方
        self.destroy()      # 关闭弹窗


# ---------------------------------------------------------------- 新增/修改弹窗
class EditDialog(tk.Toplevel):
    """新增/修改记录的弹窗。开始观看时间仅在新增时可修改。"""

    def __init__(self, master, title, row=None, on_save=None, name_checker=None):
        super().__init__(master)          # 独立弹窗，附属于主窗口
        self.title(title)                 # 弹窗标题（"新增记录"/"修改记录"）
        self.resizable(False, False)      # 固定弹窗大小
        self.transient(master)            # 临时窗口：不单独出现在任务栏
        self.on_save = on_save            # 保存回调：点击保存时把字段值传回主程序写库
        self.name_checker = name_checker  # 名称查重回调: (name, exclude_id) -> bool
        self.is_new = row is None         # 新增模式（row 为空）还是修改模式
        self.edit_id = row[0] if row else None  # 修改模式记录要更新的记录 id
        # row = (id, name, season, platform, start_time, last_time, status)
        name = row[1] if row else ''      # 名称：新增为空
        season = row[2] if row else 1     # 季数：新增默认第 1 季
        platform = row[3] if row else DEFAULT_PLATFORM  # 平台：新增默认红果短剧
        start = row[4] if row else datetime.datetime.now().strftime(TIME_FMT)  # 开始时间：新增默认当前时间
        last = row[5] if row else datetime.datetime.now().strftime(TIME_FMT)   # 最后观看时间：新增默认当前时间
        status = row[6] if row and len(row) > 6 and row[6] else '更新中'  # 状态：空值回退默认「更新中」

        self.name_var = tk.StringVar(value=name)          # 名称输入框绑定变量
        self.season_var = tk.StringVar(value=str(season)) # 季数输入框绑定变量
        self.platform_var = tk.StringVar(value=platform)  # 平台输入框绑定变量
        self.start_var = tk.StringVar(value=start)        # 开始时间显示变量
        self.last_var = tk.StringVar(value=last)          # 最后观看时间显示变量
        self.status_var = tk.StringVar(value=status)      # 状态下拉框绑定变量

        frm = ttk.Frame(self, padding=12)         # 表单容器，四周留白
        frm.pack(fill='both', expand=True)        # 填满弹窗
        rows = [  # (标签, 控件) 列表：统一循环布局
            ('短剧名称:', ttk.Entry(frm, textvariable=self.name_var, width=30)),  # 名称文本框
            ('第几季:', tk.Spinbox(frm, from_=1, to=999, width=8,                    # 季数数字微调框（经典版：上下箭头均分高度）
                                    textvariable=self.season_var, justify='center',
                                    buttonbackground='#E4E6EA')),
            ('观看平台:', ttk.Entry(frm, textvariable=self.platform_var, width=28)),  # 平台文本框（自由输入）
            ('状态:', ttk.Combobox(frm, textvariable=self.status_var,                 # 状态只读下拉框
                                   values=['更新中', '已完结'], state='readonly', width=10)),
        ]
        for i, (label, widget) in enumerate(rows):  # 逐行：标签靠右、控件靠左
            ttk.Label(frm, text=label).grid(row=i, column=0, sticky='e', pady=4, padx=(0, 6))  # 标签在左列
            widget.grid(row=i, column=1, sticky='w', pady=4)  # 输入控件在右列

        # 开始观看时间：新增时可编辑；修改时禁用（需求8）
        ttk.Label(frm, text='开始观看时间:').grid(row=4, column=0, sticky='e', pady=4, padx=(0, 6))  # 行 4 标签
        e1 = ttk.Entry(frm, textvariable=self.start_var, width=22, justify='center')  # 时间显示框
        e1.grid(row=4, column=1, sticky='w', pady=4)  # 输入框放中列
        b1 = ttk.Button(frm, text='选择…', command=lambda: self._pick('start'))  # 打开时间选择器
        b1.grid(row=4, column=2, padx=(4, 0))  # 选择按钮放右列
        if not self.is_new:       # 修改模式
            e1.state(['disabled'])  # 禁用开始时间输入框（保证只读）
            b1.state(['disabled'])  # 禁用选择按钮

        ttk.Label(frm, text='最后观看时间:').grid(row=5, column=0, sticky='e', pady=4, padx=(0, 6))  # 行 5 标签
        ttk.Entry(frm, textvariable=self.last_var, width=22, justify='center',   # 最后时间只读显示框
                  state='readonly').grid(row=5, column=1, sticky='w', pady=4)
        ttk.Button(frm, text='选择…', command=lambda: self._pick('last')).grid(  # 打开时间选择器
            row=5, column=2, padx=(4, 0))

        btns = ttk.Frame(self, padding=(12, 0, 12, 12))  # 底部按钮容器
        btns.pack(fill='x')  # 按钮排成一行
        ttk.Button(btns, text='已更新', command=self._mark_updated).pack(side='left')    # 季数+1 并把最后时间设为当前
        ttk.Button(btns, text='未更新', command=self._mark_not_updated).pack(side='left', padx=4)  # 仅把最后时间设为当前
        ttk.Button(btns, text='保存', command=self._on_save).pack(side='right', padx=4)  # 保存按钮
        ttk.Button(btns, text='取消', command=self.destroy).pack(side='right')           # 取消按钮：放弃修改
        self.bind('<Return>', lambda e: self._on_save())  # 回车 = 保存
        self.bind('<Escape>', lambda e: self.destroy())   # Esc = 取消
        self.update_idletasks()  # 完成布局以获取弹窗尺寸
        x = master.winfo_rootx() + (master.winfo_width() - self.winfo_width()) // 2    # 父窗口中心 x
        y = master.winfo_rooty() + (master.winfo_height() - self.winfo_height()) // 2  # 父窗口中心 y
        self.geometry('+%d+%d' % (max(x, 0), max(y, 0)))  # 弹窗居中于父窗口
        safe_grab(self)         # 设置模态（安全 grab，防 TclError）
        rows[0][1].focus_set()  # 焦点定位到名称输入框，打开即可直接输入

    def _pick(self, which):
        """弹出时间选择框挑选 开始/最后观看时间，选定后格式化写回对应显示变量"""
        var = self.start_var if which == 'start' else self.last_var  # 选择要更新的目标变量
        initial = None  # 选择器初始时间
        try:
            initial = datetime.datetime.strptime(var.get(), TIME_FMT)  # 当前显示文本解析为初始时间
        except ValueError:
            pass  # 文本不是合法时间格式则不设初始值（选择器用当前时间）
        label = '开始观看时间' if which == 'start' else '最后观看时间'  # 选择器标题
        DateTimePicker(self, title='选择' + label,
                       initial=initial, on_ok=lambda dt: var.set(dt.strftime(TIME_FMT)))  # 选定后格式化写回显示框

    def _mark_updated(self):
        """「已更新」按钮：第几季自动加 1，最后观看时间改为当前时间"""
        try:
            season = int(self.season_var.get())  # 读取当前季数
        except ValueError:
            messagebox.showwarning('提示', '第几季必须是整数，无法自动加 1', parent=self)
            safe_grab(self)
            return
        self.season_var.set(str(season + 1))              # 季数 +1 写回
        self.last_var.set(datetime.datetime.now().strftime(TIME_FMT))  # 最后观看时间 = 当前时间

    def _mark_not_updated(self):
        """「未更新」按钮：仅把最后观看时间改为当前时间（表示今天追过）"""
        self.last_var.set(datetime.datetime.now().strftime(TIME_FMT))  # 最后观看时间 = 当前时间

    def _on_save(self):
        """保存：依次校验 名称非空/不重复/季数为整数/时间格式合法，全部通过后组装字段回调主程序写库并关窗"""
        name = self.name_var.get().strip()  # 取名称并去首尾空格
        if not name:
            messagebox.showwarning('提示', '短剧名称不能为空', parent=self)  # 非空校验
            safe_grab(self)  # 提示框抢走焦点后重新抢回模态
            return
        if self.name_checker and self.name_checker(name, self.edit_id):  # 查重（修改时排除自身 id）
            messagebox.showwarning('提示', '短剧名称《%s》已存在，不能重复' % name, parent=self)
            safe_grab(self)
            return
        try:
            season = int(self.season_var.get())  # 季数必须是整数
        except ValueError:
            messagebox.showwarning('提示', '第几季必须是整数', parent=self)
            safe_grab(self)
            return
        try:
            start = datetime.datetime.strptime(self.start_var.get().strip(), TIME_FMT)  # 校验并规范开始时间
            last = datetime.datetime.strptime(self.last_var.get().strip(), TIME_FMT)    # 校验并规范最后时间
        except ValueError:
            messagebox.showwarning('提示', '时间格式不合法，请使用选择框选择时间', parent=self)
            safe_grab(self)
            return
        values = (name, season, self.platform_var.get().strip() or DEFAULT_PLATFORM,  # 平台为空时用默认值
                  start.strftime(TIME_FMT), last.strftime(TIME_FMT),                  # 时间统一格式化存储
                  self.status_var.get() or '更新中')                                  # 状态为空时回退默认
        if self.on_save:
            self.on_save(values)  # 校验全部通过，回调主程序写库
        self.destroy()                # 关闭弹窗


# ---------------------------------------------------------------- 自绘表格
class CanvasTable(tk.Frame):
    """Canvas 自绘表格（追剧记录页 / 操作记录页复用同一实现）：横线竖线全部显示，
    列头点击排序；非伸缩列宽按内容自动适配（auto_fit），
    伸缩列（flex_key：短剧名称/操作信息）宽 = 画布剩余宽度随窗口伸缩（_col_bounds），
    其余列边界仍可拖拽临时微调（下次数据刷新后重新自动适配）。"""

    MIN_COL_W = 40 # 任意列在拖拽/内容自适应时的最小宽度下限
    MIN_FLEX_W = 80  # 伸缩列在窗口很窄时保留的最小宽度

    def __init__(self, master, cols=None, default_sort=('last_time', True),
                 flex_key='name', on_sort=None, on_activate=None, font_size=13):
        super().__init__(master)        # 表格容器（Frame），嵌在主窗口
        self.on_sort = on_sort          # 列头排序回调 -> refresh
        self.on_activate = on_activate  # 双击行回调 -> 修改
        self.sort_key, self.sort_asc = default_sort  # 当前排序列与方向（True 升序）
        self.rows = []                  # 表格数据：每行元组第 1 元素为 id，其后按 self.cols 顺序排列各列值
        self.selected_id = None         # 当前选中行的记录 id
        self.cols = [dict(c) for c in (cols or COLS)]  # 深拷贝列定义（每列可独立调整宽度）
        self.flex_key = flex_key        # 伸缩列 key：该列宽 = 画布剩余宽度，随窗口伸缩
        self._resizing = None           # 正在拖拽调宽的列下标（None=未拖拽）
        self._drag_x0 = 0               # 拖拽起点的鼠标 x 坐标
        self._drag_w0 = 0               # 拖拽起点该列的原始宽度

        self.font = tkfont.Font(family='Microsoft YaHei', size=font_size)                # 单元格正文字体
        self.header_font = tkfont.Font(family='Microsoft YaHei', size=font_size, weight='bold')  # 表头加粗字体
        self.row_h = self.font.metrics('linespace') + 10         # 行高 = 文字行距 + 上下留白
        self.header_h = self.header_font.metrics('linespace') + 12  # 表头高 = 文字行距 + 留白
        self.pad_x = max(4, int(round(self.font.measure(' ') * 2)))  # 内容左右留白 = 2 个空格宽度（随字号变化）

        self.canvas = tk.Canvas(self, highlightthickness=0, bg='white')  # 画布：绘制表格的主体
        self.vs = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)    # 垂直滚动条
        self.hs = ttk.Scrollbar(self, orient='horizontal', command=self.canvas.xview)  # 水平滚动条
        self.canvas.configure(yscrollcommand=self.vs.set, xscrollcommand=self.hs.set,  # 滚动条与画布双向联动
                              yscrollincrement=self.row_h)  # 垂直滚动按整行步进，对齐行
        self.canvas.grid(row=0, column=0, sticky='nsew')  # 画布占满剩余空间
        self.vs.grid(row=0, column=1, sticky='ns')        # 垂直滚动条贴右侧
        self.hs.grid(row=1, column=0, sticky='ew')        # 水平滚动条贴底部
        self.rowconfigure(0, weight=1)     # 窗口拉大时画布纵向扩展
        self.columnconfigure(0, weight=1)  # 窗口拉大时画布横向扩展

        self.canvas.bind('<Button-1>', self._on_press)        # 按下：判定列宽拖拽/排序/选中行
        self.canvas.bind('<B1-Motion>', self._on_motion)      # 按住拖动：实时调整列宽
        self.canvas.bind('<ButtonRelease-1>', self._on_release)  # 松开：结束拖拽
        self.canvas.bind('<Double-Button-1>', self._on_double)   # 双击行：打开修改弹窗
        self.canvas.bind('<MouseWheel>', self._on_wheel)      # 滚轮：上下滚动
        self.canvas.bind('<Motion>', self._on_hover)          # 移动：边界处切换拖拽光标
        self.canvas.bind('<Leave>', lambda e: self.canvas.configure(cursor=''))  # 移出画布恢复默认光标
        self.canvas.bind('<Configure>', lambda e: self.redraw())  # 尺寸变化时重绘

    # ---- 布局辅助 ----
    def _col_bounds(self):
        """计算各列边界 x 坐标：返回 [0, 第1列右边界, 第2列右边界, ...]。
        伸缩列(flex_key)宽度 = 画布可视宽 - 其余列宽之和（最小 MIN_FLEX_W），
        随窗口拉伸/压缩自动伸缩，其余内容自适应列始终贴表格右边缘对齐；
        窗口窄到放不下时保持最小伸缩列宽，整体靠横向滚动查看"""
        xs = [0]                              # 首列左边界固定为 0
        for col in self.cols:
            xs.append(xs[-1] + col['width'])  # 累加(基准)列宽得到右边界
        canvas_w = self.canvas.winfo_width()  # 画布当前可视宽度
        if canvas_w <= 2:
            return xs                         # 画布尚未完成布局，按基准宽度返回
        for j, col in enumerate(self.cols):   # 找伸缩列下标
            if col['key'] == self.flex_key:
                break
        else:
            return xs                         # 未配置伸缩列，按基准宽度返回
        auto_total = xs[-1] - self.cols[j]['width']  # 非伸缩列宽之和
        flex_w = max(self.MIN_FLEX_W, canvas_w - auto_total)  # 伸缩列吃掉全部剩余宽度
        if flex_w == self.cols[j]['width']:
            return xs                         # 恰好相等，基准边界即最终边界
        xs = [0]
        for i, col in enumerate(self.cols):   # 用伸缩列实际宽度重建全部边界
            xs.append(xs[-1] + (flex_w if i == j else col['width']))
        return xs

    def _hit_boundary(self, x):
        """鼠标在列右边界附近(±5px)时返回列下标，用于拖拽调宽"""
        flex_i = next((i for i, c in enumerate(self.cols)
                       if c['key'] == self.flex_key), None)  # 伸缩列下标
        for i, b in enumerate(self._col_bounds()[1:]):
            if i == flex_i:
                continue  # 伸缩列宽随窗口自动伸缩，其右边界不提供拖拽
            if abs(x - b) <= 5:  # 距右边界 5 像素内判定命中
                return i
        return None

    def _hit_col(self, x):
        """返回 x 坐标所在列的下标（用于点击列头排序）"""
        xs = self._col_bounds()
        for i in range(len(self.cols)):
            if xs[i] <= x < xs[i + 1]:  # 落在第 i 列 [左边界, 右边界) 区间内
                return i
        return None

    # ---- 事件 ----
    def _on_press(self, e):
        """鼠标按下：依次判定 列宽拖拽起点 / 列头排序 / 选中数据行"""
        cx, cy = self.canvas.canvasx(e.x), self.canvas.canvasy(e.y)  # 换算为画布坐标（含滚动偏移）
        if 0 <= cy <= self.header_h:              # 点在表头区域
            i = self._hit_boundary(cx)            # 先判定是否点在列边界（拖拽调宽）
            if i is not None:
                self._resizing = i                # 记录要调宽的列
                self._drag_x0 = cx                # 记录拖拽起点
                self._drag_w0 = self.cols[i]['width']  # 记录原始列宽
                return
            i = self._hit_col(cx)                 # 否则判定点击的列头
            if i is not None:
                key = self.cols[i]['key']         # 取该列的排序键（数据库字段名）
                if key == self.sort_key:          # 同一列再点：升/降序切换
                    self.sort_asc = not self.sort_asc
                else:                             # 换列：默认升序
                    self.sort_key, self.sort_asc = key, True
                self.redraw()                     # 重绘排序指示箭头 ▲/▼
                if self.on_sort:
                    self.on_sort(key)             # 通知主程序按新排序刷新数据
                return
        r = int((cy - self.header_h) // self.row_h)  # 数据区：换算点击的行号
        if 0 <= r < len(self.rows):
            self.selected_id = self.rows[r][0]    # 选中该行（记 id，排序刷新后仍能对上）
        else:
            self.selected_id = None               # 点空白处：取消选中
        self.redraw()                             # 重绘选中高亮

    def _on_motion(self, e):
        """按住拖动：实时调整正在拖拽的列宽"""
        if self._resizing is not None:
            cx = self.canvas.canvasx(e.x)  # 当前鼠标画布 x
            # 新宽度 = 原宽 + 鼠标位移，不小于最小列宽
            self.cols[self._resizing]['width'] = max(
                self.MIN_COL_W, self._drag_w0 + int(cx - self._drag_x0))
            self.redraw()  # 实时重绘新列宽

    def _on_release(self, e):
        """松开鼠标：结束列宽拖拽"""
        if self._resizing is not None:
            self._resizing = None  # 清除拖拽状态
            self.redraw()          # 按最终列宽重绘一次

    def _on_hover(self, e):
        """鼠标移动：在列边界处显示左右拖拽光标，提示可调宽"""
        cx, cy = self.canvas.canvasx(e.x), self.canvas.canvasy(e.y)
        if 0 <= cy <= self.header_h:  # 表头区域才判定
            i = self._hit_boundary(cx)
            self.canvas.configure(cursor='sb_h_double_arrow' if i is not None else 'arrow')
        else:
            self.canvas.configure(cursor='arrow')  # 数据区用普通光标

    def _on_double(self, e):
        """双击数据行：打开修改弹窗"""
        cx, cy = self.canvas.canvasx(e.x), self.canvas.canvasy(e.y)
        r = int((cy - self.header_h) // self.row_h)  # 换算双击的行号
        if 0 <= r < len(self.rows) and self.on_activate:
            self.selected_id = self.rows[r][0]  # 双击即选中该行
            self.redraw()                       # 立即显示选中高亮
            self.on_activate(self.rows[r])      # 回调主程序打开修改弹窗

    def _on_wheel(self, e):
        """滚轮滚动：Windows 每 120 delta 为一格，向上滚向上移"""
        self.canvas.yview_scroll(-1 * (e.delta // 120), 'units')

    # ---- 数据 / 外观 ----
    def set_rows(self, rows):
        """整体替换表格数据并重绘；尽量保留之前的选中行"""
        self.rows = list(rows)  # 拷贝一份，避免外部修改影响
        if self.selected_id is not None and \
                not any(r[0] == self.selected_id for r in self.rows):
            self.selected_id = None  # 原选中记录已不在数据中（被删/被过滤），取消选中
        self.auto_fit()  # 数据变化后按内容自适应列宽并重绘（需求13）

    def get_selected_row(self):
        """返回当前选中行的完整数据元组，无选中返回 None"""
        for r in self.rows:
            if r[0] == self.selected_id:  # 按 id 匹配
                return r
        return None

    def set_font_size(self, size):
        """调整字体大小并重算行高/表头高（工具栏字号联动）"""
        self.font.configure(size=size)         # 更新正文字体
        self.header_font.configure(size=size)  # 更新表头字体
        self.row_h = self.font.metrics('linespace') + 10         # 行高随字体变化
        self.header_h = self.header_font.metrics('linespace') + 12  # 表头高随字体变化
        self.canvas.configure(yscrollincrement=self.row_h)  # 滚动步进同步为新行高
        self.auto_fit()  # 字号变化后重新自适应列宽并以新字号重绘

    def auto_fit(self):
        """伸缩列(flex_key)以外的列：列宽 = 表头/单元格最大文字宽 + 左右各 2 个空格，随数据/字号自动适配"""
        self.pad_x = max(4, int(round(self.font.measure(' ') * 2)))  # 2 个空格宽度（随字号变化）
        for i, col in enumerate(self.cols):
            if col['key'] == self.flex_key:
                continue  # 伸缩列宽由 _col_bounds 按画布剩余宽度动态计算，不参与内容适配
            w = self.header_font.measure(col['title'])  # 表头文字宽度
            if col['key'] == self.sort_key:
                w += self.header_font.measure(' ▲')     # 当前排序列预留 ▲/▼ 箭头宽度
            for row in self.rows:                     # 遍历所有单元格取最宽内容
                val = '' if row[i + 1] is None else str(row[i + 1])
                w = max(w, self.font.measure(val))
            # 列宽 = 内容宽(向上取整) + 左右各 2 个空格，且不小于最小列宽
            col['width'] = max(self.MIN_COL_W, int(w) + 1 + 2 * self.pad_x)
        self.redraw()  # 按自适应后的列宽重绘

    # ---- 绘制（横线竖线全部画出，需求13）----
    def redraw(self):
        """全量重绘表格：表头/斑马纹数据行/文字/横竖线/外框/空数据提示"""
        c = self.canvas  # 简写画布引用，方便下文绘制
        c.delete('all')  # 清空画布上所有旧元素
        win_w = c.winfo_width()   # 画布当前可视宽度
        xs = self._col_bounds()   # 各列实际绘制边界（伸缩列随窗口伸缩）
        view_w = max(win_w, xs[-1], 1)  # 滚动区域宽度：撑满可视区且不超出实际绘制列总宽
        total_h = self.header_h + len(self.rows) * self.row_h + 1  # 内容总高：表头+行数
        view_h = max(c.winfo_height(), total_h, 1)  # 滚动区域高度
        c.configure(scrollregion=(0, 0, view_w, view_h))  # 设置滚动范围
        if win_w < 2:
            return  # 画布尚未完成首次布局（宽度≈0），等 Configure 事件后再绘

        # 表头
        c.create_rectangle(0, 0, view_w, self.header_h, fill='#E4E6EA', outline='')  # 表头底色
        for i, col in enumerate(self.cols):
            title = col['title']  # 列头标题（排序时后面追加 ▲/▼）
            if col['key'] == self.sort_key:
                title += ' ▲' if self.sort_asc else ' ▼'  # 当前排序列加升降序箭头
            # 列头文字：列中心水平居中
            c.create_text((xs[i] + xs[i + 1]) // 2, self.header_h // 2, text=title,
                          font=self.header_font, fill='#222222')
        c.create_line(0, self.header_h, view_w, self.header_h, fill='#7A7A7A')  # 表头底部粗分隔线

        # 数据行（斑马纹 + 选中高亮）
        for r, row in enumerate(self.rows):
            y0 = self.header_h + r * self.row_h  # 本行顶部 y
            y1 = y0 + self.row_h                 # 本行底部 y
            if row[0] == self.selected_id:
                fill = '#CDE3FF'    # 选中行：浅蓝高亮
            elif r % 2:
                fill = '#F4F6F8'    # 奇数行：浅灰斑马纹
            else:
                fill = '#FFFFFF'    # 偶数行：白色
            c.create_rectangle(0, y0, view_w, y1, fill=fill, outline='')  # 行底色
            for i, col in enumerate(self.cols):
                val = '' if row[i + 1] is None else str(row[i + 1])  # None 显示为空串
                if col['anchor'] == 'w':        # 左对齐：贴左边界+留白
                    tx, anch = xs[i] + self.pad_x, 'w'
                else:                           # 居中：列中点
                    tx, anch = (xs[i] + xs[i + 1]) // 2, 'center'
                max_w = (xs[i + 1] - xs[i]) - 2 * self.pad_x  # 文字可用最大宽度（按实际绘制边界计算）
                if max_w > 12 and self.font.measure(val) > max_w:
                    while val and self.font.measure(val + '…') > max_w:
                        val = val[:-1]          # 逐字截短直到放得下
                    val += '…'                  # 截断后加省略号
                c.create_text(tx, (y0 + y1) // 2, text=val, font=self.font,
                              anchor=anch, fill='#1A1A1A')  # 文字垂直居中于行

        # 竖线（每列分隔线；最右侧边界收进 1px，避免被画布裁剪导致右边缘无竖线）
        for x in xs[1:]:
            xl = min(x, view_w - 1)  # 贴右边缘的边界线向内收 1 像素，确保可见
            c.create_line(xl, 0, xl, self.header_h + len(self.rows) * self.row_h,
                          fill='#B4B4B4')  # 从表头顶画到数据区底
        # 横线（每行分隔线）
        for r in range(1, len(self.rows) + 1):
            y = self.header_h + r * self.row_h  # 第 r 行底边 y
            c.create_line(0, y, view_w - 1, y, fill='#B4B4B4')  # 通栏横线(收边与右框对齐)
        # 外框（右下各收 1px，保证右边线/底边线完整可见）
        c.create_rectangle(0, 0, view_w - 1, total_h - 1, outline='#7A7A7A')  # 表格整体边框
        if not self.rows:
            c.create_text(win_w // 2, self.header_h + 40, text='暂无数据',  # 空数据友好提示
                          font=self.font, fill='#999999')


# ---------------------------------------------------------------- 主程序
class DramaApp(tk.Tk):
    """主窗口：顶部工具栏（增删改查/刷新/操作记录/统计/字号）+ 内容区
    （追剧记录表 / 操作记录表互斥显示），数据读写 SQLite，启动时恢复窗口配置"""

    DEFAULT_GEO = '1000x600'  # 无有效保存配置时的默认窗口大小

    def __init__(self):
        super().__init__()          # 初始化主窗口
        self.title('追剧记录管理器')  # 窗口标题
        self._init_fonts()          # 先从配置读取并应用全局字号（表格创建时要用）

        # —— 工具栏：增删改查 + 刷新 + 查询框同行，位于表格上方（需求4/5）——
        bar = ttk.Frame(self, padding=(8, 6))  # 工具栏容器
        bar.pack(fill='x')
        self.btn_add = ttk.Button(bar, text='新增', width=6, command=self.on_add)  # 新增按钮（日志页禁用）
        self.btn_add.pack(side='left')
        self.btn_edit = ttk.Button(bar, text='修改', width=6, command=self.on_edit)  # 修改按钮（日志页禁用）
        self.btn_edit.pack(side='left', padx=4)
        self.btn_del = ttk.Button(bar, text='删除', width=6, command=self.on_delete)  # 删除按钮（日志页禁用）
        self.btn_del.pack(side='left')
        ttk.Button(bar, text='刷新', width=6, command=self.on_refresh).pack(side='left', padx=4)  # 刷新按钮：重载当前页并恢复默认排序
        ttk.Label(bar, text='查询:').pack(side='left', padx=(12, 3))  # 查询框标签
        self.search_var = tk.StringVar()  # 查询关键词绑定变量
        self.search_entry = ttk.Entry(bar, textvariable=self.search_var, width=24)  # 关键词输入框
        self.search_entry.pack(side='left')  # 紧跟查询标签
        self.search_entry.bind('<Return>', lambda e: self.refresh())  # 输入框内回车即查询
        self.btn_query = ttk.Button(bar, text='查询', width=6, command=self.refresh)  # 查询按钮（日志页禁用）
        self.btn_query.pack(side='left', padx=4)
        self.btn_reset = ttk.Button(bar, text='重置', width=6, command=self.on_reset)  # 重置：清空关键词+恢复默认排序并刷新（日志页禁用）
        self.btn_reset.pack(side='left')

        # —— 字号调整区（工具栏行最右侧）——
        font_box = ttk.Frame(bar, padding=(0, 0, 8, 0))  # 右侧字号调整区
        font_box.pack(side='right')    # 字号区靠右
        ttk.Label(font_box, text='当前字体大小:').pack(side='left')  # 字号标签
        self.font_var = tk.IntVar(value=self.font_size)  # 字号下拉框绑定变量
        self.font_box = ttk.Combobox(font_box, values=list(FONT_SIZES), width=3,  # 只读下拉框：可选预设字号
                                     state='readonly', textvariable=self.font_var,
                                     justify='center')
        self.font_box.pack(side='left')  # 下拉框跟在标签后
        self.font_box.bind('<<ComboboxSelected>>', lambda e: self._change_font())  # 选字号即生效

        # —— 统计文案：位于工具栏行、字号区前面（refresh 会实时更新）——
        self.status = ttk.Label(bar, text='共 0 个短剧', padding=(8, 2))  # 统计文案
        self.status.pack(side='right', padx=(12, 8))  # 紧贴在字号区左侧显示

        # —— 操作记录入口：pack(side='right') 后 packed 者在其左，故显示在"共 N 个短剧"前面 ——
        self.op_btn = ttk.Button(bar, text='操作记录', command=self.on_toggle_view)  # 切换 追剧记录/操作记录 页
        self.op_btn.pack(side='right')

        # —— 导出 CSV 入口：再后 pack，显示在"操作记录"按钮前面（截图红框位置）——
        self.export_btn = ttk.Button(bar, text='导出', command=self.on_export)  # 导出当前追剧记录为 CSV（日志页禁用）
        self.export_btn.pack(side='right')

        # —— 内容区：追剧记录表 / 操作记录表（互斥显示，工具栏"操作记录/返回"按钮切换）——
        self.body = ttk.Frame(self)  # 内容区容器（两个表格共用同一位置）
        self.body.pack(fill='both', expand=True, padx=(8, 8), pady=(4, 8))
        self.showing_ops = False  # 当前内容区是否显示操作记录页
        self.table = CanvasTable(self.body, on_sort=lambda k: self.refresh(),  # 排序变化 -> 按新序刷新数据
                                 on_activate=lambda row: self.on_edit(),  # 双击行 -> 打开修改弹窗
                                 font_size=self.font_size)                # 用配置的初始字号
        self.table.pack(fill='both', expand=True)  # 追剧记录表占满内容区
        # 左右留白对称：右侧留白 = 垂直滚动条宽 + 8px 边距，左侧补足同样宽度
        self.table.update_idletasks()  # 先完成布局以取到滚动条请求宽度
        vs_w = self.table.vs.winfo_reqwidth()  # 垂直滚动条宽度（约 17px，随主题）
        self.body.pack_configure(padx=(8 + vs_w, 8))  # 留白设在容器上，两页共享
        # 操作记录表：操作时间/操作信息两列，复用同一自绘表格；未传双击回调（日志只读）
        self.optable = CanvasTable(self.body, cols=OP_COLS,
                                   default_sort=('op_time', False),       # 默认最新操作排最上
                                   flex_key='op_info',                    # 操作信息列吃掉剩余宽度
                                   on_sort=lambda k: self._load_op_log(),  # 点列头 -> 按新序重查日志
                                   font_size=self.font_size)

        self._restore_geometry()  # 恢复上次关闭时的窗口大小位置
        self.protocol('WM_DELETE_WINDOW', self.on_close)  # 点关闭按钮走保存配置流程
        self.refresh()            # 启动后立即加载一次数据

    # ---- 字体 ----
    def _init_fonts(self):
        """启动时从配置读取字号（默认 13）并应用到全局"""
        self.font_size = int(get_config('font_size', 13) or 13)  # 读取保存的字号，异常回退 13
        self._apply_fonts()  # 应用到全局命名字体

    def _apply_fonts(self):
        """把当前字号应用到 tkinter 各命名字体，全局控件同步变化"""
        for name in ('TkDefaultFont', 'TkTextFont', 'TkMenuFont', 'TkHeadingFont'):
            try:
                tkfont.nametofont(name).configure(size=self.font_size)  # 逐个设置命名字体大小
            except tk.TclError:
                pass  # 某命名字体在当前主题不存在时忽略

    def _change_font(self):
        """工具栏字号下拉框变更：应用新字号并持久化"""
        try:
            self.font_size = int(self.font_var.get())  # 读取选中的字号
        except (tk.TclError, ValueError, TypeError):
            return  # 取值异常则不处理
        self._apply_fonts()                    # 全局控件字体生效
        self.table.set_font_size(self.font_size)    # 追剧记录表字体/行高同步
        self.optable.set_font_size(self.font_size)  # 操作记录表字体/行高同步
        set_config('font_size', self.font_size)   # 保存，下次启动沿用

    # ---- 几何恢复（需求9）----
    def _restore_geometry(self):
        """恢复上次保存的窗口大小位置；越界/损坏则回退默认大小"""
        geo = get_config('geometry')  # 如 '1000x600+100+80'
        ok = False  # 是否成功应用了保存的几何
        if geo:
            m = re.match(r'^(\d+)x(\d+)([+-]\d+)([+-]\d+)$', geo.strip())  # 严格匹配格式
            if m:
                w, h, x, y = map(int, m.groups())  # 解析宽/高/x/y
                sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()  # 屏幕尺寸
                # 宽高在屏幕内、位置大致在屏幕上，才应用（防显示器变更后窗口丢失）
                if 200 <= w <= sw and 150 <= h <= sh and -sw + 100 <= x <= sw - 100 \
                        and -sh + 100 <= y <= sh - 100:
                    self.geometry(geo)  # 应用保存的窗口大小位置
                    ok = True
        if not ok:
            self.geometry(self.DEFAULT_GEO)  # 无配置/非法时用默认大小

    # ---- 查询 / 刷新（需求3/5）----
    def refresh(self):
        """按当前排序+查询关键词加载数据，刷新表格与工具栏统计文案"""
        q = self.search_var.get().strip()  # 查询关键词（空=查全部）
        order = SORT_SQL.get(self.table.sort_key, 'last_time')  # 排序列（白名单校验）
        d = 'ASC' if self.table.sort_asc else 'DESC'  # 升/降序
        sql = "SELECT id, name, season, platform, start_time, last_time, status FROM dramas"
        params = []
        if q:
            like = '%' + q + '%'  # 模糊匹配两侧通配
            sql += " WHERE name LIKE ? OR platform LIKE ?"  # 按名称/平台模糊查询
            params = [like, like]
        sql += " ORDER BY %s %s" % (order, d)  # 拼接排序列（白名单内，防注入）
        con = sqlite3.connect(DB_PATH)  # 打开数据库连接
        rows = con.execute(sql, params).fetchall()  # 取当前视图数据
        # 统计 SQL 与查询用同一 WHERE 条件，计数跟随过滤结果
        if q:
            count_where = " WHERE (name LIKE ? OR platform LIKE ?) AND status=?"
        else:
            count_where = " WHERE status=?"
        (n_done,) = con.execute(
            "SELECT COUNT(*) FROM dramas" + count_where, params + ['已完结']).fetchone()  # 已完结数量
        (n_updating,) = con.execute(
            "SELECT COUNT(*) FROM dramas" + count_where, params + ['更新中']).fetchone()  # 更新中数量
        con.close()  # 查询完毕关闭连接
        self.table.set_rows(rows)  # 更新表格（保留选中行）
        text = '共 %d 个短剧（更新中 %d 个，已完结 %d 个）' % (len(rows), n_updating, n_done)  # 统计文案
        if q:
            text += '，查询关键词: %s' % q  # 搜索时附显关键词
        self.status.configure(text=text)
        if self.showing_ops:
            self._load_op_log()  # 操作记录页打开时，刷新同步重查日志列表

    def on_refresh(self):
        """刷新按钮：排序复位为默认（最后观看时间升序），再重新加载数据"""
        self.table.sort_key = 'last_time'  # 默认排序列：最后观看时间
        self.table.sort_asc = True         # 默认升序
        self.refresh()                     # 按默认排序重新查询并刷新表格/统计

    def on_reset(self):
        """重置查询：清空关键词、恢复默认排序（最后观看时间升序），刷新为全量数据"""
        self.search_var.set('')  # 清空查询框
        self.on_refresh()        # 复位排序并重新加载全部数据

    # ---- 增删改（需求4/8/名称唯一）----
    def _name_exists(self, name, exclude_id=None):
        """查重：名称是否已存在；修改时用 exclude_id 排除自身"""
        con = sqlite3.connect(DB_PATH)  # 打开数据库连接
        if exclude_id is None:
            row = con.execute("SELECT id FROM dramas WHERE name=?", (name,)).fetchone()  # 新增查重
        else:
            row = con.execute("SELECT id FROM dramas WHERE name=? AND id<>?",
                              (name, exclude_id)).fetchone()  # 修改查重：排除本条记录
        con.close()  # 查完关闭连接
        return row is not None  # 查到即已存在

    def on_add(self):
        """新增记录：弹出空表单，确认后 INSERT 入库并刷新"""
        def save(values):
            """新增弹窗保存回调：INSERT 六字段入库 -> 写操作记录 -> 刷新表格与统计"""
            con = sqlite3.connect(DB_PATH)  # 打开数据库连接
            con.execute("INSERT INTO dramas(name, season, platform, start_time, last_time, status) "
                        "VALUES(?,?,?,?,?,?)", values)  # 插入新记录（含状态）
            con.commit()  # 提交插入
            con.close()   # 关闭连接
            log_op('新增短剧' + record_brief(values))  # 写入操作记录（含该条全部关键信息）
            self.refresh()  # 刷新表格与统计
        try:
            EditDialog(self, '新增记录', row=None, on_save=save,
                       name_checker=self._name_exists)  # 打开新增弹窗
        except Exception:
            messagebox.showerror('错误', '打开弹窗失败：\n' + traceback.format_exc())  # 兜底报错，防静默失败

    def on_edit(self):
        """修改记录：取选中行弹表单，确认后 UPDATE 入库（不改开始时间）"""
        row = self.table.get_selected_row()
        if row is None:
            messagebox.showinfo('提示', '请先选中一行记录（双击行也可修改）')  # 未选中先提示
            return

        def save(values):
            """修改弹窗保存回调：UPDATE 五字段（不动开始时间）-> 写差异操作记录 -> 刷新表格与统计"""
            con = sqlite3.connect(DB_PATH)  # 打开数据库连接
            con.execute("UPDATE dramas SET name=?, season=?, platform=?, last_time=?, status=? "
                        "WHERE id=?", (values[0], values[1], values[2], values[4], values[5], row[0]))
            # 只更新名称/季/平台/最后时间/状态；start_time 保持不变（需求8）
            con.commit()  # 提交更新
            con.close()   # 关闭连接
            # 逐项对比修改前后差异，日志写明"字段 由 X 改为 Y"；无变化时明确记录未改动
            log_op('修改短剧《%s》：%s' % (
                values[0], describe_changes(row, values) or '未改动任何信息'))
            self.refresh()  # 刷新表格与统计
        try:
            EditDialog(self, '修改记录', row=row, on_save=save,
                       name_checker=self._name_exists)  # 打开修改弹窗（开始时间禁用）
        except Exception:
            messagebox.showerror('错误', '打开弹窗失败：\n' + traceback.format_exc())

    def on_delete(self):
        """删除记录：确认后按 id DELETE 并刷新"""
        row = self.table.get_selected_row()
        if row is None:
            messagebox.showinfo('提示', '请先选中一行记录')
            return
        if messagebox.askyesno('确认删除', '确定删除《%s》第 %s 季的记录吗？' % (row[1], row[2])):  # 二次确认
            con = sqlite3.connect(DB_PATH)  # 打开数据库连接
            con.execute("DELETE FROM dramas WHERE id=?", (row[0],))  # 按主键删除
            con.commit()  # 提交删除
            con.close()   # 关闭连接
            # 写入操作记录（含被删记录的全部关键信息，便于日后追查）
            log_op('删除短剧' + record_brief(
                (row[1], row[2], row[3], row[4], row[5], row[6])))
            self.table.selected_id = None  # 清除选中（记录已不存在）
            self.refresh()

    # ---- 导出追剧记录为 CSV ----
    def on_export(self):
        """把当前显示的追剧记录（跟随查询过滤与排序）导出为 CSV 文件；UTF-8-BOM 编码 Excel 直接打开不乱码"""
        if not self.table.rows:  # 当前无任何记录可导
            messagebox.showinfo('提示', '当前没有可导出的记录')
            return
        path = filedialog.asksaveasfilename(  # 弹出系统"另存为"对话框选择保存位置/文件名
            title='导出追剧记录', parent=self,
            defaultextension='.csv',                                        # 未输扩展名自动补 .csv
            initialfile='追剧记录_%s.csv' % datetime.datetime.now().strftime('%Y%m%d'),  # 默认文件名含当天日期
            filetypes=[('CSV 文件', '*.csv'), ('所有文件', '*.*')])
        if not path:
            return  # 用户取消保存
        try:
            with open(path, 'w', newline='', encoding='utf-8-sig') as f:  # BOM 头让 Excel 正确识别中文；newline='' 防 Windows 多出空行
                writer = csv.writer(f)                                    # 标准库 CSV 写入器（自动处理逗号/引号转义）
                writer.writerow([c['title'] for c in COLS])               # 表头行：各列标题
                for row in self.table.rows:                               # 数据行：与表格显示顺序一致
                    writer.writerow(row[1:])                              # row[0] 是数据库 id，不导出
        except OSError as e:
            messagebox.showerror('错误', '导出失败：%s' % e)  # 路径不可写/被占用等
            return
        messagebox.showinfo('提示', '已导出 %d 条记录到：\n%s' % (len(self.table.rows), path))

    # ---- 操作记录页切换 / 数据加载 ----
    def on_toggle_view(self):
        """工具栏「操作记录/返回」按钮：在追剧记录页与操作记录页之间切换"""
        self.showing_ops = not self.showing_ops
        log_page_widgets = (self.btn_add, self.btn_edit, self.btn_del, self.search_entry,
                            self.btn_query, self.btn_reset, self.export_btn)  # 日志页下不适用的增删改查/导出控件
        if self.showing_ops:
            self.table.pack_forget()                       # 隐藏追剧记录表
            self.optable.pack(fill='both', expand=True)    # 操作记录表占满内容区
            for w in log_page_widgets:
                w.configure(state='disabled')              # 禁用增删改查控件（刷新/字号仍可用）
            self.op_btn.configure(text='返回')             # 按钮变身为返回入口
            self._load_op_log()                            # 载入并显示操作记录
        else:
            self.optable.pack_forget()                     # 隐藏操作记录表
            self.table.pack(fill='both', expand=True)      # 恢复追剧记录表
            for w in log_page_widgets:
                w.configure(state='normal')                # 恢复增删改查控件
            self.op_btn.configure(text='操作记录')
            self.table.redraw()                            # 重新映射后按当前画布宽重绘

    def _load_op_log(self):
        """读取 op_log 表填充操作记录表格（跟随列头点击产生的排序，默认时间降序最新在上）"""
        key = self.optable.sort_key if self.optable.sort_key in OP_SORT else 'op_time'  # 白名单校验
        d = 'ASC' if self.optable.sort_asc else 'DESC'  # 升/降序
        con = sqlite3.connect(DB_PATH)  # 打开数据库连接
        rows = con.execute("SELECT id, op_time, op_info FROM op_log "
                           "ORDER BY %s %s, id DESC" % (key, d)).fetchall()  # 同值时按插入倒序兜底
        con.close()  # 查询完毕关闭连接
        self.optable.set_rows(rows)  # 更新操作记录表格（自适应列宽+重绘）

    # ---- 关闭时保存窗口几何与字号（需求9）----
    def on_close(self):
        """窗口关闭：保存几何/字号配置后退出（列宽为自动适配，无需保存）"""
        try:
            set_config('geometry', self.geometry())                    # 窗口大小位置
            set_config('font_size', self.font_size)                    # 字号
        finally:
            self.destroy()  # 无论保存是否成功都确保退出


def main():
    """程序入口：初始化数据库，创建主窗口并进入事件循环"""
    db_init()       # 建表/迁移/索引
    app = DramaApp()  # 创建主窗口
    app.mainloop()    # 进入事件循环，直到关闭窗口


if __name__ == '__main__':
    main()

