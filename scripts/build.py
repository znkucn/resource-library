#!/usr/bin/env python3
"""Build the public collection catalog pages and DawnUI index pages."""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCE_LABELS = {
    "github": "GitHub 项目",
    "douyin_note": "抖音视频总结笔记",
    "official_site": "官方网站",
    "article": "文章 / 网页",
    "other": "其他来源",
}

SYNC_LABELS = {
    "mirror": "镜像同步",
    "tracked": "跟踪更新",
    "none": "静态收藏",
}

SUB_CATEGORY_ORDER = {
    "software": [
        "AI 与开发",
        "远程与传输",
        "系统与效率",
        "影音与媒体",
        "知识与创作",
    ],
}


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def cell(value) -> str:
    if value is None:
        return "—"
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def fmt_num(n) -> str:
    if not isinstance(n, (int, float)):
        return "—"
    if n >= 10000:
        return f"{n / 10000:.1f}万".replace(".0万", "万")
    if n >= 1000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    return str(int(n))


def date_part(value) -> str:
    if not value:
        return "—"
    return str(value)[:10]


def format_updated(value) -> str:
    if not value:
        return "尚未刷新"
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone(timedelta(hours=8)))
        dt = dt.astimezone(timezone(timedelta(hours=8)))
        return dt.strftime("%Y-%m-%d %H:%M") + "（北京时间）"
    except ValueError:
        return str(value)


def link(label: str, url: str | None) -> str:
    if not url:
        return ""
    return f"[{label}]({url})"


def get_links(res: dict) -> dict:
    links = res.get("links")
    if isinstance(links, dict):
        return links
    # Backward compatibility for older resources.json data.
    old = {}
    if res.get("homepage"):
        old["homepage"] = res["homepage"]
    if res.get("repo"):
        old["upstream"] = res["repo"]
    if res.get("mirror"):
        old["mirrors"] = [{"url": res["mirror"], "type": "git-fork"}]
    return old


def mirrors_text(res: dict) -> str:
    links = get_links(res)
    parts = []
    for item in links.get("mirrors") or []:
        if isinstance(item, str):
            parts.append(link("备用源", item))
        elif isinstance(item, dict) and item.get("url"):
            note = item.get("note")
            label = "镜像" + (f"（{note}）" if note else "")
            parts.append(link(label, item["url"]))
    return " · ".join(p for p in parts if p)


def resource_links(res: dict) -> str:
    links = get_links(res)
    parts = []
    if links.get("homepage"):
        parts.append(link("官网", links["homepage"]))
    if links.get("upstream"):
        parts.append(link("项目地址", links["upstream"]))
    if links.get("releases"):
        parts.append(link("版本下载", links["releases"]))
    if links.get("download"):
        parts.append(link("下载地址", links["download"]))
    if links.get("original"):
        parts.append(link("原始来源", links["original"]))
    if links.get("note"):
        parts.append(link("笔记", links["note"]))
    mirrors = mirrors_text(res)
    if mirrors:
        parts.append(mirrors)
    return " · ".join(p for p in parts if p) or "—"


def license_text(res: dict) -> str:
    return res.get("license") or "未标注"


def upstream_update(res: dict) -> str:
    gh = res.get("github") or {}
    release = gh.get("latest_release") or {}
    dates = []
    if gh.get("pushed_at"):
        dates.append(date_part(gh["pushed_at"]))
    if release.get("published_at"):
        dates.append(date_part(release["published_at"]))
    return max(dates) if dates else "—"


def anchor(text: str | None) -> str:
    raw = (text or "").strip().lower()
    raw = re.sub(r"[^\w\u4e00-\u9fff\- ]+", "", raw)
    return re.sub(r"\s+", "-", raw).strip("-") or "item"


