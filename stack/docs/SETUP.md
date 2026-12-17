# 安装设置

## 前置条件

- **Node 18+** 和 **Python 3.x**
- 已启用插件的 **Claude Code**（运行一次 `/plugin` 以启用）

## 1. 一键安装

```bash
./scripts/setup.sh
```

该脚本会安装审计依赖（Playwright + Chromium）以及 `ui-ux-pro-max` skill，
然后打印出必须在 Claude Code 内完成的两步操作。

## 2. 安装 taste 插件（在 Claude Code 内）

```
/plugin install frontend-design@anthropics/claude-code
```

## 3. 批准 MCP 服务器

在该目录中打开 Claude Code。它会读取 `.mcp.json`，并提示你批准项目
MCP 服务器（**playwright**、**chrome-devtools**、**shadcn**）。批准即可。`.claude/settings.json`
已经设置了 `enableAllProjectMcpServers: true`，因此它们会在启动时加载。用 `/mcp` 验证。

就是这样——`CLAUDE.md` 定义了设计循环，并会自动加载。

## 验证是否正常工作

```
> /design-plan portfolio site for a photographer, editorial and minimal
> Build the hero, then screenshot it at 375px and 1440px and fix anything that breaks.
> /design-review http://localhost:3000
```

你应该会看到 Claude 从 `ui-ux-pro-max` 获取 token、打开浏览器、截图，并返回
按优先级排序的发现。

## 独立审计（无需 Claude）

```bash
npm run audit -- --url http://localhost:3000
npm run audit -- --file ./index.html
```

输出 `audit-output/report.md` 及各视口截图。当存在高严重级别发现时，退出码为非零
（可用于 CI——参见 `.github/workflows/design-review.yml`）。

---

## 可选附加项

### Figma Dev Mode MCP
需要 Figma 桌面应用。启用 Dev Mode → 打开 MCP 服务器开关。然后添加到
`.mcp.json`：

```json
"figma": { "url": "http://127.0.0.1:3845/mcp" }
```

指南：<https://help.figma.com/hc/en-us/articles/39888612464151-Claude-Code-and-Figma-Set-up-the-MCP-server>

### 21st.dev Magic MCP
根据提示词生成 React 组件。在 <https://21st.dev> 获取 API key，然后添加：

```json
"magic": { "command": "npx", "args": ["-y", "@21st-dev/magic@latest"], "env": { "API_KEY": "<your-key>" } }
```

不要把密钥提交到 git——优先使用 `.claude/settings.local.json` 或 shell 环境变量，两者都已加入 gitignore。

## 故障排查

- **`/mcp` 显示服务器失败**——手动运行其命令查看错误，例如
  `npx -y @playwright/mcp@latest`。通常是 Node 版本或网络/代理问题。
- **审计找不到 Chromium**——运行 `npx playwright install chromium`，或将
  `PW_EXECUTABLE_PATH` 设置为你的 Chromium 二进制文件路径。
- **找不到 ui-ux-pro-max 命令**——重新运行 `npx ui-ux-pro-max-cli init --ai claude`，
  并检查打印出的 skill 路径；在 `python3 …/search.py` 命令中使用该路径。
