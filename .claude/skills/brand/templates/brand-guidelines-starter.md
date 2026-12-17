# 品牌指南 v1.0

> 最近更新：{DATE}
> 状态：草稿

## 快速参考

| 元素 | 值 |
|---------|-------|
| 主色 | #2563EB |
| 辅助色 | #8B5CF6 |
| 主字体 | Inter |
| 语调 | 专业、有帮助、清晰 |

---

## 1. 调色板

### 主色

| 名称 | Hex | RGB | 用途 |
|------|-----|-----|-------|
| Primary Blue | #2563EB | rgb(37,99,235) | CTA、页眉、链接 |
| Primary Dark | #1D4ED8 | rgb(29,78,216) | 悬停状态、强调 |

### 辅助色

| 名称 | Hex | RGB | 用途 |
|------|-----|-----|-------|
| Secondary Purple | #8B5CF6 | rgb(139,92,246) | 点缀、高亮 |
| Accent Green | #10B981 | rgb(16,185,129) | 成功、正面状态 |

### 中性色

| 名称 | Hex | RGB | 用途 |
|------|-----|-----|-------|
| Background | #FFFFFF | rgb(255,255,255) | 页面背景 |
| Surface | #F9FAFB | rgb(249,250,251) | 卡片、区块 |
| Text Primary | #111827 | rgb(17,24,39) | 标题、正文 |
| Text Secondary | #6B7280 | rgb(107,114,128) | 说明文字、弱化文本 |
| Border | #E5E7EB | rgb(229,231,235) | 分隔线、边框 |

### 语义色

| 状态 | Hex | 用途 |
|-------|-----|-------|
| Success | #22C55E | 正面操作、确认 |
| Warning | #F59E0B | 警示、待处理状态 |
| Error | #EF4444 | 错误、破坏性操作 |
| Info | #3B82F6 | 信息提示 |

### 无障碍

白底（#FFFFFF）上的对比度，基于 WCAG 2.1 相对亮度：

- Text Primary #111827：17.74:1（AAA）。Primary Blue #2563EB：5.17:1（AA）。Text Secondary #6B7280：4.83:1（AA）
- Secondary Purple #8B5CF6（4.23:1）、Error #EF4444（3.76:1）、Info #3B82F6（3.68:1）：达到大字号文本和 UI 组件的 3:1 要求，但未达到正文文本的 4.5:1 要求
- Accent Green #10B981（2.54:1）、Success #22C55E（2.28:1）、Warning #F59E0B（2.15:1）：低于 3:1；请添加图标或标签，并使用更深的色调显示文本
- 使用前请对照 WCAG 2.1 AA（正文文本 4.5:1，大字号文本与 UI 组件 3:1）检查每一组文本与 UI 配色

---

## 2. 字体排印

### 字体栈

```css
--font-heading: 'Inter', system-ui, -apple-system, sans-serif;
--font-body: 'Inter', system-ui, -apple-system, sans-serif;
--font-mono: 'JetBrains Mono', 'Fira Code', monospace;
```

### 字号阶梯

| 元素 | 字号（桌面端） | 字号（移动端） | 字重 | 行高 |
|---------|----------------|---------------|--------|-------------|
| H1 | 48px | 32px | 700 | 1.2 |
| H2 | 36px | 28px | 600 | 1.25 |
| H3 | 28px | 24px | 600 | 1.3 |
| H4 | 24px | 20px | 600 | 1.35 |
| Body | 16px | 16px | 400 | 1.5 |
| Body Large | 18px | 18px | 400 | 1.6 |
| Small | 14px | 14px | 400 | 1.5 |
| Caption | 12px | 12px | 400 | 1.4 |