def subcategories(items: list[dict], section_id: str | None = None):
    groups = {}
    for res in items:
        key = res.get("subcategory") or "未分类"
        groups.setdefault(key, []).append(res)

    order = SUB_CATEGORY_ORDER.get(section_id or "")
    if not order:
        return groups.items()

    ordered = []
    used = set()
    for key in order:
        if key in groups:
            ordered.append((key, groups[key]))
            used.add(key)
    ordered.extend((key, group) for key, group in groups.items() if key not in used)
    return ordered


def primary_source_link(res: dict) -> str:
    links = get_links(res)
    if links.get("homepage"):
        return link("官网", links["homepage"])
    if links.get("upstream"):
        return link("项目地址", links["upstream"])
    if links.get("original"):
        return link("原始来源", links["original"])
    if links.get("releases"):
        return link("版本下载", links["releases"])
    if links.get("download"):
        return link("下载地址", links["download"])
    if links.get("note"):
        return link("笔记", links["note"])
    return "—"


def resource_table(items: list[dict]) -> list[str]:
    lines = [
        "| 资源名称 | 更新时间 | 许可类型 | 资源介绍 | 原始来源 |",
        "|---|---|---|---|---|",
    ]
    for res in items:
        purpose = res.get("purpose") or res.get("description") or "—"
        lines.append(
            "| **{name}** | {updated} | {lic} | {purpose} | {source} |".format(
                name=cell(res.get("name")),
                updated=date_part(res.get("updated_at")),
                lic=license_text(res),
                purpose=cell(purpose),
                source=primary_source_link(res),
            )
        )
    return lines


def section_summary(data: dict) -> list[str]:
    resources = data.get("resources", [])
    lines = [
        "| 栏目 | 内容 | 条目数 | 详细页 |",
        "|---|---|---:|---|",
    ]
    for section in data.get("sections", []):
        items = [r for r in resources if r.get("section") == section["id"]]
        lines.append(
            f"| **{cell(section['name'])}** | {cell(section.get('description'))} | {len(items)} | "
            f"[查看](catalog/{section['id']}.md) |"
        )
    return lines


def build_readme(data: dict) -> str:
    resources = data.get("resources", [])
    section_names = "、".join(s.get("name", "") for s in data.get("sections", []))
    lines = ["# 资源收藏库", ""]
    description = str(data.get("description") or "").strip()
    paragraphs = [
        para.strip()
        for para in re.split(r"\n\s*\n", description)
        if para.strip()
    ]
    if paragraphs:
        lines.extend(["## 建库初衷", "", paragraphs[0], ""])
        if len(paragraphs) > 1:
            lines.extend(["## 使用说明及免责提醒", ""])
            for para in paragraphs[1:]:
                lines.extend([para, ""])

    lines.extend(
        [
            "## 目录",
            "",
            f"本库按「{section_names}」四个栏目整理，当前共收录 {len(resources)} 条资源。点击一级分类查看完整列表，或点击二级分组直接跳转到对应位置；完整用途、来源、许可与时间见各分类页及 `resources.json`。",
            "",
            f"- 最近同步时间：**{format_updated(data.get('updated_at'))}**",
            f"- 资源数：**{len(resources)}** · 一级栏目：**{len(data.get('sections', []))}**",
            "- 机器可读总表：[resources.json](resources.json) · 字段说明：[data/schema.json](data/schema.json)",
        ]
    )

    lines.extend(["", "### 分类导航", ""])
    for section in data.get("sections", []):
        items = [r for r in resources if r.get("section") == section["id"]]
        section_url = f"catalog/{section['id']}.md"
        lines.append(
            f"- **[{section['name']}（{len(items)}）]({section_url})**"
        )
        groups = list(subcategories(items, section["id"]))
        if groups:
            for sub, group in groups:
                sub_anchor = anchor(f"{sub}（{len(group)}）")
                lines.append(
                    f"  - [{sub}（{len(group)}）]({section_url}#{sub_anchor})"
                )
        else:
            lines.append("  - 暂无收录")
    lines.append("")
    return "\n".join(lines)


