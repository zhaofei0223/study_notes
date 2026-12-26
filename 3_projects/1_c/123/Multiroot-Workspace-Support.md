> [!IMPORTANT] 
> 该功能目前以实验性（Experimental）方式提供，可能无法稳定运行。

Multiroot Workspace Support 让 Cline<sup>SR</sup> 能够同时感知并操作 VSCode 中的多个 workspace。这对于如下所示、在单个 repository 中包含多个相关联项目的结构非常有用。借助 Multiroot Workspace Support，可以让 Cline<sup>SR</sup> 执行诸如"将 web 和 mobile 的 API endpoint 更新为与新的 backend 路径一致。"之类的任务。

```
my-app.code-workspace
├── web/          (React frontend)
├── api/          (Node.js backend)
├── mobile/       (React Native)
└── shared/       (Common utilities)
```

# 使用方法
## 步骤 1. 创建或打开 Multiroot Workspace
- 通过 VSCode 的 `File > Add Folder to Workspace...` 菜单可将多个文件夹添加到 workspace，或通过 `File > Open Workspace as File...` 打开。
- 详细内容请参阅 [VSCode 官方文档](https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces)。

## 步骤 2. 启用 Multiroot Workspace Support
- 点击 `Settings > Features > Enable Multi-Root Workspace`

<img src="images/advanced-features/multiroot-workspace-support-1.png">


## 步骤 3. 发起任务
- 在 Chat 窗口中请求执行任务。

> [!TIP]
> ### 高效提示与技巧
> - 明确指定 workspace："在 Backend workspace 中更新用户模型。"
> - 说明 workspace 之间的关系："Frontend 正在使用 Shared workspace 的 API types。"
> - 说明任务是跨 workspace 的："这些变更需要同时反映到 web 和 mobile app 中。"
> - 限定搜索范围："只在 Frontend workspace 内查找 TODO。"
> - 尽量按 workspace 为单位拆分任务进行尝试。
> - 考虑将 `node_modules` 等大型文件夹排除在搜索之外。

<hr>
<div dir="ltr">
[[:point_left: YOLO 模式|YOLO]]
</div>
<div dir="rtl">
[[Hooks :point_right:|Hooks]]
</div>