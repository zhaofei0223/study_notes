"use strict";
/* 追剧记录管理器 —— 前端逻辑（原生 JS，无第三方依赖，配合 drama_web.py 的 /api/* 使用）
 *
 * 数据流：init() 读取字号并加载列表 -> 调用 /api/* 取 JSON -> 写入 state -> 渲染表格。
 * 界面状态全部集中在 state 对象里；只有字号会写回数据库 config 表，
 * 列宽手动拖拽结果仅存内存，刷新/重置/查询/内容变化后重新自动适配。
 */

/* ------------------------------ 列定义 ------------------------------
 * key    数据库字段名，同时作为排序参数 sort 的取值
 * label  表头显示文字
 * align  单元格对齐方式（left / center）
 * flex   是否为吸收剩余宽度的弹性列（每张表只有一列，即名称/信息列）
 * min    弹性列的最小宽度（px），窗口过窄时靠横向滚动查看
 * _th / _arrow  构建表头后回填的 DOM 引用，用于更新排序箭头
 */
const DRAMA_COLS = [
  { key: "name", label: "短剧名称", align: "left", flex: true, min: 140 },
  { key: "season", label: "第几季", align: "center" },
  { key: "platform", label: "观看平台", align: "center" },
  { key: "start_time", label: "开始观看时间", align: "center" },
  { key: "last_time", label: "最后观看时间", align: "center" },
  { key: "status", label: "观看状态", align: "center" },
];

const OP_COLS = [
  { key: "op_time", label: "操作时间", align: "center" },
  { key: "op_info", label: "操作信息", align: "left", flex: true, min: 240 },
];

const DEFAULT_DRAMA_SORT = { key: "last_time", order: "asc" };   // 打开时默认按最后观看时间升序
const DEFAULT_OP_SORT = { key: "op_time", order: "desc" };       // 操作记录默认按时间降序
const DEFAULT_FONT_SIZE = 16;    // 首次启动（数据库里没有字号记录时）的默认字号
const DEFAULT_OP_KEEP = 100;     // 操作记录条数上限的兜底值（正常由接口 keep 字段给出）

/* ------------------------------ 状态 ------------------------------ */
const state = {
  page: "drama",                        // 当前页：drama 追剧记录 / oplog 操作记录
  q: "",                                // 当前查询关键词（名称/平台模糊匹配）
  sort: DEFAULT_DRAMA_SORT.key,         // 追剧记录排序列
  order: DEFAULT_DRAMA_SORT.order,      // 追剧记录排序方向：asc / desc
  opSort: DEFAULT_OP_SORT.key,          // 操作记录排序列
  opOrder: DEFAULT_OP_SORT.order,       // 操作记录排序方向
  rows: [],                             // 当前显示的短剧记录（后端已按 sort/order 排好）
  opRows: [],                           // 当前显示的操作记录
  stats: { total: 0, updating: 0, finished: 0 },   // 统计数字（跟随当前查询结果）
  opTotal: 0,                           // 操作记录条数
  opKeep: DEFAULT_OP_KEEP,              // 操作记录保留上限（由接口 keep 返回）
  selectedId: null,                     // 单击选中的行 id（null 表示未选中）
  editingId: null,                      // 弹窗正在编辑的记录 id（null 表示新增）
  widths: {},                           // 追剧记录表手动拖拽的列宽（key -> px）
  opWidths: {},                         // 操作记录表手动拖拽的列宽
  fontSize: DEFAULT_FONT_SIZE,          // 当前字号(px)，同步到 <html> 的 font-size
};

/* ------------------------------ 小工具 ------------------------------ */
/** 按 id 取元素（全文件高频使用，简写） */
const $ = (id) => document.getElementById(id);

/** 数字补零成两位，用于拼装日期时间字符串 */
function pad2(n) {
  return String(n).padStart(2, "0");
}

