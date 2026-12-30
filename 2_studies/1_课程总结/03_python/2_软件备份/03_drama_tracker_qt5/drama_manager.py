#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""追剧记录管理器 - PyQt5 + sqlite3

实现功能清单：
 1. 表格记录追剧记录（短剧名称/第几季/观看平台/开始观看时间/最后观看时间/观看状态）
 2. 数据存储到本地 SQLite 数据库（drama.db，与脚本同目录）
 3. 点击列头排序（再次点击切换升/降序），启动默认按"最后观看时间"升序；
    「刷新」按钮重新加载数据并恢复默认排序
 4. 新增/修改弹出独立窗口（双击表格行可直接修改）；删除带确认；弹窗底部快捷按钮：
    「已更新」= 第几季自动加 1 且最后观看时间改为当前时间；
    「未更新」= 仅把最后观看时间改为当前时间（点保存后才入库）；
    弹窗内回车 = 保存/确定，Esc = 取消
 5. 「刷新」按钮同一行放置查询框，支持按名称/平台模糊查询（回车或「查询」按钮触发，
    「重置」清空查询并恢复默认排序）；工具栏右侧显示"共 N 个短剧（更新中 X 个，
    已完结 Y 个）"及当前查询关键词，统计数量跟随查询结果；旧数据的空状态启动时自动回填
 6. 观看状态为下拉选择（更新中/已完结，默认更新中），旧数据自动迁移
 7. 观看平台为自由输入框，默认"红果短剧"
 8. 开始观看时间仅在初次新增时可修改，之后只读
 9. 记录并恢复：窗口大小位置、字体大小（表格列宽自动适配，无需记忆）；
    工具栏字号下拉框实时调整（默认 16）
10. 时间通过「选择时间」按钮弹出独立选择框，精确到年月日时分秒；选择框内置"当前时间"按钮，
    一键填入当前系统时间后可再微调
11. 表格横线竖线全部绘制显示，各列按配置对齐（短剧名称左对齐，其余居中）；
    行底色斑马纹，选中行高亮；单元格文字过长自动截断并显示省略号
12. 短剧名称唯一（弹窗内校验 + 数据库唯一索引兜底）
13. 第几季/观看平台/开始观看时间/最后观看时间/状态 列宽按内容自动适配，内容左右
    各留 2 个空格宽度；短剧名称列宽 = 画布剩余宽度，随窗口拉伸/压缩自动伸缩，
    右侧各列始终贴表格右边缘对齐（窗口过窄时名称列保最小宽并横向滚动）；
    非名称列边界拖拽调宽时显示左右箭头光标提示；表格支持滚轮与横竖滚动条；
    数字微调框（第几季/时间各字段）为经典样式，上下箭头均分控件高度；
    编辑弹窗中时间输入框按当前字体动态定宽（fontMetrics 计算），保证完整显示
    "yyyy-MM-dd HH:mm:ss"，任何字号下都不截断
14. 使用 Python pyqt5 + sqlite3
15. 新增/修改/删除自动写入操作记录（op_log 表：操作时间 + 操作信息），修改记录
    逐项写明差异（如"修改短剧《X》：第几季 由 1 改为 2"），仅保留最新 100 条；
    默认按操作时间降序，点列头可切换排序；工具栏「操作记录」按钮切换页面，
    页内按钮变「返回」切回追剧记录
16. 工具栏「导出」按钮把当前显示的追剧记录（跟随查询过滤与排序）导出为 CSV 文件
    （UTF-8-BOM 编码，Excel 直接打开中文不乱码；首行为列标题，不含数据库 id）
17. 启动失败时完整报错写入脚本同目录 startup_error.log，便于排查
18. 全局禁用弹窗标题栏「?」上下文帮助按钮，弹窗标题栏仅保留标准按钮
19. 应用图标由代码绘制（电影胶片 + 播放键，紫红渐变圆角底），主窗口、所有弹窗
    与任务栏共用，保持单文件、无需外部图片资源
