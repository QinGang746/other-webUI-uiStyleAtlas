# 社交媒体图片设计指南

通过 HTML/CSS 渲染 + 截图导出来设计社交媒体图片。编排内置的 `ui-ux-pro-max`、`brand` 和 `design-system` 技能；截图导出通过 Chrome headless、Playwright 或 Puppeteer 执行。

## 平台尺寸

| 平台 | 类型 | 尺寸 (px) | 宽高比 |
|----------|------|-----------|--------|
| Instagram | Post | 1080 x 1080 | 1:1 |
| Instagram | Story/Reel | 1080 x 1920 | 9:16 |
| Instagram | Carousel | 1080 x 1350 | 4:5 |
| Facebook | Post | 1200 x 630 | ~1.9:1 |
| Facebook | Story | 1080 x 1920 | 9:16 |
| Twitter/X | Post | 1200 x 675 | 16:9 |
| Twitter/X | Card | 800 x 418 | ~1.91:1 |
| LinkedIn | Post | 1200 x 627 | ~1.91:1 |
| LinkedIn | Article | 1200 x 644 | ~1.86:1 |
| Pinterest | Pin | 1000 x 1500 | 2:3 |
| YouTube | Thumbnail | 1280 x 720 | 16:9 |
| TikTok | Cover | 1080 x 1920 | 9:16 |
| Threads | Post | 1080 x 1080 | 1:1 |

## 工作流

### 第 1 步：规划工作

使用运行时的原生任务列表创建 TODO 任务。拆分为：
- 需求分析任务
- 创意生成任务
- HTML 设计任务 — 可按尺寸/变体并行
- 截图导出任务 — 可按文件并行
- 报告生成任务

为独立任务（例如不同尺寸的多个 HTML 文件）派生并行子代理。

### 第 2 步：分析需求

解析用户输入以获取：
- **主题/话题** — 社交媒体图片所代表的内容
- **目标平台** — 需要哪些尺寸（默认：Instagram Post 1:1 + Story 9:16）
- **视觉风格** — 极简、大胆、渐变、基于照片等
- **品牌上下文** — 若存在则从 `docs/brand-guidelines.md` 读取
- **内容元素** — 标题、副文案、CTA、图片、图标
- **数量** — 需要多少个变体（默认：3）

### 第 3 步：生成创意

创建 3-5 个概念创意，需满足：
- 与输入提示/需求匹配
- 考虑平台专属最佳实践
- 在构图、色彩、排版方式上有所变化
- 若有品牌指南，则与其保持一致

设计前通过 `AskUserQuestion` 向用户展示创意以获得批准。

### 第 4 步：设计 HTML 文件

按顺序使用以下内置技能：

1. **`brand`** — 从用户项目中提取品牌色、字体、语调
2. **`design-system`** — 获取设计 token（间距、排版尺度、配色方案）
3. **`ui-ux-pro-max`** — 布局、层级、视觉平衡；为每个概念搜索不同的风格、配色或字体搭配以保证设计多样性。

为每个已批准的创意 + 每个目标尺寸创建一个 HTML 文件：

```
output/social-photos/
├── idea-1-instagram-post-1080x1080.html
├── idea-1-instagram-story-1080x1920.html
├── idea-2-instagram-post-1080x1080.html
├── idea-2-instagram-story-1080x1920.html
└── ...
```

#### HTML 设计规则

- **视口** — 设置与目标尺寸一致的精确像素尺寸
- **自包含** — 内联所有 CSS，通过 Google Fonts CDN 嵌入字体
- **无滚动** — 所有内容都在单个视口内
- **高对比度** — 文字在缩略图尺寸下也可读
- **品牌一致** — 使用提取的品牌色/字体
- **安全区** — 关键内容位于中央 80% 区域内
- **排版** — 在 1080px 宽度下，标题最小 24px，正文最小 16px
- **视觉层级** — 一个视觉焦点，清晰的阅读流