/** 当前系统时间 -> "YYYY-MM-DDTHH:MM:SS"（datetime-local 用） */
function nowInput() {
  const d = new Date();
  return (
    d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate()) +
    "T" + pad2(d.getHours()) + ":" + pad2(d.getMinutes()) + ":" + pad2(d.getSeconds())
  );
}

/** 数据库时间 "YYYY-MM-DD HH:MM:SS" -> datetime-local 值 */
function toInputTime(value) {
  const text = String(value || "").trim();
  if (!text) return "";
  const iso = text.replace(" ", "T");
  return /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(iso) ? iso + ":00" : iso;
}

/** datetime-local 值 -> 数据库时间（补齐秒） */
function toDbTime(value) {
  const text = String(value || "").trim();
  if (!text) return "";
  const iso = text.replace("T", " ");
  return /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(iso) ? iso + ":00" : iso;
}

/** GET 请求封装：解析 JSON，HTTP 非 2xx 或 ok=false 时抛出带后端提示的错误 */
async function apiGet(url) {
  const resp = await fetch(url, { cache: "no-store" });   // 不缓存，保证看到最新数据
  let data = null;
  try {
    data = await resp.json();
  } catch (e) {
    data = null;                    // 响应不是 JSON（如服务异常）时按失败处理
  }
  if (!resp.ok || !data || data.ok === false) {
    throw new Error((data && data.error) || "请求失败（HTTP " + resp.status + "）");
  }
  return data;
}

/** POST 请求封装：body 序列化为 JSON，错误处理同 apiGet */
async function apiPost(url, body) {
  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  let data = null;
  try {
    data = await resp.json();
  } catch (e) {
    data = null;
  }
  if (!resp.ok || !data || data.ok === false) {
    throw new Error((data && data.error) || "请求失败（HTTP " + resp.status + "）");
  }
  return data;
}

let toastTimer = null;          // 气泡自动隐藏的定时器，重复提示时重置计时

/** 在页面底部显示 2.6 秒的轻提示气泡；isError 为真时使用红色样式 */
function toast(message, isError) {
  const el = $("toast");
  el.textContent = message;
  el.classList.toggle("error", !!isError);
  el.classList.remove("hidden");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.add("hidden"), 2600);
}

/* ------------------------------ 表头 / 渲染 ------------------------------ */
/** 生成表头单元格：文字 + 排序箭头 + （非弹性列）拖拽调宽手柄，并绑定点击排序 */
function buildHead(rowEl, cols) {
  rowEl.innerHTML = "";
  cols.forEach((col) => {
    const th = document.createElement("th");
    th.className = "align-" + col.align + (col.flex ? "" : " resizable");
    th.title = "点击按「" + col.label + "」排序（再次点击切换升/降序）";

    const text = document.createElement("span");
    text.className = "th-text";
    text.textContent = col.label;
    const arrow = document.createElement("span");
    arrow.className = "arrow";
    th.append(text, arrow);

    th.addEventListener("click", () => onSortClick(col.key));

    if (!col.flex) {
      // 非名称列：右缘拖拽调宽（col-resize 光标由 CSS 提供）
      const handle = document.createElement("span");
      handle.className = "resize-handle";
      handle.title = "拖拽调整本列宽度";
      handle.addEventListener("click", (e) => e.stopPropagation());
      handle.addEventListener("mousedown", (e) => startResize(e, col));
      th.appendChild(handle);
    }

    rowEl.appendChild(th);
    col._th = th;
    col._arrow = arrow;
  });
}

/** 刷新排序箭头：当前排序列显示 ▲/▼，其余列清空 */
function updateArrows(cols, sortKey, order) {
  cols.forEach((col) => {
    if (!col._arrow) return;
    col._arrow.textContent = col.key === sortKey ? (order === "asc" ? "▲" : "▼") : "";
  });
}

/** 取单元格文本：null/undefined 一律显示为空串 */
function cellText(col, row) {
  const value = row[col.key];
  return value === null || value === undefined ? "" : String(value);
}