### 字体加载

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```

---

## 3. Logo 使用

### 变体

| 变体 | 文件 | 使用场景 |
|---------|------|----------|
| 完整横向版 | logo-full-horizontal.svg | 页眉、文档 |
| 堆叠版 | logo-stacked.svg | 方形空间 |
| 仅图标 | logo-icon.svg | Favicon、小空间 |
| 单色版 | logo-mono.svg | 色彩受限场景 |

### 留白空间

最小留白空间 = Logo 图标（mark）的高度

### 最小尺寸

| 场景 | 最小宽度 |
|---------|---------------|
| 数字端 - 完整 Logo | 120px |
| 数字端 - 图标 | 24px |
| 印刷 - 完整 Logo | 35mm |
| 印刷 - 图标 | 10mm |

### 禁止事项

- 不要旋转或倾斜 Logo
- 不要在已批准的调色板之外更改颜色
- 不要添加阴影或特效
- 不要裁剪或修改比例
- 不要在缺乏足够对比度的复杂背景上放置 Logo

---

## 4. 语调与语气

### 品牌个性

| 特质 | 描述 |
|-------|-------------|
| **专业** | 专家级知识，权威而平易近人 |
| **有帮助** | 聚焦解决方案，给出可操作的建议 |
| **清晰** | 沟通直接，不使用行话 |
| **自信** | 胸有成竹但不傲慢 |

### 语调图表

| 特质 | 我们是 | 我们不是 |
|-------|--------|------------|
| 专业 | 专家、博学 | 刻板、企业腔 |
| 有帮助 | 支持性、赋能 | 居高临下 |
| 清晰 | 直接、简洁 | 含糊、冗长 |
| 自信 | 笃定、可信 | 傲慢、过度推销 |

### 按语境划分的语气

| 语境 | 语气 | 示例 |
|---------|------|---------|
| 营销 | 吸引人、聚焦收益 | "Create campaigns that convert." |
| 文档 | 清晰、指导性 | "Run the command to start." |
| 错误消息 | 平静、聚焦解决方案 | "Try refreshing the page." |
| 成功提示 | 简短、庆祝式 | "Campaign published!" |

### 禁用词

| 避免 | 原因 |
|-------|--------|
| Revolutionary | 过度使用 |
| Best-in-class | 空泛的宣称 |
| Seamless | 过度使用 |
| Synergy | 企业行话 |
| Leverage | 改用 "use" |

---

## 5. 图像指南

### 摄影风格

- **光线：** 首选自然、柔和的光线
- **主体：** 真实的人物、真实的场景
- **色彩处理：** 后期保留品牌色彩
- **构图：** 干净、主体聚焦

### 插画

- 风格：现代扁平化设计，带细腻渐变
- 色彩：仅限品牌调色板
- 线宽：统一 2px 描边
- 圆角：4px 圆角

### 图标

- 风格：线性描边，24px 基础网格
- 描边：统一 1.5px
- 圆角半径：2px
- 填充：无（仅描边）

---

## 6. 设计组件

### 按钮

| 类型 | 背景色 | 文字颜色 | 圆角半径 |
|------|------------|------|---------------|
| Primary | #2563EB | #FFFFFF | 8px |
| Secondary | Transparent | #2563EB | 8px |
| Tertiary | Transparent | #6B7280 | 8px |

### 间距尺度

| Token | 值 | 用途 |
|-------|-------|-------|
| xs | 4px | 紧凑间距 |
| sm | 8px | 紧凑元素 |
| md | 16px | 标准间距 |
| lg | 24px | 区块间距 |
| xl | 32px | 大间隔 |
| 2xl | 48px | 区块分隔 |

### 圆角半径

| 元素 | 半径 |
|---------|--------|
| 按钮 | 8px |
| 卡片 | 12px |
| 输入框 | 8px |
| 弹窗 | 16px |
| 胶囊/标签 | 9999px |

---

## AI 图像生成

### 基础提示词模板

在图像生成提示词前始终加上：

```
{DESCRIBE YOUR VISUAL STYLE HERE - mood, colors with hex codes, lighting, atmosphere}
```

### 风格关键词

| 类别 | 关键词 |
|----------|----------|
| **光线** | {e.g., soft lighting, dramatic, natural} |
| **情绪** | {e.g., professional, energetic, calm} |
| **构图** | {e.g., centered, rule of thirds, minimal} |
| **处理** | {e.g., high contrast, muted, vibrant} |
| **美学** | {e.g., modern, vintage, minimalist} |

### 视觉情绪描述词

- {情绪描述词 1}
- {情绪描述词 2}
- {情绪描述词 3}

### 视觉禁止事项

| 避免 | 原因 |
|-------|--------|
| {要避免的元素} | {避免它的原因} |

### 提示词示例

**主视觉横幅：**
```
{Example prompt for hero banners}
```

**社交媒体帖文：**
```
{Example prompt for social graphics}
```

---

## 变更日志

| 版本 | 日期 | 变更 |
|---------|------|---------|
| 1.0 | {DATE} | 初始指南 |