#### HTML 模板结构

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width={WIDTH}, initial-scale=1.0">
  <link href="https://fonts.googleapis.com/css2?family={FONT}&display=swap" rel="stylesheet">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body {
      width: {WIDTH}px;
      height: {HEIGHT}px;
      overflow: hidden;
      font-family: '{FONT}', sans-serif;
    }
    .canvas {
      width: {WIDTH}px;
      height: {HEIGHT}px;
      position: relative;
      /* Background: gradient, solid, or image */
    }
    /* Design tokens from brand/design-system */
  </style>
</head>
<body>
  <div class="canvas">
    <!-- Content layers -->
  </div>
</body>
</html>
```

### 第 5 步：截图导出

使用 Chrome headless、Playwright 或 Puppeteer 截取精确尺寸的截图。

**重要：** 页面加载后始终添加延迟（3-5s），以确保字体/图片在截取前完全渲染。

#### 方案 A：Chrome Headless CLI（推荐 — 零依赖）

```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DELAY=5  # seconds for fonts/images to load

"$CHROME" \
  --headless \
  --disable-gpu \
  --no-sandbox \
  --hide-scrollbars \
  --window-size="${WIDTH},${HEIGHT}" \
  --virtual-time-budget=$((DELAY * 1000)) \
  --screenshot="output.png" \
  "file:///path/to/file.html"
```

关键参数：
- `--virtual-time-budget=5000` — 等待 5s 虚拟时间以加载资源（Google Fonts、图片）
- `--hide-scrollbars` — 防止截图中出现滚动条痕迹
- `--window-size=WxH` — 设置精确的像素尺寸

#### 方案 B：运行时提供的浏览器自动化

如果运行时提供浏览器自动化或截图能力（例如浏览器 MCP server），请用它来：
1. 在浏览器中打开每个 HTML 文件
2. 将视口设置为精确的目标尺寸
3. 等待 3-5s 让字体/图片完全加载
4. 将整页截图为 PNG
5. 保存到 `output/social-photos/exports/`

#### 方案 C：Playwright 脚本

```javascript
const { chromium } = require('playwright');

async function captureScreenshots(htmlFiles) {
  const browser = await chromium.launch();

  for (const file of htmlFiles) {
    const [width, height] = file.match(/(\d+)x(\d+)/).slice(1).map(Number);

    const page = await browser.newPage();
    await page.setViewportSize({ width, height });
    await page.goto(`file://${file}`, { waitUntil: 'networkidle' });
    // Wait for fonts/images to fully render
    await page.waitForTimeout(3000);

    const outputPath = file.replace('.html', '.png').replace('social-photos/', 'social-photos/exports/');
    await page.screenshot({ path: outputPath, type: 'png' });
    await page.close();
  }

  await browser.close();
}
```

#### 方案 D：Puppeteer 脚本

```javascript
const puppeteer = require('puppeteer');

async function captureScreenshots(htmlFiles) {
  const browser = await puppeteer.launch();

  for (const file of htmlFiles) {
    const [width, height] = file.match(/(\d+)x(\d+)/).slice(1).map(Number);

    const page = await browser.newPage();
    await page.setViewport({ width, height, deviceScaleFactor: 2 }); // 2x for retina
    await page.goto(`file://${file}`, { waitUntil: 'networkidle0' });
    // Wait for fonts/images to fully render
    await new Promise(r => setTimeout(r, 3000));

    const outputPath = file.replace('.html', '.png').replace('social-photos/', 'social-photos/exports/');
    await page.screenshot({ path: outputPath, type: 'png' });
    await page.close();
  }

  await browser.close();
}
```

**重要：** 使用 `deviceScaleFactor: 2` 获得视网膜级质量的输出（仅 Puppeteer）。

### 第 6 步：验证并修复设计

在可用的浏览器或图片查看器中打开每个已导出的 PNG 并进行检查：

1. 打开导出的截图，检查布局/样式问题
2. 验证：字体渲染正确、颜色符合品牌、文字在缩略图尺寸下可读
3. 检查：无溢出、无内容被裁切、遵守安全区、视觉层级清晰
4. 若发现问题 → 修复 HTML 源文件 → 重新导出截图 → 再次验证
5. 重复以上步骤，直到所有设计通过视觉 QA

**需要检查的常见问题：**
- 字体未加载（回退到系统字体）
- 文字溢出或被裁剪
- 元素位于安全区（中央 80%）之外
- 文字对比度低（低于 WCAG AA 4.5:1）
- 元素未对齐或布局损坏

### 第 7 步：生成总结报告

将报告保存为 `plans/reports/{YYMMDD}-social-photos-{topic}.md`。

报告结构：

```markdown
# Social Photos Design Report