def build_section_page(section: dict, items: list[dict]) -> str:
    lines = [
        f"# {section['name']}",
        "",
        f"> {section.get('description', '')}",
        "",
        "[← 返回总目录](../README.md)",
        "",
        f"共 **{len(items)}** 个资源。",
        "",
    ]
    if section.get("id") == "tutorials":
        lines.extend(
            [
                "- 抖音视频总结笔记：[笔记目录与收录模板](../notes/douyin/README.md)",
                "",
            ]
        )
    if not items:
        lines.extend(["暂无收录；后续按收藏内容补充子分类与条目。", ""])
        return "\n".join(lines)

    lines.extend(["## 资源速览", ""])
    lines.extend(resource_table(items))
    lines.extend(["", "## 详细说明", ""])

    for sub, group in subcategories(items, section.get("id")):
        lines.extend([f"## {sub}（{len(group)}）", ""])
        for res in group:
            gh = res.get("github") or {}
            links = get_links(res)
            source_type = SOURCE_LABELS.get(res.get("source_type"), res.get("source_type") or "—")
            lines.extend(
                [
                    f"### {res.get('name')}",
                    "",
                    f"- **一句话**：{res.get('description') or '—'}",
                    f"- **能做什么 / 干什么用**：{res.get('purpose') or '—'}",
                    f"- **怎么用**：{res.get('how_to_use') or '—'}",
                    f"- **适合场景**：{res.get('suitable_for') or '—'}",
                    f"- **不适合场景**：{res.get('not_suitable_for') or '—'}",
                    f"- **来源类型**：{source_type}",
                ]
            )
            if links.get("homepage"):
                lines.append(f"- **官网 / 首页**：{links['homepage']}")
            if links.get("upstream"):
                lines.append(f"- **来源 / 更新源**：{links['upstream']}")
            if links.get("releases"):
                lines.append(f"- **版本 / 下载入口**：{links['releases']}")
            if links.get("download"):
                lines.append(f"- **下载地址**：{links['download']}")
            if links.get("original"):
                lines.append(f"- **原始来源地址**：{links['original']}")
            if links.get("note"):
                lines.append(f"- **笔记文件**：[{links['note']}](../{links['note']})")
            demo_href = None
            if links.get("demo"):
                demo = links["demo"]
                if demo.startswith(("http://", "https://")):
                    demo_href = demo
                    lines.append(f"- **交互演示**：[打开 Demo]({demo})")
                else:
                    demo_href = f"../{demo}"
                    lines.append(f"- **交互演示**：[打开 Demo](../{demo})")
            if links.get("preview"):
                preview = links["preview"]
                preview_src = preview if preview.startswith(("http://", "https://")) else f"../{preview}"
                image_md = f"![效果预览]({preview_src})"
                if demo_href:
                    image_md = f"[![效果预览]({preview_src})]({demo_href})"
                lines.extend(["", image_md, ""])
            mirrors = mirrors_text(res)
            if mirrors:
                lines.append(f"- **备用 / 镜像源**：{mirrors}")
            release = gh.get("latest_release") or {}
            if release.get("tag_name"):
                pub = date_part(release.get("published_at"))
                assets = release.get("assets") or []
                asset_names = "、".join(a.get("name", "") for a in assets[:6])
                if len(assets) > 6:
                    asset_names += f" 等 {len(assets)} 个文件"
                lines.append(
                    f"- **最新 Release**：`{release.get('tag_name')}`（{pub}）"
                    + (f"，资产：{asset_names}" if asset_names else "")
                )
            lines.append(f"- **许可**：{res.get('license') or '未标注'}")
            if res.get("license_note"):
                lines.append(f"- **许可说明**：{res['license_note']}")
            lines.append(
                "- **时间**：收录 {collected} · 条目更新 {updated} · 上游更新 {upstream} · 最后检查 {checked}".format(
                    collected=date_part(res.get("collected_at")),
                    updated=date_part(res.get("updated_at")),
                    upstream=upstream_update(res),
                    checked=date_part(res.get("last_checked")),
                )
            )
            if res.get("tags"):
                lines.append(f"- **标签**：{'、'.join(res['tags'])}")
            if res.get("id") == "dawnui":
                lines.append("- **组件索引**：[DawnUI 组件与应用索引](../dawnui/README.md)")
            lines.append("")
    return "\n".join(lines)


