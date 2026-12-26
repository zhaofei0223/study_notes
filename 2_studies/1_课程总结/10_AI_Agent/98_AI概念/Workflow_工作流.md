## 一、在 AI 领域，Workflow 是什么？

在 AI（尤其 LLM 应用）领域，**Workflow 指“预先编排好流程、由程序或规则固定执行顺序的多步 LLM 系统”**。

这个定义来自 Anthropic 的经典文章《Building Effective Agents》，它把 AI 系统分成两类，核心区别是**谁来决定流程**：

| | Workflow（工作流） | Agent（智能体） |
|---|---|---|
| 流程谁定 | **开发者预先编排**，代码/配置写死步骤顺序 | **LLM 自己临场决定**下一步做什么 |
| 执行路径 | 固定，可预测 | 动态，不可预测 |
| 适用场景 | 需求明确、步骤可枚举的任务 | 开放性、无法预先规划步骤的任务 |
| 成本/延迟 | 低、可控 | 高、波动 |
| 可靠性 | 高（每步可测试） | 相对低（需护栏） |

一句话：**Workflow = 用代码把多次 LLM 调用像流水线一样串起来**；Agent = 把方向盘交给 LLM 自己。

## 二、AI 中常见的 5 种 Workflow 模式

1. **提示链（Prompt Chaining）**：A 的输出是 B 的输入，如“生成文章 → 翻译 → 润色”
2. **路由（Routing）**：先分类，再走不同分支，如客服系统分流“退款/咨询/投诉”
3. **并行化（Parallelization）**：多个 LLM 同时处理，汇总结果，如“同时生成 3 版方案再选优”
4. **编排者-执行者（Orchestrator-Workers）**：一个 LLM 拆任务，多个 LLM 并行执行，如“把大文档按章节分给多个模型摘要”
5. **评估者-优化者（Evaluator-Optimizer）**：一个 LLM 生成，另一个 LLM 打分反馈，循环改进，如“写代码 → 代码审查 → 修改”闭环

## 三、示例：一个“智能客服工单”Workflow

以最典型的**路由 + 提示链**组合为例，用伪代码 + YAML 表达流程逻辑：

```yaml
# 智能客服工单处理 workflow
name: support-ticket-workflow

steps:
  # 第 1 步：LLM 分类（路由模式）
  - id: classify
    model: gpt-4o-mini          # 分类简单，用便宜的小模型
    prompt: |
      将用户工单分类为以下之一：退款 / 技术故障 / 咨询
      工单内容：{{ ticket.content }}
    output: category

  # 第 2 步：按分类走不同分支
  - switch:
      on: category

      # 分支 A：退款 → 提示链（查订单 → 生成回复）
      refund:
        - id: check_order
          tool: query_database    # 调工具查订单状态
          input: {{ ticket.order_id }}
        - id: reply
          model: gpt-4o
          prompt: |
            订单状态：{{ check_order.result }}
            请以客服口吻生成退款处理回复。

      # 分支 B：技术故障 → 并行化模式（同时诊断 + 查历史）
      tech_issue:
        - parallel:
            - id: diagnose
              tool: run_diagnostics
            - id: similar_cases
              tool: search_kb     # 搜索知识库相似案例
        - id: tech_reply
          model: gpt-4o
          prompt: |
            诊断结果：{{ diagnose.result }}
            相似案例：{{ similar_cases.result }}
            请生成技术支持回复。

      # 分支 C：咨询 → 单步直接回答
      inquiry:
        - id: faq_reply
          model: gpt-4o-mini
          prompt: 根据FAQ回答：{{ ticket.content }}

  # 第 3 步：评估者-优化者模式——回复质量把关
  - id: review
    model: claude-sonnet-4
    prompt: |
      检查回复是否专业、是否解决了用户问题。
      不合格则给出修改意见并要求重写（最多 2 轮）。
    input: {{ reply.result or faq_reply.result or tech_reply.result }}
```

**这段 workflow 的关键特征**（对照第一节的定义）：

- ✅ 步骤和分支**预先写死**——分类后走哪条路是 `switch` 规则决定的，不是 LLM 临场决定
- ✅ 每步用哪个模型、调用哪个工具都是**编排时确定的**
- ✅ 上一步输出作为下一步输入（`{{ }}` 变量引用），形成依赖链
- ✅ 只有单步内部的“怎么答”由 LLM 发挥，**整体路线不由 LLM 决定**

如果改写成 Agent 模式，这段 YAML 会退化成一句指令：“你是客服，用户提交了工单，你自己决定查什么、怎么回复”——路线交给模型，这就是 Workflow 和 Agent 的分界线。

## 四、实际落地形式

| 平台 | Workflow 表达形式 |
|---|---|
| Dify / Coze / n8n | 可视化节点连线（拖拽式编排） |
| LangChain / LangGraph | Python 代码编排（`StateGraph` 定义节点和边） |
| LlamaIndex | Workflows 模块（事件驱动的 Python 类） |
| 企业级 | YAML/JSON 声明式（如第三节示例） |

选择建议：**需求固定、追求稳定可控 → Workflow；探索性强、无法预知步骤 → Agent**。生产环境中常见的做法是“混合式”——整体框架用 workflow 保证可控，个别开放环节（如诊断）内嵌一个小 agent 自主处理。