/** 渲染追剧记录表：重建 tbody、恢复选中态与箭头，并按内容适配列宽 */
function renderDramas() {
  const body = $("dramaBody");
  body.innerHTML = "";
  ensureColgroup($("dramaCols"), DRAMA_COLS);

  const frag = document.createDocumentFragment();     // 一次性插入，避免逐行重排
  state.rows.forEach((row) => {
    const tr = document.createElement("tr");
    if (row.id === state.selectedId) tr.classList.add("selected");
    DRAMA_COLS.forEach((col) => {
      const td = document.createElement("td");
      const text = cellText(col, row);
      td.className = "align-" + col.align;
      td.textContent = text;
      td.title = text;                      // 被省略号截断时，悬停可看全文
      tr.appendChild(td);
    });
    tr.addEventListener("click", () => selectRow(row.id));      // 单击选中/取消选中
    tr.addEventListener("dblclick", () => openEdit(row.id));    // 双击行直接修改
    frag.appendChild(tr);
  });
  body.appendChild(frag);

  $("dramaEmpty").classList.toggle("hidden", state.rows.length > 0);
  syncRowButtons();
  updateArrows(DRAMA_COLS, state.sort, state.order);
  requestAnimationFrame(() => fitColumns(DRAMA_COLS, $("dramaTable"), $("dramaWrap"), $("dramaCols"), state.widths));
}

/** 渲染操作记录表（只读，无选中态） */
function renderOplog() {
  const body = $("oplogBody");
  body.innerHTML = "";
  ensureColgroup($("oplogCols"), OP_COLS);

  const frag = document.createDocumentFragment();
  state.opRows.forEach((row) => {
    const tr = document.createElement("tr");
    OP_COLS.forEach((col) => {
      const td = document.createElement("td");
      const text = cellText(col, row);
      td.className = "align-" + col.align;
      td.textContent = text;
      td.title = text;
      tr.appendChild(td);
    });
    frag.appendChild(tr);
  });
  body.appendChild(frag);

  $("oplogEmpty").classList.toggle("hidden", state.opRows.length > 0);
  updateArrows(OP_COLS, state.opSort, state.opOrder);
  requestAnimationFrame(() => fitColumns(OP_COLS, $("oplogTable"), $("oplogWrap"), $("oplogCols"), state.opWidths));
}

/** 单击行：选中该行；再次单击同一行则取消选中 */
function selectRow(id) {
  state.selectedId = state.selectedId === id ? null : id;
  const rows = $("dramaBody").children;     // tbody 行序与 state.rows 一一对应
  for (let i = 0; i < rows.length; i += 1) {
    const item = state.rows[i];
    rows[i].classList.toggle("selected", !!item && item.id === state.selectedId);
  }
  syncRowButtons();
}

/** 「修改」「删除」仅在选中某行且处于追剧记录页时可用 */
function syncRowButtons() {
  const enabled = state.page === "drama" && state.selectedId !== null;
  $("btnEdit").disabled = !enabled;
  $("btnDelete").disabled = !enabled;
}

/** 工具栏右侧统计文案：追剧页显示数量统计，操作记录页显示条数与保留上限 */
function updateStatsText() {
  const el = $("statText");
  if (state.page === "drama") {
    const s = state.stats;
    let text = "共 " + s.total + " 个短剧（更新中 " + s.updating + " 个，已完结 " + s.finished + " 个）";
    if (state.q) text += "　当前查询：" + state.q;
    el.textContent = text;
  } else {
    // 上限取接口返回的 keep，后端改 OPLOG_KEEP 时前端文案自动跟随
    el.textContent = "共 " + state.opTotal + " 条操作记录（仅保留最新 " + state.opKeep + " 条）";
  }
}

/** 使 <colgroup> 里的 <col> 数量与列数一致（列宽由 fitColumns 逐个赋值） */
function ensureColgroup(colgroup, cols) {
  while (colgroup.children.length < cols.length) {
    colgroup.appendChild(document.createElement("col"));
  }
  while (colgroup.children.length > cols.length) {
    colgroup.removeChild(colgroup.lastElementChild);
  }
}

