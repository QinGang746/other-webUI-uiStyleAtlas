---
name: design
description: "综合设计技能：品牌识别、设计 token、UI 样式、logo 生成（55 种风格，Gemini、Atlas Cloud、MuAPI 或 MartLLM AI）、企业视觉识别计划 CIP（50 项交付物，CIP mockup）、HTML 演示文稿（Chart.js）、横幅设计（22 种风格，社交/广告/网页/印刷）、图标设计（15 种风格，SVG，Gemini 3.1 Pro）、社交媒体图片（HTML→截图，多平台）。动作：设计 logo、创建 CIP、生成 mockup、构建幻灯片、设计横幅、生成图标、创建社交媒体图片、社交媒体图像、品牌识别、设计系统。平台：Facebook、Twitter、LinkedIn、YouTube、Instagram、Pinterest、TikTok、Threads、Google Ads。"
argument-hint: "[design-type] [context]"
license: MIT
metadata:
  author: claudekit
  version: "2.1.0"
---

# 设计

统一设计技能：品牌、token、UI、logo、CIP、幻灯片、横幅、社交媒体图片、图标。

## 何时使用

- 品牌识别、语调、资产
- 设计系统 token 与规范
- 使用 shadcn/ui + Tailwind 的 UI 样式
- Logo 设计与 AI 生成
- 企业视觉识别计划（CIP）交付物
- 演示文稿和 pitch deck
- 面向社交媒体、广告、网页、印刷的横幅设计
- 面向 Instagram、Facebook、LinkedIn、Twitter、Pinterest、TikTok 的社交媒体图片

## 子技能路由

| 任务 | 子技能 | 详情 |
|------|-----------|---------|
| 品牌识别、语调、资产 | `brand` | 内置同级技能 |
| Token、规范、CSS 变量 | `design-system` | 内置同级技能 |
| shadcn/ui、Tailwind、代码 | `ui-styling` | 内置同级技能 |
| Logo 创作、AI 生成 | Logo（内置） | `references/logo-design.md` |
| CIP mockup、交付物 | CIP（内置） | `references/cip-design.md` |
| 演示文稿、pitch deck | Slides（内置） | `references/slides.md` |
| 横幅、封面、页眉 | Banner（内置） | `references/banner-sizes-and-styles.md` |
| 社交媒体图片/照片 | Social Photos（内置） | `references/social-photos-design.md` |
| SVG 图标、图标集 | Icon（内置） | `references/icon-design.md` |

## 脚本路径

此技能及其 `references/` 中的脚本路径相对于包含本 SKILL.md 的目录，而非项目目录：`scripts/<file>` 是本技能自己的 `scripts/` 文件夹，`../<skill>/scripts/<file>` 是与其一同安装的同级子技能。请从该目录构造完整路径（Claude Code 在技能加载时会将其报告为技能的基准目录），并保持工作目录为项目根目录 — 脚本会相对于它读写项目文件（例如 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/`）。

## Logo 设计（内置）

55+ 种风格、30 套配色、25 个行业指南。支持 Gemini Nano Banana、Atlas Cloud、MuAPI 和 MartLLM 图像生成。

### Logo：生成设计简报

```bash
python3 scripts/logo/search.py "tech startup modern" --design-brief -p "BrandName"
```

### Logo：搜索风格/配色/行业

```bash
python3 scripts/logo/search.py "minimalist clean" --domain style
python3 scripts/logo/search.py "tech professional" --domain color
python3 scripts/logo/search.py "healthcare medical" --domain industry
```

### Logo：使用 AI 生成

**务必**使用白色背景生成输出的 logo 图片。

```bash
python3 scripts/logo/generate.py --brand "TechFlow" --style minimalist --industry tech
python3 scripts/logo/generate.py --prompt "coffee shop vintage badge" --style vintage
python3 scripts/logo/generate.py --brand "TechFlow" --provider atlas
python3 scripts/logo/generate.py --brand "TechFlow" --provider muapi
python3 scripts/logo/generate.py --brand "TechFlow" --provider muapi --muapi-model nano-banana-pro
python3 scripts/logo/generate.py --brand "TechFlow" --provider uberllm
```

**重要：** 当脚本失败时，尝试直接修复它们。

生成后，**务必**通过 `AskUserQuestion` 询问用户是否需要 HTML 预览。如果需要，使用内置的 `ui-ux-pro-max` 技能制作图库。

## CIP 设计（内置）

50+ 项交付物、20 种风格、20 个行业。Gemini Nano Banana（Flash/Pro）。

### CIP：生成简报

```bash
python3 scripts/cip/search.py "tech startup" --cip-brief -b "BrandName"
```

### CIP：搜索领域

```bash
python3 scripts/cip/search.py "business card letterhead" --domain deliverable
python3 scripts/cip/search.py "luxury premium elegant" --domain style
python3 scripts/cip/search.py "hospitality hotel" --domain industry
python3 scripts/cip/search.py "office reception" --domain mockup
```

### CIP：生成 Mockup

```bash
# With logo (RECOMMENDED)
python3 scripts/cip/generate.py --brand "TopGroup" --logo /path/to/logo.png --deliverable "business card" --industry "consulting"