def build_dawnui_readme(dawnui: dict, res: dict) -> str:
    reg = dawnui["registry"]
    collections = reg.get("collections", [])
    examples = reg.get("examples", [])
    components = reg.get("components", [])
    apps = [e for e in examples if e.get("kind") == "apps"]
    creative = [e for e in examples if e.get("kind") == "creative"]
    preview_base = (res.get("preview_base") or "https://dawnui.csuyincs.dpdns.org").rstrip("/")
    source_base = (res.get("source_base_mirror") or "https://github.com/znkucn/dawnui/blob/main").rstrip("/")
    interactions = {"hands": 0, "auto": 0}
    for c in components:
        interactions[c.get("interaction", "auto")] = interactions.get(c.get("interaction", "auto"), 0) + 1

    lines = [
        "# DawnUI 索引",
        "",
        "> 本页由 `scripts/update.py` 自动生成；源码镜像保存在 [znkucn/dawnui](https://github.com/znkucn/dawnui)，每天北京时间 03:30 自动合并上游更新，不占用本地空间。",
        "",
        "- 返回 [总目录](../README.md) · [设计资源](../catalog/design.md)",
        f"- 索引刷新：{dawnui.get('fetched_at') or '—'}",
        "- 上游仓库：[csuyincs-creator/dawnui](https://github.com/csuyincs-creator/dawnui)",
        "- 在线站点：[dawnui.csuyincs.dpdns.org](https://dawnui.csuyincs.dpdns.org/)",
        "- 全部组件：[components.md](components.md)",
        "- 原始数据：[../data/dawnui.json](../data/dawnui.json)",
        "",
        "## 概览",
        "",
        "| 项目 | 数量 |",
        "|---|---:|",
        f"| 组件 | {len(components)} |",
        f"| 合集 | {len(collections)} |",
        f"| 应用界面 | {len(apps)} |",
        f"| 创意网站 | {len(creative)} |",
        f"| 可操作组件 | {interactions.get('hands', 0)} |",
        f"| 自动演示组件 | {interactions.get('auto', 0)} |",
        "",
        "## 合集",
        "",
        "| 编号 | 中文名 | 英文名 | 组件数 |",
        "|---|---|---|---:|",
    ]
    for col in collections:
        lines.append(
            f"| {cell(col.get('number'))} | {cell(col.get('zh'))} | {cell(col.get('en'))} | {cell(col.get('count'))} |"
        )
    lines.extend(["", "## 应用界面（9）", "", "| 应用 | 英文名 | 在线预览 | 源码 |", "|---|---|---|---|"])
    for e in apps:
        lines.append(
            f"| {cell(e.get('zh'))} | {cell(e.get('en'))} | "
            f"[预览]({preview_base}{e.get('preview', '')}) | [源码]({source_base}{e.get('source', '')}) |"
        )
    lines.extend(["", "## 创意网站（2）", "", "| 名称 | 在线预览 | 源码 |", "|---|---|---|"])
    for e in creative:
        lines.append(
            f"| {cell(e.get('zh'))} | [预览]({preview_base}{e.get('preview', '')}) | "
            f"[源码]({source_base}{e.get('source', '')}) |"
        )
    lines.extend(
        [
            "",
            "## 许可与说明",
            "",
            f"- 上游 LICENSE 标识：**{reg.get('license', '未标注')}**；{reg.get('notice', '')}",
            "- 第三方字体、素材与依赖按各自原许可使用；转载或再分发时请一并核对。",
            "- 注意：上游仓库 `docs/agents.md` 仍残留较早的「商业项目需先获得作者授权」文案，与当前 `LICENSE`/`README` 的 MIT 存在冲突；如用于商业项目，建议向作者确认后再使用。",
            "",
        ]
    )
    return "\n".join(lines)


