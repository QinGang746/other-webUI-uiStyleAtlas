# 工作流——端到端的设计循环

本技术栈围绕一个循环构建：**规划 → 定调 → 构建 → 查看 → 评审**。跳过
“查看”和“评审”步骤，正是让 AI 设计看起来像 AI 设计的原因。下面是一个真实任务上的循环示例。

## 示例：“为开发者工具构建价格区块”

### 1. 基于数据规划（`/design-plan` → `ui-ux-pro-max`）

```
> /design-plan developer tool pricing section, technical audience, trustworthy, high-contrast
```

Claude 运行设计系统生成器，并提取配色方案、字体搭配以及相关的
UX 反模式（例如“不要隐藏总价”“让推荐方案一目了然”）。输出是一套
紧凑的 token——4–6 种颜色、2 个字体角色、间距尺度。

### 2. 定下一个外观（`frontend-design`）

Claude 回答*用途 / 基调 / 约束 / 差异化*，选定一种基调（比如
“精确、工程感、等宽字体点缀”），并选择一个标志性元素（推荐方案背后
一块微妙的方格纸背景）。它明确拒绝奶油色+衬线体和酸色配黑底这两种默认做法。

### 3. 构建

使用选定的 token 进行实现。在 React 项目中，它使用 **shadcn MCP** 添加
`card`、`toggle` 和 `badge`，而不是手写它们。

### 4. 查看（Playwright MCP）——至关重要的步骤

```
> Open it at http://localhost:3000/pricing. Screenshot mobile (375) and desktop (1440).
> Toggle monthly/annual and check the focus states.
```

Claude 打开真实页面，并发现代码评审无法发现的问题：年付/月付切换没有
可见的焦点环，“Most popular”徽章在 375px 下与卡片边框重叠，以及价格
数字在卡片滚入视野之前就开始动画。它逐一修复并重新截图。

### 5. 评审（`/design-review`）

```
> /design-review http://localhost:3000/pricing
```

子智能体驱动全部六个视口层级，用 Tab 遍历整个区块，检查灰淡的“per month”文字的对比度，并返回：

```
Verdict: Ship with fixes
Blockers: none
High: "per user / month" text is 3.9:1 on the card background (fails AA for body text)
Medium: CTA tap target is 40px tall on mobile (<44)
What's working: type scale is consistent; recommended-plan emphasis is clear
```

Claude 修复 High + Medium 问题后，该区块就完成了——独特、响应式、无障碍，
并且经过了真实验证。

## 对现有站点使用同样的循环

把工具指向已经部署的内容：

```
> npm run audit -- --url https://your-site.com        # fast heuristic pass + screenshots
> /design-review https://your-site.com/pricing         # full review with taste + flows
```

## 生产站点上的完整审计示例

`examples/juniper-audit/` 包含一次针对在线营销站点运行 `scripts/design-audit.mjs` 的真实记录
——生成的 `report.md`、各视口截图，以及关于如何
阅读输出的说明。这是在你把技术栈接入自己的项目之前，了解启发式层能发现什么问题的最快方式。

## 经验法则

- **没有完成第 4 步，绝不要报告 UI 工作“完成”。** 如果没亲眼看过，就不算完成。
- **让 `ui-ux-pro-max` 设定 token，让 `frontend-design` 设定态度。** 数据保证正确性，
  品味保证独特性。
- **Blocker/High 决定能否合并；Medium/Nit 不阻塞。** 保持推进节奏；不要纠结细枝末节。
- **每次修复后都要重新截图。** 循环成本很低；回归的代价不低。