# Full CIP set
python3 scripts/cip/generate.py --brand "TopGroup" --logo /path/to/logo.png --industry "consulting" --set

# Pro model (4K text)
python3 scripts/cip/generate.py --brand "TopGroup" --logo logo.png --deliverable "business card" --model pro

# Without logo
python3 scripts/cip/generate.py --brand "TechFlow" --deliverable "business card" --no-logo-prompt
```

模型：`flash`（默认，`gemini-2.5-flash-image`）、`pro`（`gemini-3-pro-image`）。可通过 `GEMINI_FLASH_IMAGE_MODEL` / `GEMINI_PRO_IMAGE_MODEL` 覆盖 id。

### CIP：渲染 HTML 演示文稿

```bash
python3 scripts/cip/render-html.py --brand "TopGroup" --industry "consulting" --images /path/to/cip-output
```

**提示：** 如果不存在 logo，请先使用上方的 Logo 设计章节。

## Slides（内置）

使用 Chart.js、设计 token、文案公式的战略性 HTML 演示文稿。

加载 `references/slides-create.md` 获取创建工作流。

### Slides：知识库

| 主题 | 文件 |
|-------|------|
| 创建指南 | `references/slides-create.md` |
| 布局模式 | `references/slides-layout-patterns.md` |
| HTML 模板 | `references/slides-html-template.md` |
| 文案 | `references/slides-copywriting-formulas.md` |
| 策略 | `references/slides-strategies.md` |

## 横幅设计（内置）

覆盖社交、广告、网页、印刷的 22 种艺术指导风格。此工作流不需要 bundle 之外的任何内容：`references/banner-sizes-and-styles.md` 以及内置的 `ui-ux-pro-max` 技能可提供风格和配色指导。浏览器调研、图像生成和截图捕获属于可选的运行时能力；当不可用时，使用提供的资产、CSS 构建的视觉元素以及运行时的标准预览或捕获工作流。

加载 `references/banner-sizes-and-styles.md` 获取完整的尺寸和风格参考。

### Banner：工作流

1. **收集需求** 通过 `AskUserQuestion` — 目的、平台、内容、品牌、风格、数量
2. **调研** — 阅读 `references/banner-sizes-and-styles.md` 并使用内置的 `ui-ux-pro-max` 技能获取风格和配色指导；如果浏览器调研可用且获允许，收集 3–5 个参考
3. **设计** — 以精确的平台尺寸创建 HTML/CSS 横幅；使用提供的资产或 CSS 构建的视觉元素，或在运行时提供的情况下使用已授权的图像生成能力
4. **导出** — 使用运行时的浏览器或截图能力以精确尺寸捕获 PNG；若不可用，交付 HTML/CSS 源文件并将 PNG 导出标记为待处理
5. **展示** — 并排展示所有选项，根据反馈迭代

### Banner：尺寸速查

| 平台 | 类型 | 尺寸 (px) |
|----------|------|-----------|
| Facebook | Cover | 820 x 312 |
| Twitter/X | Header | 1500 x 500 |
| LinkedIn | Personal | 1584 x 396 |
| YouTube | Channel art | 2560 x 1440 |
| Instagram | Story | 1080 x 1920 |
| Instagram | Post | 1080 x 1080 |
| Google Ads | Med Rectangle | 300 x 250 |
| Website | Hero | 1920 x 600-1080 |

### Banner：热门艺术风格

| 风格 | 最适合 |
|-------|----------|
| Minimalist（极简） | SaaS、科技 |
| Bold Typography（大胆排版） | 公告 |
| Gradient（渐变） | 现代品牌 |
| Photo-Based（基于照片） | 生活方式、电商 |
| Geometric（几何） | 科技、金融科技 |
| Glassmorphism（玻璃拟态） | SaaS、应用 |
| Neon/Cyberpunk（霓虹/赛博朋克） | 游戏、活动 |

### Banner：设计规则

- 安全区：关键内容位于中央 70-80%
- 每个横幅一个 CTA，位于右下角，高度至少 44px
- 最多 2 种字体，正文最小 16px，标题 ≥32px
- 广告文字占比低于 20%（Meta 会降权）
- 印刷：300 DPI、CMYK、3-5mm 出血

## 图标设计（内置）

15 种风格、12 个类别。Gemini 3.1 Pro Preview 生成 SVG 文本输出。

### Icon：生成单个图标

```bash
python3 scripts/icon/generate.py --prompt "settings gear" --style outlined
python3 scripts/icon/generate.py --prompt "shopping cart" --style filled --color "#6366F1"
python3 scripts/icon/generate.py --name "dashboard" --category navigation --style duotone
```

### Icon：批量生成变体

```bash
python3 scripts/icon/generate.py --prompt "cloud upload" --batch 4 --output-dir ./icons
```

### Icon：多尺寸导出

```bash
python3 scripts/icon/generate.py --prompt "user profile" --sizes "16,24,32,48" --output-dir ./icons
```

### Icon：热门风格

| 风格 | 最适合 |
|-------|----------|
| outlined | UI 界面、Web 应用 |
| filled | 移动应用、导航栏 |
| duotone | 营销、落地页 |
| rounded | 友好的应用、健康 |
| sharp | 科技、金融科技、企业 |
| flat | Material design、Google 风格 |
| gradient | 现代品牌、SaaS |

**模型：** `gemini-3.1-pro-preview` — 仅文本输出（SVG 即 XML 文本）。无需图像生成 API。

## 社交媒体图片（内置）

多平台社交图片设计：HTML/CSS → 截图导出。使用内置的 `ui-ux-pro-max`、`brand` 和 `design-system` 技能；截图导出通过 Chrome headless、Playwright 或 Puppeteer 执行（参见参考文档）。

加载 `references/social-photos-design.md` 获取尺寸、模板、最佳实践。

### Social Photos：工作流

1. **编排** — 使用运行时的原生任务列表跟踪以下步骤；独立工作使用并行子代理
2. **分析** — 解析提示：主题、平台、风格、品牌上下文、内容元素
3. **构思** — 3-5 个概念，通过 `AskUserQuestion` 展示
4. **设计** — 内置的 `brand` → `design-system` → `ui-ux-pro-max` 技能；每个创意 × 尺寸一个 HTML
5. **导出** — 使用 Chrome headless、Playwright 或 Puppeteer 按精确 px 截图（在工具支持的地方使用 2x device scale factor；参见参考文档）
6. **验证** — 在可用的浏览器或图片查看器中打开导出的 PNG 并检查；修复布局/样式问题并重新导出
7. **报告** — 将包含设计决策的总结输出到 `plans/reports/`
8. **整理** — 将输出文件和报告归类到项目的资源目录中

### Social Photos：关键尺寸

| 平台 | 尺寸 (px) | 平台 | 尺寸 (px) |
|----------|-----------|----------|-----------|
| IG Post | 1080×1080 | FB Post | 1200×630 |
| IG Story | 1080×1920 | X Post | 1200×675 |
| IG Carousel | 1080×1350 | LinkedIn | 1200×627 |
| YT Thumb | 1280×720 | Pinterest | 1000×1500 |

## 工作流

### 完整品牌包

1. **Logo** → `scripts/logo/generate.py` → 生成 logo 变体
2. **CIP** → `scripts/cip/generate.py --logo ...` → 创建交付物 mockup
3. **演示文稿** → 加载 `references/slides-create.md` → 构建 pitch deck

### 新建设计系统

1. **品牌**（brand 技能）→ 定义色彩、排版、语调
2. **Token**（design-system 技能）→ 创建语义 token 层
3. **实现**（ui-styling 技能）→ 配置 Tailwind、shadcn/ui

## 参考

| 主题 | 文件 |
|-------|------|
| 设计路由 | `references/design-routing.md` |
| Logo 设计指南 | `references/logo-design.md` |
| Logo 风格 | `references/logo-style-guide.md` |
| Logo 色彩 | `references/logo-color-psychology.md` |
| Logo 提示词 | `references/logo-prompt-engineering.md` |
| CIP 设计指南 | `references/cip-design.md` |
| CIP 交付物 | `references/cip-deliverable-guide.md` |
| CIP 风格 | `references/cip-style-guide.md` |
| CIP 提示词 | `references/cip-prompt-engineering.md` |
| 幻灯片创建 | `references/slides-create.md` |
| 幻灯片布局 | `references/slides-layout-patterns.md` |
| 幻灯片模板 | `references/slides-html-template.md` |
| 幻灯片文案 | `references/slides-copywriting-formulas.md` |
| 幻灯片策略 | `references/slides-strategies.md` |
| 横幅尺寸与风格 | `references/banner-sizes-and-styles.md` |
| 社交媒体图片指南 | `references/social-photos-design.md` |
| 图标设计指南 | `references/icon-design.md` |

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/logo/search.py` | 搜索 logo 风格、配色、行业 |
| `scripts/logo/generate.py` | 使用 Gemini AI 生成 logo |
| `scripts/logo/core.py` | Logo 数据的 BM25 搜索引擎 |
| `scripts/cip/search.py` | 搜索 CIP 交付物、风格、行业 |
| `scripts/cip/generate.py` | 使用 Gemini 生成 CIP mockup |
| `scripts/cip/render-html.py` | 从 CIP mockup 渲染 HTML 演示文稿 |
| `scripts/cip/core.py` | CIP 数据的 BM25 搜索引擎 |
| `scripts/icon/generate.py` | 使用 Gemini 3.1 Pro 生成 SVG 图标 |

