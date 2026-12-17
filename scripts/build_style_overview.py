#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the global overview page (style library / palettes / typography / example pages).

Reads CSV data from src/ui-ux-pro-max/data/ and writes <repo>/index.html.

Usage: python scripts/build_style_overview.py
"""
import os
import re
import csv
import json

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SCRIPTS)
DATA_DIR = os.path.join(REPO, "src", "ui-ux-pro-max", "data")
OUT = os.path.join(REPO, "index.html")


def read_csv(name):
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def extract_hex(text):
    seen, out = set(), []
    for m in re.findall(r"#[0-9A-Fa-f]{3,8}\b", text or ""):
        h = m.upper()
        if len(h) in (4, 5, 7, 9) and h not in seen:
            seen.add(h)
            out.append(h)
    return out


def derive_radius(style):
    src = (style.get("Design System Variables", "") + " " + style.get("CSS/Technical Keywords", "")).lower()
    for m in re.finditer(r"(?:--border-radius|border-radius)\s*[:=]\s*([^,;]+)", src):
        val = m.group(1).strip()
        if not val or val in ("none", "auto"):
            continue
        if "full" in val or "pill" in val or "999" in val or "50%" in val:
            return "999px"
        if "organic" in val or "varied" in val:
            return "16px"
        if re.search(r"0(px)?(\b|\))", val) and re.match(r"^0", val):
            return "0px"
        rng = re.search(r"(\d+)\s*[-–]\s*(\d+)", val)
        if rng:
            n = (int(rng.group(1)) + int(rng.group(2))) // 2
            return "%dpx" % min(max(n, 0), 28)
        num = re.search(r"(\d+)", val)
        if num:
            n = int(num.group(1))
            return "%dpx" % min(max(n, 0), 28)
    # fallback heuristics by name
    low = (style.get("Style Category", "") + " " + style.get("Keywords", "")).lower()
    if "brutal" in low or "sharp" in low or "pixel" in low:
        return "0px"
    if "soft" in low or "glass" in low or "clay" in low or "organic" in low or "rounded" in low:
        return "16px"
    return "10px"


def build_styles():
    rows = read_csv("styles.csv")
    out = []
    for r in rows:
        raw_colors = r.get("Primary Colors", "") + " " + r.get("Secondary Colors", "")
        colors = extract_hex(raw_colors)[:8]
        out.append({
            "no": r.get("No", ""),
            "id": r.get("Style ID", ""),
            "name": r.get("Style Category", ""),
            "type": r.get("Type", ""),
            "status": r.get("Status", ""),
            "keywords": r.get("Keywords", ""),
            "primary": r.get("Primary Colors", ""),
            "secondary": r.get("Secondary Colors", ""),
            "effects": r.get("Effects & Animation", ""),
            "bestFor": r.get("Best For", ""),
            "notFor": r.get("Do Not Use For", ""),
            "light": r.get("Light Mode ✓", ""),
            "dark": r.get("Dark Mode ✓", ""),
            "performance": r.get("Performance", ""),
            "accessibility": r.get("Accessibility", ""),
            "mobile": r.get("Mobile-Friendly", ""),
            "conversion": r.get("Conversion-Focused", ""),
            "framework": r.get("Framework Compatibility", ""),
            "era": r.get("Era/Origin", ""),
            "complexity": r.get("Complexity", ""),
            "prompt": r.get("AI Prompt Keywords", ""),
            "css": r.get("CSS/Technical Keywords", ""),
            "checklist": r.get("Implementation Checklist", ""),
            "vars": r.get("Design System Variables", ""),
            "aliases": r.get("Aliases", ""),
            "rtl": r.get("rtl_level", ""),
            "preferred": r.get("Preferred Mode", ""),
            "colors": colors,
            "radius": derive_radius(r),
        })
    return out


def build_colors():
    rows = read_csv("colors.csv")
    out = []
    for r in rows:
        out.append({
            "no": r.get("No", ""),
            "type": r.get("Product Type", ""),
            "primary": r.get("Primary", ""),
            "onPrimary": r.get("On Primary", ""),
            "secondary": r.get("Secondary", ""),
            "onSecondary": r.get("On Secondary", ""),
            "accent": r.get("Accent", ""),
            "onAccent": r.get("On Accent", ""),
            "bg": r.get("Background", ""),
            "fg": r.get("Foreground", ""),
            "card": r.get("Card", ""),
            "cardFg": r.get("Card Foreground", ""),
            "muted": r.get("Muted", ""),
            "mutedFg": r.get("Muted Foreground", ""),
            "border": r.get("Border", ""),
            "destructive": r.get("Destructive", ""),
            "onDestructive": r.get("On Destructive", ""),
            "ring": r.get("Ring", ""),
            "notes": r.get("Notes", ""),
        })
    return out


def build_typography():
    rows = read_csv("typography.csv")
    out = []
    for r in rows:
        out.append({
            "no": r.get("No", ""),
            "name": r.get("Font Pairing Name", ""),
            "category": r.get("Category", ""),
            "heading": r.get("Heading Font", ""),
            "body": r.get("Body Font", ""),
            "mood": r.get("Mood/Style Keywords", ""),
            "bestFor": r.get("Best For", ""),
            "url": r.get("Google Fonts URL", ""),
            "cssImport": r.get("CSS Import", ""),
            "tailwind": r.get("Tailwind Config", ""),
            "notes": r.get("Notes", ""),
        })
    return out


EXAMPLES_META = [
    {
        "path": "projects/saas-landing/index.html",
        "name": "SaaSify Landing",
        "desc": "SaaS 产品落地页：悬浮导航、Hero、特性卡片、定价与 CTA。",
        "tags": ["Landing", "SaaS"],
    },
    {
        "path": "projects/healthcare-dashboard/index.html",
        "name": "HealthView Dashboard",
        "desc": "医疗健康数据分析仪表盘：KPI 卡片与图表（Chart.js）。",
        "tags": ["Dashboard", "BI / Analytics"],
    },
    {
        "path": "projects/portfolio-dark/index.html",
        "name": "Alex Chen Portfolio",
        "desc": "暗色个人作品集：开发者介绍、项目与联系区块。",
        "tags": ["Portfolio", "Dark"],
    },
    {
        "path": "preview/xiaomaomi-app.html",
        "name": "小猫咪 · 萌宠日常",
        "desc": "单文件宠物 App 页面（Pet Tech 配色），由 UI/UX Pro Max 设计系统生成。",
        "tags": ["Single-file", "Mobile App"],
    },
]


def build_examples():
    out = []
    for ex in EXAMPLES_META:
        full = os.path.join(REPO, ex["path"])
        if not os.path.exists(full):
            continue
        html = open(full, encoding="utf-8", errors="replace").read(4000)
        m = re.search(r"<title>([^<]*)</title>", html)
        item = dict(ex)
        item["title"] = (m.group(1).strip() if m else ex["name"])
        out.append(item)
    return out


def main():
    data = {
        "styles": build_styles(),
        "colors": build_colors(),
        "typography": build_typography(),
        "examples": build_examples(),
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = (payload.replace("<", "\\u003c").replace(">", "\\u003e")
               .replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))
    html = TEMPLATE.replace("/*__DATA__*/", payload)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("built", OUT, "(%.1f KB)" % (os.path.getsize(OUT) / 1024))
    print("styles:", len(data["styles"]), "colors:", len(data["colors"]),
          "typography:", len(data["typography"]), "examples:", len(data["examples"]))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI Style Atlas · UI/UX 风格库与示例总览</title>
<style>
:root{
  --bg:#f4f3ef; --panel:#fff; --ink:#17171a; --ink2:#3c3c44; --muted:#6d6d76; --faint:#9a9aa3;
  --line:#e7e5df; --line2:#d5d2c9; --shadow:0 1px 2px rgba(20,20,25,.04),0 10px 26px -14px rgba(20,20,25,.16);
  --shadow2:0 2px 4px rgba(20,20,25,.05),0 22px 42px -18px rgba(20,20,25,.26);
  --font-ui:ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei","Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font-ui);font-size:13.5px;line-height:1.5;-webkit-font-smoothing:antialiased}
button,input{font:inherit;color:inherit}
a{color:inherit}
::selection{background:#17171a;color:#fff}
.serif{font-family:Georgia,"Times New Roman","Songti SC",serif}
.mono{font-family:var(--mono)}

/* header */
.top{position:sticky;top:0;z-index:40;background:rgba(244,243,239,.88);backdrop-filter:saturate(1.4) blur(14px);-webkit-backdrop-filter:saturate(1.4) blur(14px);border-bottom:1px solid var(--line)}
.top-inner{max-width:1560px;margin:0 auto;padding:13px 26px 10px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:11px;min-width:0}
.logo{width:36px;height:36px;border-radius:10px;flex:none;background:conic-gradient(from 210deg,#ff385c,#f7b500,#1ed760,#3e6ae1,#7132f5,#ff385c);position:relative;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.logo::after{content:"";position:absolute;inset:5px;border-radius:6px;background:#f4f3ef;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}
.logo span{position:absolute;inset:0;z-index:1;display:grid;place-items:center;font-weight:800;font-size:13px;letter-spacing:-.04em}
.brand h1{margin:0;font-size:16px;font-weight:720;letter-spacing:-.02em;line-height:1.25}
.brand p{margin:1px 0 0;font-size:11.5px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.brand p b{color:var(--ink2);font-weight:650}
.controls{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.search{position:relative;display:flex;align-items:center;width:280px;max-width:100%}
.search svg{position:absolute;left:10px;width:14px;height:14px;color:var(--faint);pointer-events:none}
.search input{width:100%;height:35px;padding:0 38px 0 31px;border:1px solid var(--line2);border-radius:10px;background:#fff;outline:none;font-size:12.5px;transition:border-color .15s,box-shadow .15s}
.search input:focus{border-color:#9a978e;box-shadow:0 0 0 3px rgba(23,23,26,.07)}
.search kbd{position:absolute;right:8px;top:50%;transform:translateY(-50%);font-family:var(--font-ui);font-size:10px;color:var(--faint);border:1px solid var(--line);border-radius:5px;padding:0 5px;background:#faf9f6}
.count{font-size:12px;color:var(--muted);white-space:nowrap}
.count b{color:var(--ink);font-weight:700}
.tabs-row{max-width:1560px;margin:0 auto;padding:0 26px 10px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.tabs{display:inline-flex;background:#eae8e2;border-radius:11px;padding:3px;gap:2px}
.tab{border:0;background:transparent;padding:6px 13px;border-radius:8px;font-size:12.5px;font-weight:600;color:var(--muted);cursor:pointer;display:inline-flex;align-items:center;gap:6px;white-space:nowrap;transition:background .15s,color .15s}
.tab em{font-style:normal;font-size:10px;font-weight:500;color:var(--faint);font-variant-numeric:tabular-nums}
.tab:hover{color:var(--ink)}
.tab.active{background:#fff;color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.tab.active em{color:var(--muted)}
.filters{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.pill{border:1px solid var(--line2);background:transparent;border-radius:999px;padding:4.5px 11px;font-size:11.5px;color:var(--ink2);cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:5px;transition:background .15s,border-color .15s,color .15s}
.pill em{font-style:normal;font-size:10px;color:var(--faint)}
.pill:hover{background:rgba(255,255,255,.75);border-color:#bdbab1}
.pill.active{background:var(--ink);border-color:var(--ink);color:#fff}
.pill.active em{color:rgba(255,255,255,.6)}

/* layout */
main{max-width:1560px;margin:0 auto;padding:20px 26px 40px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(292px,1fr));gap:18px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;text-align:left;padding:0;box-shadow:var(--shadow);transition:transform .2s cubic-bezier(.2,.7,.2,1),box-shadow .2s,border-color .2s;outline:none}
.card:hover,.card:focus-visible{transform:translateY(-3px);box-shadow:var(--shadow2);border-color:var(--line2)}
.card:focus-visible{box-shadow:0 0 0 3px rgba(23,23,26,.16),var(--shadow2)}
.card-body{padding:12px 14px 13px;display:flex;flex-direction:column;gap:6px;flex:1}
.card-head{display:flex;align-items:center;justify-content:space-between;gap:8px}
.card-head h3{margin:0;font-size:14.5px;font-weight:690;letter-spacing:-.015em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chip{flex:none;font-size:10px;padding:2px 7px;border-radius:999px;background:#f1efe9;color:#6a6a72;border:1px solid #e6e4dd;white-space:nowrap}
.chip.green{background:#eaf7ee;color:#137a3a;border-color:#cfe9d7}
.chip.amber{background:#fdf4e3;color:#8f5b08;border-color:#f0dfbd}
.chip.red{background:#fdeeee;color:#a12626;border-color:#f3d2d2}
.desc{margin:0;font-size:11.5px;line-height:1.55;color:var(--muted);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:35px}
.kw{display:flex;gap:4px;flex-wrap:wrap;overflow:hidden;max-height:21px}
.kw span{font-size:10px;padding:1px 6px;border-radius:5px;background:#f6f5f1;border:1px solid #eeede8;color:#6a6a72;white-space:nowrap}
.foot{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;padding-top:2px}
.mini-dots{display:flex;gap:4px;align-items:center}
.mini-dots i{width:11px;height:11px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(0,0,0,.14)}
.path{font-family:var(--mono);font-size:9.5px;color:var(--faint);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:150px}
.more{font-size:11px;color:var(--muted);white-space:nowrap}
.card:hover .more{color:var(--ink)}
.empty{display:none;text-align:center;padding:70px 20px;color:var(--muted);font-size:13px}
.empty.show{display:block}

/* ---- style preview visual ---- */
.sp{position:relative;aspect-ratio:16/9.4;overflow:hidden;padding:13px 14px;display:flex;flex-direction:column;border-bottom:1px solid var(--line);isolation:isolate}
.sp::before{content:"";position:absolute;right:-40px;top:-50px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.22),transparent 68%);z-index:-1}
.sp-top{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:9px;letter-spacing:.06em;text-transform:uppercase;opacity:.85}
.sp-brand{display:flex;align-items:center;gap:5px;font-weight:700}
.sp-brand i{width:10px;height:10px;border-radius:50%;display:block}
.sp-card{flex:1;margin-top:9px;padding:10px 11px;display:flex;flex-direction:column;gap:5px;overflow:hidden;box-shadow:0 8px 24px -12px rgba(0,0,0,.25);border:1px solid rgba(127,127,127,.2)}
.sp-kicker{font-size:8px;letter-spacing:.11em;text-transform:uppercase;font-weight:700}
.sp-title{font-size:15px;font-weight:750;line-height:1.12;letter-spacing:-.015em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sp-lines{display:flex;flex-direction:column;gap:4px;margin-top:1px}
.sp-lines i{display:block;height:4px;border-radius:99px;background:currentColor;opacity:.22}
.sp-lines i:first-child{width:84%}
.sp-lines i:last-child{width:58%}
.sp-actions{display:flex;gap:6px;margin-top:auto}
.sp-btn{font-size:9px;font-weight:650;padding:4px 10px;line-height:1.2;display:inline-flex;align-items:center}
.sp-swatches{position:absolute;right:12px;bottom:12px;display:flex;gap:3px}
.sp-swatches i{width:9px;height:9px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35),0 1px 2px rgba(0,0,0,.25)}
.sp.big{aspect-ratio:16/7.4;padding:18px 20px;border-bottom:1px solid var(--line)}
.sp.big .sp-title{font-size:23px}
.sp.big .sp-card{margin-top:12px;padding:14px 16px;max-height:none}
.sp.big .sp-lines i{height:5px}

/* ---- palette preview visual ---- */
.pp{position:relative;aspect-ratio:16/10;overflow:hidden;padding:11px 12px;display:flex;flex-direction:column;gap:7px;border-bottom:1px solid var(--line)}
.pp-nav{display:flex;align-items:center;gap:5px;padding:5px 8px;border-radius:8px;border:1px solid;font-size:8px}
.pp-nav i{display:block;height:4px;border-radius:99px;flex:1;max-width:34px;opacity:.6}
.pp-logo{width:11px;height:11px;border-radius:4px;flex:none}
.pp-body{padding:2px 2px 0;display:flex;flex-direction:column;gap:4px;flex:1;min-height:0}
.pp-h{font-size:15px;font-weight:750;line-height:1.15;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pp-sub{font-size:8.5px;opacity:.9}
.pp-btns{display:flex;gap:5px;margin-top:3px}
.pp-btns span{font-size:8.5px;font-weight:650;padding:3.5px 9px;border-radius:6px;line-height:1.15}
.pp-card{margin-top:auto;border:1px solid;border-radius:8px;padding:7px 8px;display:flex;align-items:center;gap:6px;font-size:8px}
.pp-accent{width:16px;height:16px;border-radius:5px;flex:none}
.pp-card .l{flex:1;display:flex;flex-direction:column;gap:3px}
.pp-card .l i{display:block;height:3.5px;border-radius:99px;background:currentColor;opacity:.25}
.pp-card .l i:first-child{width:70%}
.pp-card .l i:last-child{width:44%}
.pp-badge{font-size:7.5px;font-weight:700;padding:2px 5px;border-radius:99px}
.pp-bar{display:flex;gap:3px;padding:8px 12px 10px;border-bottom:1px solid var(--line)}
.pp-bar i{flex:1;height:16px;border-radius:4px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.swatch-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px}
.swatch{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff;padding:0;text-align:left;cursor:pointer;transition:transform .15s,box-shadow .15s}
.swatch:hover{transform:translateY(-2px);box-shadow:0 8px 18px -10px rgba(0,0,0,.25)}
.swatch i{display:block;height:42px;border-bottom:1px solid var(--line)}
.swatch b{display:block;padding:6px 8px 0;font-size:10.5px;font-weight:650;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.swatch code{display:block;padding:1px 8px 7px;font-family:var(--mono);font-size:9.5px;color:var(--muted);white-space:nowrap}

/* ---- typography preview ---- */
.tp{position:relative;aspect-ratio:16/7.6;overflow:hidden;padding:14px 16px;display:flex;flex-direction:column;justify-content:center;gap:4px;background:#fff;border-bottom:1px solid var(--line)}
.tp-h{font-size:22px;font-weight:700;line-height:1.15;color:#17171a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tp-b{font-size:11px;line-height:1.5;color:#5c5c66;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tp-meta{position:absolute;right:10px;top:9px;font-family:var(--mono);font-size:8.5px;color:#a2a2aa;letter-spacing:.02em}
.tp.big{aspect-ratio:16/6.4;padding:20px 22px;gap:7px}
.tp.big .tp-h{font-size:32px}
.tp.big .tp-b{font-size:14px}

/* ---- examples ---- */
.ex-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:18px}
.ex-card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;text-align:left;padding:0;box-shadow:var(--shadow);transition:transform .2s,box-shadow .2s,border-color .2s;outline:none}
.ex-card:hover,.ex-card:focus-visible{transform:translateY(-3px);box-shadow:var(--shadow2);border-color:var(--line2)}
.ex-thumb{position:relative;aspect-ratio:16/10;overflow:hidden;background:#ecebe6;border-bottom:1px solid var(--line)}
.ex-thumb iframe{width:1280px;height:920px;border:0;transform-origin:0 0;pointer-events:none;display:block;background:#fff}
.ex-hint{position:absolute;right:10px;bottom:10px;background:rgba(23,23,26,.84);color:#fff;font-size:10.5px;padding:4px 9px;border-radius:999px;opacity:0;transition:opacity .15s}
.ex-card:hover .ex-hint{opacity:1}
.ex-meta{padding:12px 14px 13px;display:flex;flex-direction:column;gap:6px}
.ex-meta h3{margin:0;font-size:14.5px;font-weight:690;display:flex;align-items:center;justify-content:space-between;gap:8px}
.ex-tags{display:flex;gap:4px;flex-wrap:wrap}

/* ---- modal ---- */
.modal-backdrop{position:fixed;inset:0;z-index:100;background:rgba(15,15,20,.56);backdrop-filter:blur(7px);-webkit-backdrop-filter:blur(7px);display:none;align-items:flex-start;justify-content:center;padding:26px 20px 40px;overflow-y:auto}
.modal-backdrop.open{display:flex}
.modal{width:min(1040px,100%);background:#fff;border-radius:20px;box-shadow:0 30px 90px rgba(0,0,0,.32);overflow:hidden;animation:in .2s cubic-bezier(.2,.8,.2,1);position:relative}
@keyframes in{from{opacity:0;transform:translateY(14px) scale(.985)}to{opacity:1;transform:none}}
.modal.iframe-modal{width:min(1320px,100%);height:calc(100vh - 56px);display:flex;flex-direction:column}
.modal-toolbar{flex:none;height:46px;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 12px 0 16px;border-bottom:1px solid var(--line);background:#fbfaf8}
.m-counter{font-size:12px;color:var(--ink2);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.m-actions{display:flex;gap:6px;align-items:center}
.icon-btn{min-width:32px;height:32px;padding:0 9px;border-radius:999px;border:1px solid var(--line2);background:#fff;color:#1c1c20;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;font-size:13px;font-weight:600;transition:background .15s}
.icon-btn:hover{background:#f1efe9}
.icon-btn.close{background:#17171a;color:#fff;border-color:#17171a}
.icon-btn.close:hover{background:#2c2c32}
.modal-close-float{position:absolute;top:10px;right:10px;z-index:5}
.m-viewer{flex:1;min-height:0;position:relative;background:#fff}
.m-viewer iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}
.modal-body{padding:22px 28px 36px}
.m-head{padding-bottom:16px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start}
.m-kicker{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);font-weight:650;margin-bottom:4px}
.m-head h2{margin:0;font-size:26px;font-weight:720;letter-spacing:-.03em;line-height:1.15}
.m-sub{margin:6px 0 0;color:var(--muted);font-size:13px;max-width:680px}
.m-badges{display:flex;gap:6px;flex-wrap:wrap;margin-top:9px}
.m-links{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.btn-link{display:inline-flex;align-items:center;gap:5px;text-decoration:none;font-size:12px;padding:7px 12px;border-radius:9px;border:1px solid var(--line2);background:#fff;color:var(--ink2);cursor:pointer;white-space:nowrap}
.btn-link:hover{background:#f7f6f2;border-color:#bdbab1}
.btn-link.solid{background:var(--ink);color:#fff;border-color:var(--ink)}
.m-sec{padding-top:20px}
.m-sec h3{display:flex;align-items:baseline;gap:8px;margin:0 0 10px;font-size:12.5px;font-weight:700;letter-spacing:.02em}
.m-sec h3 small{font-weight:500;color:var(--faint);font-size:11px;letter-spacing:0}
.m-text{margin:0;font-size:12.5px;line-height:1.75;color:var(--ink2);max-width:900px}
.m-grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.m-box{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fcfcfa}
.m-box h4{margin:0 0 5px;font-size:11.5px;font-weight:700;color:var(--ink)}
.m-box p{margin:0;font-size:12px;line-height:1.7;color:var(--ink2)}
.m-box.danger{border-top:2px solid rgba(220,38,38,.5)}
.m-box.good{border-top:2px solid rgba(22,163,74,.55)}
.code-box{position:relative;border:1px solid var(--line);border-radius:11px;background:#17171a;color:#e8e8ea;padding:12px 14px;font-family:var(--mono);font-size:11px;line-height:1.65;white-space:pre-wrap;word-break:break-word;margin:0;overflow:auto;max-height:220px}
.code-wrap{position:relative}
.copy-btn{position:absolute;right:8px;top:8px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.1);color:#fff;border-radius:6px;padding:2px 8px;font-size:10px;cursor:pointer}
.copy-btn:hover{background:rgba(255,255,255,.2)}
.copy-btn.light{background:#fff;color:var(--ink2);border-color:var(--line2);position:static;margin-left:6px}
.kv{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}
.kv div{border:1px solid var(--line);border-radius:10px;padding:8px 11px;background:#fcfcfa}
.kv b{display:block;font-size:10px;color:var(--faint);font-weight:600;letter-spacing:.04em;text-transform:uppercase;margin-bottom:2px}
.kv span{font-size:12px;color:var(--ink2);word-break:break-word}
.code-inline{font-family:var(--mono);font-size:11px;background:#f4f3ef;border:1px solid var(--line);border-radius:5px;padding:1px 5px}
.toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,12px);background:#17171a;color:#fff;font-size:12px;padding:8px 14px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .18s,transform .18s;z-index:300}
.toast.show{opacity:1;transform:translate(-50%,0)}
body.modal-open{overflow:hidden}
footer.page-foot{max-width:1560px;margin:0 auto;padding:0 26px 36px;font-size:11px;color:var(--faint);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}

@media (max-width:760px){
  .top-inner{padding:11px 14px 9px}
  .tabs-row{padding:0 14px 9px}
  .search{width:100%}
  .controls{width:100%}
  main{padding:14px 14px 30px}
  .grid{grid-template-columns:1fr}
  .ex-grid{grid-template-columns:1fr}
  .modal-backdrop{padding:10px 8px 24px}
  .modal-body{padding:18px 16px 28px}
  .m-head h2{font-size:21px}
  .m-grid2{grid-template-columns:1fr}
  .modal.iframe-modal{height:calc(100vh - 20px)}
  footer.page-foot{padding:0 14px 26px}
}
</style>
</head>
<body>

<header class="top">
  <div class="top-inner">
    <div class="brand">
      <div class="logo" aria-hidden="true"><span>D</span></div>
      <div>
        <h1>UI Style Atlas · 风格图谱</h1>
        <p id="brandSub">UI 风格库 · 配色方案 · 字体搭配 · 示例页面，一站式可视化总览</p>
      </div>
    </div>
    <div class="controls">
      <label class="search" aria-label="搜索">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.2-3.2"></path></svg>
        <input id="q" type="search" placeholder="搜索风格、配色、字体…" autocomplete="off" spellcheck="false">
        <kbd>/</kbd>
      </label>
      <span class="count" id="count"></span>
    </div>
  </div>
  <div class="tabs-row">
    <div class="tabs" id="tabs" role="tablist">
      <button class="tab active" data-tab="styles">风格库 <em id="cntStyles"></em></button>
      <button class="tab" data-tab="colors">配色方案 <em id="cntColors"></em></button>
      <button class="tab" data-tab="typography">字体搭配 <em id="cntTypography"></em></button>
      <button class="tab" data-tab="examples">示例页 <em id="cntExamples"></em></button>
    </div>
    <div class="filters" id="filters"></div>
  </div>
</header>

<main>
  <div class="grid" id="grid"></div>
  <div class="empty" id="empty">没有找到匹配内容，试试其他关键词或筛选条件。</div>
</main>

<footer class="page-foot">
  <span>数据来源：src/ui-ux-pro-max/data/*.csv（styles 89 · colors 194 · typography 74 · projects / preview 示例页）</span>
  <span>点击卡片查看详情 · ← → 切换 · Esc 关闭 · / 搜索</span>
</footer>

<div class="modal-backdrop" id="modal" aria-hidden="true">
  <div class="modal" id="modalBox" role="dialog" aria-modal="true"></div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script id="app-data" type="application/json">/*__DATA__*/</script>
<script>
(function () {
  'use strict';
  var DATA = JSON.parse(document.getElementById('app-data').textContent);
  var STYLES = DATA.styles, COLORS = DATA.colors, TYPO = DATA.typography, EXAMPLES = DATA.examples;

  var qInput = document.getElementById('q');
  var tabsEl = document.getElementById('tabs');
  var filtersEl = document.getElementById('filters');
  var gridEl = document.getElementById('grid');
  var emptyEl = document.getElementById('empty');
  var countEl = document.getElementById('count');
  var modal = document.getElementById('modal');
  var modalBox = document.getElementById('modalBox');
  var toastEl = document.getElementById('toast');
  var toastTimer = null;

  var state = { tab: 'styles', q: '', status: 'all', stype: 'all', hue: 'all', tcat: 'all' };
  var currentList = [], currentIndex = -1;
  var io = null;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (m) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m];
    });
  }
  function escAttr(s) { return esc(s); }

  /* ---------------- color utils ---------------- */
  function parseColor(str) {
    if (!str) return null;
    var s = String(str).trim().toLowerCase();
    var m = /^#([0-9a-f]{3,8})$/.exec(s);
    if (m) {
      var h = m[1];
      if (h.length === 3 || h.length === 4) h = h.split('').map(function (c) { return c + c; }).join('');
      if (h.length === 6 || h.length === 8) {
        return { r: parseInt(h.slice(0, 2), 16), g: parseInt(h.slice(2, 4), 16), b: parseInt(h.slice(4, 6), 16) };
      }
      return null;
    }
    m = /^rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)/.exec(s);
    if (m) return { r: +m[1], g: +m[2], b: +m[3] };
    if (s === 'white') return { r: 255, g: 255, b: 255 };
    if (s === 'black') return { r: 0, g: 0, b: 0 };
    return null;
  }
  function lum(c) {
    function ch(v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
    return 0.2126 * ch(c.r) + 0.7152 * ch(c.g) + 0.0722 * ch(c.b);
  }
  function contrast(a, b) {
    if (!a || !b) return 1;
    var l1 = lum(a), l2 = lum(b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }
  function mixRgb(a, b, t) {
    return { r: a.r + (b.r - a.r) * t, g: a.g + (b.g - a.g) * t, b: a.b + (b.b - a.b) * t };
  }
  function rgbCss(c, a) {
    return 'rgba(' + Math.round(c.r) + ',' + Math.round(c.g) + ',' + Math.round(c.b) + ',' + (a == null ? 1 : a) + ')';
  }
  function hueOf(c) {
    var r = c.r / 255, g = c.g / 255, b = c.b / 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn;
    var h = 0;
    if (d) {
      if (mx === r) h = ((g - b) / d) % 6;
      else if (mx === g) h = (b - r) / d + 2;
      else h = (r - g) / d + 4;
      h = (h * 60 + 360) % 360;
    }
    var s = mx === 0 ? 0 : d / mx;
    return { h: h, s: s, l: (mx + mn) / 2 };
  }
  function hueGroup(hex) {
    var c = parseColor(hex);
    if (!c) return 'neutral';
    var x = hueOf(c);
    if (x.s < 0.12) return 'neutral';
    if (x.h < 55 || x.h >= 330) return 'warm';
    if (x.h < 165) return 'green';
    if (x.h < 255) return 'blue';
    return 'purple';
  }
  function isBgDark(hex) {
    var c = parseColor(hex);
    return c ? lum(c) < 0.28 : false;
  }

  /* ---------------- shared helpers ---------------- */
  function copyText(text) {
    function fb() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); } catch (e) { }
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { toast('已复制：' + String(text).slice(0, 46)); }, function () { fb(); toast('已复制：' + String(text).slice(0, 46)); });
    } else { fb(); toast('已复制'); }
  }
  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove('show'); }, 1500);
  }
  function statusLabel(s) { return s === 'active' ? '启用' : s === 'supplemental' ? '补充' : s === 'deprecated' ? '已弃用' : s; }
  function statusClass(s) { return s === 'active' ? 'green' : s === 'supplemental' ? 'amber' : s === 'deprecated' ? 'red' : ''; }
  function splitList(str) { return String(str || '').split(/,|，/).map(function (x) { return x.trim(); }).filter(Boolean); }
  function matchesText(text, q) {
    if (!q) return true;
    var t = text.toLowerCase();
    return q.toLowerCase().split(/\s+/).every(function (w) { return t.indexOf(w) >= 0; });
  }

  /* ---------------- state / search ---------------- */
  function styleMatches(s) {
    if (state.status !== 'all' && s.status !== state.status) return false;
    if (state.stype !== 'all' && s.type !== state.stype) return false;
    var q = state.q.trim();
    if (!q) return true;
    return matchesText([s.name, s.id, s.type, s.keywords, s.primary, s.secondary, s.effects, s.bestFor, s.prompt, s.era, s.aliases].join(' '), q);
  }
  function colorMatches(c) {
    var q = state.q.trim();
    if (state.hue !== 'all' && hueGroup(c.primary) !== state.hue) return false;
    if (!q) return true;
    return matchesText([c.type, c.primary, c.secondary, c.accent, c.bg, c.notes].join(' '), q);
  }
  function typoMatches(t) {
    if (state.tcat !== 'all') {
      var cat = t.category;
      if (state.tcat === 'sans' && !/^Sans \+ Sans$/.test(cat)) return false;
      if (state.tcat === 'serif' && !/^Serif \+ Sans$/.test(cat)) return false;
      if (state.tcat === 'display' && !/^Display \+ /.test(cat)) return false;
      if (state.tcat === 'other' && /^(Sans \+ Sans|Serif \+ Sans|Display \+ )/.test(cat)) return false;
    }
    var q = state.q.trim();
    if (!q) return true;
    return matchesText([t.name, t.category, t.heading, t.body, t.mood, t.bestFor, t.notes].join(' '), q);
  }
  function currentData() {
    if (state.tab === 'styles') return STYLES.filter(styleMatches);
    if (state.tab === 'colors') return COLORS.filter(colorMatches);
    if (state.tab === 'typography') return TYPO.filter(typoMatches);
    return EXAMPLES.filter(function (e) { return matchesText([e.title, e.name, e.desc, e.tags.join(' ')].join(' '), state.q.trim()); });
  }

  /* ---------------- style preview visual ---------------- */
  function styleFallback(s) {
    var t = (s.name + ' ' + s.keywords + ' ' + s.primary).toLowerCase();
    if (/dark|oled|cyber|neon|night|vapor|hud|black/.test(t)) return ['#0b0b12', '#7c3aed', '#22d3ee', '#f8fafc'];
    if (/glass|liquid|aurora|gradient|3d|hologram/.test(t)) return ['#eef2ff', '#6366f1', '#22d3ee', '#0f172a'];
    if (/brutal|kinetic|maximal|memphis|pop|vivid|vibrant/.test(t)) return ['#fff7ed', '#ff4d00', '#111111', '#2563eb'];
    if (/luxury|elegant|gold|editorial|academia|magazine|art deco/.test(t)) return ['#f6f1e7', '#1f1a17', '#b08d57', '#8a6a3b'];
    if (/pastel|soft|clay|organic|nature|biophil|wellness/.test(t)) return ['#f3f7f2', '#7fa88a', '#e8b4b8', '#2f3a33'];
    if (/pixel|retro|y2k|vintage|analog|e-ink/.test(t)) return ['#f4efe4', '#3b2f2f', '#c46a3a', '#7c8f6c'];
    if (/dashboard|data|analytics|enterprise|monochrome|minimal/.test(t)) return ['#ffffff', '#2563eb', '#0f172a', '#e2e8f0'];
    return ['#f7f7f5', '#17171a', '#4f46e5', '#fbbf24'];
  }

  function stylePalette(s) {
    var colors = (s.colors && s.colors.length) ? s.colors.slice() : styleFallback(s);
    var parsed = colors.map(function (c) { return { raw: c, c: parseColor(c) }; }).filter(function (x) { return x.c; });
    if (!parsed.length) parsed = styleFallback(s).map(function (c) { return { raw: c, c: parseColor(c) }; });
    var sorted = parsed.slice().sort(function (a, b) { return lum(a.c) - lum(b.c); });
    var low = (s.name + ' ' + s.keywords + ' ' + s.id).toLowerCase();
    var wantDark = s.preferred === 'dark' || (/dark|oled|cyber|night|neon|vapor|hud/.test(low));
    var bgEntry = wantDark ? sorted[0] : sorted[sorted.length - 1];
    var bg = bgEntry.raw, bgC = bgEntry.c;
    var dark = lum(bgC) < 0.32;
    var fg = dark ? '#ffffff' : '#111111';
    var fgC = dark ? { r: 255, g: 255, b: 255 } : { r: 17, g: 17, b: 17 };
    var accentEntry = null;
    for (var i = 0; i < parsed.length; i++) {
      if (parsed[i].c === bgC) continue;
      if (contrast(parsed[i].c, bgC) >= 1.8) { accentEntry = parsed[i]; break; }
    }
    if (!accentEntry) accentEntry = parsed.find(function (x) { return x.c !== bgC; }) || { raw: fg, c: fgC };
    var accent = accentEntry.raw, accentC = accentEntry.c;
    var onAccent = contrast(accentC, { r: 255, g: 255, b: 255 }) >= contrast(accentC, { r: 0, g: 0, b: 0 }) ? '#ffffff' : '#000000';
    var surface = dark ? rgbCss(mixRgb(bgC, { r: 255, g: 255, b: 255 }, 0.12), 0.96) : 'rgba(255,255,255,.82)';
    return {
      bg: bg, bgC: bgC, fg: fg, accent: accent, accentC: accentC, onAccent: onAccent,
      surface: surface, dark: dark, all: parsed.map(function (x) { return x.raw; }), radius: s.radius || '12px'
    };
  }

  function styleVisualHtml(s, big) {
    var p = stylePalette(s);
    var btnR = p.radius === '999px' ? '999px' : 'min(' + p.radius + ', 10px)';
    var cardR = p.radius;
    var swatches = p.all.slice(0, 5).map(function (c) {
      return '<i style="background:' + escAttr(c) + '"></i>';
    }).join('');
    return '<div class="sp' + (big ? ' big' : '') + '" style="background:linear-gradient(135deg,' + escAttr(p.bg) + ' 0%,' + escAttr(rgbCss(mixRgb(p.bgC, p.accentC, p.dark ? 0.22 : 0.14))) + ' 100%);color:' + escAttr(p.fg) + '">' +
      '<div class="sp-top"><span class="sp-brand"><i style="background:' + escAttr(p.accent) + '"></i>' + esc((s.name || '').split(' ')[0]) + '</span><span>' + esc(s.type || 'Style') + '</span></div>' +
      '<div class="sp-card" style="background:' + escAttr(p.surface) + ';color:' + escAttr(p.fg) + ';border-radius:' + escAttr(cardR) + '">' +
      '<div class="sp-kicker" style="color:' + escAttr(p.accent) + '">' + esc(s.era || 'Design Style') + '</div>' +
      '<div class="sp-title" style="font-family:' + (/(serif|editorial|luxury|academia|magazine|classic|vintage)/i.test(s.name + ' ' + s.keywords) ? 'Georgia,serif' : 'inherit') + '">' + esc(s.name) + '</div>' +
      '<div class="sp-lines"><i></i><i></i></div>' +
      '<div class="sp-actions"><span class="sp-btn" style="background:' + escAttr(p.accent) + ';color:' + escAttr(p.onAccent) + ';border-radius:' + escAttr(btnR) + '">Explore</span>' +
      '<span class="sp-btn" style="border:1px solid ' + escAttr(p.fg) + '55;color:' + escAttr(p.fg) + ';border-radius:' + escAttr(btnR) + '">Details</span></div>' +
      '</div>' +
      '<div class="sp-swatches">' + swatches + '</div></div>';
  }

  /* ---------------- cards: styles ---------------- */
  function styleCard(s) {
    var kw = splitList(s.keywords).slice(0, 4).map(function (k) { return '<span>' + esc(k) + '</span>'; }).join('');
    var dots = (s.colors && s.colors.length ? s.colors : styleFallback(s)).slice(0, 6).map(function (c) {
      return '<i style="background:' + escAttr(c) + '"></i>';
    }).join('');
    return '<button class="card" type="button" data-kind="style" data-id="' + escAttr(s.id) + '">' +
      styleVisualHtml(s, false) +
      '<div class="card-body">' +
      '<div class="card-head"><h3>' + esc(s.name) + '</h3><span class="chip ' + statusClass(s.status) + '">' + esc(statusLabel(s.status)) + '</span></div>' +
      '<div class="kw">' + kw + '</div>' +
      '<div class="foot"><div class="mini-dots">' + dots + '</div><span class="chip">' + esc(s.type) + '</span></div>' +
      '</div></button>';
  }

  /* ---------------- cards: colors ---------------- */
  function palettePreview(c) {
    var light = !isBgDark(c.bg);
    var mutedFg = c.mutedFg || c.fg;
    return '<div class="pp" style="background:' + escAttr(c.bg) + ';color:' + escAttr(c.fg) + '">' +
      '<div class="pp-nav" style="background:' + escAttr(c.card) + ';color:' + escAttr(c.cardFg) + ';border-color:' + escAttr(c.border) + '">' +
      '<span class="pp-logo" style="background:' + escAttr(c.primary) + '"></span><i></i><i></i><i></i><span style="margin-left:auto;background:' + escAttr(c.primary) + ';color:' + escAttr(c.onPrimary) + ';font-weight:650;padding:2px 6px;border-radius:4px;">Start</span></div>' +
      '<div class="pp-body">' +
      '<div class="pp-h" style="color:' + escAttr(c.fg) + '">' + esc(c.type.split(/[\/,(]/)[0].trim().slice(0, 22)) + '</div>' +
      '<div class="pp-sub" style="color:' + escAttr(mutedFg) + '">Aa 配色预览 · Palette Preview</div>' +
      '<div class="pp-btns"><span style="background:' + escAttr(c.primary) + ';color:' + escAttr(c.onPrimary) + ';">主要操作</span>' +
      '<span style="background:' + escAttr(c.secondary) + ';color:' + escAttr(c.onSecondary) + ';">次要操作</span></div>' +
      '</div>' +
      '<div class="pp-card" style="background:' + escAttr(c.card) + ';color:' + escAttr(c.cardFg) + ';border-color:' + escAttr(c.border) + '">' +
      '<span class="pp-accent" style="background:' + escAttr(c.accent) + '"></span>' +
      '<span class="l"><i></i><i></i></span>' +
      '<span class="pp-badge" style="background:' + escAttr(c.accent) + ';color:' + escAttr(c.onAccent) + '">Accent</span>' +
      '</div></div>' +
      '<div class="pp-bar" style="background:' + escAttr(c.bg) + '">' +
      ['primary', 'secondary', 'accent', 'bg', 'fg', 'card', 'muted', 'border', 'destructive', 'ring'].map(function (k) {
        return '<i style="background:' + escAttr(c[k]) + '" title="' + k + ': ' + escAttr(c[k]) + '"></i>';
      }).join('') + '</div>';
  }
  function colorCard(c) {
    var dots = ['primary', 'secondary', 'accent', 'bg', 'fg'].map(function (k) {
      return '<i style="background:' + escAttr(c[k]) + '"></i>';
    }).join('');
    return '<button class="card" type="button" data-kind="color" data-id="' + escAttr(c.no) + '">' +
      palettePreview(c) +
      '<div class="card-body">' +
      '<div class="card-head"><h3>' + esc(c.type) + '</h3><span class="chip">' + esc(c.no) + '</span></div>' +
      '<p class="desc">' + esc(c.notes || '产品配色方案') + '</p>' +
      '<div class="foot"><div class="mini-dots">' + dots + '</div><span class="path">' + esc(c.primary) + ' · ' + esc(c.bg) + '</span></div>' +
      '</div></button>';
  }

  /* ---------------- cards: typography ---------------- */
  function headFamily(t) { return /^serif/i.test(t.category) ? 'serif' : /^mono/i.test(t.category) ? 'mono' : /^script/i.test(t.category) ? 'cursive' : /^display serif/i.test(t.category) ? 'serif' : 'sans'; }
  function bodyFamily(t) { return /mono/i.test(t.body) || /Mono/.test(t.body) ? 'mono' : /serif/i.test(t.category) && /serif/i.test(t.body) ? 'serif' : 'sans'; }
  function familyStack(fam) {
    if (fam === 'serif') return 'Georgia,"Times New Roman","Songti SC",serif';
    if (fam === 'mono') return 'ui-monospace,"SF Mono",Menlo,Consolas,monospace';
    if (fam === 'cursive') return '"Segoe Script","Comic Sans MS",cursive';
    return 'ui-sans-serif,-apple-system,"Segoe UI","Helvetica Neue",Arial,sans-serif';
  }
  function typoVisualHtml(t, big) {
    var hf = familyStack(headFamily(t)), bf = familyStack(bodyFamily(t));
    return '<div class="tp' + (big ? ' big' : '') + '">' +
      '<span class="tp-meta">' + esc(t.category) + '</span>' +
      '<div class="tp-h" style="font-family:' + escAttr(hf) + '">' + esc(t.heading) + '</div>' +
      '<div class="tp-h" style="font-family:' + escAttr(hf) + ';opacity:.55">Aa 设计 · Design</div>' +
      '<div class="tp-b" style="font-family:' + escAttr(bf) + '">' + esc(t.body) + ' — The quick brown fox jumps over the lazy dog. 清晰易读的正文字体搭配。</div>' +
      '</div>';
  }
  function typoCard(t) {
    var mood = splitList(t.mood).slice(0, 3).map(function (k) { return '<span>' + esc(k) + '</span>'; }).join('');
    return '<button class="card" type="button" data-kind="typo" data-id="' + escAttr(t.no) + '">' +
      typoVisualHtml(t, false) +
      '<div class="card-body">' +
      '<div class="card-head"><h3>' + esc(t.name) + '</h3><span class="chip">' + esc(t.category) + '</span></div>' +
      '<div class="kw">' + mood + '</div>' +
      '<div class="foot"><span class="path">' + esc(t.heading) + ' / ' + esc(t.body) + '</span><span class="more">详情 →</span></div>' +
      '</div></button>';
  }

  /* ---------------- cards: examples ---------------- */
  function exampleCard(e, idx) {
    var tags = e.tags.map(function (x) { return '<span class="chip">' + esc(x) + '</span>'; }).join('');
    return '<button class="ex-card" type="button" data-kind="example" data-id="' + idx + '">' +
      '<div class="ex-thumb"><iframe data-src="' + escAttr(e.path) + '" title="' + escAttr(e.title) + '" scrolling="no" tabindex="-1"></iframe><span class="ex-hint">点击查看完整示例 ↗</span></div>' +
      '<div class="ex-meta"><h3><span>' + esc(e.title) + '</span><span class="more">打开预览 →</span></h3>' +
      '<p class="desc" style="min-height:0;-webkit-line-clamp:1">' + esc(e.desc) + '</p>' +
      '<div class="ex-tags">' + tags + '<span class="path" style="margin-left:auto">' + esc(e.path) + '</span></div></div></button>';
  }

  /* ---------------- render tabs & filters ---------------- */
  function countBy(arr, fn) {
    var m = {};
    arr.forEach(function (x) { var k = fn(x); m[k] = (m[k] || 0) + 1; });
    return m;
  }

  function renderFilters() {
    var html = '';
    if (state.tab === 'styles') {
      var sc = countBy(STYLES, function (s) { return s.status; });
      var pills = [['all', '全部', STYLES.length], ['active', '启用', sc.active || 0], ['supplemental', '补充', sc.supplemental || 0], ['deprecated', '已弃用', sc.deprecated || 0]];
      html += pills.map(function (p) {
        return '<button class="pill' + (state.status === p[0] ? ' active' : '') + '" data-f="status" data-v="' + p[0] + '">' + p[1] + ' <em>' + p[2] + '</em></button>';
      }).join('');
      var tc = countBy(STYLES, function (s) { return s.type; });
      html += '<span style="width:1px;height:18px;background:var(--line2);margin:0 2px;"></span>';
      html += '<button class="pill' + (state.stype === 'all' ? ' active' : '') + '" data-f="stype" data-v="all">全部类型</button>';
      Object.keys(tc).forEach(function (k) {
        html += '<button class="pill' + (state.stype === k ? ' active' : '') + '" data-f="stype" data-v="' + escAttr(k) + '">' + esc(k) + ' <em>' + tc[k] + '</em></button>';
      });
    } else if (state.tab === 'colors') {
      var hc = countBy(COLORS, function (c) { return hueGroup(c.primary); });
      var hues = [['all', '全部色系', COLORS.length], ['blue', '蓝', hc.blue || 0], ['purple', '紫', hc.purple || 0], ['green', '绿', hc.green || 0], ['warm', '暖色', hc.warm || 0], ['neutral', '中性', hc.neutral || 0]];
      html += hues.filter(function (x) { return x[0] === 'all' || x[2] > 0; }).map(function (p) {
        return '<button class="pill' + (state.hue === p[0] ? ' active' : '') + '" data-f="hue" data-v="' + p[0] + '">' + p[1] + ' <em>' + p[2] + '</em></button>';
      }).join('');
    } else if (state.tab === 'typography') {
      var cats = [['all', '全部分类', TYPO.length], ['sans', 'Sans + Sans', 0], ['serif', 'Serif + Sans', 0], ['display', 'Display + Sans', 0], ['other', '其他组合', 0]];
      TYPO.forEach(function (t) {
        if (/^Sans \+ Sans$/.test(t.category)) cats[1][2]++;
        else if (/^Serif \+ Sans$/.test(t.category)) cats[2][2]++;
        else if (/^Display \+ /.test(t.category)) cats[3][2]++;
        else cats[4][2]++;
      });
      html += cats.map(function (p) {
        return '<button class="pill' + (state.tcat === p[0] ? ' active' : '') + '" data-f="tcat" data-v="' + p[0] + '">' + p[1] + ' <em>' + p[2] + '</em></button>';
      }).join('');
    } else {
      html += '<span style="font-size:11.5px;color:var(--muted)">项目内置示例页（' + EXAMPLES.length + '）· 点击卡片内嵌查看</span>';
    }
    filtersEl.innerHTML = html;
  }

  function fitExThumbs() {
    var thumbs = gridEl.querySelectorAll('.ex-thumb');
    for (var i = 0; i < thumbs.length; i++) {
      var t = thumbs[i], f = t.querySelector('iframe');
      if (f) f.style.transform = 'scale(' + ((t.clientWidth || 500) / 1280) + ')';
    }
  }
  function lazyExThumbs() {
    if (io) io.disconnect();
    var frames = gridEl.querySelectorAll('.ex-thumb iframe[data-src]');
    if (!frames.length) return;
    Array.prototype.forEach.call(frames, function (f) { if (!f.src) f.src = f.getAttribute('data-src'); });
    fitExThumbs();
  }

  function render() {
    document.getElementById('cntStyles').textContent = STYLES.length;
    document.getElementById('cntColors').textContent = COLORS.length;
    document.getElementById('cntTypography').textContent = TYPO.length;
    document.getElementById('cntExamples').textContent = EXAMPLES.length;
    Array.prototype.forEach.call(tabsEl.querySelectorAll('.tab'), function (t) {
      t.classList.toggle('active', t.getAttribute('data-tab') === state.tab);
    });
    qInput.placeholder = { styles: '搜索风格、关键词、配色…', colors: '搜索产品类型、颜色值、说明…', typography: '搜索字体、风格关键词…', examples: '搜索示例页…' }[state.tab];
    renderFilters();
    currentList = currentData();
    countEl.innerHTML = '显示 <b>' + currentList.length + '</b> / ' + ({ styles: STYLES.length, colors: COLORS.length, typography: TYPO.length, examples: EXAMPLES.length }[state.tab]);
    if (!currentList.length) {
      gridEl.innerHTML = '';
      emptyEl.classList.add('show');
      return;
    }
    emptyEl.classList.remove('show');
    if (state.tab === 'styles') {
      gridEl.className = 'grid';
      gridEl.innerHTML = currentList.map(styleCard).join('');
    } else if (state.tab === 'colors') {
      gridEl.className = 'grid';
      gridEl.innerHTML = currentList.map(colorCard).join('');
    } else if (state.tab === 'typography') {
      gridEl.className = 'grid';
      gridEl.innerHTML = currentList.map(typoCard).join('');
    } else {
      gridEl.className = 'ex-grid';
      gridEl.innerHTML = currentList.map(exampleCard).join('');
      lazyExThumbs();
    }
    gridEl.scrollTop = 0;
  }

  /* ---------------- modal detail builders ---------------- */
  function modalShell(kicker, title, sub, badgesHtml, linksHtml, bodyHtml) {
    return '<div class="modal-close-float"><button class="icon-btn close" type="button" data-act="close" aria-label="关闭">✕</button></div>' +
      '<div class="modal-body">' +
      '<div class="m-head"><div><div class="m-kicker">' + kicker + '</div><h2>' + title + '</h2>' +
      (sub ? '<p class="m-sub">' + sub + '</p>' : '') +
      '<div class="m-badges">' + badgesHtml + '</div></div>' +
      '<div class="m-links">' + linksHtml + '</div></div>' + bodyHtml + '</div>';
  }
  function mSec(title, small, inner) {
    return '<section class="m-sec"><h3>' + title + (small ? '<small>' + small + '</small>' : '') + '</h3>' + inner + '</section>';
  }
  function kvHtml(pairs) {
    return '<div class="kv">' + pairs.map(function (p) { return '<div><b>' + esc(p[0]) + '</b><span>' + esc(p[1] || '—') + '</span></div>'; }).join('') + '</div>';
  }
  function codeBox(text, dark) {
    if (!text) return '<p class="m-text">—</p>';
    var id = 'c' + Math.random().toString(36).slice(2, 8);
    return '<div class="code-wrap"><pre class="code-box" id="' + id + '">' + esc(text) + '</pre><button class="copy-btn" type="button" data-copy-el="' + id + '">复制</button></div>';
  }

  function styleModalHtml(s) {
    var p = stylePalette(s);
    var swatches = p.all.map(function (c, i) {
      return '<button class="swatch" type="button" data-copy="' + escAttr(c) + '"><i style="background:' + escAttr(c) + '"></i><b>色值 ' + (i + 1) + '</b><code>' + esc(c) + '</code></button>';
    }).join('');
    var bad = '<span class="chip ' + statusClass(s.status) + '">' + esc(statusLabel(s.status)) + '</span>' +
      '<span class="chip">' + esc(s.type) + '</span>' +
      (s.era ? '<span class="chip">' + esc(s.era) + '</span>' : '') +
      '<span class="chip">复杂度 ' + esc(s.complexity || '—') + '</span>' +
      '<span class="chip">浅色 ' + esc(s.light || '—') + '</span>' +
      '<span class="chip">深色 ' + esc(s.dark || '—') + '</span>';
    var links = '<button class="btn-link solid" type="button" data-nav="1">下一个 →</button>';
    var body = '';
    if (s.keywords) body += mSec('关键词', 'Keywords', '<div class="kw" style="max-height:none;gap:5px">' + splitList(s.keywords).map(function (k) { return '<span>' + esc(k) + '</span>'; }).join('') + '</div>');
    var pal = '<p class="m-text" style="margin-bottom:10px"><b>主色：</b>' + esc(s.primary || '—') + '<br><b>辅助色：</b>' + esc(s.secondary || '—') + '</p>';
    if (p.all.length) pal += '<div class="swatch-grid">' + swatches + '</div>';
    body += mSec('配色', 'Colors · ' + p.all.length + ' 个提取色值 · 点击复制', pal);
    body += mSec('动效与视觉特征', 'Effects & Animation', '<p class="m-text">' + esc(s.effects || '—') + '</p>');
    body += mSec('适用与避免', 'Best For / Do Not Use For',
      '<div class="m-grid2"><div class="m-box good"><h4>✓ 适合</h4><p>' + esc(s.bestFor || '—') + '</p></div>' +
      '<div class="m-box danger"><h4>✕ 避免</h4><p>' + esc(s.notFor || '—') + '</p></div></div>');
    if (s.prompt) body += mSec('AI Prompt 关键词', '复制给 AI 使用', codeBox(s.prompt));
    if (s.css) body += mSec('CSS / 技术关键词', 'Technical Keywords', codeBox(s.css));
    if (s.vars) body += mSec('设计系统变量', 'Design System Variables', codeBox(s.vars));
    if (s.checklist) body += mSec('实施清单', 'Implementation Checklist', '<p class="m-text" style="white-space:pre-wrap">' + esc(s.checklist) + '</p>');
    body += mSec('属性', 'Meta', kvHtml([
      ['Style ID', s.id], ['类型 Type', s.type], ['状态 Status', statusLabel(s.status)], ['年代 Era', s.era],
      ['性能 Performance', s.performance], ['无障碍 Accessibility', s.accessibility],
      ['移动端 Mobile-Friendly', s.mobile], ['转化 Conversion-Focused', s.conversion],
      ['框架兼容', s.framework], ['首选模式', s.preferred], ['RTL 支持', s.rtl], ['别名 Aliases', s.aliases]
    ]));
    return modalShell('UI Style · ' + esc(s.id), esc(s.name), '', bad, links,
      mSec('风格预览', 'Live Preview', styleVisualHtml(s, true)) + body);
  }

  function colorModalHtml(c) {
    var keys = [
      ['primary', 'Primary 主色'], ['onPrimary', 'On Primary 主色前景'], ['secondary', 'Secondary 辅色'], ['onSecondary', 'On Secondary 辅色前景'],
      ['accent', 'Accent 强调色'], ['onAccent', 'On Accent 强调色前景'], ['bg', 'Background 背景'], ['fg', 'Foreground 前景文字'],
      ['card', 'Card 卡片'], ['cardFg', 'Card Foreground 卡片文字'], ['muted', 'Muted 弱化背景'], ['mutedFg', 'Muted Foreground 弱化文字'],
      ['border', 'Border 边框'], ['destructive', 'Destructive 危险操作'], ['onDestructive', 'On Destructive 危险前景'], ['ring', 'Ring 聚焦环']
    ];
    var sw = keys.map(function (k) {
      var v = c[k[0]] || '—';
      return '<button class="swatch" type="button" data-copy="' + escAttr(v) + '"><i style="background:' + escAttr(v) + '"></i><b>' + esc(k[1]) + '</b><code>' + esc(v) + '</code></button>';
    }).join('');
    var body = mSec('配色预览', 'Palette Preview', palettePreview(c));
    body += mSec('完整色板', '16 个语义色 Token · 点击复制', '<div class="swatch-grid">' + sw + '</div>');
    if (c.notes) body += mSec('说明', 'Notes', '<p class="m-text">' + esc(c.notes) + '</p>');
    body += mSec('CSS 变量建议', 'CSS Variables', codeBox(':root {\n  --background: ' + c.bg + ';\n  --foreground: ' + c.fg + ';\n  --card: ' + c.card + ';\n  --card-foreground: ' + c.cardFg + ';\n  --primary: ' + c.primary + ';\n  --primary-foreground: ' + c.onPrimary + ';\n  --secondary: ' + c.secondary + ';\n  --accent: ' + c.accent + ';\n  --muted: ' + c.muted + ';\n  --muted-foreground: ' + c.mutedFg + ';\n  --border: ' + c.border + ';\n  --destructive: ' + c.destructive + ';\n  --ring: ' + c.ring + ';\n}'));
    return modalShell('Palette · No.' + esc(c.no), esc(c.type), '产品配色方案 · 主要色相：' + hueGroup(c.primary),
      '<span class="chip">' + esc(c.primary) + '</span><span class="chip">' + esc(c.bg) + '</span>',
      '<button class="btn-link solid" type="button" data-nav="1">下一个 →</button>', body);
  }

  function typoModalHtml(t) {
    var hf = familyStack(headFamily(t)), bf = familyStack(bodyFamily(t));
    var body = mSec('字体样张', 'Type Specimen', typoVisualHtml(t, true));
    body += mSec('细节样张', 'Long-form Sample',
      '<div style="border:1px solid var(--line);border-radius:12px;padding:18px 20px;background:#fcfcfa">' +
      '<div style="font-family:' + escAttr(hf) + ';font-size:26px;font-weight:700;line-height:1.2;margin-bottom:8px">The quick brown fox jumps over the lazy dog</div>' +
      '<div style="font-family:' + escAttr(bf) + ';font-size:13.5px;line-height:1.75;color:var(--ink2)">设计不仅是外观与感觉，更是功能与体验的融合。' + esc(t.name) + ' 适合用于：' + esc(t.bestFor || '各类界面与品牌设计') + '。0123456789 — ABCDEFGHIJKLMNOPQRSTUVWXYZ</div></div>');
    body += mSec('Google Fonts', 'Link', '<p class="m-text"><a href="' + escAttr(t.url) + '" target="_blank" rel="noopener" style="color:#4f46e5;word-break:break-all">' + esc(t.url || '—') + ' ↗</a></p>');
    if (t.cssImport) body += mSec('CSS Import', '直接复制到样式表', codeBox(t.cssImport));
    if (t.tailwind) body += mSec('Tailwind Config', 'tailwind.config.js', codeBox(t.tailwind));
    body += mSec('属性', 'Meta', kvHtml([
      ['配对名称', t.name], ['分类', t.category], ['标题字体', t.heading], ['正文字体', t.body],
      ['气质关键词', t.mood], ['适用场景', t.bestFor], ['备注', t.notes]
    ]));
    return modalShell('Typography · No.' + esc(t.no), esc(t.name), esc(t.mood || ''),
      '<span class="chip">' + esc(t.category) + '</span><span class="chip">' + esc(t.heading) + '</span><span class="chip">' + esc(t.body) + '</span>',
      '<button class="btn-link solid" type="button" data-nav="1">下一个 →</button>', body);
  }

  function exampleModalOpener(e) {
    modalBox.className = 'modal iframe-modal';
    modalBox.innerHTML = '<div class="modal-toolbar"><div class="m-counter">' + esc(e.title) + ' · ' + esc(e.path) + '</div>' +
      '<div class="m-actions">' +
      '<a class="btn-link" href="' + escAttr(e.path) + '" target="_blank" rel="noopener" style="padding:5px 10px;font-size:11.5px">新窗口打开 ↗</a>' +
      '<button class="icon-btn" type="button" data-nav="-1" title="上一个">←</button>' +
      '<button class="icon-btn" type="button" data-nav="1" title="下一个">→</button>' +
      '<button class="icon-btn close" type="button" data-act="close" title="关闭">✕</button>' +
      '</div></div>' +
      '<div class="m-viewer"><iframe src="' + escAttr(e.path) + '" title="' + escAttr(e.title) + '"></iframe></div>';
  }

  /* ---------------- modal control ---------------- */
  function openModal(index) {
    if (!currentList.length) return;
    currentIndex = (index + currentList.length) % currentList.length;
    var item = currentList[currentIndex];
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('modal-open');
    modal.scrollTop = 0;
    if (state.tab === 'examples') {
      exampleModalOpener(item);
    } else {
      modalBox.className = 'modal';
      if (state.tab === 'styles') {
        modalBox.innerHTML = styleModalHtml(item);
        var mc = document.createElement('div');
        // prepend counter into modal body header is optional; add small floating counter
        modalBox.querySelector('.m-kicker').textContent += '  ·  ' + (currentIndex + 1) + ' / ' + currentList.length;
      } else if (state.tab === 'colors') {
        modalBox.innerHTML = colorModalHtml(item);
        modalBox.querySelector('.m-kicker').textContent += '  ·  ' + (currentIndex + 1) + ' / ' + currentList.length;
      } else {
        modalBox.innerHTML = typoModalHtml(item);
        modalBox.querySelector('.m-kicker').textContent += '  ·  ' + (currentIndex + 1) + ' / ' + currentList.length;
      }
      modalBox.scrollTop = 0;
    }
  }
  function closeModal() {
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('modal-open');
    var vf = modalBox.querySelector('.m-viewer iframe');
    currentIndex = -1;
  }
  function stepModal(delta) {
    if (currentIndex < 0 || !currentList.length) return;
    openModal(currentIndex + delta);
  }

  /* ---------------- events ---------------- */
  tabsEl.addEventListener('click', function (ev) {
    var btn = ev.target.closest('.tab');
    if (!btn) return;
    var tab = btn.getAttribute('data-tab');
    if (tab === state.tab) return;
    state.tab = tab;
    state.q = ''; qInput.value = '';
    if (tab === 'styles') { state.status = 'all'; state.stype = 'all'; }
    if (tab === 'colors') state.hue = 'all';
    if (tab === 'typography') state.tcat = 'all';
    try { history.replaceState(null, '', '#' + tab); } catch (e) { }
    render();
  });

  filtersEl.addEventListener('click', function (ev) {
    var p = ev.target.closest('.pill');
    if (!p) return;
    var f = p.getAttribute('data-f'), v = p.getAttribute('data-v');
    state[f] = v;
    render();
  });

  var qT = null;
  qInput.addEventListener('input', function () {
    clearTimeout(qT);
    qT = setTimeout(function () { state.q = qInput.value; render(); }, 110);
  });

  gridEl.addEventListener('click', function (ev) {
    var card = ev.target.closest('[data-kind]');
    if (!card) return;
    var kind = card.getAttribute('data-kind'), id = card.getAttribute('data-id');
    var idx = -1;
    for (var i = 0; i < currentList.length; i++) {
      var it = currentList[i];
      if (kind === 'style' && it.id === id) { idx = i; break; }
      if (kind === 'color' && String(it.no) === String(id)) { idx = i; break; }
      if (kind === 'typo' && String(it.no) === String(id)) { idx = i; break; }
      if (kind === 'example' && String(i) === String(id)) { idx = i; break; }
    }
    if (idx >= 0) openModal(idx);
  });

  modal.addEventListener('click', function (ev) {
    if (ev.target === modal) { closeModal(); return; }
    if (ev.target.closest('[data-act="close"]')) { closeModal(); return; }
    var nav = ev.target.closest('[data-nav]');
    if (nav) { stepModal(parseInt(nav.getAttribute('data-nav'), 10)); return; }
    var copyEl = ev.target.closest('[data-copy-el]');
    if (copyEl) { var el = document.getElementById(copyEl.getAttribute('data-copy-el')); if (el) copyText(el.textContent); return; }
    var cp = ev.target.closest('[data-copy]');
    if (cp) copyText(cp.getAttribute('data-copy'));
  });

  document.addEventListener('keydown', function (ev) {
    var open = modal.classList.contains('open');
    var tag = (document.activeElement || {}).tagName || '';
    var typing = tag === 'INPUT' || tag === 'TEXTAREA';
    if (ev.key === 'Escape') {
      if (open) closeModal();
      else if (document.activeElement === qInput) qInput.blur();
      return;
    }
    if (open) {
      if (ev.key === 'ArrowRight') { stepModal(1); return; }
      if (ev.key === 'ArrowLeft') { stepModal(-1); return; }
    }
    if (!typing && ev.key === '/') { ev.preventDefault(); qInput.focus(); }
  });

  var rzT = null;
  window.addEventListener('resize', function () {
    clearTimeout(rzT);
    rzT = setTimeout(function () { if (state.tab === 'examples') fitExThumbs(); }, 120);
  });

  /* ---------------- boot ---------------- */
  var hash = (location.hash || '').slice(1);
  if (['styles', 'colors', 'typography', 'examples'].indexOf(hash) >= 0) state.tab = hash;
  render();
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
