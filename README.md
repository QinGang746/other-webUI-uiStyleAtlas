# UI Style Atlas · UI/UX 风格图谱

> 建议仓库名：`ui-ux-style-atlas`

基于 UI UX Pro Max 数据集整理的「设计风格可视化」仓库：把 89 种 UI 风格、194 套配色方案、74 组字体搭配和示例页面集中到一个可直接打开的总览页里，同时保留完整的 Skill 数据、搜索脚本、CLI 安装器与示例工程。

## 快速查看

直接用浏览器打开根目录的 **`index.html`**（单文件、离线可用、无外部依赖）：

| 标签页 | 内容 |
|--------|------|
| **风格库 (89)** | 按状态（启用 51 / 补充 29 / 已弃用 9）与类型筛选；每张卡片用该风格提取色 + 圆角 token 实时生成迷你预览，点击查看配色、动效、适用/避免场景、AI Prompt、CSS 关键词、设计变量、实施清单等完整字段 |
| **配色方案 (194)** | 194 个产品类型的 16 个语义色 token（primary / secondary / accent / bg / fg / card / muted / border / destructive / ring），按色系筛选，卡片与详情均为真实配色渲染的 UI 预览，点击色块可复制 hex |
| **字体搭配 (74)** | 标题 / 正文字体配对卡片，详情包含样张、Google Fonts 链接、CSS Import、Tailwind Config，可一键复制 |
| **示例页 (4)** | 内嵌预览 `projects/saas-landing`、`projects/healthcare-dashboard`、`projects/portfolio-dark`、`preview/xiaomaomi-app.html`，点击可全屏查看并新窗口打开 |

支持 `/` 搜索、`← →` 切换详情、`Esc` 关闭，URL hash 直达（`#styles` / `#colors` / `#typography` / `#examples`）。

## 目录结构

```
.
├── index.html                  # ⭐ 全局总览页（风格库 / 配色 / 字体 / 示例页）
├── skill.json                  # Skill 清单
├── AGENTS.md                   # Antigravity / Agentic AI 工作区指令
├── CLAUDE.md                   # 开发与数据同步说明
├── LICENSE                     # MIT（保留原作者版权声明）
├── src/ui-ux-pro-max/          # 唯一可信源：CSV 数据库 + Python 搜索/生成脚本 + 模板
│   ├── data/                   #   styles / colors / typography / products / landing / charts / motion ...
│   │   └── stacks/             #   23 种技术栈规范
│   ├── scripts/                #   search.py / core.py / design_system.py / preview.py
│   └── templates/              #   Skill 模板与各平台配置
├── .claude/skills/             # Claude Code 技能（ui-ux-pro-max、design、brand、slides 等 7 个）
├── .claude-plugin/ / .agents/  # 插件市场 / 各平台 Agent 配置
├── cli/                        # CLI 安装器（ui-ux-pro-max-cli）
├── gallery/                    # Next.js 风格画廊源码
├── projects/                   # 示例落地页（saas-landing / healthcare-dashboard / portfolio-dark）
├── preview/                    # 单文件示例页（xiaomaomi-app.html）
├── stack/                      # Claude 网站设计技术栈（工作流 / 审查脚本 / 示例）
├── docs/                       # 安装说明、IME 说明、数据脚本说明
└── scripts/                    # 数据校验 / 目录刷新等维护脚本 + 总览页生成脚本
    └── build_style_overview.py #   ⭐ 生成根目录 index.html
```

## 核心数据

| 文件 | 行数 | 说明 |
|------|------|------|
| `styles.csv` | 89 | UI 风格（active 51 / supplemental 29 / deprecated 9），含 AI Prompt、CSS 关键词、设计变量、RTL 等级 |
| `colors.csv` | 194 | 产品类型配色方案（16 个语义色 token） |
| `typography.csv` | 74 | 字体搭配（Google Fonts / CSS Import / Tailwind Config） |
| `products.csv` | 194 | 产品类型 → 风格 / 落地页 / 配色建议 |
| `landing.csv` | 34 | 落地页结构模式 |
| `charts.csv` | 25 | 图表类型推荐 |
| `motion.csv` | 20 | GSAP 动效骨架 |
| `ux-guidelines.csv` | 141 | UX 最佳实践与反模式 |
| `ui-reasoning.csv` | 194 | 行业推理规则 |
| `icons.csv` | 105 | 图标推荐（Phosphor 等） |
| `google-fonts.csv` | 1934 | Google Fonts 目录 |
| `stacks/*.csv` | 23 个栈 | html-tailwind / react / nextjs / vue / svelte / flutter / swiftui 等 |

## 使用 Skill

```bash
# 搜索风格 / 配色 / 字体 / UX 指南
python src/ui-ux-pro-max/scripts/search.py "saas landing" --domain style

# 生成整套设计系统（--preview 输出自包含 preview.html）
python src/ui-ux-pro-max/scripts/search.py "beauty spa" --design-system --preview

# 按技术栈查询规范
python src/ui-ux-pro-max/scripts/search.py "form validation" --stack react

# 安装到 AI 平台
npx ui-ux-pro-max-cli init --ai claude
```

> Windows 下用 `python` 代替 `python3`；Python 3.x 无需额外依赖。

## 重新生成总览页

```bash
python scripts/build_style_overview.py
```

脚本读取 `src/ui-ux-pro-max/data/*.csv` 与示例页路径，重新生成根目录 `index.html`（路径均为仓库内相对路径，重命名或移动文件夹后仍可直接使用）。

## 数据同步说明

`src/ui-ux-pro-max/` 是唯一可信源；修改 `data/` 或 `scripts/` 后运行：

```bash
cd cli
npm run sync:assets   # 同步 src -> cli/assets 与 .claude/skills/ui-ux-pro-max/{data,scripts}
npm run check:assets
```

## 说明

- 本仓库保留了功能所需的 `.claude/skills`、`.claude-plugin`、`.agents`、`cli`、`stack` 等目录，清理掉了原仓库的 GitHub 配置、社区文档、多语言 README 与营销截图，并重写了本 README。
- 数据与原始设计文档版权归原作者（NextLevelBuilder / UI UX Pro Max）所有，遵循 `LICENSE`（MIT）。
