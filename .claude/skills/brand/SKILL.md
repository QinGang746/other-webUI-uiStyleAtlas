---
name: brand
description: 品牌语调、视觉识别、信息传达框架、资产管理、品牌一致性。适用于品牌内容、语气语调、营销素材、品牌合规、风格指南。
argument-hint: "[update|review|create] [args]"
metadata:
  author: claudekit
  version: "1.0.0"
---

# Brand

品牌识别、语调、信息传达、资产管理及一致性框架。

## 何时使用

- 品牌语调定义与内容语气指导
- 视觉识别标准与风格指南制定
- 信息传达框架创建
- 品牌一致性评审与审计
- 资产整理、命名与审批
- 调色板管理与字体排印规范

## 脚本路径

本 skill 及其 `references/` 中的脚本路径相对于包含本 SKILL.md 的目录，而非项目目录：`scripts/<file>` 是本 skill 自己的 `scripts/` 文件夹，`../<skill>/scripts/<file>` 是与其一同安装的兄弟子 skill。请基于该目录构建完整路径（Claude Code 在加载 skill 时会将其报告为该 skill 的 base directory），并保持工作目录位于项目根目录——脚本会相对于项目根目录读写 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/` 等项目文件。

## 快速开始

**将品牌上下文注入提示词：**
```bash
node scripts/inject-brand-context.cjs
node scripts/inject-brand-context.cjs --json
```

**校验资产：**
```bash
node scripts/validate-asset.cjs <asset-path>
```

**提取/比对颜色：**
```bash
node scripts/extract-colors.cjs --palette
node scripts/extract-colors.cjs <image-path>
```

## 品牌同步工作流

```bash
# 1. Edit docs/brand-guidelines.md (or use /brand update)
# 2. Sync to design tokens
node scripts/sync-brand-to-tokens.cjs
# 3. Verify
node scripts/inject-brand-context.cjs --json | head -20
```

当在常见 CSS 入口及其本地 CSS import 中检测到已有 token 文件、`:root` 自定义属性或 Tailwind v4 `@theme` 变量，或在 Tailwind 主题颜色与预设中检测到相关内容时，同步会停止。继续之前请先查看所报告的来源。如果检测到的文件是早先同步生成、由工具管理的 `assets/design-tokens.*` 输出且确实有意替换它们，请使用 `--force` 重新运行。

**同步的文件：**
- `docs/brand-guidelines.md` → 单一事实来源
- `assets/design-tokens.json` → Token 定义
- `assets/design-tokens.css` → CSS 变量

## 子命令

| 子命令 | 描述 | 参考 |
|------------|-------------|-----------|
| `update` | 更新品牌识别并同步到所有设计系统 | `references/update.md` |

## 参考资料

| 主题 | 文件 |
|-------|------|
| 语调框架 | `references/voice-framework.md` |
| 视觉识别 | `references/visual-identity.md` |
| 信息传达 | `references/messaging-framework.md` |
| 一致性 | `references/consistency-checklist.md` |
| 指南模板 | `references/brand-guideline-template.md` |
| 资产整理 | `references/asset-organization.md` |
| 色彩管理 | `references/color-palette-management.md` |
| 字体排印 | `references/typography-specifications.md` |
| Logo 使用 | `references/logo-usage-rules.md` |
| 审批清单 | `references/approval-checklist.md` |

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/inject-brand-context.cjs` | 提取品牌上下文用于提示词注入 |
| `scripts/sync-brand-to-tokens.cjs` | 同步 brand-guidelines.md → design-tokens.json/css |
| `scripts/validate-asset.cjs` | 校验资产命名、尺寸、格式 |
| `scripts/extract-colors.cjs` | 提取颜色并与调色板比对 |

## 模板

| 模板 | 用途 |
|----------|---------|
| `templates/brand-guidelines-starter.md` | 新品牌的完整起步模板 |

## 路由

1. 从 `$ARGUMENTS` 中解析子命令（第一个词）
2. 加载对应的 `references/{subcommand}.md`
3. 使用剩余参数执行