/* --------------------------- 数据加载 / 排序 --------------------------- */
/**
 * 加载追剧记录
 * @param {"keep"|"refresh"|"reset"} mode
 *   keep    —— 保持当前查询与排序（翻页/排序/增删改后刷新数据）
 *   refresh —— 重新加载并恢复默认「最后观看时间升序」，保留查询关键词
 *   reset   —— 在 refresh 基础上再清空查询关键词与选中行
 */
async function loadDramas(mode) {
  if (mode === "refresh" || mode === "reset") {
    state.sort = DEFAULT_DRAMA_SORT.key;
    state.order = DEFAULT_DRAMA_SORT.order;
    state.widths = {};                 // 列宽自动适配，不记忆
    if (mode === "reset") {
      state.q = "";
      state.selectedId = null;
      $("searchBox").value = "";
    }
  }
  try {
    const url =
      "/api/list?q=" + encodeURIComponent(state.q) +
      "&sort=" + encodeURIComponent(state.sort) +
      "&order=" + encodeURIComponent(state.order);
    const data = await apiGet(url);
    state.rows = data.items || [];
    state.stats = {
      total: data.total || 0,
      updating: data.updating || 0,
      finished: data.finished || 0,
    };
    if (!state.rows.some((r) => r.id === state.selectedId)) state.selectedId = null;
    renderDramas();
    updateStatsText();
  } catch (err) {
    toast("加载失败：" + err.message, true);
  }
}

/**
 * 加载操作记录
 * @param {boolean} resetView  true 时恢复默认「操作时间降序」并清空手动列宽
 */
async function loadOplog(resetView) {
  if (resetView) {
    state.opSort = DEFAULT_OP_SORT.key;
    state.opOrder = DEFAULT_OP_SORT.order;
    state.opWidths = {};
  }
  try {
    const url =
      "/api/oplog?sort=" + encodeURIComponent(state.opSort) +
      "&order=" + encodeURIComponent(state.opOrder);
    const data = await apiGet(url);
    state.opRows = data.items || [];
    state.opTotal = data.total || 0;
    state.opKeep = data.keep || DEFAULT_OP_KEEP;   // 保留上限以后端为准
    renderOplog();
    updateStatsText();
  } catch (err) {
    toast("加载操作记录失败：" + err.message, true);
  }
}

/** 点击列头：同一列则切换升/降序，换列则用该列默认排序方向（功能 11） */
function onSortClick(key) {
  if (state.page === "drama") {
    if (state.sort === key) {
      state.order = state.order === "asc" ? "desc" : "asc";   // 再次点击切换升/降序
    } else {
      state.sort = key;
      state.order = "asc";
    }
    loadDramas("keep");
  } else {
    if (state.opSort === key) {
      state.opOrder = state.opOrder === "asc" ? "desc" : "asc";
    } else {
      state.opSort = key;
      state.opOrder = key === "op_time" ? "desc" : "asc";     // 时间列首点降序（最新在前）
    }
    loadOplog(false);
  }
}

/* --------------------------- 列宽自动适配 --------------------------- */
const measureCanvas = document.createElement("canvas");
const measureCtx = measureCanvas.getContext("2d");   // 用 canvas 测量文本像素宽度

/** 以 fontEl 的字体测量 text 的像素宽度（列宽自动适配的基础） */
function textPx(fontEl, text) {
  const cs = getComputedStyle(fontEl);
  measureCtx.font = cs.fontStyle + " " + cs.fontWeight + " " + cs.fontSize + " " + cs.fontFamily;
  return measureCtx.measureText(String(text === null || text === undefined ? "" : text)).width;
}

/** 按表格 id 取出该表的列定义、容器、colgroup 与手动列宽集合 */
function tableContext(table) {
  if (table.id === "oplogTable") {
    return { cols: OP_COLS, wrap: $("oplogWrap"), colgroup: $("oplogCols"), widths: state.opWidths };
  }
  return { cols: DRAMA_COLS, wrap: $("dramaWrap"), colgroup: $("dramaCols"), widths: state.widths };
}

