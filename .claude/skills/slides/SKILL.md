---
name: slides
description: 使用 Chart.js、设计 token、响应式布局、文案公式与场景化幻灯片策略，创建具有策略性的 HTML 演示文稿。
argument-hint: "[topic] [slide-count]"
metadata:
  author: claudekit
  version: "1.0.0"
---

# Slides

具有数据可视化能力的策略性 HTML 演示文稿设计。

## 适用场景

- 营销演示与融资路演
- 基于 Chart.js 的数据驱动幻灯片
- 结合布局模式的策略性幻灯片设计
- 针对文案优化的演示内容

## 子命令

| 子命令 | 描述 | 参考 |
|------------|-------------|-----------|
| `create` | 创建策略性演示幻灯片 | `references/create.md` |

## 脚本路径

本技能及其 `references/` 中的脚本路径，相对于包含此 SKILL.md 的目录，而非项目目录：`scripts/<file>` 指本技能自己的 `scripts/` 文件夹，`../<skill>/scripts/<file>` 指与它一同安装的同级子技能。请基于该目录拼出完整路径（Claude Code 在加载技能时会将其报告为技能的基础目录），并保持工作目录在项目根目录——这些脚本会相对于项目根目录读写项目文件，例如 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/`。

## 参考资料（知识库）

| 主题 | 文件 |
|-------|------|
| 布局模式 | `references/layout-patterns.md` |
| HTML 模板 | `references/html-template.md` |
| 文案公式 | `references/copywriting-formulas.md` |
| 幻灯片策略 | `references/slide-strategies.md` |

## 路由

1. 从 `$ARGUMENTS` 中解析子命令（第一个词）
2. 加载对应的 `references/{subcommand}.md`
3. 使用剩余参数执行
