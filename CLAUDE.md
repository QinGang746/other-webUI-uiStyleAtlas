# CLAUDE.md

本文件为在本仓库中处理代码时提供开发与数据维护指引（已清理原仓库的 GitHub 协作流程）。

## 项目概述

UI UX Pro Max 是一个由 AI 驱动的设计智能工具包，提供可搜索的 UI 风格、配色方案、字体搭配、图表类型和 UX 指南数据库。它作为 AI 编码助手（Claude Code、Windsurf、Cursor 等）的 skill/工作流使用。

## 搜索命令

```bash
python3 src/ui-ux-pro-max/scripts/search.py "<query>" --domain <domain> [-n <max_results>]
```

**Domain 搜索：**
- `product` - 产品类型推荐（SaaS、e-commerce、portfolio）
- `style` - UI 风格（玻璃拟态、极简主义、粗野主义）+ AI prompt 与 CSS 关键词
- `typography` - 带 Google Fonts 导入的字体搭配
- `color` - 按产品类型划分的配色方案
- `landing` - 页面结构与 CTA 策略
- `chart` - 图表类型与库推荐
- `ux` - 最佳实践与反模式
- `icons` - 图标推荐及导入代码（Phosphor、Heroicons、Lucide）
- `react` - React/Next.js 性能模式
- `web` - 应用界面指南（iOS/Android/React Native）
- `google-fonts` - 单个 Google Fonts 查询
- `gsap` - 按强度分级划分的 GSAP 动画骨架（hover、scroll reveal、stagger、page transition、parallax、loading）

**设计旋钮（可选，仅在配合 `--design-system` 时使用）：**
```bash
python3 src/ui-ux-pro-max/scripts/search.py "<query>" --design-system --variance <1-10> --motion <1-10> --density <1-10>
```
`--preview`（仅与 `--design-system` 配合）会写出所生成系统的自包含 `preview.html`。配合 `--persist` 时它落在 `MASTER.md` 旁边；不带 `--persist` 时写入 `--output-dir` 或临时文件。
`--variance` 会影响风格选择的倾向（居中/极简 → 大胆/非对称），`--motion` 会从 `motion.csv` 附加匹配的 GSAP 代码片段，`--density` 会覆盖间距尺度 token（宽松 → 紧凑/仪表盘）。未设置的旋钮行为与之前完全一致。

**RTL 过滤（可选，仅适用于 `style` 和 `product`）：**
```bash
python3 src/ui-ux-pro-max/scripts/search.py "<query>" --domain style --rtl[=full|partial|caveats]
```
`styles.csv` 和 `products.csv` 带有 `rtl_level` 列（`full`、`partial`、`caveats`），用于描述布局在镜像后对阿拉伯语、希伯来语、波斯语和乌尔都语界面的适应程度。不带值的 `--rtl` 接受所有等级；带值时只保留该等级。过滤在 BM25 评分之后、`-n/--max-results` 截断之前执行，因此较小的上限不会隐藏匹配行。与 `--design-system`、`--stack` 以及没有 RTL 列的 domain 一起使用时会被拒绝。

**Stack 搜索：**
```bash
python3 src/ui-ux-pro-max/scripts/search.py "<query>" --stack <stack>
```
可用的技术栈：`html-tailwind`（默认）、`react`、`nextjs`、`astro`、`vue`、`nuxtjs`、`nuxt-ui`、`svelte`、`swiftui`、`react-native`、`flutter`、`shadcn`、`jetpack-compose`、`threejs`、`angular`、`laravel`、`javafx`、`wpf`、`winui`、`avalonia`、`uno`、`uwp`、`pyside6-qss`

## 架构

```
src/ui-ux-pro-max/                # Source of Truth
├── data/                         # Canonical CSV databases
│   ├── products.csv, styles.csv, colors.csv, typography.csv, ...
│   └── stacks/                   # Stack-specific guidelines
├── scripts/
│   ├── search.py                 # CLI entry point
│   ├── core.py                   # BM25 + regex hybrid search engine
│   └── design_system.py          # Design system generation
└── templates/
    ├── base/                     # Base templates (skill-content.md, quick-reference.md)
    └── platforms/                # Platform configs (claude.json, cursor.json, ...)

cli/                              # CLI installer (ui-ux-pro-max-cli on npm)
├── src/
│   ├── commands/init.ts          # Install command with template generation
│   └── utils/template.ts         # Template rendering engine
├── scripts/sync-assets.mjs       # Mirrors src/ -> cli/assets/ AND src/ -> .claude/skills/ui-ux-pro-max/
└── assets/                       # Bundled assets (~564KB)
    ├── data/                     # Copy of src/ui-ux-pro-max/data/
    ├── scripts/                  # Copy of src/ui-ux-pro-max/scripts/
    └── templates/                # Copy of src/ui-ux-pro-max/templates/

.claude/skills/ui-ux-pro-max/     # Claude Code skill: hand-authored SKILL.md +
                                   # data/, scripts/ mirrored from src/ (see Sync Rules)
.claude-plugin/                   # Claude Marketplace publishing
```

搜索引擎使用 BM25 排序并结合正则匹配。省略 `--domain` 时支持 domain 自动检测。

## 同步规则

**唯一可信来源：** `src/ui-ux-pro-max/`

本仓库中没有符号链接（git-on-Windows 会将它们检出为指向某个路径的纯文本文件，这会悄无声息地破坏 skill）——下面每一份镜像副本都是真实的、独立提交的文件，由 `cli/scripts/sync-assets.mjs` 保持同步，建议每次修改后执行 `npm run check:assets` 校验。

修改文件时：

1. **数据与脚本** - 在 `src/ui-ux-pro-max/` 中编辑：
   - `data/*.csv` 和 `data/stacks/*.csv`
   - `scripts/*.py`
   - 然后运行下面的同步 -- 改动不会自动反映到其他任何地方。

2. **模板** - 在 `src/ui-ux-pro-max/templates/` 中编辑：
   - `base/skill-content.md` - 通用的 SKILL.md 内容
   - `base/quick-reference.md` - 快速参考章节（仅 Claude）
   - `platforms/*.json` - 平台专属配置

3. **发布/提交数据或脚本改动前先同步：**
   ```bash
   cd cli
   npm run sync:assets   # mirrors src/ -> cli/assets/ AND src/ -> .claude/skills/ui-ux-pro-max/{data,scripts}
   npm run check:assets  # verify, no npm install required
   ```
   `.claude/skills/ui-ux-pro-max/SKILL.md` 本身是手工编写的，不是镜像或由模板生成的 -- 请直接编辑它。

4. **Reference Folders** - 无需手动同步。CLI 会在 `uipro init` 期间根据模板生成它们。

## 前置条件

Python 3.x（无需外部依赖）

**注意：** 在 Windows 上，运行脚本时请使用 `python` 而不是 `python3`。
