# Antigravity 指令：UI/UX Pro Max

本工作区指令用于指导 Antigravity 及 Agentic AI 助手在本工作区中设计、样式化、构建、审查或重构用户界面。

有关 Antigravity 的 skills、rules 及自定义文档，请参见：
- [Antigravity Documentation](https://antigravity.google)
- [Agent Skills & Rules Specification](https://docs.agentic.org)

---

## Skill 架构与位置

Antigravity 会自动发现并激活为工作区或用户配置的 skills：

1. **项目 Skills（通过 `uipro init --ai antigravity` 安装）：**
   - 位于 `.agents/skills/<skill-name>/SKILL.md`
   - 数据与搜索脚本同置于 `.agents/skills/<skill-name>/` 下
2. **个人 / 全局 Skills（通过 `uipro init --ai antigravity --global` 安装）：**
   - 位于 `~/.agents/skills/<skill-name>/SKILL.md`（或 `~/.gemini/antigravity/skills/`）
3. **仓库开发（在本仓库内工作）：**
   - 唯一可信来源文件位于 `src/ui-ux-pro-max/` 和 `.claude/skills/`

---

## Skill 路由矩阵

处理 UI/UX 请求时，在生成代码之前先路由到相关的 skill 域：

| Skill | 主要焦点 | 触发场景 / 用例 |
| :--- | :--- | :--- |
| **`ui-ux-pro-max`** | 核心 UI/UX 智能与策略 | 完整界面设计、产品样式化、风格推荐（51 种启用风格）、194 套产品配色、74 组字体搭配、141 条 UX 指南、23 种技术栈 |
| **`ui-styling`** | 组件样式与 token | shadcn/ui 组件集成、Tailwind CSS 定制、响应式布局规则、暗色模式主题化与微交互 |
| **`design-system`** | 系统化设计 token 与规范 | 设计 token（primitive、semantic、component）、CSS 变量、token 架构与设计 token 校验 |
| **`brand`** | 视觉品牌识别与一致性 | 品牌规范创建、品牌配色、字体规范、logo 规则以及语气/语调框架 |
| **`slides`** | 演示文稿与幻灯片设计 | 路演 deck、幻灯片布局、文案公式与数据呈现策略 |
| **`banner-design`** | 营销与广告创意 | Hero banner、推广广告尺寸、展示横幅、社交图形与布局安全区 |
| **`design`** | 多领域创意生成 | Logo 设计、CIP（Corporate Identity Pack）、SVG 图标设计与 mockup 场景 |

---

## 搜索设计数据

搜索推荐内容时，使用内置的搜索脚本：

```bash
# In projects initialized with `uipro init --ai antigravity`:
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<query>" --domain <domain> [-n <max_results>]

# In repository development checkout:
python3 src/ui-ux-pro-max/scripts/search.py "<query>" --domain <domain> [-n <max_results>]
```

可用 domain：
- `product`：产品类型推荐（SaaS、e-commerce、mobile app、dashboard）
- `style`：视觉风格指南（极简主义、玻璃拟态、粗野主义、bento-grid 等）
- `color`：带有语义角色定义的精选配色方案
- `typography`：带 Google Fonts 导入链接的字体搭配
- `ux`：交互模式、可用性启发式原则与反模式
- `chart`：数据可视化与图表推荐
- `landing`：高转化页面结构与 CTA 策略

特定技术栈的指导：
```bash
python3 .agents/skills/ui-ux-pro-max/scripts/search.py "<query>" --stack <stack>
```
支持的技术栈（共 22 种）包括：`html-tailwind`、`react`、`nextjs`、`astro`、`vue`、`nuxtjs`、`nuxt-ui`、`svelte`、`swiftui`、`react-native`、`flutter`、`shadcn`、`jetpack-compose`、`angular`、`laravel`、`wpf`、`winui`。

---

## UI/UX 质量指南

1. **默认可访问性：**
   - 维持 WCAG AA 最低对比度（正文 4.5:1，大号文字和 UI 组件 3:1）。
   - 确保完整的键盘导航（`Tab`、`Shift+Tab`、`Enter`、`Space`、`Escape`），并提供可见且清晰的 `:focus-visible` 轮廓。
   - 优雅处理文本输入的 IME 组合输入，避免过早拦截 `Enter`。
   - 当仅靠语义化 HTML 元素不足时，添加 ARIA 属性（`aria-label`、`aria-expanded`、`aria-hidden`）。

2. **响应式与移动优先：**
   - 使用 CSS Grid 和 Flexbox 在移动端、平板和桌面断点上设计流式布局。
   - 避免导致水平溢出的固定宽度元素。
   - 移动端视口上的触控目标必须至少为 44×44px。

3. **系统化的设计决策：**
   - 优先使用设计 token（颜色、间距尺度、字号），而非随意的临时十六进制色值或魔法像素值。
   - 保持视觉层级：每个视口 1 个主要 CTA、清晰的标题递进（h1 → h2 → h3），以及一致的间距节奏。
   - 提供具体、可直接用于生产且文件结构整洁的代码。
