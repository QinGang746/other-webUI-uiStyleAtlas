# 在 AutoClaw 中安装 UI/UX Pro Max

UI/UX Pro Max 通过 `ui-ux-pro-max-cli` 包安装到 AutoClaw 中。CLI 使用与所有其他受支持平台相同的规范模板生成该 skill，因此安装后的副本始终与当前发布版本一致。

AutoClaw 从以下位置加载 skills（优先级从高到低）：

- `<workspace>/skills` - 每个工作区的 skills（本地安装使用）
- `~/.openclaw-autoclaw/skills` - 机器上所有代理共享的 skills（`--global` 使用）
- `<workspace>/.agents/skills` 和 `~/.agents/skills`

`autoclaw` 平台配置定向前两个路径，因此安装后的 skill 无需额外配置即可被发现。

## 前置条件

- 已安装 AutoClaw（从 <https://autoclaw.z.ai/?channel=zai> 下载）
- Node.js 18+ 和 npm（用于 CLI 安装器）
- 系统上有 Python 3.x（内置搜索脚本仅使用标准库）

---

## 安装 CLI

```bash
npm install -g ui-ux-pro-max-cli
```

这将安装 `uipro` 命令。

---

## 方法 1：本地安装（按工作区）

在 AutoClaw 工作区根目录（你的代理使用的项目文件夹）中运行安装器：

```bash
uipro init --ai autoclaw
```

CLI 会将 skill 写入该工作区内的 `skills/`：

```text
skills/
├── ui-ux-pro-max/          # orchestrator skill
│   ├── SKILL.md
│   ├── data/
│   └── scripts/
│       └── search.py
├── banner-design/
├── brand/
├── design/
├── design-system/
├── slides/
└── ui-styling/
```

一次 `uipro init` 调用会安装编排器 skill 及其六个同级子 skill。

有用的参数：

```bash
uipro init --ai autoclaw --dry-run   # Preview every path the install would write
uipro init --ai autoclaw --force     # Overwrite an existing installation
```

你也可以省略 `--ai`，让 CLI 从现有安装中检测平台：

```bash
uipro init
```

---

## 方法 2：全局安装（所有代理）

使用 `--global` 运行安装器：

```bash
uipro init --ai autoclaw --global
```

CLI 会将 skill 写入 `~/.openclaw-autoclaw/skills/`，而不是当前工作区。在生成的 `SKILL.md` 中，脚本命令以主目录为锚点（`~/.openclaw-autoclaw/skills/ui-ux-pro-max/scripts/search.py`），以便从任何项目都能解析。

---

## 在 AutoClaw 中激活 Skill

1. 打开 AutoClaw
2. 前往 **Settings → Skills**
3. 点击 **Refresh**
4. 确认 `ui-ux-pro-max` 出现且开关已启用
5. 用设计类 prompt 开始聊天（例如 "Build a dashboard for healthcare analytics"）—— 该 skill 会自动触发

---

## 验证安装

### 检查生成的文件

本地安装（在工作区根目录运行）：

```bash
ls skills/ui-ux-pro-max/SKILL.md
ls skills/ui-ux-pro-max/scripts/search.py
```

全局安装：

```bash
ls ~/.openclaw-autoclaw/skills/ui-ux-pro-max/SKILL.md
ls ~/.openclaw-autoclaw/skills/ui-ux-pro-max/scripts/search.py
```

生成的 `SKILL.md` 应引用安装位置，而非源码检出目录。对于本地安装，其命令以 `skills/ui-ux-pro-max/scripts/search.py` 开头；对于全局安装，则以 `~/.openclaw-autoclaw/skills/ui-ux-pro-max/scripts/search.py` 开头。

### 运行搜索脚本

```bash
# Local install (from the workspace root)
python3 skills/ui-ux-pro-max/scripts/search.py "saas dashboard" --design-system

# Global install
python3 ~/.openclaw-autoclaw/skills/ui-ux-pro-max/scripts/search.py "saas dashboard" --design-system
```

在 Windows 上，请使用 `python` 而不是 `python3`。

如果脚本打印出设计系统报告，则说明该 skill 及其数据目录已正确安装。

---

## 更新

```bash
# Update a local installation
uipro update --ai autoclaw

# Update a global installation
uipro update --ai autoclaw --global
```

`uipro update` 会检查最新的 CLI 发布版本。如果已安装的 CLI 已是最新，它会使用 `--force` 重新生成 skill 文件。如果存在更新的 CLI，它会先安装该版本，然后要求你重新运行上面的命令。

---

## 卸载

```bash
# Remove the workspace-local installation
uipro uninstall --ai autoclaw

# Remove the global installation
uipro uninstall --ai autoclaw --global
```

在移除编排器及六个同级子 skill 之前，CLI 会提示确认。之后，请在 AutoClaw 的 Skills 页面中点击 **Refresh**。

---

## 故障排查

### Skill 未出现在 Settings → Skills 中

- 确认文件位于被扫描的根目录下：`skills/ui-ux-pro-max/SKILL.md`（工作区）或 `~/.openclaw-autoclaw/skills/ui-ux-pro-max/SKILL.md`（全局）。
- 确保你是从 AutoClaw 使用的工作区根目录运行安装器，而不是在无关的文件夹中运行。
- 确认目录名与 frontmatter 中的 `name` 字段一致（两者都应为 `ui-ux-pro-max`）。
- 在 Skills 页面中点击 **Refresh**。
- 检查诊断面板中是否有任何错误消息。

### Skill 出现了但从未自动触发

常见原因：

1. **启用了太多 skills** - AutoClaw 会将每个已启用 skill 的元数据注入模型上下文。如果你超出了预算，描述会被丢弃，模型就无法判断何时触发。请禁用你不常用的 skills。
2. **描述过于模糊** - 该 skill 的 `description` 已经明确列出了触发条件，但如果你做过自定义，请确保你的版本包含具体的触发短语。
3. **位于带有自定义 `tools` 允许列表的子代理中** - 如果你定义了限制工具的子代理，skill 工具可能不在允许列表中。请移除 `tools` 字段或显式添加 skill 工具。

### 搜索脚本运行失败

```bash
# Verify Python 3 is on PATH
python3 --version

# Run the script directly to see the error
python3 skills/ui-ux-pro-max/scripts/search.py "saas dashboard" --design-system
```

该脚本仅使用 Python 3 标准库，因此不应出现缺少模块的错误。如果你看到导入错误，你的 Python 安装可能不是标准的。

### 生成的 SKILL.md 中路径错误

使用 `--force` 重新安装，以便文件根据当前模板重新生成：

```bash
uipro init --ai autoclaw --force
```

或对于全局安装：

```bash
uipro init --ai autoclaw --global --force
```

---

## 许可证

与上游相同：MIT。
