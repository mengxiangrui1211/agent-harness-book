---
hide:
  - navigation
  - toc
---

# 《执辔》

**Agent Harness 与智能体工程 —— 从 Claude Code 到自主智能体**

![封面](cover.png)

---

> 一器而工聚焉者，车为多。
>
> ——《周礼·冬官考工记》

这不是一本《Claude Code 使用手册》，而是一部关于 **Agent Harness（智能体运行框架）** 的技术专著：它的历史脉络、理论体系与工程实践。

Claude Code 是全书的主线案例，但真正要回答的，是一个更大的工程命题：

> **为什么足够聪明的模型，仍然需要一套完整的 Harness，才能承担复杂、长期、可交付的任务？**

## 全书核心主张

模型决定智能的上限，Harness 决定智能能否转化为可靠的行动。**从模型能力到工程能力，是 Agent 时代必须跨越的一道门槛。**

## 全书六篇

<div class="grid cards" markdown>

- :material-history: **第一篇 · 历史篇**

    ---

    从 Anthropic 成立到 Opus 5.5，模型轨 / 协议轨 / 产品轨三线交织的完整演进史——理解 Harness 为什么在这个时刻出现。

    [:material-arrow-right: 进入第一篇](第一篇-历史篇/01-Anthropic 的诞生：Claude 背后的技术理念.md)

- :material-lan-connect: **第二篇 · 理论篇**

    ---

    把 Harness 拆解为八大系统，建立可分析、可设计、可实现的架构模型。

    [:material-arrow-right: 进入第二篇](第二篇-理论篇/05-什么是 Agent Harness.md)

- :material-code-braces: **第三篇 · 核心篇**

    ---

    以 Claude Code 为解剖样本，逐组件研究 CLAUDE.md、Skills、MCP、Hooks、Subagents、Plugins 的机制与工程用法。

    [:material-arrow-right: 进入第三篇](第三篇-核心篇/10-Claude Code 整体架构与工作原理.md)

- :material-account-group: **第四篇 · 高级篇**

    ---

    多智能体编排、长期自主任务、评估框架与安全治理。

    [:material-arrow-right: 进入第四篇](第四篇-高级篇/19-Multi-Agent：多智能体协作架构.md)

- :material-tools: **第五篇 · 实战篇**

    ---

    用 Agent SDK 自建 Harness，最终落地一个连接真实硬件的嵌入式开发智能体。

    [:material-arrow-right: 进入第五篇](第五篇-实战篇/23-Claude Agent SDK：复用 Claude Code 的 Harness.md)

- :material-compass: **第六篇 · 未来篇**

    ---

    生态竞争格局、双标准治理，以及人类工程师的角色变化。

    [:material-arrow-right: 进入第六篇](第六篇-未来篇/27-Agent Harness 的生态与竞争格局.md)

</div>

## 三种阅读路径

- **初次阅读**：从[序言](00-序言.md)开始按篇推进，打好概念地基再进核心篇；
- **动手派**：直取[第三篇](第三篇-核心篇/10-Claude Code 整体架构与工作原理.md)与[第五篇](第五篇-实战篇/23-Claude Agent SDK：复用 Claude Code 的 Harness.md)，边查边做；
- **按需查阅**：[附录 A-L](附录/A-Anthropic 与 Claude 完整发展时间线（2021—2026，三轨排版，可拉页）.md)定位时间线、模板与术语。

## 写作状态

本书正在写作中（目标 28 章 / 35—45 万字）。当前进度见 [仓库 README](https://github.com/mengxiangrui1211/agent-harness-book#写作进度)。
