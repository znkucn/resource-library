#!/usr/bin/env python3
"""Validate catalog data, local links, and protected README structure."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"缺少文件：{path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        fail(f"JSON 格式错误：{path.relative_to(ROOT)}:{exc.lineno}:{exc.colno} {exc.msg}")
    return None


def validate_schema(data: dict) -> None:
    schema = load_json(ROOT / "data" / "schema.json")
    if schema is None or data is None:
        return
    try:
        import jsonschema
    except ImportError:
        print("::warning::未安装 jsonschema，已跳过完整 schema 校验；CI 中会安装并校验。")
        return

    try:
        jsonschema.Draft202012Validator.check_schema(schema)
        validator = jsonschema.Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(data), key=str):
            location = "/".join(str(part) for part in error.absolute_path) or "<root>"
            fail(f"schema 校验失败 [{location}]：{error.message}")
    except Exception as exc:  # noqa: BLE001 - report all validation setup errors as CI failure
        fail(f"schema 校验器异常：{exc}")


def validate_resources(data: dict) -> None:
    if not isinstance(data, dict):
        return
    resources = data.get("resources")
    if not isinstance(resources, list):
        fail("resources.json 必须包含 resources 数组")
        return

    required = ["id", "name", "section", "description", "source_type", "sync", "links", "collected_at"]
    ids: set[str] = set()
    valid_sections = {"software", "design", "tutorials", "knowledge"}

    for index, item in enumerate(resources):
        where = f"resources[{index}]"
        if not isinstance(item, dict):
            fail(f"{where} 必须是对象")
            continue

        resource_id = item.get("id")
        if not resource_id:
            fail(f"{where} 缺少 id")
        elif resource_id in ids:
            fail(f"重复的资源 id：{resource_id}")
        else:
            ids.add(resource_id)

        for field in required:
            if field not in item or item[field] in (None, ""):
                fail(f"{where}（{resource_id or '未命名'}）缺少必填字段：{field}")

        if item.get("section") not in valid_sections:
            fail(f"{where}（{resource_id}）的 section 非法：{item.get('section')!r}")

        links = item.get("links")
        if isinstance(links, dict):
            for link_field in ("note", "demo", "preview"):
                local_path = links.get(link_field)
                if (
                    local_path
                    and not str(local_path).startswith(("http://", "https://"))
                    and not (ROOT / str(local_path)).exists()
                ):
                    fail(f"{resource_id} 的 links.{link_field} 指向不存在的文件：{local_path}")
        elif "links" in item:
            fail(f"{resource_id} 的 links 必须是对象")


def validate_local_markdown_links() -> None:
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    markdown_files = [
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and "__pycache__" not in path.parts
    ]

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        for raw_target in link_pattern.findall(text):
            target = raw_target.strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                fail(f"{path.relative_to(ROOT)} 存在失效本地链接：{target}")


def validate_protected_readme() -> None:
    readme = ROOT / "README.md"
    if not readme.exists():
        fail("缺少 README.md")
        return

    text = readme.read_text(encoding="utf-8")
    headings = [
        "## 建库初衷",
        "## 使用说明及免责提醒",
        "## 目录",
        "### 分类导航",
    ]
    positions = []
    for heading in headings:
        position = text.find(heading)
        if position < 0:
            fail(f"README 缺少已定稿结构标题：{heading}")
            positions.append(None)
        else:
            positions.append(position)

    if all(position is not None for position in positions):
        if positions != sorted(positions):
            fail("README 固定章节顺序被改变；应为：建库初衷 → 使用说明及免责提醒 → 目录 → 分类导航")


def main() -> int:
    data = load_json(ROOT / "resources.json")
    validate_schema(data)
    validate_resources(data)
    validate_local_markdown_links()
    validate_protected_readme()

    if ERRORS:
        print(f"\n校验失败，共 {len(ERRORS)} 个问题：", file=sys.stderr)
        for message in ERRORS:
            print(f"- {message}", file=sys.stderr)
        return 1

    print("校验通过：JSON/schema、资源 ID、本地链接和 README 固定结构均正常。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