"""

import csv
import os
import sqlite3
import sys

from PyQt5.QtCore import (
    QDateTime, QEvent, QPointF, QSettings, QSortFilterProxyModel, Qt, QTimer,
)
from PyQt5.QtGui import (
    QBrush, QColor, QIcon, QLinearGradient, QPalette, QPainter, QPixmap,
    QPolygonF, QStandardItem, QStandardItemModel,
)
from PyQt5.QtWidgets import (
    QApplication, QComboBox, QDateTimeEdit, QDialog, QFileDialog,
    QFormLayout, QHBoxLayout, QHeaderView, QLabel, QLineEdit, QMessageBox,
    QPushButton, QSpinBox, QStackedWidget, QTableView, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget,
)

TIME_FMT = "yyyy-MM-dd HH:mm:ss"  # display/storage format for all datetimes
COLUMNS = ["短剧名称", "第几季", "观看平台", "开始观看时间", "最后观看时间", "观看状态"]  # drama table headers
LOG_COLUMNS = ["操作时间", "操作信息"]  # operation log table headers
STATUSES = ["更新中", "已完结"]  # watch status options
DEFAULT_PLATFORM = "红果短剧"  # pre-filled platform for new records
DEFAULT_SORT_COL = 4          # 默认按"最后观看时间"升序
MIN_NAME_WIDTH = 160          # 窗口过窄时名称列保最小宽并横向滚动
LOG_LIMIT = 100               # 操作记录仅保留最新 100 条

# path of the local SQLite database, always next to this script
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "drama.db")


def make_app_icon():
    """Draw the app icon in code: film-strip frame + white play button.

    Keeps the app single-file (no external .ico/.png needed). The same
    icon is used by the main window, all dialogs and the taskbar.
    """
    size = 256
    pm = QPixmap(size, size)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)

    # rounded gradient background (violet -> rose, cinema vibe)
    grad = QLinearGradient(0, 0, size, size)
    grad.setColorAt(0.0, QColor("#7b4bd6"))
    grad.setColorAt(1.0, QColor("#e0426e"))
    p.setPen(Qt.NoPen)
    p.setBrush(QBrush(grad))
    p.drawRoundedRect(8, 8, size - 16, size - 16, 52, 52)

    # film sprocket holes: two rows of small rounded squares
    p.setBrush(QColor(255, 255, 255, 215))
    hole_w, hole_h = 22, 16
    n = 6
    gap = (size - n * hole_w) / (n + 1)
    for row_y in (30, size - 30 - hole_h):
        x = gap
        for _ in range(n):
            p.drawRoundedRect(int(x), int(row_y), hole_w, hole_h, 4, 4)
            x += hole_w + gap

    # white play triangle in the center
    p.setBrush(QColor("#ffffff"))
    tri = QPolygonF([
        QPointF(size * 0.40, size * 0.36),
        QPointF(size * 0.40, size * 0.64),
        QPointF(size * 0.70, size * 0.50),
    ])
    p.drawPolygon(tri)
    p.end()
    return QIcon(pm)

# classic spinbox style: up/down arrows split the control height evenly
APP_QSS = """
QSpinBox::up-button, QDoubleSpinBox::up-button, QDateTimeEdit::up-button {
    subcontrol-origin: border; subcontrol-position: top right;
    width: 16px; border-left: 1px solid #b8b8b8;
    border-bottom: 1px solid #b8b8b8; background: #f3f3f3;
}
QSpinBox::down-button, QDoubleSpinBox::down-button, QDateTimeEdit::down-button {
    subcontrol-origin: border; subcontrol-position: bottom right;
    width: 16px; border-left: 1px solid #b8b8b8; background: #f3f3f3;
}
"""


# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------

def get_conn():
    """Open a new SQLite connection to the local drama database."""
    # longer busy timeout so a second instance won't fail with
    # "database is locked" while the first one is writing
    return sqlite3.connect(DB_PATH, timeout=10)


def init_db():
    """Create tables / migrate old data (empty status backfilled)."""
    conn = get_conn()
    conn.execute("PRAGMA journal_mode=WAL")   # allow multi-instance access
    c = conn.cursor()
    c.execute(
        """CREATE TABLE IF NOT EXISTS dramas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            season INTEGER NOT NULL DEFAULT 1,
            platform TEXT NOT NULL DEFAULT '红果短剧',
            start_time TEXT NOT NULL,
            last_time TEXT NOT NULL,
            status TEXT)"""
    )
    # unique index as a hard guarantee against duplicate drama names
    c.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_dramas_name ON dramas(name)")
    cols = [r[1] for r in c.execute("PRAGMA table_info(dramas)").fetchall()]
    if "status" not in cols:
        c.execute("ALTER TABLE dramas ADD COLUMN status TEXT DEFAULT '更新中'")
    # migrate old rows: empty/NULL status -> 更新中
    c.execute("UPDATE dramas SET status='更新中' WHERE status IS NULL OR status=''")
    c.execute(
        """CREATE TABLE IF NOT EXISTS op_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            op_time TEXT NOT NULL,
            op_info TEXT NOT NULL)"""
    )
    conn.commit()
    conn.close()


def add_op_log(op_info):
    """Append an operation record and keep only the newest LOG_LIMIT rows."""
    conn = get_conn()
    c = conn.cursor()
    c.execute(
        "INSERT INTO op_log (op_time, op_info) VALUES (?, ?)",
        (QDateTime.currentDateTime().toString(TIME_FMT), op_info),
    )
    c.execute(
        """DELETE FROM op_log WHERE id NOT IN (
               SELECT id FROM op_log ORDER BY id DESC LIMIT ?)""",
        (LOG_LIMIT,),
    )
    conn.commit()
    conn.close()


def name_exists(name, exclude_id=None):
    """Return True if a drama named `name` exists.

    `exclude_id` skips one row so an edit can keep its own name.
    """
    conn = get_conn()
    if exclude_id is None:
        row = conn.execute("SELECT 1 FROM dramas WHERE name = ?", (name,)).fetchone()
    else:
        row = conn.execute(
            "SELECT 1 FROM dramas WHERE name = ? AND id != ?", (name, exclude_id)
        ).fetchone()
    conn.close()
    return row is not None




# ---------------------------------------------------------------------------
# Filter proxy: header sorting + fuzzy search over name / platform
# ---------------------------------------------------------------------------

class DramaFilterProxy(QSortFilterProxyModel):
    """Proxy model: header sorting + fuzzy search over name / platform."""

    def __init__(self, parent=None):
        """Set up an empty keyword (no filtering)."""
        super().__init__(parent)
        self.keyword = ""  # current search keyword (empty = show all)

    def set_keyword(self, kw):
        """Set the search keyword and re-apply the filter immediately."""
        self.keyword = (kw or "").strip().lower()
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        """Keep a row if the keyword matches its name or platform."""
        if not self.keyword:
            return True
        m = self.sourceModel()
        name = m.index(source_row, 0, source_parent).data(Qt.DisplayRole) or ""
        platform = m.index(source_row, 2, source_parent).data(Qt.DisplayRole) or ""
        return (self.keyword in str(name).lower()
                or self.keyword in str(platform).lower())


# ---------------------------------------------------------------------------
# Time picker: accurate to seconds, with a "current time" quick button
# ---------------------------------------------------------------------------

class DateTimePickerDialog(QDialog):
    """Modal time picker: second-accurate datetime + "current time" quick button."""

    def __init__(self, parent=None, title="选择时间", initial=None):
        """Build the picker UI; `initial` seeds the editor (defaults to now)."""
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        lay = QVBoxLayout(self)  # top-to-bottom: label, editor, buttons
        lay.addWidget(QLabel("时间（精确到秒）："))
        self.dt_edit = QDateTimeEdit(initial or QDateTime.currentDateTime())  # falls back to now
        self.dt_edit.setDisplayFormat(TIME_FMT)
        self.dt_edit.setCalendarPopup(True)  # popup calendar for fast date picking
        lay.addWidget(self.dt_edit)

        row = QHBoxLayout()  # bottom row: [当前时间] ... [确定][取消]
        btn_now = QPushButton("当前时间")
        btn_now.clicked.connect(self._fill_now)
        row.addWidget(btn_now)
        row.addStretch()
        btn_ok = QPushButton("确定")
        btn_ok.setDefault(True)
        btn_ok.clicked.connect(self.accept)
        btn_cancel = QPushButton("取消")
        btn_cancel.clicked.connect(self.reject)
        row.addWidget(btn_ok)
        row.addWidget(btn_cancel)
        lay.addLayout(row)
        self.resize(360, 150)

    def _fill_now(self):
        """Quick button: fill the editor with the current system time."""
        self.dt_edit.setDateTime(QDateTime.currentDateTime())

    def get_time_str(self):
        """Return the picked datetime as a TIME_FMT formatted string."""
        return self.dt_edit.dateTime().toString(TIME_FMT)




# ---------------------------------------------------------------------------
# Add / edit dialog
# ---------------------------------------------------------------------------

class DramaEditDialog(QDialog):
    """Add / edit dialog with quick buttons and time pickers.

    `record` is None for add mode, otherwise the record dict to edit.
    """

    def __init__(self, parent=None, record=None):
        """Build the form; fill values from `record` in edit mode."""
        super().__init__(parent)
        self.record = record  # original record dict (edit mode), None (add mode)
        self.is_new = record is None  # True = adding, False = editing
        if self.is_new:
            self.setWindowTitle("新增短剧")
        else:
            self.setWindowTitle("修改短剧《%s》" % record["name"])

        form = QFormLayout()  # label: field rows for the six attributes
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        self.name_edit = QLineEdit()  # drama name (unique, validated on save)
        self.season_spin = QSpinBox()  # season number, 1..9999
        self.season_spin.setRange(1, 9999)
        self.season_spin.setFixedWidth(90)
        self.platform_edit = QLineEdit(DEFAULT_PLATFORM)  # free-text platform
        self.status_combo = QComboBox()  # watch status dropdown
        self.status_combo.addItems(STATUSES)

        # start time: editable only on initial creation
        self.start_edit = QLineEdit()  # read-only, filled by the picker
        self.start_edit.setReadOnly(True)
        self.start_btn = QPushButton("选择时间")  # opens the time picker
        start_row = QHBoxLayout()  # editor + picker button on one line
        start_row.addWidget(self.start_edit, 1)
        start_row.addWidget(self.start_btn)

        # last watch time
        self.last_edit = QLineEdit()  # read-only, filled by the picker
        self.last_edit.setReadOnly(True)
        self.last_btn = QPushButton("选择时间")  # opens the time picker
        last_row = QHBoxLayout()  # editor + picker button on one line
        last_row.addWidget(self.last_edit, 1)
        last_row.addWidget(self.last_btn)

        form.addRow("短剧名称：", self.name_edit)
        form.addRow("第几季：", self.season_spin)
        form.addRow("观看平台：", self.platform_edit)
        form.addRow("开始观看时间：", start_row)
        form.addRow("最后观看时间：", last_row)
        form.addRow("观看状态：", self.status_combo)

        # bottom row: quick buttons at the left, save/cancel at the right;
        # quick buttons only apply to the form, saved to DB only on 保存
        quick_row = QHBoxLayout()  # [已更新][未更新] ... [保存/确定][取消]
        self.btn_updated = QPushButton("已更新")
        self.btn_updated.setToolTip("第几季自动加 1，最后观看时间改为当前时间")
        self.btn_updated.clicked.connect(self._on_updated)
        self.btn_not_updated = QPushButton("未更新")
        self.btn_not_updated.setToolTip("最后观看时间改为当前时间")
        self.btn_not_updated.clicked.connect(self._on_not_updated)
        quick_row.addWidget(self.btn_updated)
        quick_row.addWidget(self.btn_not_updated)
        quick_row.addStretch()
        btn_save = QPushButton("保存" if self.is_new else "确定")  # default button
        btn_save.setDefault(True)
        btn_save.clicked.connect(self._on_save)
        btn_cancel = QPushButton("取消")
        btn_cancel.clicked.connect(self.reject)
        quick_row.addWidget(btn_save)    # save/confirm at the right end of the same row
        quick_row.addWidget(btn_cancel)

        lay = QVBoxLayout(self)  # dialog layout: form + single bottom button row
        lay.addLayout(form)
        lay.addLayout(quick_row)

        self.start_btn.clicked.connect(self._pick_start)
        self.last_btn.clicked.connect(self._pick_last)

        # time fields wide enough to fully show "yyyy-MM-dd HH:mm:ss"
        fm = self.start_edit.fontMetrics()
        time_min_w = fm.horizontalAdvance("2026-12-30 15:58:08 ") + 40
        self.start_edit.setMinimumWidth(time_min_w)
        self.last_edit.setMinimumWidth(time_min_w)

        if self.is_new:
            now = QDateTime.currentDateTime().toString(TIME_FMT)
            self.start_edit.setText(now)
            self.last_edit.setText(now)

        # edit mode: start time becomes read-only (picker disabled too)
        if not self.is_new:
            self.name_edit.setText(record["name"])
            self.season_spin.setValue(int(record["season"]))
            self.platform_edit.setText(record["platform"])
            self.start_edit.setText(record["start_time"])
            self.last_edit.setText(record["last_time"])
            si = STATUSES.index(record["status"]) if record["status"] in STATUSES else 0
            self.status_combo.setCurrentIndex(si)
            self.start_btn.setEnabled(False)

        # Enter = save/confirm, Esc = cancel (dialog default)
        for w in (self.name_edit, self.platform_edit):
            w.returnPressed.connect(self._on_save)
        self.setFixedSize(self.sizeHint())

    def _pick_start(self):
        """Open the time picker for the start time and apply the result."""
        dlg = DateTimePickerDialog(
            self, "选择开始观看时间",
            QDateTime.fromString(self.start_edit.text(), TIME_FMT))
        if dlg.exec_() == QDialog.Accepted:
            self.start_edit.setText(dlg.get_time_str())

    def _pick_last(self):
        """Open the time picker for the last watch time and apply the result."""
        dlg = DateTimePickerDialog(
            self, "选择最后观看时间",
            QDateTime.fromString(self.last_edit.text(), TIME_FMT))
        if dlg.exec_() == QDialog.Accepted:
            self.last_edit.setText(dlg.get_time_str())

    def _now_str(self):
        """Current system time as a TIME_FMT formatted string."""
        return QDateTime.currentDateTime().toString(TIME_FMT)

    def _on_updated(self):
        """已更新 quick button: season +1 and last time = now."""
        self.season_spin.setValue(self.season_spin.value() + 1)
        self.last_edit.setText(self._now_str())

    def _on_not_updated(self):
        """未更新 quick button: only set last time = now."""
        self.last_edit.setText(self._now_str())

    def _on_save(self):
        """Validate the form (name non-empty, unique) then accept the dialog."""
        name = self.name_edit.text().strip()
        if not name:
            QMessageBox.warning(self, "提示", "短剧名称不能为空！")
            self.name_edit.setFocus()
            return
        exclude = None if self.is_new else self.record["id"]  # keep own name when editing
        if name_exists(name, exclude):
            QMessageBox.warning(self, "提示", "短剧名称《%s》已存在！" % name)
            self.name_edit.setFocus()
            return
        self.accept()

    def get_values(self):
        """Collect all six fields as a dict for the caller to store."""
        return {
            "name": self.name_edit.text().strip(),
            "season": self.season_spin.value(),
            "platform": self.platform_edit.text().strip() or DEFAULT_PLATFORM,
            "start_time": self.start_edit.text(),
            "last_time": self.last_edit.text(),
            "status": self.status_combo.currentText(),
        }




# ---------------------------------------------------------------------------
# Table view: auto column fitting (name column fills remaining width)
# ---------------------------------------------------------------------------

class DramaTable(QTableView):
    """Drama table: row selection, zebra stripes, grid lines, no in-cell editing."""

    def __init__(self, parent=None):
        """Configure look & feel; `fit_cb` is wired up by MainWindow."""
        super().__init__(parent)
        self.fit_cb = None  # callback that refits column widths (set by MainWindow)
        self.setSelectionBehavior(QTableView.SelectRows)
        self.setSelectionMode(QTableView.SingleSelection)
        self.setEditTriggers(QTableView.NoEditTriggers)
        self.setAlternatingRowColors(True)
        self.setTextElideMode(Qt.ElideRight)
        self.setWordWrap(False)
        self.setGridStyle(Qt.SolidLine)
        self.verticalHeader().setVisible(False)
        self.verticalHeader().setDefaultSectionSize(28)
        header = self.horizontalHeader()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setSectionsClickable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

    def resizeEvent(self, event):
        """Refit columns whenever the table itself is resized."""
        super().resizeEvent(event)
        if self.fit_cb:
            self.fit_cb()

    def eventFilter(self, obj, event):
        """Watch the viewport: resize (e.g. scrollbar appearing) also refits."""
        # viewport resize (e.g. scrollbar appearing) also triggers refit
        if obj is self.viewport() and event.type() == QEvent.Resize:
            if self.fit_cb:
                self.fit_cb()
        return super().eventFilter(obj, event)


FONT_SIZES = ["12", "13", "14", "16", "18", "20", "22"]  # toolbar font-size choices




class MainWindow(QWidget):
    """Main window: drama table + operation log page + toolbar actions."""

    def __init__(self):
        """Build UI, restore saved settings, and load data from the DB."""
        super().__init__()
        self.setWindowTitle("追剧记录管理器")
        self.records = {}          # id -> record dict (mirror of the DB rows)
        self._fitting = False      # guard against refit recursion
        self.settings = QSettings("ClineSR", "DramaManager")  # window/font persistence

        self.model = QStandardItemModel(0, len(COLUMNS), self)  # source data model
        self.model.setHorizontalHeaderLabels(COLUMNS)
        self.proxy = DramaFilterProxy(self)  # sorting + fuzzy filtering on top of model
        self.proxy.setSourceModel(self.model)

        self.table = DramaTable(self)  # main drama table (page 0)
        self.table.setModel(self.proxy)
        self.table.setSortingEnabled(True)
        self.table.fit_cb = self.fit_columns  # table tells us to refit on resize
        self.table.viewport().installEventFilter(self)
        self.table.horizontalHeader().sectionResized.connect(
            self._on_section_resized)
        self.table.doubleClicked.connect(self._on_double_click)

        # zebra stripe & selection highlight colors
        pal = self.table.palette()
        pal.setColor(QPalette.AlternateBase, QColor(240, 244, 250))
        pal.setColor(QPalette.Highlight, QColor(0, 120, 215))
        pal.setColor(QPalette.HighlightedText, QColor(255, 255, 255))
        self.table.setPalette(pal)

        # --- operation log page ---
        self.log_table = QTableWidget(0, len(LOG_COLUMNS), self)  # log page (page 1)
        self.log_table.setHorizontalHeaderLabels(LOG_COLUMNS)
        self.log_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.log_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.log_table.setAlternatingRowColors(True)
        self.log_table.setWordWrap(False)
        self.log_table.verticalHeader().setVisible(False)
        self.log_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.log_table.horizontalHeader().setSortIndicatorShown(True)

        self.stack = QStackedWidget()  # page switcher: drama table <-> log page
        self.stack.addWidget(self.table)      # page 0: drama records
        self.stack.addWidget(self.log_table)  # page 1: operation log

        self._build_toolbar()  # create the toolbar before the layout uses it

        lay = QVBoxLayout(self)
        lay.setContentsMargins(6, 6, 6, 6)
        lay.setSpacing(6)
        lay.addWidget(self._toolbar)
        lay.addWidget(self.stack, 1)

        # restore window geometry and font size
        geo = self.settings.value("geometry")
        if geo is not None:
            self.restoreGeometry(geo)
        else:
            self.resize(1000, 560)
        # default font size 16; one-time migration ignores the value saved
        # by older versions so the new default takes effect, after that the
        # user's own choice is remembered
        size = self.settings.value("font_size", "16")
        if size not in FONT_SIZES:
            size = "16"
        if not self.settings.value("font_default_migrated", False, type=bool):
            size = "16"
            self.settings.setValue("font_default_migrated", True)
        self.font_combo.blockSignals(True)
        self.font_combo.setCurrentText(size)
        self.font_combo.blockSignals(False)
        self.apply_font_size(int(size), refit=False)
        QTimer.singleShot(0, self.fit_columns)

        self.load_data(reset_sort=True)

    # -- toolbar ----------------------------------------------------------

    def _build_toolbar(self):
        """Create the toolbar: CRUD buttons, query area, export/log, stats, font."""
        self._toolbar = QWidget(self)
        row = QHBoxLayout(self._toolbar)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(6)

        self.btn_add = QPushButton("新增")
        self.btn_add.clicked.connect(self.on_add)
        self.btn_edit = QPushButton("修改")
        self.btn_edit.clicked.connect(self.on_edit)
        self.btn_delete = QPushButton("删除")
        self.btn_delete.clicked.connect(self.on_delete)
        self.btn_refresh = QPushButton("刷新")
        self.btn_refresh.clicked.connect(self.on_refresh)
        for b in (self.btn_add, self.btn_edit, self.btn_delete, self.btn_refresh):
            row.addWidget(b)

        # query area: label + input + query/reset buttons
        self.query_label = QLabel("查询:")
        row.addWidget(self.query_label)
        self.search_edit = QLineEdit()  # fuzzy search over name / platform
        self.search_edit.setPlaceholderText("名称/平台")
        self.search_edit.setFixedWidth(220)
        self.search_edit.returnPressed.connect(self.on_query)  # Enter triggers search
        row.addWidget(self.search_edit)
        self.btn_query = QPushButton("查询")
        self.btn_query.clicked.connect(self.on_query)
        self.btn_reset = QPushButton("重置")
        self.btn_reset.clicked.connect(self.on_reset)
        row.addWidget(self.btn_query)
        row.addWidget(self.btn_reset)

        self.btn_export = QPushButton("导出")
        self.btn_export.clicked.connect(self.on_export)
        self.btn_log = QPushButton("操作记录")
        self.btn_log.clicked.connect(self.on_toggle_page)
        # 导出/操作记录 placed at the right side, near the stats label
        row.addStretch()
        row.addWidget(self.btn_export)
        row.addWidget(self.btn_log)

        # 2-space gap between 操作记录 and the stats text
        fm = self.fontMetrics()
        row.addSpacing(fm.horizontalAdvance("  "))

        # stats label at the right, before the font-size area
        self.stats_label = QLabel("")
        row.addWidget(self.stats_label)

        row.addWidget(QLabel("字号:"))
        self.font_combo = QComboBox()  # instant font-size selector
        self.font_combo.addItems(FONT_SIZES)
        self.font_combo.setFixedWidth(60)
        self.font_combo.currentTextChanged.connect(
            lambda s: self.apply_font_size(int(s)))
        row.addWidget(self.font_combo)



    # -- data loading / sorting / stats ------------------------------------

    def load_data(self, reset_sort=False):
        """Reload all rows from the DB into the model.

        `reset_sort` restores the default sort (last time ascending);
        otherwise the current header sort indicator is kept.
        """
        # decide the sort to apply after reload
        if reset_sort:
            sort_col, sort_order = DEFAULT_SORT_COL, Qt.AscendingOrder
        else:
            hdr = self.table.horizontalHeader()
            sort_col = hdr.sortIndicatorSection()
            sort_order = hdr.sortIndicatorOrder()

        self.model.setRowCount(0)  # clear the model before refilling
        self.records = {}  # rebuild the id -> record mirror
        conn = get_conn()
        rows = conn.execute(
            """SELECT id, name, season, platform, start_time, last_time, status
               FROM dramas ORDER BY id"""
        ).fetchall()
        conn.close()

        aligns = [Qt.AlignLeft | Qt.AlignVCenter] + \
                 [Qt.AlignCenter | Qt.AlignVCenter] * (len(COLUMNS) - 1)  # name left, rest centered
        for did, name, season, platform, st, lt, status in rows:
            values = [name, int(season), platform, st, lt, status]
            self.records[did] = {  # keep raw values for edit/delete logic
                "id": did, "name": name, "season": int(season),
                "platform": platform, "start_time": st,
                "last_time": lt, "status": status,
            }
            items = []  # one QStandardItem per column
            for col, v in enumerate(values):
                it = QStandardItem()
                it.setData(v, Qt.DisplayRole)
                it.setTextAlignment(aligns[col])
                if col == 0:
                    it.setData(did, Qt.UserRole)  # hide the DB id in the name column
                items.append(it)
            self.model.appendRow(items)

        # apply the sort (default = last_time ascending on open / refresh)
        self.table.horizontalHeader().setSortIndicator(sort_col, sort_order)
        self.proxy.sort(sort_col, sort_order)
        self.proxy.set_keyword(self.search_edit.text())  # re-apply current query
        self.update_stats()
        self.fit_columns()

    def update_stats(self):
        """Refresh the toolbar stats label from the currently filtered rows."""
        total = self.proxy.rowCount()  # count over the filtered (proxy) view
        updating = finished = 0
        for r in range(total):
            st = self.proxy.index(r, 5).data(Qt.DisplayRole)  # status column
            if st == "更新中":
                updating += 1
            else:
                finished += 1
        text = "共 %d 个短剧（更新中 %d 个，已完结 %d 个）" % (
            total, updating, finished)
        kw = self.search_edit.text().strip()  # append keyword when a query is active
        if kw:
            text += "　关键词：%s" % kw
        self.stats_label.setText(text)

    # -- column fitting -----------------------------------------------------

    def fit_columns(self):
        """Fit column widths: name column takes the remaining viewport width.

        Other columns get content-based width plus a 2-space pad each side.
        """
        if self._fitting:
            return
        self._fitting = True
        try:
            table = self.table
            fm = table.fontMetrics()
            space_w = fm.horizontalAdvance(" ")
            pad = space_w * 2  # each side keeps a 2-space width
            hdr = table.horizontalHeader()
            hdr.setSectionResizeMode(0, QHeaderView.Fixed)  # name column set manually
            other_total = 0
            for col in range(1, len(COLUMNS)):
                w = max(table.sizeHintForColumn(col), hdr.sectionSizeHint(col))  # content vs header
                w += pad * 2
                table.setColumnWidth(col, w)
                other_total += w
            remaining = table.viewport().width() - other_total
            table.setColumnWidth(0, max(remaining, MIN_NAME_WIDTH))  # name fills the rest
        finally:
            self._fitting = False



    def _on_section_resized(self, col, old, new):
        """Compensate for user-dragged non-name columns.

        Keeps the right columns flush with the right edge by adjusting
        the name column width.
        """
        # user drags a non-name column: keep right columns flush with the
        # right edge by adjusting the name column width
        if self._fitting or col == 0:
            return
        self._fitting = True
        try:
            table = self.table
            other_total = sum(table.columnWidth(c) for c in range(1, len(COLUMNS)))
            remaining = table.viewport().width() - other_total
            table.setColumnWidth(0, max(remaining, MIN_NAME_WIDTH))
        finally:
            self._fitting = False

    # -- toolbar actions -----------------------------------------------------

    def on_query(self):
        """Apply the search keyword from the query box to the proxy."""
        self.proxy.set_keyword(self.search_edit.text())
        self.update_stats()

    def on_reset(self):
        """Clear the query and reload with the default sort."""
        self.search_edit.clear()
        self.load_data(reset_sort=True)

    def on_refresh(self):
        """Reload data: keep current query, restore default sort."""
        # reload data: keep current query, restore default sort
        self.load_data(reset_sort=True)

    def _selected_id(self):
        """DB id of the selected row, or None if nothing is selected."""
        idx = self.table.currentIndex()
        if not idx.isValid():
            return None
        src = self.proxy.mapToSource(idx)
        item = self.model.item(src.row(), 0)
        return item.data(Qt.UserRole) if item else None

    def on_add(self):
        """Open the add dialog and insert a new row + operation log on accept."""
        dlg = DramaEditDialog(self)
        if dlg.exec_() != QDialog.Accepted:
            return
        v = dlg.get_values()
        conn = get_conn()
        try:
            conn.execute(
                """INSERT INTO dramas (name, season, platform, start_time,
                   last_time, status) VALUES (?, ?, ?, ?, ?, ?)""",
                (v["name"], v["season"], v["platform"], v["start_time"],
                 v["last_time"], v["status"]),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "提示", "短剧名称《%s》已存在！" % v["name"])
            conn.close()
            return
        conn.close()
        add_op_log(
            "新增短剧《%s》（第几季:%d，观看平台:%s，开始观看时间:%s，"
            "最后观看时间:%s，观看状态:%s）"
            % (v["name"], v["season"], v["platform"], v["start_time"],
               v["last_time"], v["status"])
        )
        self.load_data()



    def on_edit(self):
        """Open the edit dialog for the currently selected row."""
        did = self._selected_id()
        if did is None:
            QMessageBox.information(self, "提示", "请先选中要修改的记录！")
            return
        self._open_edit_dialog(did)

    def _on_double_click(self, proxy_index):
        """Double-click a row: open the edit dialog for that record."""
        src = self.proxy.mapToSource(proxy_index)
        item = self.model.item(src.row(), 0)
        did = item.data(Qt.UserRole) if item else None
        if did is not None:
            self._open_edit_dialog(did)

    def _open_edit_dialog(self, did):
        """Edit one record: update the DB and write a per-field diff log."""
        old = self.records.get(did)  # pre-edit values, used for the diff log
        if old is None:
            return
        dlg = DramaEditDialog(self, old)
        if dlg.exec_() != QDialog.Accepted:
            return
        v = dlg.get_values()
        conn = get_conn()
        try:
            conn.execute(
                """UPDATE dramas SET name=?, season=?, platform=?,
                   start_time=?, last_time=?, status=? WHERE id=?""",
                (v["name"], v["season"], v["platform"], v["start_time"],
                 v["last_time"], v["status"], did),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "提示", "短剧名称《%s》已存在！" % v["name"])
            conn.close()
            return
        conn.close()
        # per-item diff log: list (label, old value, new value) for every field
        fields = [
            ("短剧名称", old["name"], v["name"]),
            ("第几季", str(old["season"]), str(v["season"])),
            ("观看平台", old["platform"], v["platform"]),
            ("开始观看时间", old["start_time"], v["start_time"]),
            ("最后观看时间", old["last_time"], v["last_time"]),
            ("观看状态", old["status"], v["status"]),
        ]
        diffs = ["%s 由 %s 改为 %s" % (lab, o, n) for lab, o, n in fields
                 if str(o) != str(n)]  # only changed fields are logged
        if diffs:
            add_op_log("修改短剧《%s》：%s" % (old["name"], "；".join(diffs)))
        else:
            add_op_log("修改短剧《%s》：无变更" % old["name"])
        self.load_data()

    def on_delete(self):
        """Delete the selected row after a confirmation question."""
        did = self._selected_id()
        if did is None:
            QMessageBox.information(self, "提示", "请先选中要删除的记录！")
            return
        rec = self.records.get(did)
        ret = QMessageBox.question(
            self, "确认删除", "确定删除短剧《%s》吗？此操作不可恢复。" % rec["name"],
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if ret != QMessageBox.Yes:
            return
        conn = get_conn()
        conn.execute("DELETE FROM dramas WHERE id=?", (did,))
        conn.commit()
        conn.close()
        add_op_log("删除短剧《%s》" % rec["name"])
        self.load_data()



    # -- export / log page / font / close ------------------------------------

    def on_export(self):
        """Export the currently visible rows (filtered + sorted) to a CSV file."""
        path, _ = QFileDialog.getSaveFileName(
            self, "导出 CSV", "追剧记录.csv", "CSV 文件 (*.csv)")
        if not path:
            return  # user cancelled the file dialog
        if not path.lower().endswith(".csv"):
            path += ".csv"  # always give the file a .csv extension
        # export rows follow the current query filter and sort order
        rows = []  # visible proxy rows in their displayed order
        for r in range(self.proxy.rowCount()):
            rows.append([
                self.proxy.index(r, c).data(Qt.DisplayRole)
                for c in range(len(COLUMNS))
            ])
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(COLUMNS)   # first row: column titles, no db id
            w.writerows(rows)
        QMessageBox.information(
            self, "导出成功", "已导出 %d 条记录到：\n%s" % (len(rows), path))

    def on_toggle_page(self):
        """Switch between the drama table page and the operation log page.

        Hides drama-only toolbar widgets while the log page is shown.
        """
        # widgets that only make sense on the drama records page
        drama_widgets = (self.btn_add, self.btn_edit, self.btn_delete,
                         self.btn_refresh, self.btn_export, self.query_label,
                         self.search_edit, self.btn_query, self.btn_reset)
        if self.stack.currentIndex() == 0:
            self.refresh_logs()
            self.stack.setCurrentIndex(1)
            self.btn_log.setText("返回")
            for w in drama_widgets:
                w.setVisible(False)
            self.stats_label.setVisible(False)
        else:
            self.stack.setCurrentIndex(0)
            self.btn_log.setText("操作记录")
            for w in drama_widgets:
                w.setVisible(True)
            self.stats_label.setVisible(True)

    def refresh_logs(self):
        """Refill the log table with the newest LOG_LIMIT operation records."""
        t = self.log_table  # shorthand used throughout the refill below
        t.setSortingEnabled(False)  # disable sorting while refilling
        t.setRowCount(0)
        conn = get_conn()
        rows = conn.execute(
            """SELECT op_time, op_info FROM op_log
               ORDER BY op_time DESC, id DESC LIMIT ?""",
            (LOG_LIMIT,),
        ).fetchall()
        conn.close()
        for r, (op_time, op_info) in enumerate(rows):
            t.insertRow(r)
            # one space before/after the time for readability
            t.setItem(r, 0, QTableWidgetItem(" %s " % op_time))
            t.setItem(r, 1, QTableWidgetItem(op_info))
        t.resizeColumnToContents(0)
        # default sort: op time descending, header click toggles
        t.setSortingEnabled(True)
        t.horizontalHeader().setSortIndicator(0, Qt.DescendingOrder)
        t.sortItems(0, Qt.DescendingOrder)

    def apply_font_size(self, size, refit=True):
        """Apply a new point size to the whole app and refit table columns."""
        app = QApplication.instance()
        f = app.font()
        f.setPointSize(int(size))
        app.setFont(f)
        # QApplication.setFont() only reliably affects widgets created
        # afterwards; force-update every existing widget immediately
        for w in app.allWidgets():
            w.setFont(f)
        if refit:
            self.fit_columns()
            QTimer.singleShot(0, self.fit_columns)

    def closeEvent(self, event):
        """Save window geometry and font size before the window closes."""
        self.settings.setValue("geometry", self.saveGeometry())
        self.settings.setValue("font_size", self.font_combo.currentText())
        super().closeEvent(event)


def main():
    """App entry point: error hooks, DB init, main window, event loop."""
    # log any startup failure next to the script for easy diagnosis
    def _excepthook(t, v, tb):
        """Write any unhandled exception traceback to startup_error.log."""
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "startup_error.log"), "a", encoding="utf-8") as f:
            import traceback
            traceback.print_exception(t, v, tb, file=f)
        sys.__excepthook__(t, v, tb)

    sys.excepthook = _excepthook
    if os.environ.get("QT_QPA_PLATFORM") == "offscreen":
        # window would be rendered on a virtual screen: invisible to the user
        sys.stderr.write(
            "[warn] QT_QPA_PLATFORM=offscreen is set: the window will NOT be "
            "visible. Remove it with:  Remove-Item Env:QT_QPA_PLATFORM\n")
    try:
        init_db()
    except Exception as e:
        sys.stderr.write("init_db failed: %r\n" % e)
        raise
    QApplication.setAttribute(Qt.AA_DisableWindowContextHelpButton)  # no "?" in dialog title bars
    app = QApplication(sys.argv)
    app.setStyle("Fusion")   # classic spinbox style: arrows split evenly
    app.setStyleSheet(APP_QSS)
    app.setWindowIcon(make_app_icon())  # drama icon for window + all dialogs + taskbar
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()








