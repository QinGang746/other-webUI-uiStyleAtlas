# 设计路由指南

何时使用各个设计子 skill。

## Skill 概览

| Skill | 用途 | 关键文件 |
|-------|---------|-----------|
| brand | 品牌识别、语调、资产 | SKILL.md + 10 个 references + 3 个 scripts |
| design-system | Token 架构、规格 | SKILL.md + 7 个 references + 2 个 scripts |
| ui-styling | 组件实现 | SKILL.md + 7 个 references + 2 个 scripts |
| logo-design | AI Logo 生成（55 种风格、30 套调色板） | SKILL.md + 4 个 references + 2 个 scripts |
| cip-design | 企业识别项目（50 种交付物） | SKILL.md + 3 个 references + 3 个 scripts |
| slides | 使用 Chart.js 的 HTML 演示 | SKILL.md + 4 个 references |
| banner-design | 面向社交、广告、Web、印刷的 Banner（22 种风格） | SKILL.md + 1 个 reference |
| icon-design | SVG 图标生成（15 种风格、Gemini 3.1 Pro） | SKILL.md + 1 个 reference + 1 个 script |

## 按任务类型路由

### 品牌识别任务
**→ brand**

- 定义品牌色彩与字体排印
- 创建 Logo 使用指南
- 确立品牌语调与语气
- 整理并校验资产
- 创建信息传达框架
- 审核品牌一致性

### Token 系统任务
**→ design-system**

- 创建设计 token JSON
- 生成 CSS 变量
- 定义组件规格
- 将 token 映射到 Tailwind 配置
- 校验代码中的 token 使用
- 记录状态与变体

### 实现任务
**→ ui-styling**

- 添加 shadcn/ui 组件
- 使用 Tailwind 类进行样式设计
- 实现深色模式
- 创建响应式布局
- 构建无障碍组件

### Logo 设计任务
**→ logo-design**

- 使用 AI（Gemini Nano Banana）创建 Logo
- 搜索 Logo 风格、调色板、行业指南
- 生成设计简报
- 探索 55+ 种风格（极简、复古、奢华、几何等）

### 企业识别项目任务
**→ cip-design**

- 生成 CIP 交付物（名片、信纸、标识、车辆、服饰）
- 创建包含行业/风格分析的 CIP 简报
- 带/不带 Logo 生成效果图（Gemini Flash/Pro）
- 基于 CIP 效果图渲染 HTML 演示

### 演示文稿任务
**→ slides**

- 创建策略性 HTML 演示
- 使用 Chart.js 进行数据可视化
- 将文案公式应用于幻灯片内容
- 使用布局模式与设计 token

### Banner 设计任务
**→ banner-design**

- 为社交媒体（Facebook、Twitter、LinkedIn、YouTube、Instagram）设计 Banner
- 创建广告 Banner（Google Ads、Meta Ads）
- 网站主视觉 Banner 与页眉
- 印刷 Banner 与封面
- 22 种艺术指导风格（极简、粗体排版、渐变、玻璃拟态等）

### 图标设计任务
**→ icon-design**

- 使用 AI（Gemini 3.1 Pro Preview）生成 SVG 图标
- 批量生成多种风格的图标变体
- 多尺寸导出（16px、24px、32px、48px）
- 15 种风格：描边、填充、双色调、圆角、锐利、渐变等
- 12 个类别：导航、操作、沟通、媒体、商务、数据

## 按问题类型路由

| 问题 | Skill |
|----------|-------|
| "这个应该用什么颜色？" | brand |
| "如何为 X 创建 token？" | design-system |
| "如何构建按钮组件？" | ui-styling |
| "这是否符合品牌规范？" | brand |
| "这里应该使用 CSS 变量吗？" | design-system |
| "如何添加深色模式？" | ui-styling |
| "为我的品牌创建 Logo" | logo-design |
| "生成名片效果图" | cip-design |
| "制作一份融资路演 PPT" | slides |
| "设计品牌识别整套方案" | cip-design |
| "什么 Logo 风格适合我的行业？" | logo-design |
| "设计一个 Facebook 封面" | banner-design |
| "为 Google 创建广告 Banner" | banner-design |
| "制作网站主视觉 Banner" | banner-design |
| "生成一个设置图标" | icon-design |
| "为我的应用创建 SVG 图标" | icon-design |
| "设计一套图标" | icon-design |

## 多 Skill 工作流

### 新项目搭建

```
1. brand → Define identity
   - Colors, typography, voice

2. design-system → Create tokens
   - Primitive, semantic, component

3. ui-styling → Implement
   - Configure Tailwind, add components
```

### 设计系统迁移

```
1. brand → Audit existing
   - Extract brand colors, fonts

2. design-system → Formalize tokens
   - Create three-layer architecture

3. ui-styling → Update code
   - Replace hardcoded values
```

### 组件创建

```
1. design-system → Reference specs
   - Button states, sizes, variants

2. ui-styling → Implement
   - Build with shadcn/ui + Tailwind
```

## Skill 依赖关系

```
brand
    ↓ (colors, typography)
design-system
    ↓ (tokens, specs)
ui-styling
    ↓ (components)
Application Code
```

## 快捷命令

**Brand：**
```bash
node ../brand/scripts/inject-brand-context.cjs
node ../brand/scripts/validate-asset.cjs <path>
```

**Tokens：**
```bash
node ../design-system/scripts/generate-tokens.cjs -c tokens.json
node ../design-system/scripts/validate-tokens.cjs -d src/
```

**Components：**
```bash
npx shadcn@latest add button card input
```

## 何时使用多个 Skill

在以下情况使用**全部八个**：
- 从零构建完整品牌方案（Logo → CIP → 演示）

在以下情况使用 **brand + design-system + ui-styling**：
- 设计系统的搭建与实现

在以下情况使用 **logo-design + cip-design**：
- 包含交付物效果图的完整品牌识别方案

在以下情况使用 **logo-design + cip-design + slides**：
- 品牌路演：生成 Logo、创建 CIP 效果图、制作融资路演 PPT

在以下情况使用 **banner-design + brand**：
- 社交媒体形象：覆盖全平台的品牌化 Banner

在以下情况使用 **icon-design + design-system**：
- 与设计 token 和组件规格相匹配的定制图标集

在以下情况使用 **brand + design-system**：
- 只定义设计语言而不做实现

在以下情况使用 **design-system + ui-styling**：
- 在代码中实现现有品牌
- 构建组件库
