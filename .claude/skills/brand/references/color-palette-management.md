# 配色方案管理

定义、提取并强制执行品牌颜色的指引。

## 色彩系统结构

### 层级
```
Primary Colors (1-2)
├── Main brand color - Used for CTAs, headers, key elements
└── Supporting primary - Secondary emphasis

Secondary Colors (2-3)
├── Accent colors - Highlights, interactive states
└── Supporting visuals - Icons, illustrations

Neutral Palette (3-5)
├── Background colors - Page, card, modal backgrounds
├── Text colors - Headings, body, muted text
└── UI elements - Borders, dividers, shadows

Semantic Colors (4)
├── Success - #22C55E (green)
├── Warning - #F59E0B (amber)
├── Error - #EF4444 (red)
└── Info - #3B82F6 (blue)
```

## 颜色文档格式

### Markdown 表格
```markdown
| Name | Hex | RGB | HSL | Usage |
|------|-----|-----|-----|-------|
| Primary Blue | #2563EB | rgb(37,99,235) | hsl(217,91%,53%) | CTAs, links |
```

### CSS 变量
```css
:root {
  /* Primary */
  --color-primary: #2563EB;
  --color-primary-light: #3B82F6;
  --color-primary-dark: #1D4ED8;

  /* Secondary */
  --color-secondary: #8B5CF6;
  --color-accent: #F59E0B;

  /* Neutral */
  --color-background: #FFFFFF;
  --color-surface: #F9FAFB;
  --color-text-primary: #111827;
  --color-text-secondary: #6B7280;
  --color-border: #E5E7EB;
}
```

### Tailwind 配置
```javascript
colors: {
  primary: {
    DEFAULT: '#2563EB',
    50: '#EFF6FF',
    100: '#DBEAFE',
    500: '#3B82F6',
    600: '#2563EB',
    700: '#1D4ED8',
  }
}
```

## 无障碍要求

### 对比度（WCAG 2.1）
| 级别 | 普通文字 | 大字号文字 | UI 组件 |
|-------|-------------|------------|---------------|
| AA | 4.5:1 | 3:1 | 3:1 |
| AAA | 7:1 | 4.5:1 | 不适用 |

大字号文字指 24px+（18pt），或 18.66px+（14pt）粗体。非文字对比度（WCAG 1.4.11）仅是 AA 标准；UI 组件没有 AAA 级别。

### 检查对比度
```javascript
// Formula for relative luminance
function luminance(r, g, b) {
  const [rs, gs, bs] = [r, g, b].map(v => {
    v /= 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
  return 0.2126 * rs + 0.7152 * gs + 0.0722 * bs;
}

function contrastRatio(l1, l2) {
  const lighter = Math.max(l1, l2);
  const darker = Math.min(l1, l2);
  return (lighter + 0.05) / (darker + 0.05);
}
```

## 颜色提取

### 从图像中提取
使用 `extract-colors.cjs` 脚本以：
1. 加载图像文件
2. 使用 k-means 聚类提取主色
3. 映射到最接近的品牌颜色
4. 报告合规百分比

### 从品牌规范中提取
解析 Markdown 以提取：
- 表格中的 Hex 值
- CSS 变量定义
- 颜色名称与用途说明

## 品牌合规校验

### 规则
1. **主色比例**：占设计的 60-70%
2. **辅助色比例**：占设计的 20-30%
3. **强调色比例**：占设计的 5-10%
4. **非品牌容忍度**：色板外颜色最多 20%

### 校验输出
```json
{
  "compliance": 85,
  "colors": {
    "brand": ["#2563EB", "#8B5CF6", "#FFFFFF"],
    "offBrand": ["#FF5500"],
    "dominant": "#2563EB"
  },
  "issues": [
    "Off-brand color #FF5500 detected (15% coverage)",
    "Primary color underused (45% vs 60% target)"
  ]
}
```

## 颜色使用指引

### 应当
- 主色用于主要 CTA 和关键元素
- 保持悬停/激活状态一致
- 测试所有组合的无障碍性
- 记录颜色决策

### 不应
- 单个组件中使用超过 2-3 种颜色
- 无意图地混用暖色和冷色
- 正文使用纯黑（#000）（改用 #111 或相近颜色）
- 仅靠颜色传达含义（同时使用图标/文字）

## 配色方案示例

### 科技/SaaS
```
Primary: #2563EB (Blue)
Secondary: #8B5CF6 (Purple)
Accent: #10B981 (Emerald)
Background: #F9FAFB
Text: #111827
```

### 营销/创意
```
Primary: #F97316 (Orange)
Secondary: #EC4899 (Pink)
Accent: #14B8A6 (Teal)
Background: #FFFFFF
Text: #1F2937
```

### 专业/企业
```
Primary: #1E40AF (Navy)
Secondary: #475569 (Slate)
Accent: #0EA5E9 (Sky)
Background: #F8FAFC
Text: #0F172A
```

## 工具与资源

- [Coolors](https://coolors.co) - 配色方案生成
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [Tailwind Color Reference](https://tailwindcss.com/docs/customizing-colors)
- [Color Hunt](https://colorhunt.co) - 精选配色方案
