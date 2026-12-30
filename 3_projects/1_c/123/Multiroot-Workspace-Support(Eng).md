> [!IMPORTANT]
> 该功能目前处于实验阶段，可能无法稳定运行。

多根工作区支持（Multiroot Workspace Support）让 Cline<sup>SR</sup> 能够在 VSCode 中同时识别并操作多个工作区。该功能对于单个仓库包含多个相关项目的结构尤为有用，如下所示。借助多根工作区支持，你可以让 Cline<sup>SR</sup> 执行诸如"更新 web 和 mobile 的 API 端点以对齐新的后端路径"之类的任务。

```
my-app.code-workspace
├── web/          (React 前端)
├── api/          (Node.js 后端)
├── mobile/       (React Native)
└── shared/       (公共工具)
```

# 使用方法
## 步骤 1. 创建或打开多根工作区
- 通过 VSCode 的 `File > Add Folder to Workspace...` 菜单向工作区添加多个文件夹，或使用 `File > Open Workspace as File...` 打开工作区文件。
- 更多详细信息请参阅 [VSCode 官方文档](https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces)。

## 步骤 2. 启用多根工作区支持
- 进入 `Settings > Features > Enable Multi-Root Workspace`。

<img src="images/advanced-features/multiroot-workspace-support-1.png">

## 步骤 3. 请求任务
- 向 Cline<sup>SR</sup> 请求一个任务。

> [!TIP]
> ### 高效提示与技巧
> - 在需要区分工作区时要**明确指定**是哪个工作区："更新 backend 工作区中的用户模型"
> - **描述工作区之间的关联**："前端使用 shared 工作区中的 API 类型"
> - **描述跨工作区的操作**："此变更需要同时反映到 web 和 mobile 应用中"
> - 处理大型代码库时**限定搜索范围**："只在 frontend 工作区中搜索 'TODO'"
> - 尽可能**将大型任务拆分**为针对特定工作区的操作
> - 考虑在搜索范围中**排除** `node_modules` 等大型文件夹

<hr>
<div dir="ltr">
[[:point_left: YOLO 模式|YOLO(Eng)]]
</div>
<div dir="rtl">
[[Hooks :point_right:|Hooks(Eng)]]
</div>