## 前置条件

**Python：** 此技能使用 Python 脚本。在 Windows 上，请使用 `python` 而不是 `python3`（例如用 `python scripts/logo/search.py` 而不是 `python3 scripts/logo/search.py`）。

检查 Python 是否已安装：
```bash
python3 --version || python --version
```

## 安装配置

```bash
export GEMINI_API_KEY="your-key"  # https://aistudio.google.com/apikey
pip install google-genai pillow

# Optional MuAPI provider (no extra Python package required)
export MUAPI_API_KEY="your-key"

# Optional MartLLM provider (no extra Python package required)
export UBERLLM_API_KEY="your-key"  # https://martllm.com/signup
```

MuAPI 使用异步模型端点和预测结果 API。关于认证以及当前模型专属 schema，请参见
[MuAPI API 参考](https://muapi.ai/docs/api-reference)、
[nano-banana 模型契约](https://api.muapi.ai/api/v1/models/nano-banana)
或 [nano-banana-pro 模型契约](https://api.muapi.ai/api/v1/models/nano-banana-pro)。
logo 生成器支持两个已文档化的模型 slug，并发送它们共有的必填 `prompt` 以及可选的 `aspect_ratio`
字段；Pro 模型还接受一个可选的 `resolution` 字段，本聚焦的 logo 工作流将其保留为提供商默认值。

MartLLM（原 UberLLM，仍通过 `--provider uberllm` 选择）使用 OpenAI 兼容的 `POST /v1/images/generations` 路由，
并设置 `response_format: b64_json`，因此图片会随响应返回，无需下载其他内容。默认模型为 `google/venice-nano-banana-2-lite`；
`--uberllm-model` 可接受 `https://api.martllm.com/v1/models?type=image` 中的任意图像模型 id
（`GET /v1/models/<id>` 显示每个模型接受的宽高比）。实时价格：https://martllm.com/models。

> **Windows 提示：** 在需要时使用 `python` 而不是 `pip`（例如 `python -m pip install ...`）。

## 集成

**内置子技能：** brand, design-system, ui-styling
**相关技能：** ui-ux-pro-max
