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

// 「查看全部」视图（admin 专属）额外显示的归属用户列
const USERNAME_COL = { key: "username", label: "所属用户", align: "center" };

/** 追剧表当前应显示的列：admin 在「查看全部」时多一列「所属用户」 */
function dramaCols() {
  return state.scope === "all" && state.me && state.me.is_admin
    ? DRAMA_COLS.concat([USERNAME_COL])
    : DRAMA_COLS;
}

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
  me: null,                             // 当前登录用户 {username, is_admin}；null 表示未登录
  scope: "mine",                        // admin 的查看范围：mine 我的记录 / all 全部用户（只读）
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
  if (resp.status === 401) showLogin();   // 会话过期/未登录：切回登录页（功能 17）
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
  if (resp.status === 401) showLogin();   // 会话过期/未登录：切回登录页（功能 17）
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

/* --------------------------- 登录 / 用户管理（功能 17）--------------------------- */
/** 显示登录页（全屏遮罩），并清空上次的错误提示 */
function showLogin() {
  state.me = null;
  $("loginError").classList.add("hidden");
  $("loginMask").classList.remove("hidden");
  $("loginUser").focus();
}

/** 隐藏登录页 */
function hideLogin() {
  $("loginMask").classList.add("hidden");
}

/** 登录提交：成功后进入主界面；失败在卡片内显示红字提示 */
async function handleLogin() {
  const username = $("loginUser").value.trim();
  const password = $("loginPwd").value;
  const errEl = $("loginError");
  const btn = $("btnLogin");
  if (!username || !password) {
    errEl.textContent = "请输入用户名和密码";
    errEl.classList.remove("hidden");
    return;
  }
  btn.disabled = true;
  try {
    const result = await apiPost("/api/login", { username, password });
    $("loginPwd").value = "";
    startApp(result.user);
  } catch (err) {
    errEl.textContent = err.message;
    errEl.classList.remove("hidden");
  } finally {
    btn.disabled = false;
  }
}

/** 退出登录：服务端删除会话后刷新页面回到登录页 */
async function doLogout() {
  try {
    await apiPost("/api/logout", {});
  } catch (err) {
    // 即使请求失败也刷新，让前端回到未登录状态
  }
  window.location.reload();
}

/** 按当前登录用户显示/隐藏工具栏的用户区按钮与徽标 */
function applyUserUi() {
  const isAdmin = !!(state.me && state.me.is_admin);
  const badge = $("userBadge");
  badge.textContent = "当前用户：" + state.me.username + (isAdmin ? "（管理员）" : "");
  badge.classList.remove("hidden");
  $("btnScope").classList.toggle("hidden", !isAdmin);
  $("btnUsers").classList.toggle("hidden", !isAdmin);
  $("btnPwd").classList.remove("hidden");
  $("btnLogout").classList.remove("hidden");
  $("btnScope").textContent = state.scope === "all" ? "我的记录" : "查看全部";
  $("btnAdd").disabled = state.scope === "all";   // 查看全部为只读视图
  syncRowButtons();
}

