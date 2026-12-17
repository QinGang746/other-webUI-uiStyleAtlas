---
name: design-system
description: Token 架构、组件规范与幻灯片生成。三层 token（primitive→semantic→component）、CSS 变量、间距/排版尺度、组件规范、战略性幻灯片创作。用于设计 token、系统化设计、符合品牌的演示文稿。
argument-hint: "[component or token]"
license: MIT
metadata:
  author: claudekit
  version: "1.0.0"
---

# Design System

Token 架构、组件规范、系统化设计、幻灯片生成。

## 何时使用

- 设计 token 创建
- 组件状态定义
- CSS 变量系统
- 间距/排版尺度
- 设计到代码的交接
- Tailwind 主题配置
- **幻灯片/演示文稿生成**

## Token 架构

加载：`references/token-architecture.md`

### 三层结构

```
Primitive (raw values)
       ↓
Semantic (purpose aliases)
       ↓
Component (component-specific)
```

**示例：**
```css
/* Primitive */
--color-blue-600: #2563EB;

/* Semantic */
--color-primary: var(--color-blue-600);

/* Component */
--button-bg: var(--color-primary);
```

## 脚本路径

此技能及其 `references/` 中的脚本路径相对于包含本 SKILL.md 的目录，而非项目目录：`scripts/<file>` 是本技能自己的 `scripts/` 文件夹，`../<skill>/scripts/<file>` 是与其一同安装的同级子技能。请从该目录构造完整路径（Claude Code 在技能加载时会将其报告为技能的基准目录），并保持工作目录为项目根目录 — 脚本会相对于它读写项目文件（例如 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/`）。

## 快速开始

**生成 token：**
```bash
node scripts/generate-tokens.cjs --config tokens.json -o tokens.css
```

**校验用法：**
```bash
node scripts/validate-tokens.cjs --dir src/
```

## 参考

| 主题 | 文件 |
|-------|------|
| Token 架构 | `references/token-architecture.md` |
| Primitive Token | `references/primitive-tokens.md` |
| Semantic Token | `references/semantic-tokens.md` |
| Component Token | `references/component-tokens.md` |
| 组件规范 | `references/component-specs.md` |
| 状态与变体 | `references/states-and-variants.md` |
| Tailwind 集成 | `references/tailwind-integration.md` |

## 组件规范模式

| 属性 | Default | Hover | Active | Disabled |
|----------|---------|-------|--------|----------|
| 背景 | primary | primary-dark | primary-darker | muted |
| 文字 | white | white | white | muted-fg |
| 边框 | none | none | none | muted-border |
| 阴影 | sm | md | none | none |

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `generate-tokens.cjs` | 从 JSON token 配置生成 CSS |
| `validate-tokens.cjs` | 检查代码中的硬编码值 |
| `search-slides.py` | BM25 搜索 + 上下文推荐 |
| `slide-token-validator.py` | 校验幻灯片 HTML 是否符合 token 规范 |
| `fetch-background.py` | 从 Pexels/Unsplash 获取图片 |

## 模板

| 模板 | 用途 |
|----------|---------|
| `design-tokens-starter.json` | 带三层结构的起始 JSON |

## 集成

**与 brand：** 从品牌色/排版中提取 primitive
**与 ui-styling：** Component token → Tailwind 配置

**技能依赖：** brand, ui-styling
**主要代理：** ui-ux-designer, frontend-developer

## 幻灯片系统

使用设计 token + Chart.js + 上下文决策系统的、符合品牌的演示文稿。

### 唯一可信来源

| 文件 | 用途 |
|------|---------|
| `docs/brand-guidelines.md` | 品牌识别、语调、色彩 |
| `assets/design-tokens.json` | Token 定义（primitive→semantic→component） |
| `assets/design-tokens.css` | CSS 变量（在幻灯片中导入） |
| `assets/css/slide-animations.css` | CSS 动画库 |

### 幻灯片搜索（BM25）

```bash
# Basic search (auto-detect domain)
python scripts/search-slides.py "investor pitch"

# Domain-specific search
python scripts/search-slides.py "problem agitation" -d copy
python scripts/search-slides.py "revenue growth" -d chart

# Contextual search (Premium System)
python scripts/search-slides.py "problem slide" --context --position 2 --total 9
python scripts/search-slides.py "cta" --context --position 9 --prev-emotion frustration
```

### 决策系统 CSV

| 文件 | 用途 |
|------|---------|
| `data/slide-strategies.csv` | 15 种 deck 结构 + 情绪弧线 + sparkline 节拍 |
| `data/slide-layouts.csv` | 25 种布局 + 组件变体 + 动画 |
| `data/slide-layout-logic.csv` | 目标 → 布局 + break_pattern 标志 |
| `data/slide-typography.csv` | 内容类型 → 排版尺度 |
| `data/slide-color-logic.csv` | 情绪 → 色彩处理 |
| `data/slide-backgrounds.csv` | 幻灯片类型 → 图片类别（Pexels/Unsplash） |
| `data/slide-copy.csv` | 25 个文案公式（PAS、AIDA、FAB） |
| `data/slide-charts.csv` | 25 种图表类型及 Chart.js 配置 |

### 上下文决策流程

```
1. Parse goal/context
        ↓
2. Search slide-strategies.csv → Get strategy + emotion beats
        ↓
3. For each slide:
   a. Query slide-layout-logic.csv → layout + break_pattern
   b. Query slide-typography.csv → type scale
   c. Query slide-color-logic.csv → color treatment
   d. Query slide-backgrounds.csv → image if needed
   e. Apply animation class from slide-animations.css
        ↓
4. Generate HTML with design tokens
        ↓
5. Validate with slide-token-validator.py
```

### 模式断裂（Duarte Sparkline）

高端 deck 在情绪之间交替以提升参与度：
```
"What Is" (frustration) ↔ "What Could Be" (hope)
```

系统会在 1/3 和 2/3 位置计算模式断裂点。

### 幻灯片要求

**所有幻灯片必须：**
1. 导入 `assets/design-tokens.css` — 单一可信来源
2. 使用 CSS 变量：`var(--color-primary)`、`var(--slide-bg)` 等
3. 图表使用 Chart.js（而非仅 CSS 的条形）
4. 包含导航（键盘方向键、点击、进度条）
5. 内容居中对齐
6. 聚焦说服/转化

### Chart.js 集成

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>

<canvas id="revenueChart"></canvas>
<script>
new Chart(document.getElementById('revenueChart'), {
    type: 'line',
    data: {
        labels: ['Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [{
            data: [5, 12, 28, 45],
            borderColor: '#FF6B6B',  // Use brand coral
            backgroundColor: 'rgba(255, 107, 107, 0.1)',
            fill: true,
            tension: 0.4
        }]
    }
});
</script>
```

### Token 合规性

```css
/* CORRECT - uses token */
background: var(--slide-bg);
color: var(--color-primary);
font-family: var(--typography-font-heading);

/* WRONG - hardcoded */
background: #0D0D0D;
color: #FF6B6B;
font-family: 'Space Grotesk';
```

### 参考实现

包含所有特性的可运行示例：
```
assets/designs/slides/claudekit-pitch-251223.html
```

### 命令

```bash
/slides:create "10-slide investor pitch for ClaudeKit Marketing"
```

## 最佳实践

1. 组件中切勿使用原始 hex — 始终引用 token
2. 语义层支持主题切换（浅色/深色）
3. Component token 支持按组件定制
4. 使用 HSL 格式以控制不透明度
5. 记录每个 token 的用途
6. **幻灯片必须导入 design-tokens.css 并仅使用 var()**