def build_components(dawnui: dict, res: dict) -> str:
    reg = dawnui["registry"]
    collections = reg.get("collections", [])
    components = reg.get("components", [])
    preview_base = (res.get("preview_base") or "https://dawnui.csuyincs.dpdns.org").rstrip("/")
    source_base = (res.get("source_base_mirror") or "https://github.com/znkucn/dawnui/blob/main").rstrip("/")
    by_col = {}
    for c in components:
        by_col.setdefault(c.get("collection"), []).append(c)
    for items in by_col.values():
        items.sort(key=lambda c: (c.get("number") is None, c.get("number")))

    lines = [
        "# DawnUI 组件清单",
        "",
        f"> 共 **{len(components)}** 个组件，按 {len(collections)} 个合集分组；"
        f"自动生成于 {dawnui.get('fetched_at') or '—'}。返回 [DawnUI 索引](README.md)。",
        "",
        "交互说明：**可操作** = 鼠标/触控可交互；**自动演示** = 自动循环动效。",
        "",
    ]
    for col in collections:
        number = col.get("number")
        items = by_col.get(number, [])
        lines.extend(
            [
                f"## {number} {col.get('zh')} · {col.get('en')}（{len(items)}）",
                "",
                "| # | 组件 | 类型 | 交互 | 说明 | 预览 | 源码 |",
                "|---:|---|---|---|---|---|---|",
            ]
        )
        for c in items:
            interaction = "可操作" if c.get("interaction") == "hands" else "自动演示"
            desc = c.get("description") or {}
            zh_desc = desc.get("zh") if isinstance(desc, dict) else str(desc)
            preview = f"{preview_base}{c.get('preview', '')}"
            source = f"{source_base}{c.get('source', '')}"
            lines.append(
                "| {num} | **{zh}**<br><small>{en}</small> | {typ} | {inter} | {desc} | "
                "[预览]({preview}) | [源码]({source}) |".format(
                    num=cell(c.get("number")),
                    zh=cell(c.get("zh")),
                    en=cell(c.get("en")),
                    typ=cell(c.get("typeName") or c.get("type")),
                    inter=interaction,
                    desc=cell(zh_desc),
                    preview=preview,
                    source=source,
                )
            )
        lines.append("")
    return "\n".join(lines)


def build_all():
    data = load_json(ROOT / "resources.json")
    dawnui_path = ROOT / "data" / "dawnui.json"
    dawnui = load_json(dawnui_path) if dawnui_path.exists() else None
    resources = data.get("resources", [])
    (ROOT / "README.md").write_text(build_readme(data), encoding="utf-8")

    catalog = ROOT / "catalog"
    catalog.mkdir(exist_ok=True)
    for section in data.get("sections", []):
        items = [r for r in resources if r.get("section") == section["id"]]
        (catalog / f"{section['id']}.md").write_text(build_section_page(section, items), encoding="utf-8")

    dawnui_dir = ROOT / "dawnui"
    dawnui_dir.mkdir(exist_ok=True)
    if dawnui:
        dawn_res = next((r for r in resources if r.get("id") == "dawnui"), {})
        (dawnui_dir / "README.md").write_text(build_dawnui_readme(dawnui, dawn_res), encoding="utf-8")
        (dawnui_dir / "components.md").write_text(build_components(dawnui, dawn_res), encoding="utf-8")
    print("built README.md + catalog pages" + (" + dawnui pages" if dawnui else ""))


if __name__ == "__main__":
    build_all()
