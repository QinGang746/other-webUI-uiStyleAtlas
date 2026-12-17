更新品牌颜色、排版和风格——自动同步到所有设计系统文件。

<args>$ARGUMENTS</args>

## 概述

此命令会系统性地更新：
1. `docs/brand-guidelines.md` - 人类可读的品牌文档
2. `assets/design-tokens.json` - token 的唯一可信来源
3. `assets/design-tokens.css` - 生成的 CSS 变量

## 工作流

### 第 1 步：收集品牌输入

使用 `AskUserQuestion` 收集：

**主题选择：**
- 主题名称（例如 "Ocean Professional"、"Electric Creative"、"Forest Calm"）

**主色：**
- 颜色名称（例如 "Ocean Blue"、"Coral"、"Forest Green"）
- Hex 色值（例如 #3B82F6）

**辅助色：**
- 颜色名称（例如 "Golden Amber"、"Electric Purple"）
- Hex 色值

**强调色：**
- 颜色名称（例如 "Emerald"、"Neon Mint"）
- Hex 色值

**品牌情绪（用于 AI 图像生成）：**
- 情绪关键词（例如 "professional, trustworthy, premium" 或 "bold, creative, energetic"）

### 第 2 步：更新品牌规范

编辑 `docs/brand-guidelines.md`：

1. **Quick Reference 表格** - 更新颜色名称和 hex 色值
2. **Brand Concept 部分** - 更新主题名称和描述
3. **Color Palette 部分** - 更新主色、辅助色、强调色及其明暗色阶
4. **AI Image Generation 部分** - 更新基础提示词、关键词、情绪描述词

### 第 3 步：同步到设计 token

运行同步脚本：
```bash
node scripts/sync-brand-to-tokens.cjs
```

如果脚本报告存在现有的 token 来源，请先检查其指明的文件再继续。
检测范围涵盖 `:root` 自定义属性、常见 CSS 入口及其本地导入中的 Tailwind v4 `@theme`
变量，以及 Tailwind 主题颜色或预设。不要在这些来源旁边创建一套并行的 token 系统。
仅当检测到的来源是此前同步所管理的
`assets/design-tokens.*` 产物，并且确实有意替换它时，才使用 `--force`：
```bash
node scripts/sync-brand-to-tokens.cjs --force
```

这将：
- 用新的颜色名称和取值更新 `assets/design-tokens.json`
- 重新生成带有正确 CSS 变量的 `assets/design-tokens.css`

### 第 4 步：验证同步

确认所有文件已更新：
```bash
# Check brand context extraction
node scripts/inject-brand-context.cjs --json | head -30

# Check CSS variables
grep "primary" assets/design-tokens.css | head -5
```

### 第 5 步：汇报

输出摘要：
- 主题：[名称]
- 主色：[名称]（[hex]）
- 辅助色：[名称]（[hex]）
- 强调色：[名称]（[hex]）
- 已更新文件：brand-guidelines.md、design-tokens.json、design-tokens.css

## 修改的文件

| 文件 | 用途 |
|------|---------|
| `docs/brand-guidelines.md` | 人类可读的品牌文档 |
| `assets/design-tokens.json` | Token 定义（基础→语义→组件） |
| `assets/design-tokens.css` | 供 UI 组件使用的 CSS 变量 |

## 使用的 Skill

- `brand` - 品牌上下文提取与同步
- `design-system` - Token 生成

## 示例

```bash
# Interactive mode
/brand:update

# With theme hint
/brand:update "Ocean Professional"

# Quick preset
/brand:update "midnight purple"
```

## 颜色预设

如果用户指定了预设名称，使用以下默认值：

| 预设 | 主色 | 辅助色 | 强调色 |
|--------|---------|-----------|--------|
| ocean-professional | #3B82F6 Ocean Blue | #F59E0B Golden Amber | #10B981 Emerald |
| electric-creative | #FF6B6B Coral | #9B5DE5 Electric Purple | #00F5D4 Neon Mint |
| forest-calm | #059669 Forest Green | #92400E Warm Brown | #FBBF24 Sunlight |
| midnight-purple | #7C3AED Violet | #EC4899 Pink | #06B6D4 Cyan |
| sunset-warm | #F97316 Orange | #DC2626 Red | #FACC15 Yellow |

## 重要提示

- **始终同步全部三个文件** - 绝不要只更新 brand-guidelines.md
- **验证提取结果** - 更新后运行 inject-brand-context.cjs 进行确认
- **测试图像生成** - 可选地生成一张测试图像以验证品牌应用效果
