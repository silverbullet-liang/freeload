#!/usr/bin/env python3
"""从 data/*.json 的 doc 字段渲染中英双语文档。

每条接口一个目录，GitHub 打开即渲染：
docs/<slug>/README.md    英文（默认）
docs/<slug>/README.zh.md 中文
索引：docs/README.md
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CATS = [
    ("ai", "AI", "Free model APIs"),
    ("pan", "云盘", "Cloud storage"),
    ("server", "服务器", "Hosting"),
    ("api", "API", "Public APIs"),
]


GATE_EN = {
    "免注册": "None",
    "邮箱": "Email",
    "手机号": "Phone number",
    "GitHub": "GitHub account",
    "实名": "ID verification",
    "信用卡": "Credit card",
}
RATING_EN = {
    "夯": "Top pick",
    "顶级": "Excellent",
    "人上人": "Solid",
    "NPC": "Meh",
    "拉完了": "Dead weight",
}


def load(key: str) -> list[dict]:
    p = ROOT / "data" / f"{key}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def tbl(value: str) -> str:
    """表格单元格里的 | 会把列拆坏，转成实体。"""
    return str(value).replace("|", "&#124;")


def table_row(p: dict, lang: str) -> str:
    req = "yes" if p.get("req") else "no"
    desc = tbl(p.get(lang) or p.get("en") or "")
    return f"| `{p['name']}` | {req} | {desc} |"


def render(entry: dict, cat: str, lang: str) -> str:
    d = entry["doc"]
    zh = lang == "zh"
    other = "zh" if not zh else None

    out: list[str] = []
    title = d.get("title_zh" if zh else "title_en") or entry["name"]
    out.append(f"# {title}")
    out.append("")
    summary = d.get("summary_zh" if zh else "summary_en") or ""
    if summary:
        out.append(summary)
        out.append("")

    # 语言切换
    if zh:
        out.append("[English →](README.md)")
    else:
        out.append("[简体中文 →](README.zh.md)")
    out.append("")

    # 一览
    head = "## 一览" if zh else "## At a glance"
    out.append(head)
    out.append("")
    out.append("| 项目 | 值 |" if zh else "| Item | Value |")
    out.append("| :-- | :-- |")
    out.append(f"| {'站点' if zh else 'Site'} | [{entry['name']}]({entry['url']}) |")
    if d.get("endpoint"):
        out.append(f"| {'端点' if zh else 'Endpoint'} | `{tbl(d['endpoint'])}` |")
    if d.get("auth_en") or d.get("auth_zh"):
        out.append(f"| {'鉴权' if zh else 'Auth'} | {tbl(d.get('auth_zh' if zh else 'auth_en') or '—')} |")
    if d.get("free_en") or d.get("free_zh"):
        out.append(f"| {'免费额度' if zh else 'Free tier'} | {tbl(d.get('free_zh' if zh else 'free_en') or '—')} |")
    if entry.get("gate"):
        gate = entry.get("gate") or "—"
        rating = entry.get("rating") or "—"
        if not zh:
            gate = GATE_EN.get(gate, gate)
            rating = RATING_EN.get(rating, rating)
        out.append(f"| {'门槛' if zh else 'Signup gate'} | {gate} |")
    out.append(f"| {'评级' if zh else 'Rating'} | {rating} |")
    out.append("")

    # 快速开始
    if d.get("curl") or d.get("js"):
        out.append("## 快速开始" if zh else "## Quick start")
        out.append("")
        if d.get("curl"):
            out.append("```bash")
            out.append(d["curl"].strip())
            out.append("```")
            out.append("")
        if d.get("js"):
            out.append("```javascript")
            out.append(d["js"].strip())
            out.append("```")
            out.append("")

    # 响应
    if d.get("response"):
        out.append("## 返回" if zh else "## Response")
        out.append("")
        out.append("```" + d.get("response_lang", "json"))
        out.append(d["response"].strip())
        out.append("```")
        out.append("")

    # 参数
    params = d.get("params") or []
    if params:
        out.append("## 参数" if zh else "## Parameters")
        out.append("")
        out.append("| 名称 | 必填 | 说明 |" if zh else "| Name | Required | Description |")
        out.append("| :-- | :--: | :-- |")
        for p in params:
            out.append(table_row(p, lang))
        out.append("")

    # 限额
    limits = d.get(f"limits_{lang}") or d.get("limits_en") or []
    if limits:
        out.append("## 限额" if zh else "## Limits")
        out.append("")
        for s in limits:
            out.append(f"- {s}")
        out.append("")

    # 坑
    notes = d.get(f"notes_{lang}") or d.get("notes_en") or []
    if notes:
        out.append("## 坑" if zh else "## Gotchas")
        out.append("")
        for s in notes:
            out.append(f"- {s}")
        out.append("")

    # 链接
    links = d.get("links") or []
    if links:
        out.append("## 相关" if zh else "## Links")
        out.append("")
        for ln in links:
            out.append(f"- [{ln['label']}]({ln['url']})")
        out.append("")

    out.append("---")
    out.append("")
    out.append(
        f"[← 返回清单](../../README.md) · 最后确认 {entry.get('checked', '—')}"
        if zh
        else f"[← Back to the list](../../README.en.md) · Last checked {entry.get('checked', '—')}"
    )
    out.append("")
    return "\n".join(out)


def index(entries: list[tuple[str, dict]], lang: str) -> str:
    zh = lang == "zh"
    out = ["# 接口文档" if zh else "# API docs", ""]
    out.append(
        "每一条收录的接口都有独立文档：端点、参数、免费额度、限额与实测踩到的坑。英文为默认版本，同目录的 `README.zh.md` 是中文版。"
        if zh
        else "Every listed service has its own doc: endpoint, parameters, free tier, limits, and the traps found during testing. English is the default; each folder also carries a `README.zh.md` in Chinese."
    )
    out.append("")
    for key, name, desc in CATS:
        rows = [e for c, e in entries if c == key and e.get("doc")]
        if not rows:
            continue
        out.append(f"## {name}")
        out.append("")
        for e in rows:
            d = e["doc"]
            t = d.get("title_zh" if zh else "title_en") or e["name"]
            s = d.get("summary_zh" if zh else "summary_en") or ""
            f = f"{d['slug']}/README.zh.md" if zh else f"{d['slug']}/"
            out.append(f"- [{t}]({f}) — {s}" if s else f"- [{t}]({f})")
        out.append("")
    return "\n".join(out)


def main() -> int:
    entries: list[tuple[str, dict]] = []
    for key, _, _ in CATS:
        for e in load(key):
            entries.append((key, e))

    written = 0
    missing: list[str] = []
    for key, e in entries:
        if not e.get("doc"):
            missing.append(f"{key}: {e['name']}")
            continue
        d = DOCS / e["doc"]["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(render(e, key, "en"), encoding="utf-8")
        (d / "README.zh.md").write_text(render(e, key, "zh"), encoding="utf-8")
        written += 2

    (DOCS / "README.md").write_text(index(entries, "en"), encoding="utf-8")
    (DOCS / "README.zh.md").write_text(index(entries, "zh"), encoding="utf-8")

    doc_count = sum(1 for _, e in entries if e.get("doc"))
    print(f"文档 {written} 篇（{doc_count} 条接口 × 2 语言）")
    if missing:
        print(f"缺文档 {len(missing)} 条：")
        for m in missing:
            print("  -", m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
