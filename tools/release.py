#!/usr/bin/env python3
"""发版 workflow 调的：找出 theme.json 里的版本还没发 Release 的主题，逐个打包并写好 Release 的标题与说明。

    python3 tools/release.py            # 打包到 dist/，每个写 dist/<标签>.md（说明）与 dist/<标签>.title（标题）
    python3 tools/release.py --list     # 只列出要发的标签

已经发过的标签用 gh 查（要 GH_TOKEN 或本机 gh 已登录）。在 Actions 里把要发的标签写进 $GITHUB_OUTPUT 的 tags（空格隔开）。
清单由 workflow 建完 Release 再调 index.py 生成。
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack  # noqa: E402


def published() -> dict[str, str]:
    """发过的标签 → 发布时间。"""
    out = subprocess.run(
        ["gh", "release", "list", "--limit", "1000", "--json", "tagName,publishedAt"],
        cwd=pack.ROOT, check=True, capture_output=True, text=True,
    ).stdout
    return {entry["tagName"]: entry["publishedAt"] for entry in json.loads(out)}


def notes(meta: dict) -> str:
    needs = f"需要青简 {meta['min_qingjian']} 或更新的版本。\n" if meta.get("min_qingjian") else ""
    return (
        f"{meta['description']}\n\n作者 {meta['author']}，许可 {meta['license']}。\n{needs}\n"
        f"青简「设置 → 外观 → 获取更多主题」里下载，或者下载 `{meta['id']}.qjt` 后用「导入主题」装上。\nSHA-256 见 `manifest.json`。\n"
    )


def main(args: list[str]) -> int:
    done = published()
    todo = [(directory, meta) for directory in pack.theme_dirs() if pack.tag_of(meta := pack.read_meta(directory)) not in done]
    if "--list" not in args:
        for directory, meta in todo:
            pack.pack(directory)
            tag = pack.tag_of(meta)
            (pack.DIST / f"{tag}.md").write_text(notes(meta), "utf-8")
            (pack.DIST / f"{tag}.title").write_text(f"{meta['name']} v{meta['version']}", "utf-8")
    tags = [pack.tag_of(meta) for _, meta in todo]
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as file:
            file.write(f"tags={' '.join(tags)}\n")
    print("\n".join(tags) if tags else "没有要发的版本")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