## Overview
- Prompt/requirements: {original input}
- Platforms: {target platforms}
- Variations: {count}
- Style: {chosen style}

## Ideas Generated
1. **{Idea name}** — {brief description, rationale}
2. ...

## Design Decisions
- Color palette: {colors used, why}
- Typography: {fonts, sizes, why}
- Layout: {composition approach, why}
- Brand alignment: {how brand guidelines influenced design}

## Output Files
| File | Size | Platform | Preview |
|------|------|----------|---------|
| exports/{filename}.png | {WxH} | {platform} | {description} |

## Why This Works
- {Platform-specific reasoning}
- {Brand alignment reasoning}
- {Visual hierarchy reasoning}
- {Engagement potential reasoning}

## Recommendations
- {A/B test suggestions}
- {Platform-specific tips}
- {Iteration opportunities}
```

### 第 8 步：整理输出

整理所有输出文件和报告：
- 将导出的 PNG 移动/复制到合适的资源目录
- 确保报告按第 7 步中的名称放在 `plans/reports/` 中
- 如需要，清理中间 HTML 文件
- 为输出标记元数据（平台、尺寸、概念名称）

## 设计最佳实践

### 平台专属提示

- **Instagram** — 视觉优先、文字极简（<20%）、强烈色彩、生活方式感
- **Facebook** — 信息丰富、可包含更多文字、在信息流中抓人眼球
- **Twitter/X** — 大胆标题、兼顾深色/浅色模式的对比度、信息清晰
- **LinkedIn** — 专业、干净、数据驱动的视觉、思想领导力
- **Pinterest** — 竖版格式、图片上叠加文字、how-to 风格
- **YouTube** — 面部特写效果最佳、明亮色彩、小尺寸下可读
- **TikTok** — 潮流、有活力、大胆排版、面向年轻人

### 艺术指导风格（复用自 Banner）

| 风格 | 最适合 | 关键元素 |
|-------|----------|--------------|
| Minimalist（极简） | SaaS、科技、奢华 | 留白、单一强调色、干净的字体 |
| Bold Typography（大胆排版） | 公告、引言 | 大字号、高对比、极简图像 |
| Gradient Mesh（渐变网格） | 现代品牌、应用 | 流动的色彩过渡、漂浮元素 |
| Photo-Based（基于照片） | 生活方式、电商 | Hero 图片、微妙叠层、图上文字 |
| Geometric（几何） | 科技、金融科技 | 形状、图案、结构化布局 |
| Glassmorphism（玻璃拟态） | SaaS、现代应用 | 毛玻璃、模糊效果、透明感 |
| Flat Illustration（扁平插画） | 教育、健康 | 定制插画、友好、亲切 |
| Duotone（双色调） | 创意、编辑 | 照片的双色处理 |
| Collage（拼贴） | 时尚、文化 | 混合媒介、重叠元素 |
| 3D/Isometric（3D/等距） | 科技、产品 | 深度、阴影、现代透视 |

### 色彩与对比度

- 确保所有文字达到 WCAG AA 对比度（最低 4.5:1）
- 在 50% 尺寸下测试设计以验证可读性
- 考虑平台的深色/浅色模式兼容性
- 以品牌主色为主导色，辅助色作为强调色

### 排版层级

| 元素 | 最小尺寸（在 1080px 下） | 字重 |
|---------|---------------------|--------|
| 主标题 | 48px | Bold/Black |
| 副标题 | 32px | Semibold |
| 正文 | 24px | Regular |
| 说明文字 | 18px | Regular/Light |
| CTA | 28px | Bold |

## 安全与范围

此子技能仅处理社交媒体图片设计。不处理：
- 视频内容创作
- 动画/动态图形
- 印刷生产文件（CMYK、出血）
- 直接发布/定时发布到社交媒体
- AI 图像生成（提供图片，或使用单独的已授权能力生成）
