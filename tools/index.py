#!/usr/bin/env python3
"""生成青简「设置 → 外观 → 获取更多主题」读的东西，由发版 workflow 整个推到 `index` 分支（main 有保护，自动任务推不进去）。

    python3 tools/index.py          # 写到 dist/index/；要 gh 已登录或有 GH_TOKEN

workflow 先建好 Release 再调它，所以每个主题的当前版本都下得到。

    index.json                      清单，附 tags.json 的标签译名
    covers/<id>.webp                列表上的小封面
    shots/<id>/<显示面>[-dark].webp  详情窗的截图

图由各主题的 preview/ 缩成 WebP，要装 cwebp（Debian / Ubuntu 的包名是 webp）。
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack  # noqa: E402
import release  # noqa: E402
from check import SURFACES, png_size  # noqa: E402

OUT = pack.DIST / "index"
COVER_WIDTH = 640
SHOT_WIDTH = 1200

# 我们自己的主题不逐个写 author_url
AUTHOR_URLS = {"青简": "https://qingjian.app"}

# 清单格式；改了字段的写法就加一，青简的 qingjian-download 同时改
FORMAT = 1


def webp(source: Path, target: Path, width: int) -> None:
    """缩到最宽 width，本来就窄的不放大。"""
    target.parent.mkdir(parents=True, exist_ok=True)
    resize = ["-resize", str(width), "0"] if png_size(source)[0] > width else []
    subprocess.run(["cwebp", "-quiet", "-q", "82", "-metadata", "none", *resize, str(source), "-o", str(target)], check=True)


def shots(directory: Path, theme_id: str) -> list[str]:
    """五个显示面里有的那些，按固定顺序；作者的额外截图只在官网看。"""
    names = []
    for name in (f"{surface}{suffix}" for surface in SURFACES for suffix in ("", "-dark")):
        source = directory / "preview" / f"{name}.png"
        if source.is_file():
            webp(source, OUT / "shots" / theme_id / f"{name}.webp", SHOT_WIDTH)
            names.append(f"{name}.webp")
    return names


def main() -> int:
    published = release.published()
    shutil.rmtree(OUT, ignore_errors=True)
    entries = []
    for directory in pack.theme_dirs():
        meta = pack.read_meta(directory)
        theme_id, tag = meta["id"], pack.tag_of(meta)
        manifest = json.loads((pack.pack(directory) / "manifest.json").read_text("utf-8"))
        webp(directory / "preview/cover.png", OUT / "covers" / f"{theme_id}.webp", COVER_WIDTH)
        entries.append({
            "id": theme_id,
            "name": meta["name"],
            "author": {"name": meta["author"], "url": meta.get("author_url") or AUTHOR_URLS.get(meta["author"])},
            "license": meta["license"],
            "description": meta["description"],
            "version": meta["version"],
            "tag": tag,
            "bytes": manifest["archive"]["bytes"],
            "min_qingjian": meta.get("min_qingjian"),
            "appearance": meta.get("appearance"),
            "tags": meta.get("tags", []),
            "cover": f"covers/{theme_id}.webp",
            "screenshots": shots(directory, theme_id),
        })
    # 新收录的在前：按每个主题第一次发版的日期，同一天的按 id
    entries.sort(key=lambda entry: entry["id"])
    entries.sort(key=lambda entry: first_day(entry["id"], published), reverse=True)
    tags = json.loads((pack.ROOT / "tags.json").read_text("utf-8"))
    (OUT / "index.json").write_text(json.dumps({"format": FORMAT, "tags": tags, "themes": entries}, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"index.json：{len(entries)} 个主题")
    return 0


def first_day(theme_id: str, published: dict[str, str]) -> str:
    """第一次发版的日期；刚发、gh 还没列出来的当最新的。"""
    return min((date[:10] for tag, date in published.items() if tag.rpartition("-v")[0] == theme_id), default="9999")


if __name__ == "__main__":
    sys.exit(main())
