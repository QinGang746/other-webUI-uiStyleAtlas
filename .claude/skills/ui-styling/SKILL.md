---
name: ui-styling
description: 使用 shadcn/ui 组件（基于 Radix UI + Tailwind）、Tailwind CSS 工具优先样式以及基于 canvas 的视觉设计，创建美观且无障碍的用户界面。适用于构建用户界面、落地设计系统、创建响应式布局、添加无障碍组件（对话框、下拉菜单、表单、表格）、自定义主题与配色、实现深色模式、生成视觉设计与海报，或在应用中建立一致的样式模式。
argument-hint: "[component or layout]"
license: MIT
metadata:
  author: claudekit
  version: "1.0.0"
---

# UI Styling 技能

综合技能：结合 shadcn/ui 组件、Tailwind CSS 工具类样式以及基于 canvas 的视觉设计系统，创建美观且无障碍的用户界面。

## 参考资料

- shadcn/ui：https://ui.shadcn.com/llms.txt
- Tailwind CSS：https://tailwindcss.com/docs

## 适用场景

适用于：
- 使用基于 React 的框架（Next.js、Vite、Remix、Astro）构建 UI
- 实现无障碍组件（对话框、表单、表格、导航）
- 采用工具类优先的 CSS 方式进行样式设计
- 创建响应式、移动优先的布局
- 实现深色模式与主题自定义
- 以一致的 token 构建设计系统
- 生成视觉设计、海报或品牌物料
- 通过即时视觉反馈进行快速原型设计
- 添加复杂的 UI 模式（数据表格、图表、命令面板）

## 核心技术栈

### 组件层：shadcn/ui
- 基于 Radix UI 原语的预建无障碍组件
- 复制粘贴分发模式（组件位于你的代码库中）
- TypeScript 优先，完整的类型安全
- 可用于复杂 UI 的可组合原语
- 基于 CLI 的安装与管理

### 样式层：Tailwind CSS
- 工具类优先的 CSS 框架
- 构建期处理，零运行时开销
- 移动优先的响应式设计
- 一致的设计 token（颜色、间距、字体排印）
- 自动消除死代码

### 视觉设计层：Canvas
- 博物馆级视觉构图
- 哲学驱动的设计方法
- 精致的视觉传达
- 极简文字，最大化视觉冲击
- 系统化图案与精炼美学

## 脚本路径

本技能及其 `references/` 中的脚本路径，相对于包含此 SKILL.md 的目录，而非项目目录：`scripts/<file>` 指本技能自己的 `scripts/` 文件夹，`../<skill>/scripts/<file>` 指与它一同安装的同级子技能。请基于该目录拼出完整路径（Claude Code 在加载技能时会将其报告为技能的基础目录），并保持工作目录在项目根目录——这些脚本会相对于项目根目录读写项目文件，例如 `docs/brand-guidelines.md`、`assets/design-tokens.json` 或 `src/`。

## 快速开始

### 组件 + 样式设置

**安装 shadcn/ui 与 Tailwind：**
```bash
npx shadcn@latest init
```

CLI 会提示选择框架、TypeScript、路径与主题偏好。它将同时配置 shadcn/ui 和 Tailwind CSS。

**添加组件：**
```bash
npx shadcn@latest add button card dialog form
```

**结合工具类样式使用组件：**
```tsx
import { Button } from "@/components/ui/button"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"

export function Dashboard() {
  return (
    <div className="container mx-auto p-6 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <Card className="hover:shadow-lg transition-shadow">
        <CardHeader>
          <CardTitle className="text-2xl font-bold">Analytics</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <p className="text-muted-foreground">View your metrics</p>
          <Button variant="default" className="w-full">
            View Details
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}
```

### 备选方案：仅使用 Tailwind 设置

**Vite 项目：**
```bash
npm install -D tailwindcss @tailwindcss/vite
```

```javascript
// vite.config.ts
import tailwindcss from '@tailwindcss/vite'
export default { plugins: [tailwindcss()] }
```

```css
/* src/index.css */
@import "tailwindcss";
```

## 组件库指南

**全面的组件目录，含用法模式、安装方式与组合示例。**

参见：`references/shadcn-components.md`

涵盖：
- 表单与输入组件（Button、Input、Select、Checkbox、Date Picker、表单校验）
- 布局与导航（Card、Tabs、Accordion、Navigation Menu）
- 浮层与对话框（Dialog、Drawer、Popover、Toast、Command）
- 反馈与状态（Alert、Progress、Skeleton）
- 展示组件（Table、Data Table、Avatar、Badge）

## 主题与自定义

**主题配置、CSS 变量、深色模式实现以及组件自定义。**

参见：`references/shadcn-theming.md`

涵盖：
- 使用 next-themes 设置深色模式
- CSS 变量系统
- 颜色自定义与调色板
- 组件变体自定义
- 主题切换实现

## 无障碍模式

**ARIA 模式、键盘导航、屏幕阅读器支持以及无障碍组件用法。**

参见：`references/shadcn-accessibility.md`

涵盖：
- Radix UI 无障碍特性
- 键盘导航模式
- 焦点管理
- 屏幕阅读器播报
- 表单校验无障碍

## Tailwind 工具类

