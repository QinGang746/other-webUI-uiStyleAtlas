# CIP 设计参考

企业识别项目（Corporate Identity Program）设计，包含 50+ 种交付物、20 种风格、20 个行业。使用 Gemini Nano Banana（Flash/Pro）生成效果图。

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/cip/search.py` | 搜索交付物、风格、行业；生成 CIP 简报 |
| `scripts/cip/generate.py` | 使用 Gemini（Flash/Pro）生成 CIP 效果图 |
| `scripts/cip/render-html.py` | 基于 CIP 效果图渲染 HTML 演示 |
| `scripts/cip/core.py` | 面向 CIP 数据的 BM25 搜索引擎 |

## 命令

### CIP 简报（从这里开始）

```bash
python3 scripts/cip/search.py "tech startup" --cip-brief -b "BrandName"
```

### 搜索域

```bash
# Deliverables
python3 scripts/cip/search.py "business card letterhead" --domain deliverable

# Design styles
python3 scripts/cip/search.py "luxury premium elegant" --domain style

# Industry guidelines
python3 scripts/cip/search.py "hospitality hotel" --domain industry

# Mockup contexts
python3 scripts/cip/search.py "office reception" --domain mockup
```

### 生成效果图

```bash
# With logo (RECOMMENDED - uses image editing)
python3 scripts/cip/generate.py --brand "TopGroup" --logo /path/to/logo.png --deliverable "business card" --industry "consulting"

# Full CIP set with logo
python3 scripts/cip/generate.py --brand "TopGroup" --logo /path/to/logo.png --industry "consulting" --set

# Pro model for 4K text rendering
python3 scripts/cip/generate.py --brand "TopGroup" --logo logo.png --deliverable "business card" --model pro

# Custom deliverables with aspect ratio
python3 scripts/cip/generate.py --brand "GreenLeaf" --logo logo.png --industry "organic food" --deliverables "letterhead,packaging,vehicle" --ratio 16:9

# Without logo (AI generates interpretation)
python3 scripts/cip/generate.py --brand "TechFlow" --deliverable "business card" --no-logo-prompt
```

### 渲染 HTML 演示

```bash
python3 scripts/cip/render-html.py --brand "TopGroup" --industry "consulting" --images /path/to/cip-output
python3 scripts/cip/render-html.py --brand "TopGroup" --industry "consulting" --images ./topgroup-cip --output presentation.html
```

## 模型

- `flash`（默认）：`gemini-2.5-flash-image` - 快速、经济高效
- `pro`：`gemini-3-pro-image` - 高质量，支持 4K 文字渲染

设置 `GEMINI_FLASH_IMAGE_MODEL` 或 `GEMINI_PRO_IMAGE_MODEL` 可使用其他 Gemini 模型 id。

## 交付物类别

| 类别 | 项目 |
|----------|-------|
| 核心识别 | Logo、Logo 变体 |
| 文具 | 名片、信纸、信封、文件夹、笔记本、笔 |
| 安全/门禁 | 工牌、挂绳、门禁卡 |
| 办公环境 | 前台标识、导视、会议室标牌、墙面图形 |
| 服饰 | Polo 衫、T 恤、帽子、夹克、围裙 |
| 宣传品 | 托特包、礼盒、U 盘、水杯、马克杯、雨伞 |
| 车辆 | 轿车、厢式货车、卡车 |
| 数字 | 社交媒体、邮件签名、PowerPoint、文档模板 |
| 产品 | 包装盒、标签、吊牌、零售陈列 |
| 活动 | 展会展位、易拉宝、桌布、背景板 |

## 设计风格

| 风格 | 色彩 | 最适合 |
|-------|--------|----------|
| Corporate Minimal | 藏青、白、蓝 | 金融、法律、咨询 |
| Modern Tech | 紫、青、绿 | 科技、初创、SaaS |
| Luxury Premium | 黑、金、白 | 时尚、珠宝、酒店 |
| Warm Organic | 棕、绿、奶油 | 食品、有机、手工艺 |
| Bold Dynamic | 红、橙、黑 | 体育、娱乐 |

## HTML 演示特性

- 主视觉区展示品牌名称、行业、风格、氛围
- 交付物卡片配有效果图
- 描述：概念、用途、规格
- 桌面端/移动端响应式，深色主题
- 图片以 base64 内嵌（单文件便携）

## 工作流

1. 生成 CIP 简报 → `scripts/cip/search.py --cip-brief`
2. 带 Logo 生成效果图 → `scripts/cip/generate.py --brand --logo --industry --set`
3. 渲染 HTML 演示 → `scripts/cip/render-html.py --brand --industry --images`

**提示：** 如果尚无 Logo，请先使用内置的 Logo Design 生成一个。

## 详细参考

- `references/cip-deliverable-guide.md` - 交付物规格
- `references/cip-style-guide.md` - 设计风格说明
- `references/cip-prompt-engineering.md` - AI 生成提示词

## 安装配置

```bash
export GEMINI_API_KEY="your-key"
pip install google-genai pillow
```