/**
 * 非名称列宽 = 内容宽 + 左右各 2 个空格；名称列吃掉剩余宽度，
 * 保证右侧各列始终贴表格右缘；窗口过窄时名称列保最小宽并出现横向滚动。
 */
function fitColumns(cols, table, wrap, colgroup, widths) {
  const avail = wrap.clientWidth;
  if (!avail || !table.tHead || !table.tHead.rows.length) return;   // 页面隐藏时跳过
  const th = table.tHead.rows[0].cells[0];
  if (!th) return;

  const spaceW = textPx(th, "\u0020\u0020") / 2;      // 一个空格的像素宽度
  const pad = spaceW * 4 + 2;                          // 左右各 2 空格 + 边框
  const flexCol = cols.find((c) => c.flex) || null;
  const bodyRows = table.tBodies[0] ? table.tBodies[0].rows : [];

  const auto = {};
  cols.forEach((col, index) => {
    if (col === flexCol) return;
    let width = textPx(th, col.label) + pad + 18;      // 预留排序箭头位置
    for (let r = 0; r < bodyRows.length; r += 1) {
      const cell = bodyRows[r].cells[index];
      if (cell) width = Math.max(width, textPx(th, cell.textContent) + pad);
    }
    auto[col.key] = Math.min(Math.max(Math.ceil(width), 56), 900);
  });

  let fixed = 0;
  cols.forEach((col) => {
    if (col !== flexCol) fixed += Math.round(widths[col.key] || auto[col.key]);
  });

  let flexWidth = 0;
  if (flexCol) {
    flexWidth = avail - fixed;
    const min = flexCol.min || 140;
    if (flexWidth < min) flexWidth = min;    // 名称列最小宽，其余靠横向滚动查看
  }

  const total = fixed + flexWidth;
  table.style.width = total + "px";
  table.style.minWidth = total + "px";
  const colEls = colgroup.children;
  cols.forEach((col, index) => {
    const width = col === flexCol ? flexWidth : Math.round(widths[col.key] || auto[col.key]);
    if (colEls[index]) colEls[index].style.width = width + "px";
  });
}

/** 按下拖拽手柄：实时把该列宽度写入 state.widths 并重新布局（不写库） */
function startResize(e, col) {
  if (e.button !== 0) return;           // 只响应鼠标左键
  e.preventDefault();
  const table = col._th.closest("table");
  const ctx = tableContext(table);
  const startX = e.clientX;
  const startW = Math.round(col._th.getBoundingClientRect().width);
  document.body.classList.add("resizing");   // 拖拽期间统一显示 col-resize 光标并禁用选中

  const onMove = (ev) => {
    const width = Math.min(1200, Math.max(50, Math.round(startW + (ev.clientX - startX))));
    ctx.widths[col.key] = width;
    fitColumns(ctx.cols, table, ctx.wrap, ctx.colgroup, ctx.widths);
  };
  const onUp = () => {
    document.removeEventListener("mousemove", onMove);
    document.removeEventListener("mouseup", onUp);
    document.body.classList.remove("resizing");
  };
  document.addEventListener("mousemove", onMove);
  document.addEventListener("mouseup", onUp);
}

/* ------------------------------ 新增 / 修改 弹窗 ------------------------------ */
/** 打开模态弹窗（不支持 <dialog> 的旧浏览器退化为 open 属性） */
function showModal() {
  const dlg = $("editDialog");
  hideDlgError();
  if (typeof dlg.showModal === "function") dlg.showModal();
  else dlg.setAttribute("open", "");
}

/** 关闭弹窗（Esc 由 dialog 原生 cancel 事件处理） */
function closeDialog() {
  const dlg = $("editDialog");
  if (typeof dlg.close === "function" && dlg.open) dlg.close();
  else dlg.removeAttribute("open");
}