/** admin 切换「我的记录 / 查看全部」：重建表头（多一列所属用户）并重新加载 */
async function toggleScope() {
  if (!(state.me && state.me.is_admin)) return;
  state.scope = state.scope === "all" ? "mine" : "all";
  state.selectedId = null;
  state.widths = {};
  $("btnScope").textContent = state.scope === "all" ? "我的记录" : "查看全部";
  $("btnAdd").disabled = state.scope === "all";
  buildHead($("dramaHead"), dramaCols());     // 列集合变了，需要重建表头
  syncRowButtons();
  await loadDramas("reset");
  toast(state.scope === "all" ? "正在查看全部用户的追剧记录（只读）" : "已切回我的追剧记录");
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
  const cols = dramaCols();
  ensureColgroup($("dramaCols"), cols);

  const frag = document.createDocumentFragment();     // 一次性插入，避免逐行重排
  state.rows.forEach((row) => {
    const tr = document.createElement("tr");
    if (row.id === state.selectedId) tr.classList.add("selected");
    cols.forEach((col) => {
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
  updateArrows(cols, state.sort, state.order);
  requestAnimationFrame(() => fitColumns(cols, $("dramaTable"), $("dramaWrap"), $("dramaCols"), state.widths));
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
  // 「查看全部」视图为只读：admin 只能浏览所有人的记录，不能增删改（功能 17）
  const enabled =
    state.page === "drama" && state.scope === "mine" && state.selectedId !== null;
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
 * 加载追剧记录（功能 4 / 5 / 11）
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
      "&order=" + encodeURIComponent(state.order) +
      (state.me && state.me.is_admin ? "&scope=" + state.scope : "");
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

/** 以 fontEl 的字体测量 text 的像素宽度（列宽自动适配的基础）；cs 可传入已取好的样式结果复用 */
function textPx(fontEl, text, cs) {
  const style = cs || getComputedStyle(fontEl);
  measureCtx.font = style.fontStyle + " " + style.fontWeight + " " + style.fontSize + " " + style.fontFamily;
  return measureCtx.measureText(String(text === null || text === undefined ? "" : text)).width;
}

/** 按表格 id 取出该表的列定义、容器、colgroup 与手动列宽集合 */
function tableContext(table) {
  if (table.id === "oplogTable") {
    return { cols: OP_COLS, wrap: $("oplogWrap"), colgroup: $("oplogCols"), widths: state.opWidths };
  }
  return { cols: dramaCols(), wrap: $("dramaWrap"), colgroup: $("dramaCols"), widths: state.widths };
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

  const thStyle = getComputedStyle(th);   // 整轮测量复用同一样式，避免逐格重复取 getComputedStyle
  const spaceW = textPx(th, "\u0020\u0020", thStyle) / 2;   // 一个空格的像素宽度
  const pad = spaceW * 4 + 2;                          // 左右各 2 空格 + 边框
  const flexCol = cols.find((c) => c.flex) || null;
  const bodyRows = table.tBodies[0] ? table.tBodies[0].rows : [];

  const auto = {};
  cols.forEach((col, index) => {
    if (col === flexCol) return;
    let width = textPx(th, col.label, thStyle) + pad + 18;   // 预留排序箭头位置
    for (let r = 0; r < bodyRows.length; r += 1) {
      const cell = bodyRows[r].cells[index];
      if (cell) width = Math.max(width, textPx(th, cell.textContent, thStyle) + pad);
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

/* ---- 用户管理弹窗（仅管理员，功能 17）---- */
let userSaving = false;               // 防止连点「新增用户」重复提交

/** 打开用户管理弹窗并加载用户列表 */
function openUsers() {
  $("userDlgError").classList.add("hidden");
  $("fNewUser").value = "";
  $("fNewPwd").value = "";
  $("fNewPwd2").value = "";
  openDlg($("userDialog"));
  loadUsers();
}

/** 关闭用户管理弹窗 */
function closeUsers() {
  closeDlg($("userDialog"));
}

/** 拉取用户列表并渲染（普通用户行带「重置密码」按钮） */
async function loadUsers() {
  const body = $("userBody");
  body.innerHTML = "";
  try {
    const data = await apiGet("/api/users");
    (data.items || []).forEach((u) => {
      const tr = document.createElement("tr");
      const name = document.createElement("td");
      name.textContent = u.username;
      const role = document.createElement("td");
      role.textContent = u.is_admin ? "管理员" : "普通用户";
      const created = document.createElement("td");
      created.textContent = u.created_at || "";
      const op = document.createElement("td");
      if (u.is_admin) {
        op.textContent = "—";          // admin 的密码走「修改密码」，防误锁唯一管理员
      } else {
        const btn = document.createElement("button");
        btn.className = "btn tiny";
        btn.type = "button";
        btn.textContent = "重置密码";
        btn.addEventListener("click", () => startResetPwd(u.username, tr));
        op.appendChild(btn);
      }
      tr.append(name, role, created, op);
      body.appendChild(tr);
    });
  } catch (err) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 4;
    td.textContent = "加载用户列表失败：" + err.message;
    tr.appendChild(td);
    body.appendChild(tr);
  }
}

/** 点「重置密码」：在该行下方展开内联编辑行（新密码 + 确认） */
function startResetPwd(username, row) {
  removeResetEditor();
  const edit = document.createElement("tr");
  edit.className = "pwd-editor";
  const td = document.createElement("td");
  td.colSpan = 4;

  const label = document.createElement("span");
  label.textContent = "为《" + username + "》设置新密码：";
  const pwd = document.createElement("input");
  pwd.type = "password";
  pwd.placeholder = "至少 6 位";
  const pwd2 = document.createElement("input");
  pwd2.type = "password";
  pwd2.placeholder = "确认新密码";
  const ok = document.createElement("button");
  ok.className = "btn tiny primary";
  ok.type = "button";
  ok.textContent = "确定";
  const cancel = document.createElement("button");
  cancel.className = "btn tiny";
  cancel.type = "button";
  cancel.textContent = "取消";

  ok.addEventListener("click", () => confirmResetPwd(username, pwd.value, pwd2.value, edit));
  cancel.addEventListener("click", removeResetEditor);
  pwd.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      confirmResetPwd(username, pwd.value, pwd2.value, edit);
    }
  });

  td.append(label, pwd, pwd2, ok, cancel);
  edit.appendChild(td);
  row.after(edit);
  pwd.focus();
}

/** 移除内联的重置密码编辑行（存在多个时全部移除） */
function removeResetEditor() {
  document.querySelectorAll("#userBody tr.pwd-editor").forEach((el) => el.remove());
}

/** 提交重置密码：本地先校验两次输入一致、长度足够，再交给后端 */
async function confirmResetPwd(username, pwd, pwd2, editRow) {
  if (pwd.length < 6) {
    toast("密码至少 6 位", true);
    return;
  }
  if (pwd !== pwd2) {
    toast("两次输入的密码不一致", true);
    return;
  }
  try {
    await apiPost("/api/users/password", { username, new_password: pwd });
    toast("已重置《" + username + "》的密码");
    removeResetEditor();
    loadUsers();
  } catch (err) {
    toast("重置密码失败：" + err.message, true);
  }
}

/** 用户管理弹窗里「新增用户」提交 */
async function submitNewUser() {
  if (userSaving) return;
  const username = $("fNewUser").value.trim();
  const pwd = $("fNewPwd").value;
  const pwd2 = $("fNewPwd2").value;
  const errEl = $("userDlgError");
  const showErr = (msg) => {
    errEl.textContent = msg;
    errEl.classList.remove("hidden");
  };
  if (!username) return showErr("用户名不能为空");
  if (pwd.length < 6) return showErr("密码至少 6 位");
  if (pwd !== pwd2) return showErr("两次输入的密码不一致");
  userSaving = true;
  $("btnUserSave").disabled = true;
  try {
    await apiPost("/api/users", { username, password: pwd });
    $("fNewUser").value = "";
    $("fNewPwd").value = "";
    $("fNewPwd2").value = "";
    errEl.classList.add("hidden");
    toast("已新增用户《" + username + "》");
    loadUsers();
  } catch (err) {
    showErr(err.message);
  } finally {
    userSaving = false;
    $("btnUserSave").disabled = false;
  }
}

/* ---- 修改密码弹窗（当前登录用户，功能 17）---- */
let pwdSaving = false;

/** 打开修改密码弹窗 */
function openPwd() {
  $("pwdUserHint").textContent = "当前用户：" + (state.me ? state.me.username : "");
  $("fOldPwd").value = "";
  $("fNewPwdA").value = "";
  $("fNewPwdB").value = "";
  $("pwdDlgError").classList.add("hidden");
  openDlg($("pwdDialog"));
  $("fOldPwd").focus();
}

/** 关闭修改密码弹窗 */
function closePwd() {
  closeDlg($("pwdDialog"));
}

/** 修改自己密码的提交：需原密码正确、两次新密码一致 */
async function submitOwnPwd() {
  if (pwdSaving) return;
  const oldPwd = $("fOldPwd").value;
  const newPwd = $("fNewPwdA").value;
  const newPwd2 = $("fNewPwdB").value;
  const errEl = $("pwdDlgError");
  const showErr = (msg) => {
    errEl.textContent = msg;
    errEl.classList.remove("hidden");
  };
  if (newPwd.length < 6) return showErr("新密码至少 6 位");
  if (newPwd !== newPwd2) return showErr("两次输入的新密码不一致");
  pwdSaving = true;
  $("btnPwdSave").disabled = true;
  try {
    await apiPost("/api/password", { old_password: oldPwd, new_password: newPwd });
    closePwd();
    toast("密码已修改，下次登录请使用新密码");
  } catch (err) {
    showErr(err.message);
  } finally {
    pwdSaving = false;
    $("btnPwdSave").disabled = false;
  }
}

/* ------------------------------ 新增 / 修改 弹窗 ------------------------------ */
/** 打开模态弹窗（不支持 <dialog> 的旧浏览器退化为 open 属性） */
function openDlg(dlg) {
  if (typeof dlg.showModal === "function") dlg.showModal();
  else dlg.setAttribute("open", "");
}

/** 关闭模态弹窗（Esc 由 dialog 原生 cancel 事件处理） */
function closeDlg(dlg) {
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
  if (state.scope === "all") {           // 「查看全部」只读，不能新增（功能 17）
    toast("查看全部视图为只读，请切回「我的记录」后新增", true);
    return;
  }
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
  hideDlgError();
  openDlg($("editDialog"));
  $("fName").focus();
  $("fName").select();
}

/** 打开「修改」弹窗并回填该记录（功能 2） */
function openEdit(id) {
  const row = state.rows.find((r) => r.id === id);
  if (!row) return;
  if (state.scope === "all") {           // 「查看全部」只读，不能修改（功能 17）
    toast("查看全部视图为只读，请切回「我的记录」后修改", true);
    return;
  }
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
  hideDlgError();
  openDlg($("editDialog"));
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

/** 「已更新」（功能 9）：第几季 +1，最后观看时间改为当前时间（保存后才入库） */
function quickUpdated() {
  const current = parseInt($("fSeason").value, 10);
  $("fSeason").value = String((Number.isFinite(current) && current >= 1 ? current : 0) + 1);
  if (!$("fStart").value) $("fStart").value = nowInput();
  $("fLast").value = nowInput();
  hideDlgError();
  $("fLast").focus();
}

/** 「未更新」（功能 9）：仅把最后观看时间改为当前时间（保存后才入库） */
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
let saving = false;               // 提交进行中标记：防止连按回车/双击造成重复提交
async function saveDialog() {
  if (saving) return;
  const record = collectForm();
  const error = validate(record);
  if (error) {
    showDlgError(error);
    return;
  }
  saving = true;
  $("btnSave").disabled = true;
  try {
    if (state.editingId !== null) {
      await apiPost("/api/update", Object.assign({ id: state.editingId }, record));
      closeDlg($("editDialog"));
      toast("已保存《" + record.name + "》");
    } else {
      const result = await apiPost("/api/add", record);
      state.selectedId = result.id || null;    // 新增后自动选中新记录
      closeDlg($("editDialog"));
      toast("已新增《" + record.name + "》");
    }
    state.widths = {};        // 内容变化后重新自动适配列宽
    await loadDramas("keep");
  } catch (err) {
    showDlgError(err.message);   // 数据库唯一索引兜底的重复名称等错误在弹窗内提示
  } finally {
    saving = false;
    $("btnSave").disabled = false;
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
  fitColumns(dramaCols(), $("dramaTable"), $("dramaWrap"), $("dramaCols"), state.widths);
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
  ["btnExport", "btnSearch", "btnReset", "searchBox"].forEach((id) => {
    $(id).disabled = !isDrama;
  });
  $("btnAdd").disabled = !isDrama || state.scope === "all";   // 查看全部时新增置灰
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
    "&order=" + encodeURIComponent(state.order) +
    (state.me && state.me.is_admin ? "&scope=" + state.scope : "");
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
  // 刷新 / 重置（功能 4）：追剧页恢复默认排序（刷新保留查询词，重置再清空）；
  // 操作记录页两者都表示恢复默认「操作时间降序」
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
  $("btnCancel").addEventListener("click", () => closeDlg($("editDialog")));
  // 「当前时间」按钮（功能 10）：一键填入当前时间（到秒）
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

  // 登录 / 用户区（功能 17）
  $("loginForm").addEventListener("submit", (e) => {
    e.preventDefault();
    handleLogin();
  });
  $("btnLogout").addEventListener("click", doLogout);
  $("btnScope").addEventListener("click", toggleScope);
  $("btnUsers").addEventListener("click", openUsers);
  $("btnUserClose").addEventListener("click", closeUsers);
  $("userForm").addEventListener("submit", (e) => {
    e.preventDefault();
    submitNewUser();
  });
  $("userDialog").addEventListener("cancel", removeResetEditor);
  $("btnPwd").addEventListener("click", openPwd);
  $("btnPwdCancel").addEventListener("click", closePwd);
  $("pwdForm").addEventListener("submit", (e) => {
    e.preventDefault();
    submitOwnPwd();
  });

  // 窗口连续拖拽时做 150ms 防抖，避免每次 resize 事件都全量测量列宽
  let resizeTimer = null;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(fitAll, 150);
  });
}

/** 页面入口：绑事件 -> 询问登录状态；已登录进入主界面，未登录显示登录页（功能 17） */
async function init() {
  buildHead($("oplogHead"), OP_COLS);
  bindEvents();

  try {
    const me = await apiGet("/api/me");
    if (me.user) {
      startApp(me.user);
      return;
    }
  } catch (err) {
    // 服务异常时也退回登录页，用户点登录时能看到具体错误
  }
  showLogin();
}

/** 登录成功 / 会话有效时进入主界面：建追剧表头 -> 恢复字号 -> 加载列表 */
async function startApp(user) {
  state.me = user;
  state.scope = "mine";
  hideLogin();
  applyUserUi();
  buildHead($("dramaHead"), dramaCols());   // 列集合依赖 scope，进入时构建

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
