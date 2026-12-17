# 技术栈——为什么每个工具都在这里

AI 设计会以三种可预测的方式失败。本技术栈的每一层正好修复其中一种。

| 失败模式 | 解决方式 | 工具 |
|--------------|-----|------|
| 通用、模板化的外观（“AI slop”） | 强制做出审美承诺 | `frontend-design` |
| 模糊、不一致的 token 与模式 | 让决策建立在真实数据库之上 | `ui-ux-pro-max` |
| 从不查看结果 → 交付破损的 UI | 给智能体一双眼睛 | Playwright / Chrome DevTools MCP |
| 重复造轮子 | 拉取经过验证的组件 | shadcn MCP |
| “我觉得看起来不错”式自评 | 独立、严格的评审 | `design-review` 子智能体 |

## 🧠 知识——`ui-ux-pro-max`

一个可搜索的设计智能工具包：**80 种可搜索 UI 风格、194 套配色方案、74 种字体
搭配、141 条 UX 指南、25 种图表类型、一个 Core Web Vitals 数据集和 22 个技术栈**，
外加一个可将产品简报转化为具体 token 的设计系统生成器。它回答了“这东西到底应该长什么样，又有哪些反模式？”

- 仓库：<https://github.com/nextlevelbuilder/ui-ux-pro-max-skill> · 许可证：MIT
- 安装：`npx ui-ux-pro-max-cli init --ai claude`
- 使用：`python3 <skill>/scripts/search.py "<brief>" --design-system` 和 `--domain <domain>`

## 🎨 品味——`frontend-design`（Anthropic 官方）

约 50 行 Markdown，阻止 Claude 从其训练数据的安全中心区域采样。它在写任何 CSS 之前
强制做出四个决策——*用途、基调、约束、差异化*，列出三种要避免的“AI-slop”默认做法，
并把大胆表达集中到单一标志性元素上。

- 仓库：<https://github.com/anthropics/claude-code/tree/main/plugins/frontend-design>
- 安装：`/plugin install frontend-design@anthropics/claude-code`

`ui-ux-pro-max` 决定*什么是对的*；`frontend-design` 决定*什么是独特的*。两者都要用。

## 🧩 组件——shadcn MCP

通过自然语言浏览、搜索和安装 shadcn/ui 组件（以及其他注册表），
而不是手写无障碍基础组件。最适合 React/Next/Vue/Svelte 项目。

- 文档：<https://ui.shadcn.com/docs/mcp> · 命令：`npx shadcn@latest mcp`

## 👁️ 视觉反馈——Playwright MCP + Chrome DevTools MCP

这是最大的单一杠杆。Claude 连接到**真实 Chromium**，进行导航、点击、调整窗口大小、
截图、读取控制台并获取无障碍快照——于是它能发现并修复
自己的 z-index 缺陷、动画时序错误、溢出和布局偏移。Chrome DevTools MCP
还增加了深入的性能/网络/CLS 分析能力。

- Playwright MCP：<https://github.com/microsoft/playwright-mcp> — `npx @playwright/mcp@latest`
- Chrome DevTools MCP：<https://github.com/ChromeDevTools/chrome-devtools-mcp> — `npx chrome-devtools-mcp@latest`

## ✅ 自动化评审——`design-review` 子智能体

一个资深评审员子智能体（`.claude/agents/design-review.md`），对实时页面运行 7 阶段审计：
交互状态、6 个视口层级的响应式表现、视觉打磨、WCAG 2.1
AA、边界情况和控制台健康度。通过 `/design-review <url>` 调用。启发式子集
也会在 CI 中通过 `scripts/design-audit.mjs` 以无头方式运行。

## 可选附加项（不在默认 `.mcp.json` 中）

- **Figma Dev Mode MCP**——读取画框的 token/布局以生成匹配的代码，并将
  Claude 构建的 UI 作为可编辑图层推回画布。需要 Figma 桌面应用 + Dev Mode。
  <https://help.figma.com/hc/en-us/articles/39888612464151-Claude-Code-and-Figma-Set-up-the-MCP-server>
- **21st.dev Magic MCP**——根据提示词生成 React 组件（“编辑器里的 v0”）。需要
  API key。<https://github.com/21st-dev/magic-mcp>

两者都是可选的（参见 `docs/SETUP.md`），因此基础技术栈可在零密钥的情况下运行。