/** 在弹窗内显示红色错误条（校验失败、后端返回的错误都用它） */
function showDlgError(message) {
  const el = $("dlgError");
  el.textContent = message;
  el.classList.remove("hidden");
}

/** 隐藏弹窗内的错误条 */
function hideDlgError() {
  $("dlgError").classList.add("hidden");
}

/** 打开「新增」弹窗：填入各字段默认值（功能 1） */
function openAdd() {
  state.editingId = null;
  $("dlgTitle").textContent = "新增短剧";
  $("fName").value = "";
  $("fSeason").value = "1";
  $("fPlatform").value = "红果短剧";        // 观看平台默认红果短剧
  const now = nowInput();
  $("fStart").value = now;
  $("fStart").readOnly = false;             // 功能 8：只有新增时可修改开始时间
  $("fLast").value = now;
  $("fStatus").value = "更新中";            // 状态默认更新中
  $("btnNowStart").disabled = false;
  $("startHint").textContent = "保存后开始观看时间将不可再修改，请确认无误";
  showModal();
  $("fName").focus();
  $("fName").select();
}

/** 打开「修改」弹窗并回填该记录（功能 2） */
function openEdit(id) {
  const row = state.rows.find((r) => r.id === id);
  if (!row) return;
  state.editingId = id;
  $("dlgTitle").textContent = "修改短剧";
  $("fName").value = row.name || "";
  $("fSeason").value = String(row.season || 1);
  $("fPlatform").value = row.platform || "红果短剧";
  $("fStart").value = toInputTime(row.start_time);
  // 功能 8：已有开始时间的记录只读；旧库里开始时间为空的记录允许本次补填
  const startLocked = !!(row.start_time || "").trim();
  $("fStart").readOnly = startLocked;
  $("btnNowStart").disabled = startLocked;
  $("fLast").value = toInputTime(row.last_time) || nowInput();
  $("fStatus").value = row.status === "已完结" ? "已完结" : "更新中";
  $("startHint").textContent = startLocked
    ? "开始观看时间仅初次新增时可修改，此处为只读"
    : "该记录缺少开始观看时间，请补填后再保存";
  showModal();
  $("fSeason").focus();
  $("fSeason").select();
}

/** 工具栏「修改」：修改当前选中行 */
function openEditSelected() {
  if (state.selectedId === null) {
    toast("请先单击选中要修改的行", true);
    return;
  }
  openEdit(state.selectedId);
}

/** 「已更新」：第几季 +1，最后观看时间改为当前时间（保存后才入库） */
function quickUpdated() {
  const current = parseInt($("fSeason").value, 10);
  $("fSeason").value = String((Number.isFinite(current) && current >= 1 ? current : 0) + 1);
  if (!$("fStart").value) $("fStart").value = nowInput();
  $("fLast").value = nowInput();
  hideDlgError();
  $("fLast").focus();
}

/** 「未更新」：仅把最后观看时间改为当前时间（保存后才入库） */
function quickNotUpdated() {
  if (!$("fStart").value) $("fStart").value = nowInput();
  $("fLast").value = nowInput();
  hideDlgError();
  $("fLast").focus();
}

/** 收集弹窗表单当前值，时间统一转成 "YYYY-MM-DD HH:MM:SS" 后再提交 */
function collectForm() {
  return {
    name: $("fName").value.trim(),
    season: parseInt($("fSeason").value, 10),
    platform: $("fPlatform").value.trim(),
    start_time: toDbTime($("fStart").value),
    last_time: toDbTime($("fLast").value),
    status: $("fStatus").value,
  };
}

/** 提交前的本地校验，返回错误文本；通过则返回空串（后端会再校验一次） */
function validate(record) {
  if (!record.name) return "短剧名称不能为空";
  if (!Number.isFinite(record.season) || record.season < 1) {
    return "第几季必须是大于等于 1 的整数";
  }
  if (!record.start_time) return "请选择开始观看时间";
  if (!record.last_time) return "请选择最后观看时间";
  if (record.start_time > record.last_time) return "开始观看时间不能晚于最后观看时间";
  // 重名只检查当前已加载的行（查询时可能未加载全部），最终由数据库唯一索引兜底
  const duplicate = state.rows.find(
    (r) => r.id !== state.editingId && r.name === record.name
  );
  if (duplicate) return "短剧《" + record.name + "》已存在，名称不能重复";
  return "";
}

