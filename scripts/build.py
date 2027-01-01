#!/usr/bin/env python3
"""Build README and DawnUI index pages from resources.json and data/dawnui.json."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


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


def link(label: str, url: str | None) -> str:
    if not url:
        return ""
    return f"[{label}]({url})"


def resource_links(res: dict) -> str:
    parts = []
    if res.get("repo"):
        parts.append(link("上游", res["repo"]))
    if res.get("mirror"):
        parts.append(link("镜像", res["mirror"]))
    if res.get("homepage"):
        parts.append(link("在线", res["homepage"]))
    return " · ".join(parts) or "—"


def license_text(res: dict) -> str:
    lic = res.get("license") or "未标注"
    note = res.get("license_note")
    return f"{lic}<br><small>{note}</small>" if note else lic


def build_readme(data: dict, dawnui: dict | None) -> str:
    lines = [
        "# 公开资源索引",
        "",
        f"> {data.get('description', '')}",
        "",
        f"- 最后刷新：**{data.get('updated_at') or '尚未刷新'}**",
        f"- 资源数：**{len(data.get('resources', []))}** · 分类数：**{len(data.get('categories', []))}**",
        "- 机器可读索引：[resources.json](resources.json)",
    ]
    if dawnui:
        reg = dawnui["registry"]
        lines.append(
            f"- DawnUI 专题：[详细索引](dawnui/README.md) · [全部 {len(reg.get('components', []))} 个组件](dawnui/components.md)"
        )
    lines.extend(["", "## 分类索引", ""])

    resources = data.get("resources", [])
    for cat in data.get("categories", []):
        items = [r for r in resources if r.get("category") == cat["id"]]
        lines.extend(
            [
                f"### {cat['name']}（{len(items)}）",
                "",
                cat.get("description", ""),
                "",
                "| 资源 | 说明 | 链接 | 许可 | ★ | 最近更新 |",
                "|---|---|---|---|---:|---|",
            ]
        )
        for res in items:
            gh = res.get("github") or {}
            stars = fmt_num(gh.get("stars")) if gh.get("stars") is not None else "—"
            pushed = date_part(gh.get("pushed_at")) if gh.get("pushed_at") else (res.get("verified_at") or "—")
            lines.append(
                "| **{name}** | {desc} | {links} | {lic} | {stars} | {pushed} |".format(
                    name=cell(res.get("name")),
                    desc=cell(res.get("description")),
                    links=resource_links(res),
                    lic=license_text(res),
                    stars=stars,
                    pushed=pushed,
                )
            )
        lines.append("")

    if dawnui:
        reg = dawnui["registry"]
        collections = reg.get("collections", [])
        examples = reg.get("examples", [])
        apps = [e for e in examples if e.get("kind") == "apps"]
        creative = [e for e in examples if e.get("kind") == "creative"]
        interactions = {"hands": 0, "auto": 0}
        for c in reg.get("components", []):
            interactions[c.get("interaction", "auto")] = interactions.get(c.get("interaction", "auto"), 0) + 1
        lines.extend(
            [
                "## DawnUI 专题索引",
                "",
                f"DawnUI 当前快照包含 **{len(reg.get('components', []))} 个组件**、"
                f"**{len(collections)} 个合集**、**{len(apps)} 个应用界面**、**{len(creative)} 个创意网站**；"
                f"其中可操作 {interactions.get('hands', 0)} 个、自动演示 {interactions.get('auto', 0)} 个。",
                "",
                "- [DawnUI 详细索引（合集 / 应用 / 许可）](dawnui/README.md)",
                "- [全部组件清单（按合集分组）](dawnui/components.md)",
                "- [DawnUI 机器可读索引](data/dawnui.json)",
                "- [GitHub 源码镜像](https://github.com/znkucn/dawnui) · [上游仓库](https://github.com/csuyincs-creator/dawnui) · [在线站点](https://dawnui.csuyincs.dpdns.org/)",
                "",
            ]
        )

    lines.extend(
        [
            "## 维护方式",
            "",
            "- 索引源数据：`resources.json`；DawnUI 的组件索引由 `scripts/update.py` 从上游/镜像的 `registry/index.json` 自动生成。",
            "- 自动更新：GitHub Actions 每天 UTC 04:23（北京时间 12:23）运行 `scripts/update.py`，刷新 GitHub 元数据与 DawnUI 组件索引；也支持在 Actions 页手动触发。",
            "- DawnUI 源码同步：`znkucn/dawnui` 的 `Sync upstream` 工作流每天 UTC 04:05（北京时间 12:05）调用 `merge-upstream`，把上游更新合并进 fork；随后 12:23 的索引任务刷新组件清单。",
            "- 新增资源：在 `resources.json` 的 `resources` 数组加入条目并推送；下一次运行会自动补齐仓库星标、最近提交与许可信息。",
            "- 许可提醒：本仓库只做索引，不复制第三方源码；各资源适用各自许可（尤其 `loong-model`、`cad-to-3d` 有非商用限制，`CrossDesk` 为 GPL-3.0）。",
            "",
        ]
    )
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
        "> 本页由 `scripts/update.py` 自动生成；源码镜像保存在 [znkucn/dawnui](https://github.com/znkucn/dawnui)，每天北京时间 12:05 自动合并上游更新，不占用本地空间。",
        "",
        f"- 索引刷新：{dawnui.get('fetched_at') or '—'}",
        f"- 上游仓库：[csuyincs-creator/dawnui](https://github.com/csuyincs-creator/dawnui)",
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


def anchor_for_collection(col: dict) -> str:
    raw = f"{col.get('number', '')} {col.get('zh', '')} {col.get('en', '')}".strip().lower()
    raw = re.sub(r"[^\w\u4e00-\u9fff\- ]+", "", raw)
    return re.sub(r"\s+", "-", raw).strip("-") or "section"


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
    (ROOT / "README.md").write_text(build_readme(data, dawnui), encoding="utf-8")
    dawnui_dir = ROOT / "dawnui"
    dawnui_dir.mkdir(exist_ok=True)
    if dawnui:
        dawn_res = next((r for r in data.get("resources", []) if r.get("id") == "dawnui"), {})
        (dawnui_dir / "README.md").write_text(build_dawnui_readme(dawnui, dawn_res), encoding="utf-8")
        (dawnui_dir / "components.md").write_text(build_components(dawnui, dawn_res), encoding="utf-8")
    print("built README.md" + (" + dawnui pages" if dawnui else ""))


if __name__ == "__main__":
    build_all()
