# Claude 网站设计技术栈

一个可直接克隆的 Claude Code 项目，让代理**真正擅长网站设计** —— 不是寄希望于更好的输出，而是接入通用 AI 设计所缺失的三样东西：一个**知识**层、一个**品味**层和一个**视觉反馈**层。

> 大多数 AI 设计失败的原因在于模型从未*看到*自己构建的成果，也没有有主见的观点。本仓库同时解决这两个问题：Claude 借助真实的设计数据库进行规划，承诺一种独特的审美，然后在浏览器中打开页面并针对所看到的内容进行迭代 —— 完成前还会对照 WCAG AA 进行自我审查。

## 技术栈

| 层级 | 工具 | 它带来了什么 |
|-------|------|--------------|
| 🧠 **知识** | [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 80 种可搜索 UI 风格、194 套配色、74 组字体搭配、141 条 UX 规则、Core Web Vitals、23 种技术栈 —— 可搜索，并可转化为具体的设计系统 |
| 🎨 **品味** | [`frontend-design`](https://github.com/anthropics/claude-code/tree/main/plugins/frontend-design)（Anthropic 官方） | 在编写任何 CSS 之前强制做出真正的审美承诺；消灭 "AI slop" 默认风格 |
| 🧩 **组件** | [`shadcn` MCP](https://ui.shadcn.com/docs/mcp) | 通过自然语言搜索/添加生产级组件 |
| 👁️ **视觉反馈** | [`@playwright/mcp`](https://github.com/microsoft/playwright-mcp) + [`chrome-devtools-mcp`](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Claude 打开真实浏览器、截图、读取控制台、演练各种状态，并修复看到的问题 |
| ✅ **自动化审查** | `design-review` 子代理 + `/design-review` | 跨视口的 7 阶段审计：WCAG AA、响应式、交互状态 |

## 快速开始

```bash
# 1. Clone and enter
git clone https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git
cd ui-ux-pro-max-skill/stack

# 2. Install the skills/plugins + Playwright browser
./scripts/setup.sh

# 3. Open Claude Code — the MCP servers and CLAUDE.md workflow load automatically
claude
```

然后只需提出 UI 相关的需求。Claude 会先规划 → 承诺一种外观 → 构建 → **截图并迭代** → 运行 `/design-review`。完整演练请参见 `docs/WORKFLOW.md`。

## 30 秒上手体验

```
> Build a pricing section for a developer tool. Plan it with ui-ux-pro-max,
> commit to a distinctive look, then screenshot it at mobile and desktop and fix any issues.
```

## 仓库内容

```
.
├── .mcp.json                     # Playwright + Chrome DevTools + shadcn MCP servers
├── CLAUDE.md                     # The design loop Claude follows (the "brain")
├── .claude/
│   ├── settings.json             # Enables the MCP servers + safe permissions
│   ├── agents/design-review.md   # 7-phase design-review subagent
│   └── commands/
│       ├── design-review.md      # /design-review — audit a URL/page
│       └── design-plan.md        # /design-plan — generate a design system first
├── scripts/
│   ├── setup.sh                  # Installs skills/plugins + Playwright chromium
│   └── design-audit.mjs          # Standalone multi-viewport screenshot + heuristic audit
├── .github/workflows/
│   └── design-review.yml         # Runs the audit on every PR that touches UI
├── docs/
│   ├── STACK.md                  # Why each tool is in the stack
│   ├── SETUP.md                  # Install details + optional add-ons (Figma, Magic)
│   └── WORKFLOW.md               # End-to-end worked example
└── examples/juniper-audit/       # Real audit run against a production site
```

## 独立审计（无需 MCP）

同样的检查也可作为普通脚本用于本地运行和 CI：

```bash
node scripts/design-audit.mjs --url http://localhost:3000 --out audit-output
# or audit a static file
node scripts/design-audit.mjs --file ./index.html
```

它会截取 7 档视口（360 → 1920 px）的截图，并报告启发式发现（水平溢出、缺失焦点样式、未指定尺寸的媒体、对比度风险、点击目标尺寸）。真实报告请参见 `examples/juniper-audit/`。

## 环境要求

- Node 18+ 和 Python 3.x
- 已启用插件的 Claude Code（`/plugin`）

## 许可证

MIT。内置工具保留各自的许可证 —— 链接请参见 `docs/STACK.md`。

---

为希望 Claude Code 交付独特、可访问、生产级 Web UI 而非通用 AI 输出的团队而打造的起步项目。