/** 保存：新增走 /api/add，修改走 /api/update；成功后关窗、提示并重新加载列表 */
async function saveDialog() {
  const record = collectForm();
  const error = validate(record);
  if (error) {
    showDlgError(error);
    return;
  }
  try {
    if (state.editingId !== null) {
      await apiPost("/api/update", Object.assign({ id: state.editingId }, record));
      closeDialog();
      toast("已保存《" + record.name + "》");
    } else {
      const result = await apiPost("/api/add", record);
      state.selectedId = result.id || null;    // 新增后自动选中新记录
      closeDialog();
      toast("已新增《" + record.name + "》");
    }
    state.widths = {};        // 内容变化后重新自动适配列宽
    await loadDramas("keep");
  } catch (err) {
    showDlgError(err.message);   // 数据库唯一索引兜底的重复名称等错误在弹窗内提示
  }
}

/** 删除选中行（功能 3）：确认框二次确认后调用 /api/delete */
async function deleteSelected() {
  const row = state.rows.find((r) => r.id === state.selectedId);
  if (!row) {
    toast("请先单击选中要删除的行", true);
    return;
  }
  if (!window.confirm("确定删除短剧《" + row.name + "》吗？\n删除后不可恢复。")) return;
  try {
    await apiPost("/api/delete", { id: row.id });
    state.selectedId = null;
    state.widths = {};
    toast("已删除《" + row.name + "》");
    await loadDramas("keep");
  } catch (err) {
    toast("删除失败：" + err.message, true);
  }
}

/* ------------------------------ 页面切换 / 工具栏 ------------------------------ */
/** 两张表都重新按内容适配列宽（字号变化、窗口变化、内容变化时调用） */
function fitAll() {
  fitColumns(DRAMA_COLS, $("dramaTable"), $("dramaWrap"), $("dramaCols"), state.widths);
  fitColumns(OP_COLS, $("oplogTable"), $("oplogWrap"), $("oplogCols"), state.opWidths);
}

/**
 * 切换页面（功能 12）
 * @param {"drama"|"oplog"} page
 * 操作记录页只读：禁用新增/查询/重置/导出与搜索框，按钮文字改为「返回」。
 */
function switchPage(page) {
  state.page = page;
  const isDrama = page === "drama";
  $("pageDrama").classList.toggle("hidden", !isDrama);
  $("pageOplog").classList.toggle("hidden", isDrama);
  $("btnOplog").textContent = isDrama ? "操作记录" : "返回";   // 页内按钮变「返回」
  ["btnAdd", "btnExport", "btnSearch", "btnReset", "searchBox"].forEach((id) => {
    $(id).disabled = !isDrama;
  });
  syncRowButtons();
  updateStatsText();
  if (isDrama) {
    requestAnimationFrame(fitAll);      // 刚从隐藏状态显示，需要重新测量列宽
  } else {
    loadOplog(false);
  }
}

/** 执行查询：取搜索框关键词，空关键词即显示全部（功能 5） */
function doSearch() {
  if (state.page !== "drama") return;
  state.q = $("searchBox").value.trim();
  state.selectedId = null;
  state.widths = {};          // 结果变化后重新自动适配列宽
  loadDramas("keep");
}

/** 导出当前查询与排序条件下的记录为 CSV（功能 13，交给浏览器下载） */
function exportCsv() {
  const url =
    "/api/export?q=" + encodeURIComponent(state.q) +
    "&sort=" + encodeURIComponent(state.sort) +
    "&order=" + encodeURIComponent(state.order);
  window.location.assign(url);
  toast("正在导出当前显示的追剧记录（CSV / UTF-8 BOM）");
}