**布局、间距、字体排印、颜色、边框与阴影的核心工具类。**

参见：`references/tailwind-utilities.md`

涵盖：
- 布局工具类（Flexbox、Grid、定位）
- 间距系统（padding、margin、gap）
- 字体排印（字号、字重、对齐、行高）
- 颜色与背景
- 边框与阴影
- 用于自定义样式的任意值

## 响应式设计

**移动优先断点、响应式工具类与自适应布局。**

参见：`references/tailwind-responsive.md`

涵盖：
- 移动优先方法
- 断点系统（sm、md、lg、xl、2xl）
- 响应式工具类模式
- 容器查询
- Max-width 查询
- 自定义断点

## Tailwind 自定义

**配置文件结构、自定义工具类、插件以及主题扩展。**

参见：`references/tailwind-customization.md`

涵盖：
- 用于自定义 token 的 @theme 指令
- 自定义颜色与字体
- 间距与断点扩展
- 自定义工具类创建
- 自定义变体
- 分层组织（@layer base、components、utilities）
- 用于提取组件的 @apply 指令

## 视觉设计系统

**基于 canvas 的设计哲学、视觉传达原则以及精致构图。**

参见：`references/canvas-design-system.md`

涵盖：
- 设计哲学方法
- 视觉传达优于文字
- 系统化图案与构图
- 颜色、形式与空间设计
- 极简文字融入
- 博物馆级执行水准
- 多页设计系统

## 实用脚本

**用于组件安装与配置生成的 Python 自动化。**

### shadcn_add.py
添加 shadcn/ui 组件并处理依赖：
```bash
python scripts/shadcn_add.py button card dialog
```

### tailwind_config_gen.py
生成带自定义主题的 tailwind.config.js：
```bash
python scripts/tailwind_config_gen.py --colors brand:blue --fonts display:Inter
```

当任何同级 `tailwind.config.js`、`.cjs`、`.mjs` 或 `.ts` 文件已存在时，生成器会拒绝创建或替换配置。请先查看报告中的配置，仅当冲突输出是有意为之时才传入 `--force`：
```bash
python scripts/tailwind_config_gen.py --colors brand:blue --force
```

## 最佳实践

1. **组件组合**：用简单、可组合的原语构建复杂 UI
2. **工具类优先样式**：直接使用 Tailwind 类；仅在真正重复时才提取组件
3. **移动优先响应式**：从移动端样式开始，再叠加响应式变体
4. **无障碍优先**：善用 Radix UI 原语，添加焦点状态，使用语义化 HTML
5. **设计 token**：使用一致的间距刻度、调色板和字体排印系统
6. **深色模式一致性**：为所有主题化元素应用深色变体
7. **性能**：利用自动 CSS 清理，避免动态类名
8. **TypeScript**：使用完整的类型安全以获得更好的 DX
9. **视觉层级**：让构图引导注意力，有意识地使用间距和颜色
10. **专家级工艺**：每个细节都至关重要——把 UI 当作手工艺来打磨

## 参考导航

**组件库**
- `references/shadcn-components.md` - 完整的组件目录
- `references/shadcn-theming.md` - 主题与自定义
- `references/shadcn-accessibility.md` - 无障碍模式

**样式系统**
- `references/tailwind-utilities.md` - 核心工具类
- `references/tailwind-responsive.md` - 响应式设计
- `references/tailwind-customization.md` - 配置与扩展

**视觉设计**
- `references/canvas-design-system.md` - 设计哲学与 canvas 工作流

**自动化**
- `scripts/shadcn_add.py` - 组件安装
- `scripts/tailwind_config_gen.py` - 配置生成

## 常见模式

**带校验的表单：**
```tsx
import { useForm } from "react-hook-form"
import { zodResolver } from "@hookform/resolvers/zod"
import * as z from "zod"
import { Form, FormField, FormItem, FormLabel, FormControl, FormMessage } from "@/components/ui/form"
import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"

const schema = z.object({
  email: z.string().email(),
  password: z.string().min(8)
})

export function LoginForm() {
  const form = useForm({
    resolver: zodResolver(schema),
    defaultValues: { email: "", password: "" }
  })

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(console.log)} className="space-y-6">
        <FormField control={form.control} name="email" render={({ field }) => (
          <FormItem>
            <FormLabel>Email</FormLabel>
            <FormControl>
              <Input type="email" {...field} />
            </FormControl>
            <FormMessage />
          </FormItem>
        )} />
        <Button type="submit" className="w-full">Sign In</Button>
      </form>
    </Form>
  )
}
```

**带深色模式的响应式布局：**
```tsx
<div className="min-h-screen bg-white dark:bg-gray-900">
  <div className="container mx-auto px-4 py-8">
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card className="bg-white dark:bg-gray-800 border-gray-200 dark:border-gray-700">
        <CardContent className="p-6">
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
            Content
          </h3>
        </CardContent>
      </Card>
    </div>
  </div>
</div>
```

## 资源

- shadcn/ui 文档：https://ui.shadcn.com
- Tailwind CSS 文档：https://tailwindcss.com
- Radix UI：https://radix-ui.com
- Tailwind UI：https://tailwindui.com
- Headless UI：https://headlessui.com
- v0（AI UI 生成器）：https://v0.dev
