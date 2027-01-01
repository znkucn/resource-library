#!/usr/bin/env python3
"""Refresh GitHub metadata, release info, and the DawnUI registry, then rebuild pages."""
from __future__ import annotations

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CST = timezone(timedelta(hours=8))
GITHUB_RE = re.compile(r"https?://github\.com/([^/]+)/([^/#?]+)")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def fetch_json(url: str, token: str | None = None, timeout: int = 30, accept: str | None = None, quiet: bool = False):
    headers = {"User-Agent": "znku-resource-library/1.0", "Accept": accept or "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
        if not quiet:
            print(f"[warn] fetch failed: {url} ({exc})", file=sys.stderr)
        return None


RAW_RE = re.compile(
    r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)"
)


def fetch_registry(url: str, token: str | None):
    """Fetch registry JSON; fall back to GitHub Contents API if raw.githubusercontent is blocked."""
    data = fetch_json(url, token)
    if isinstance(data, dict) and isinstance(data.get("components"), list):
        return data
    m = RAW_RE.match(url)
    if not m:
        return None
    owner, repo, branch, path = m.groups()
    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}?ref={branch}"
    payload = fetch_json(api_url, token)
    if isinstance(payload, dict) and payload.get("content"):
        try:
            decoded = base64.b64decode(payload["content"]).decode("utf-8")
            candidate = json.loads(decoded)
            if isinstance(candidate, dict) and isinstance(candidate.get("components"), list):
                return candidate
        except (ValueError, UnicodeDecodeError) as exc:
            print(f"[warn] registry decode failed: {api_url} ({exc})", file=sys.stderr)
    return None


def repo_parts(url: str | None):
    if not url:
        return None
    m = GITHUB_RE.match(url)
    return (m.group(1), m.group(2)) if m else None


def latest_commit(owner: str, repo: str, token: str | None):
    data = fetch_json(
        f"https://api.github.com/repos/{owner}/{repo}/commits?per_page=1", token
    )
    if isinstance(data, list) and data:
        item = data[0]
        commit = item.get("commit") or {}
        message = (commit.get("message") or "").splitlines()[0]
        return {
            "sha": item.get("sha"),
            "date": (commit.get("committer") or {}).get("date"),
            "message": message,
        }
    return None


def latest_release(owner: str, repo: str, token: str | None):
    data = fetch_json(
        f"https://api.github.com/repos/{owner}/{repo}/releases/latest", token, quiet=True
    )
    if not isinstance(data, dict) or not data.get("tag_name"):
        return None
    assets = []
    for asset in data.get("assets") or []:
        assets.append(
            {
                "name": asset.get("name"),
                "size": asset.get("size"),
                "content_type": asset.get("content_type"),
                "download_count": asset.get("download_count"),
                "browser_download_url": asset.get("browser_download_url"),
            }
        )
    return {
        "tag_name": data.get("tag_name"),
        "name": data.get("name"),
        "published_at": data.get("published_at"),
        "html_url": data.get("html_url"),
        "assets": assets,
    }


def get_links(res: dict) -> dict:
    links = res.get("links")
    if isinstance(links, dict):
        return links
    old = {}
    if res.get("homepage"):
        old["homepage"] = res["homepage"]
    if res.get("repo"):
        old["upstream"] = res["repo"]
    if res.get("mirror"):
        old["mirrors"] = [{"url": res["mirror"], "type": "git-fork"}]
    return old


def mirror_urls(links: dict) -> list[str]:
    urls = []
    for item in links.get("mirrors") or []:
        if isinstance(item, str):
            urls.append(item)
        elif isinstance(item, dict) and item.get("url"):
            urls.append(item["url"])
    return urls


def refresh_resource(res: dict, token: str | None):
    links = get_links(res)
    upstream_url = links.get("upstream") or res.get("repo")
    owner_repo = repo_parts(upstream_url)
    res["last_checked"] = datetime.now(CST).isoformat(timespec="seconds")
    if not owner_repo:
        return
    owner, repo = owner_repo
    meta = fetch_json(f"https://api.github.com/repos/{owner}/{repo}", token)
    gh = dict(res.get("github") or {})
    if isinstance(meta, dict) and "stargazers_count" in meta:
        gh.update(
            {
                "full_name": meta.get("full_name"),
                "html_url": meta.get("html_url"),
                "description": meta.get("description"),
                "stars": meta.get("stargazers_count"),
                "forks": meta.get("forks_count"),
                "open_issues": meta.get("open_issues_count"),
                "pushed_at": meta.get("pushed_at"),
                "updated_at": meta.get("updated_at"),
                "archived": meta.get("archived"),
                "default_branch": meta.get("default_branch"),
                "license": (meta.get("license") or {}).get("spdx_id"),
                "language": meta.get("language"),
            }
        )
    commit = latest_commit(owner, repo, token)
    if commit:
        gh["latest_commit"] = commit
    release = latest_release(owner, repo, token)
    if release:
        gh["latest_release"] = release
    if gh:
        res["github"] = gh

    mirror_list = mirror_urls(links)
    if mirror_list:
        mirror_repo = repo_parts(mirror_list[0])
        if mirror_repo:
            m_owner, m_repo = mirror_repo
            m_meta = fetch_json(f"https://api.github.com/repos/{m_owner}/{m_repo}", token)
            m_gh = dict(res.get("mirror_github") or {})
            if isinstance(m_meta, dict) and "stargazers_count" in m_meta:
                m_gh.update(
                    {
                        "full_name": m_meta.get("full_name"),
                        "html_url": m_meta.get("html_url"),
                        "fork": m_meta.get("fork"),
                        "default_branch": m_meta.get("default_branch"),
                        "pushed_at": m_meta.get("pushed_at"),
                    }
                )
            m_commit = latest_commit(m_owner, m_repo, token)
            if m_commit:
                m_gh["latest_commit"] = m_commit
            if m_gh:
                res["mirror_github"] = m_gh


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    now = datetime.now(CST).isoformat(timespec="seconds")
    data = load_json(ROOT / "resources.json")

    for res in data.get("resources", []):
        refresh_resource(res, token)

    dawn_res = next((r for r in data.get("resources", []) if r.get("id") == "dawnui"), None)
    if dawn_res:
        registry = None
        used_url = None
        for url in [dawn_res.get("registry_url"), dawn_res.get("fallback_registry_url")]:
            if not url:
                continue
            candidate = fetch_registry(url, token)
            if candidate:
                registry = candidate
                used_url = url
                break
        if registry:
            old_path = ROOT / "data" / "dawnui.json"
            payload = {
                "fetched_at": now,
                "source_url": used_url,
                "component_count": len(registry.get("components", [])),
                "collection_count": len(registry.get("collections", [])),
                "example_count": len(registry.get("examples", [])),
                "upstream_commit": (dawn_res.get("github") or {}).get("latest_commit"),
                "mirror_commit": (dawn_res.get("mirror_github") or {}).get("latest_commit"),
                "registry": registry,
            }
            write_json(old_path, payload)
            print(
                f"DawnUI: {payload['component_count']} components / "
                f"{payload['collection_count']} collections / {payload['example_count']} examples"
            )
        else:
            print("[warn] DawnUI registry unavailable; keeping previous data/dawnui.json", file=sys.stderr)

    data["updated_at"] = now
    write_json(ROOT / "resources.json", data)

    import build  # local module next to this script

    build.build_all()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
