<div align="center">

# 《执辔》—— Agent Harness 与智能体工程

**从 Claude Code 到自主智能体**

中文 · [English](en/README.md)*(规划中)*

<img src="docs/cover.png" width="420" alt="《执辔》—— Agent Harness 与智能体工程封面：橙印白马" />

📖 [在线阅读](https://mengxiangrui1211.github.io/agent-harness-book/) · 🐙 [GitHub 仓库](https://github.com/mengxiangrui1211/agent-harness-book) · 📝 [修订记录](修订记录.md)

</div>

从对话循环、工具调用与权限控制，到上下文工程、技能封装与多智能体编排——理解一个 Agent 运行时如何协同工作。全书六篇 28 章、附录 A-L，以 Claude Code 为解剖样本，结合架构图、设计权衡与实战项目（含嵌入式开发 Agent），逐步构建你自己的 Agent Harness。

> *"一器而工聚焉者，车为多。"* ——《周礼·考工记》
>
> 两千多年前，造车已是一项汇聚百工的系统工程：轮人制轮，舆人造舆，辀人制辀，攻金之工铸器。部件相合，车方能行。
>
> 今天，构建 AI 智能体亦是如此：模型提供智能，工具执行动作，上下文承载记忆，权限约束边界。而将这些能力组织起来、让智能体持续可靠运转的工程体系——**Agent Harness**——恰如车之有舆、马之有辔。
>
> Harness 一词，本义即**马具**：套在马身上、让万钧马力变成可控动力的那套装备。所谓"执辔"，既是驾驭，也是知其构造、明其机理。
>
> 本书因此以 **"执辔"** 为名。

> 模型决定智能的上限，Harness 决定这一上限能否被兑现。

## 开始阅读

- **初次阅读**：从[序言](docs/00-序言.md)开始，按篇推进；在线版可在页头切换深浅主题。
- **动手派**：直接进入[第三篇（Claude Code 深度解析）](docs/第三篇-核心篇/)与[第五篇（自研 Harness 实战）](docs/第五篇-实战篇/)，配套可运行案例。
- **按需查阅**：使用[附录 A-L](docs/附录/)定位时间线、规范模板与术语表。
- **网站阅读**：[在线阅读入口](https://mengxiangrui1211.github.io/agent-harness-book/)。

## 阅读说明

阅读时需区分**公开文档可证实的行为、实验观察到的行为与合理推演**三类内容；正文默认标注来源等级。Claude Code 为 Anthropic 产品，本书是独立的技术分析作品，并非官方出版物。

## 写作纪律（本书四条铁律）

1. **概念先行**：先讲通用工程概念，再讲 Claude Code 实现——换用任何 Agent 工具都成立；
2. **证据分级**：文档证实 / 实验观察 / 内部推测，绝不混写；
3. **双时间线交织**：历史时间线（2021—2026）× 技术演进时间线（Prompt → Tool Calling → … → Production Infrastructure）；
4. **为"假设过期"而设计**：模型每变强一次，好的 Harness 就该做一次减法——全书最高原则。

### 文风规范（每章交稿前过一遍）

**总原则**：全书正文以**准确、克制、有论证层次的工程语言**为基调（正式书面语），不搞技术博客腔，不硬凑人味。技术解释优先用准确的工程表述；比喻只用在真正帮助理解的地方，且不得与执辔马具隐喻冲突；总结与升华让技术事实自己产生说服力，少用强行收束。

**段落规范（V1.0，GPT 二轮评审定，第 10 章为样板）**：
- 普通自然段通常 2～4 句（约 60～180 字，软限制），围绕一个完整观点组织：观点、原因、例子放同一论述单元
- 单句段落仅用于：问题提出、关键定义、重要结论、技术边界警示——普通陈述句不得独占一段
- 连续多个单句段 = AI 知识卡片腔，出现即合并重写；合并时重新检查句子逻辑，禁止机械拼接
- 列表、代码、表格、图保持独立展示，不塞回大段

**文风负面清单**：
- 禁技术博客腔：口语承担解释主责、每段一个"我发现"式插叙——正文是书，不是博客
- 禁假发现式反问："发现了吗？官方自己就在用"——本就如此的事实装新发现，一眼即穿
- 禁 AI 总结模板："这张表说了三件事""看到这里你应该品出来了"——每个小节都用同一套路收束即 AI 味
- 比喻密度：生活物品比喻（车库/工具箱/行车记录仪类）不叠加使用，每章 ≤2 个
- 金句限量：每章升华句 ≤3 处；删高频句式："值得注意的是""请读者留意""这正是"出现即删
- 加粗 ≤8 处 / 章，破折号长链减半
- 排比打散：三点式排比连续出现要改写成自然叙述

**范本**：第 10 章 REV-033 版（GPT 重写稿为基底）——旧世界切入 → 核心问题 → 工程论证 → 架构收束，全程正式语域，无一句凑趣。
- 章节编号与交叉引用不入配图（见 book-plate-design skill）

## 目录

### 第一篇 · 历史篇 —— 从 Claude 到 Agent Harness

> 理解 Harness 为什么在这个时刻出现：模型轨 / 协议轨 / 产品轨三线交织的完整演进史。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 01 | [Anthropic 的诞生](docs/第一篇-历史篇/01-Anthropic%20的诞生：Claude%20背后的技术理念.md) | 安全派路线；Constitutional AI；HHH 设计理念 |
| 02 | [Claude 模型发展史](docs/第一篇-历史篇/02-Claude%20模型发展史：从%20Claude%201%20到新一代模型.md) | Claude 1 → Opus 5.5 全家谱；每代模型与 Harness 的减法互动 |
| 03 | [从 Chatbot 到 Agent](docs/第一篇-历史篇/03-从%20Chatbot%20到%20Agent：智能体范式的转变.md) | ReAct；Tool Use；AutoGPT 教训；SWE-bench 与学术 harness |
| 04 | [Claude Code 的诞生](docs/第一篇-历史篇/04-Claude%20Code%20的诞生：Anthropic%20如何构建%20Coding%20Agent.md) | 2025.02 研究预览；终端哲学；GA 与五端一核 |

### 第二篇 · 理论篇 —— Harness 的解剖学

> 八大系统分析框架：Context / Capability / Tool / Event / Memory / Security / Execution / Reliability。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 05 | [什么是 Agent Harness](docs/第二篇-理论篇/05-什么是%20Agent%20Harness.md) | 术语考据；vs Framework/Scaffold/Orchestrator；arXiv 理论；三倍分数实证 |
| 06 | [Agent Loop](docs/第二篇-理论篇/06-Agent%20Loop：智能体的执行循环.md) | Observe→Think→Act→Stop；终止条件；Adaptive Thinking |
| 07 | [Context Engineering](docs/第二篇-理论篇/07-Context%20Engineering：上下文工程.md) | 上下文是新的 RAM；Compaction；上下文污染 |
| 08 | [Memory Engineering](docs/第二篇-理论篇/08-Memory%20Engineering：智能体记忆系统.md) | 工作记忆 vs 长期记忆；文件系统记忆；Auto Memory |
| 09 | [Agent Reliability](docs/第二篇-理论篇/09-Agent%20Reliability：可靠性、安全性与可控性.md) | 权限边界；沙箱；Checkpoint；可审计 |

### 第三篇 · 核心篇 —— Claude Code 深度解析（全书核心）

> 逐组件解剖：先讲通用工程概念，再讲 Claude Code 实现。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 10 | [整体架构与工作原理](docs/第三篇-核心篇/10-Claude%20Code%20整体架构与工作原理.md) | 五端一核；启动流程；主循环机制 |
| 11 | [CLAUDE.md](docs/第三篇-核心篇/11-CLAUDE.md：项目上下文与指令管理.md) | 指令层级；与 AGENTS.md 流派对照；企业规范 |
| 12 | [Skills](docs/第三篇-核心篇/12-Skills：Agent%20专业能力的封装体系.md) | SKILL.md 规范；渐进式披露；开放标准与 AAIF |
| 13 | [MCP](docs/第三篇-核心篇/13-MCP：Agent%20与外部世界的连接协议.md) | Host/Client/Server；STDIO 与 HTTP；"AI 界的 USB-C" |
| 14 | [Hooks](docs/第三篇-核心篇/14-Hooks：Agent%20生命周期与事件驱动机制.md) | 生命周期事件；确定性执行；护栏工程 |
| 15 | [Subagents](docs/第三篇-核心篇/15-Subagents：任务委派与专业化智能体.md) | 上下文隔离；任务委派；Agent 团队 |
| 16 | [Plugins](docs/第三篇-核心篇/16-Plugins：Harness%20能力的封装与分发.md) | 能力打包；Marketplace；企业插件市场 |
| 17 | [Permissions 与 Execution](docs/第三篇-核心篇/17-Permissions%20与%20Execution：执行权限和运行环境.md) | Allow/Ask/Deny；沙箱；Auto Mode |
| 18 | [Session、Memory 与长时间运行](docs/第三篇-核心篇/18-Session、Memory%20与长时间运行机制.md) | 会话生命周期；Checkpoint；后台任务 |

### 第四篇 · 高级篇 —— 从单智能体到自主协作系统

> 多智能体编排、长期任务、评估与安全治理。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 19 | [Multi-Agent](docs/第四篇-高级篇/19-Multi-Agent：多智能体协作架构.md) | Supervisor / Planner-Executor；Agent Teams；适用边界 |
| 20 | [Long-running Agents](docs/第四篇-高级篇/20-Long-running%20Agents：长期自主任务执行.md) | 跨上下文窗口续接；交接文档；Dynamic Workflows |
| 21 | [Agent Evaluation](docs/第四篇-高级篇/21-Agent%20Evaluation：评估与质量验证.md) | SWE-bench 里的 harness 变量；评估框架 |
| 22 | [Agent Security](docs/第四篇-高级篇/22-Agent%20Security：智能体安全与治理.md) | Prompt Injection；供应链；企业治理 |

### 第五篇 · 实战篇 —— 从 Claude Code 到自研 Harness

> Agent SDK 复用与从零自建，最终落地嵌入式开发 Agent。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 23 | [Claude Agent SDK](docs/第五篇-实战篇/23-Claude%20Agent%20SDK：复用%20Claude%20Code%20的%20Harness.md) | 内核开放；事件流；自定义 Agent |
| 24 | [从零设计一个 Agent Harness](docs/第五篇-实战篇/24-从零设计一个%20Agent%20Harness.md) | 十二组件逐个实现；八系统检核清单 |
| 25 | [实战项目一：Coding Agent](docs/第五篇-实战篇/25-实战项目一：构建%20Coding%20Agent.md) | 工具循环；Skills/MCP 接入；任务恢复 |
| 26 | [实战项目二：嵌入式开发 Agent](docs/第五篇-实战篇/26-实战项目二：构建专业化嵌入式开发%20Agent.md) | 串口 Skill；MCP 连硬件；八系统收官 |

### 第六篇 · 未来篇 —— 从开发工具到自主软件工程

> 生态格局、标准化终局与人类工程师的角色变化。

| # | 章节 | 核心内容 |
|:-:|------|---------|
| 27 | [生态与竞争格局](docs/第六篇-未来篇/27-Agent%20Harness%20的生态与竞争格局.md) | Claude Code vs Codex vs Gemini CLI；双标准与 AAIF |
| 28 | [自主智能体时代](docs/第六篇-未来篇/28-自主智能体时代：软件工程的下一次演进.md) | 从 Copilot 到 Autonomous Software Engineering；执辔之喻 |

### 附录 A-L

| 附录 | 内容 |
|:-:|------|
| [A](docs/附录/A-Anthropic%20与%20Claude%20完整发展时间线（2021—2026，三轨排版，可拉页）.md) | 全史大事年表（三轨拉页） · [B](docs/附录/B-Claude%20全系列模型版本及发布时间索引（以%20System%20Cards%20为准）.md) 模型索引 · [C](docs/附录/C-Claude%20Code%20完整功能演进时间线（Changelog%20逐项考据）.md) 功能演进 · [D](docs/附录/D-Skills%20提出%20→%20发布%20→%20标准化%20→%20AAIF%20生态发展史.md) Skills 生态史 |
| [E](docs/附录/E-MCP%20发展时间线与协议版本索引.md) | MCP 时间线 · [F](docs/附录/F-Claude%20Code%20命令、配置文件与环境变量参考.md) 命令参考 · [G](docs/附录/G-SKILL.md%20完整规范与开发模板.md) SKILL.md 规范 · [H](docs/附录/H-CLAUDE.md%20企业项目模板.md) CLAUDE.md 模板 |
| [I](docs/附录/I-Hooks、Subagents、Plugins%20实战模板.md) | 实战模板 · [J](docs/附录/J-Agent%20Harness%20核心术语中英对照表.md) 术语对照 · [K](docs/附录/K-主流%20Agent%20Harness%20与%20Framework%20对比表.md) 对比表 · [L](docs/附录/L-推荐论文、官方文档与开源项目清单.md) 资料清单 |

## 写作进度

| 篇 | 章节 | 状态 |
|---|---|---|
| 序言 | — | ✅ 定稿（REV-008/015） |
| 第一篇 历史篇 | 01 | 🟠 初稿（出版级修订完成，约 1.1 万字，含参考文献体系） |
| 第一篇 历史篇 | 02 | ⚪ 未开始（写作顺位调整：第 3 章先行） |
| 第一篇 历史篇 | 03 | 🟠 初稿 |
| 第二篇 理论篇 | 05—09 | ⚪ 未开始 |
| 第三篇 核心篇 | 10 | 🟠 初稿（第三篇开写） |
| 第三篇 核心篇 | 11—18 | ⚪ 未开始 |
| 第四篇 高级篇 | 19—22 | ⚪ 未开始 |
| 第五篇 实战篇 | 23—26 | ⚪ 未开始 |
| 第六篇 未来篇 | 27—28 | ⚪ 未开始 |
| 附录 | A—L | 🟡 附录 A 日期考据中 |

状态图例：⚪ 未开始 / 🟡 进行中 / 🟠 初稿 / ✅ 定稿

---

<details>
<summary>工程信息（仓库结构与本地校验）</summary>

- 书籍内容全部位于 `docs/`；章节骨架由 `scripts/chapters.json` 数据驱动生成（`scripts/scaffold.ps1`）
- 完整性校验：`python scripts/check_book.py`（frontmatter / 文件存在性 / 字数报告）
- 封面：`scripts/design_cover.py`；站点 logo：`scripts/design_logo.py`（PIL 渲染）
- CI：`check-book`（每次 push 校验章节完整性）、`deploy-docs`（构建并发布在线阅读站）
- 排版：阅读站启用书籍级版式（首行缩进 2em、两端对齐、行距 1.85）
- 详细修改痕迹见[修订记录.md](修订记录.md)

</details>
