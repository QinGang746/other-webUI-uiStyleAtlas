# CLAUDE.md — 网站设计技术栈

本仓库是一个**即用型环境，能让 Claude Code 擅长网站设计**。当你（Claude）在使用本技术栈的项目中进行任何 UI、网页、落地页、组件或视觉打磨工作时，请遵循以下工作流。它结合了一个*知识*层（构建什么）、一个*品味*层（让它独特）和一个*反馈*层（真正看到渲染结果并加以修复）。

## 设计循环（按顺序执行）

1. **基于数据做规划 —— `ui-ux-pro-max`。** 在编写标记之前，先获得一套具体的设计系统。运行生成器，然后按界面逐一提取细节：
   ```bash
   python3 <skill>/scripts/search.py "<product> <industry> <keywords>" --design-system -p "Project"
   python3 <skill>/scripts/search.py "<query>" --domain style|color|typography|ux|landing|web-vitals
   ```
   它可用于：产品类型模式、颜色 token、字体搭配、UX 反模式、落地页结构和 Core Web Vitals 预算。将其输出视为 token（颜色、字体、间距）的唯一可信来源。

2. **承诺一种审美 —— `frontend-design`。** 不要从训练分布的"安全中间"取样。先回答四个问题 —— *目的、语调、约束、差异化* —— 选定一种语调并精确执行。除非需求明确要求，否则避开三种 AI slop 默认风格（奶油色 + 衬线体 + 陶土色；近黑色 + 酸性强调色；细线宽幅报纸风）。将大胆用在**一个**标志性元素上，其余保持克制。

3. **构建。** 使用选定的 token 进行实现。与周边代码的约定保持一致。对于组件驱动的技术栈，使用 **shadcn** MCP 搜索/添加组件，而不是手写基础原语。

4. **看效果 —— Playwright / Chrome DevTools MCP。** 代码能编译并不代表完成。在真实浏览器中打开页面，截图、读取控制台、演练交互状态（hover、focus、展开菜单、提交表单）并调整视口大小。修复你看到的问题 —— z-index、动画时序、布局偏移、溢出。这个反馈循环正是整套技术栈的意义所在；没有亲自查看过的改动不算完成。

5. **审查 —— `/design-review`（`design-review` 子代理）。** 在宣称 UI 改动完成之前，运行 design-review 子代理。它会驱动 Playwright 遍历从移动端→超宽屏的视口，检查 WCAG 2.1 AA（对比度、焦点顺序、键盘陷阱）、响应式完整性和交互状态，并返回分级排序的发现。完成前修复 Blocker/High 级别的问题。

## 质量底线（绝不低于此交付）

- **响应式：** 在 375 / 768 / 1024 / 1440 px 下无水平滚动；内容应重排而非缩小。
- **可访问：** 每个交互元素都有可见的 `:focus-visible`；WCAG AA 对比度（正文 4.5:1，大号文字 / UI 3:1）；语义化地标；带标签的控件；尊重 `prefers-reduced-motion`。
- **高性能：** 布局稳定（无未指定尺寸的媒体/字体导致的 CLS）、折叠线以下图片懒加载、`font-display: swap`、避免阻塞渲染。对照 `web-vitals` domain 检查。
- **有意图的文案：** 主动语态、句子式大小写、按用户能识别的名称来命名事物。

## 本仓库接入的内容

| 层级 | 工具 | 位置 |
|-------|------|-------|
| 知识 | `ui-ux-pro-max` skill | 通过 `scripts/setup.sh` 安装（插件） |
| 品味 | `frontend-design` skill | 通过 `scripts/setup.sh` 安装（插件） |
| 组件生成 | `shadcn` MCP | `.mcp.json` |
| 视觉反馈 | `@playwright/mcp` + `chrome-devtools-mcp` | `.mcp.json` |
| 自动化审查 | `design-review` 子代理 + `/design-review` 命令 | `.claude/agents`、`.claude/commands` |
| 独立审计 | `scripts/design-audit.mjs`（多视口截图） | `scripts/`、CI 位于 `.github/workflows` |

每个工具为何存在请参见 `docs/STACK.md`，安装请参见 `docs/SETUP.md`，端到端完整示例请参见 `docs/WORKFLOW.md`。

## 备注

- 上文的 `<skill>` 解析为已安装的 skill 路径（例如 `.claude/skills/ui-ux-pro-max` 或插件位置）。该 skill 自身的 `SKILL.md` 会告诉你确切的命令形式。
- 可选：21st.dev **Magic** MCP（`@21st-dev/magic`）可根据 prompt 生成 React 组件，但需要 API key —— 参见 `docs/SETUP.md`。它被有意排除在默认 `.mcp.json` 之外，以便该技术栈在零密钥情况下即可工作。
