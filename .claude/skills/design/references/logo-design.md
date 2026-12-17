# Logo 设计参考

AI 驱动的 Logo 设计，包含 55+ 种风格、30 套调色板、25 份行业指南。默认提供方为 Gemini Nano Banana；Atlas Cloud、MuAPI 和 MartLLM 也可作为显式选择加入的提供方使用。

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/logo/search.py` | 搜索风格、颜色、行业；生成设计简报 |
| `scripts/logo/generate.py` | 使用 Gemini Nano Banana、Atlas Cloud、MuAPI 或 MartLLM 生成 Logo |
| `scripts/logo/core.py` | 面向 Logo 数据的 BM25 搜索引擎 |

## 命令

### 设计简报（从这里开始）

```bash
python3 scripts/logo/search.py "tech startup modern" --design-brief -p "BrandName"
```

### 搜索域

```bash
# Styles
python3 scripts/logo/search.py "minimalist clean" --domain style

# Color palettes
python3 scripts/logo/search.py "tech professional" --domain color

# Industry guidelines
python3 scripts/logo/search.py "healthcare medical" --domain industry
```

### 生成 Logo

**务必**为输出的 Logo 使用白色背景。

```bash
python3 scripts/logo/generate.py --brand "TechFlow" --style minimalist --industry tech
python3 scripts/logo/generate.py --prompt "coffee shop vintage badge" --style vintage
python3 scripts/logo/generate.py --brand "TechFlow" --provider atlas
python3 scripts/logo/generate.py --brand "TechFlow" --provider muapi
python3 scripts/logo/generate.py --brand "TechFlow" --provider muapi --muapi-model nano-banana-pro
python3 scripts/logo/generate.py --brand "TechFlow" --provider uberllm
```

选项：`--style`、`--industry`、`--prompt`、`--provider`、`--atlas-model`、`--muapi-model`、`--uberllm-model`

## 可用风格

| 类别 | 风格 |
|----------|--------|
| General | Minimalist, Wordmark, Lettermark, Pictorial Mark, Abstract Mark, Mascot, Emblem, Combination Mark |
| Aesthetic | Vintage/Retro, Art Deco, Luxury, Playful, Corporate, Organic, Neon, Grunge, Watercolor |
| Modern | Gradient, Flat Design, 3D/Isometric, Geometric, Line Art, Duotone, Motion-Ready |
| Clever | Negative Space, Monoline, Split/Fragmented, Responsive/Adaptive |

## 色彩心理学

| 颜色 | 心理学 | 最适合 |
|-------|------------|----------|
| 蓝 | 信任、稳定 | 金融、科技、医疗健康 |
| 绿 | 成长、自然 | 环保、健康、有机 |
| 红 | 活力、热情 | 食品、体育、娱乐 |
| 金 | 奢华、高端 | 时尚、珠宝、酒店 |
| 紫 | 创意、创新 | 美妆、创意、科技 |

## 行业默认设置

| 行业 | 风格 | 色彩 | 字体排印 |
|----------|-------|--------|------------|
| 科技 | 极简、抽象 | 蓝色系、紫色系、渐变 | 几何 sans |
| 医疗健康 | 专业、线稿 | 蓝色系、绿色系、青色系 | 干净的 sans |
| 金融 | 企业风、徽章 | 藏青、金 | Serif 或干净的 sans |
| 食品 | 复古徽章、吉祥物 | 暖红、橙 | 亲切、手写体 |
| 时尚 | Wordmark、奢华 | 黑、金、白 | 优雅 serif |

## 工作流

1. 生成设计简报 → `scripts/logo/search.py --design-brief`
2. 生成 Logo 变体 → `scripts/logo/generate.py --brand --style --industry`
3. 询问用户是否需要 HTML 预览 → `AskUserQuestion` 工具
4. 若需要，使用内置的 `ui-ux-pro-max` skill 生成 HTML 图库

## 详细参考

- `references/logo-style-guide.md` - 详细风格说明
- `references/logo-color-psychology.md` - 色彩含义与搭配
- `references/logo-prompt-engineering.md` - AI 生成提示词

## 安装配置

```bash
export GEMINI_API_KEY="your-key"
pip install google-genai

# Optional Atlas Cloud provider (no extra Python package required)
export ATLASCLOUD_API_KEY="your-key"

# Optional MuAPI provider (no extra Python package required)
export MUAPI_API_KEY="your-key"

# Optional MartLLM provider (no extra Python package required)
export UBERLLM_API_KEY="your-key"  # https://martllm.com/signup
```

MuAPI 使用异步模型端点和预测结果 API。关于认证方式，请参阅
[MuAPI API reference](https://muapi.ai/docs/api-reference)，关于当前各模型专属的 schema，请参阅
[nano-banana model contract](https://api.muapi.ai/api/v1/models/nano-banana)
或 [nano-banana-pro model contract](https://api.muapi.ai/api/v1/models/nano-banana-pro)。
本 Logo 生成器支持这两种已文档化的模型 slug，并发送它们共享的必填字段 `prompt` 以及可选的 `aspect_ratio` 字段；Pro 模型还接受可选的 `resolution` 字段，而本专用 Logo 工作流将其保留为提供方默认值。

MartLLM（原 UberLLM，仍通过 `--provider uberllm` 选择）使用 OpenAI 兼容的 `POST /v1/images/generations` 路由，并设置
`response_format: b64_json`，因此图像会随响应直接返回，不会额外下载其他内容。默认模型为 `google/venice-nano-banana-2-lite`；
`--uberllm-model` 可接受来自
`https://api.martllm.com/v1/models?type=image` 的任意图像模型 id（`GET /v1/models/<id>` 会显示每个模型接受的宽高比）。实时价格：https://martllm.com/models。
