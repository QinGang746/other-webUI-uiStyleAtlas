# ui-ux-pro-max-cli

为 AI 编码助手安装 UI/UX Pro Max skill 的 CLI 工具。

## 安装

```bash
npm install -g ui-ux-pro-max-cli
```

## 用法

```bash
# Install for specific AI assistant
uipro init --ai claude      # Claude Code
uipro init --ai cursor      # Cursor
uipro init --ai windsurf    # Windsurf
uipro init --ai antigravity # Antigravity
uipro init --ai copilot     # GitHub Copilot
uipro init --ai kiro        # Kiro
uipro init --ai codex       # Codex (Skills)
uipro init --ai roocode     # Roo Code
uipro init --ai qoder       # Qoder
uipro init --ai gemini      # Gemini CLI
uipro init --ai trae        # Trae
uipro init --ai opencode    # OpenCode
uipro init --ai amazonq     # Amazon Q Developer
uipro init --ai openclaw    # OpenClaw (.agents/skills/)
uipro init --ai autoclaw    # AutoClaw (skills/ or ~/.openclaw-autoclaw/skills)
uipro init --ai universal   # Universal / Agent Standard (.agents/skills/)
uipro init --ai all         # All assistants

# Options
uipro init --offline        # Compatibility flag; installs bundled templates
uipro init --force          # Overwrite existing files
uipro init --global         # Install globally to home directory (~/)

# Other commands
uipro versions              # List available versions
uipro update                # Update the global CLI to the latest release
uipro update --global       # Refresh globally installed skill files from this CLI package
```

## GitHub 身份验证

GitHub 的未认证 API 允许每个 IP 每小时 60 次请求。如果遇到速率限制，你可以提供 GitHub Personal Access Token（PAT）将上限提升至每小时 5,000 次请求。

**选项（按优先级排序）：**

```bash
# 1. Pass directly as a flag (one-off use)
uipro init --token ghp_yourtoken
uipro versions --token ghp_yourtoken
uipro update --token ghp_yourtoken

# 2. Set as a project-scoped environment variable (recommended)
export UI_PRO_MAX_GITHUB_TOKEN=ghp_yourtoken
uipro init

# 3. Fallback: GITHUB_TOKEN is also read if UI_PRO_MAX_GITHUB_TOKEN is not set
export GITHUB_TOKEN=ghp_yourtoken
uipro init
```

**创建 token：** 前往 <https://github.com/settings/tokens>，点击 **Generate new token (classic)**，并选择 **no scopes** —— 访问公开仓库不需要任何权限。复制该 token 并将其存储为环境密钥；切勿将其硬编码到源文件中。

> **警告：** `GITHUB_TOKEN` 会由 GitHub Actions 自动注入，并带有广泛的仓库权限。在 CI 中请优先使用 `UI_PRO_MAX_GITHUB_TOKEN`，避免意外将工作流凭据附加到发布下载请求上。

## 工作原理

`uipro init` 根据已安装 CLI 包内置的模板生成针对具体助手的文件。要获取更新的模板和数据，请更新该包，然后重新生成：

```bash
uipro update                   # updates the global CLI to the latest release
uipro init --ai codex --force  # regenerate skill files from the new package
```

`uipro update` 会替你运行 `npm install -g ui-ux-pro-max-cli@latest`（它仅在 Windows 上通过 shell 调用 `npm`，因为那里 `npm` 是一个 `.cmd`）。如果你愿意，仍然可以手动运行该命令。当 CLI 已是最新时，`uipro update` 只会刷新已安装的 skill 文件。

## 开发

```bash
# Install dependencies
bun install

# Run locally
bun run src/index.ts --help

# Build
bun run build

# Sync bundled CLI assets from the source skill
npm run sync:assets

# Verify bundled assets are current before publishing
npm run check:assets

# Link for local testing
bun link
```

## 许可证

MIT