/** 让下拉框显示指定字号；数据库里存了列表外的值时动态补一个选项 */
function setFontSelect(size) {
  const sel = $("fontSize");
  sel.value = String(size);
  if (sel.value !== String(size)) {
    const option = document.createElement("option");
    option.value = String(size);
    option.textContent = String(size);
    sel.appendChild(option);
    sel.value = String(size);
  }
}

/**
 * 应用字号（功能 14）：改 <html> 基准字号 -> 各控件按 em 同步缩放 -> 重新适配列宽
 * @param {number} size    字号 px
 * @param {boolean} persist 是否写入 config 表持久化（启动时读取只应用、不写回）
 */
function applyFontSize(size, persist) {
  state.fontSize = size;
  document.documentElement.style.fontSize = size + "px";
  setFontSelect(size);
  requestAnimationFrame(fitAll);
  if (persist) {
    apiPost("/api/config", { font_size: String(size) }).catch((err) => {
      toast("字号保存失败：" + err.message, true);
    });
  }
}

/** 绑定所有事件监听：工具栏按钮、搜索回车、弹窗按钮、快捷键、窗口 resize */
function bindEvents() {
  $("btnAdd").addEventListener("click", openAdd);
  $("btnEdit").addEventListener("click", openEditSelected);
  $("btnRefresh").addEventListener("click", () => {
    if (state.page === "drama") loadDramas("refresh");
    else loadOplog(true);
  });
  $("btnReset").addEventListener("click", () => {
    if (state.page === "drama") loadDramas("reset");
    else loadOplog(true);
  });
  $("btnSearch").addEventListener("click", doSearch);
  $("searchBox").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {           // 输入后回车即查询
      e.preventDefault();
      doSearch();
    }
  });
  $("btnDelete").addEventListener("click", deleteSelected);
  $("btnOplog").addEventListener("click", () => {
    switchPage(state.page === "drama" ? "oplog" : "drama");
  });
  $("btnExport").addEventListener("click", exportCsv);
  $("fontSize").addEventListener("change", () => {
    applyFontSize(parseInt($("fontSize").value, 10) || DEFAULT_FONT_SIZE, true);
  });

  // 弹窗：回车=保存（form submit），Esc=取消（dialog 原生 cancel 事件）
  $("editForm").addEventListener("submit", (e) => {
    e.preventDefault();
    saveDialog();
  });
  $("btnCancel").addEventListener("click", closeDialog);
  $("btnNowStart").addEventListener("click", () => {
    if (!$("fStart").readOnly) $("fStart").value = nowInput();   // 只读时按钮已禁用，这里再兜一道
  });
  $("btnNowLast").addEventListener("click", () => {
    $("fLast").value = nowInput();
  });
  $("btnQuickUpdated").addEventListener("click", quickUpdated);
  $("btnQuickNotUpdated").addEventListener("click", quickNotUpdated);
  $("editDialog").addEventListener("cancel", () => {
    state.editingId = null;            // Esc 关闭也算放弃编辑
  });

  window.addEventListener("resize", () => requestAnimationFrame(fitAll));
}

/** 页面入口：建表头 -> 绑事件 -> 恢复字号 -> 按默认「最后观看时间升序」加载列表 */
async function init() {
  buildHead($("dramaHead"), DRAMA_COLS);
  buildHead($("oplogHead"), OP_COLS);
  bindEvents();

  try {
    const cfg = await apiGet("/api/config");
    const saved = parseInt((cfg.values || {}).font_size, 10);
    // 数据库已有设置就用它，否则沿用默认字号（只同步下拉框，不写库）
    applyFontSize(Number.isFinite(saved) && saved >= 10 && saved <= 40 ? saved : DEFAULT_FONT_SIZE, false);
  } catch (err) {
    applyFontSize(DEFAULT_FONT_SIZE, false);   // 读取配置失败时使用默认字号
  }

  await loadDramas("reset");  // 打开时默认按最后观看时间升序
}

document.addEventListener("DOMContentLoaded", init);
