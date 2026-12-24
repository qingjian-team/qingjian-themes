#!/usr/bin/env python3
"""把主题打成 Release 附件：`dist/<id>-v<版本>/` 下的 `<id>.qjt` 与 `manifest.json`。

    python3 tools/pack.py                # 全部投稿主题
    python3 tools/pack.py themes/foo     # 只打这几个

`.qjt` 是 ZIP，里面是主题文件夹去掉 `preview/`；时间戳固定，同样的内容每次打出同样的字节。
manifest.json 与词库仓库、模型仓库的同一个格式（archive + parts），青简的下载代码三边共用。
"""

from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import ROOT, strip_jsonc  # noqa: E402

DIST = ROOT / "dist"


def theme_dirs() -> list[Path]:
    """投稿的主题；examples/ 是青简自带的，不发 Release。"""
    return sorted(path.parent for path in (ROOT / "themes").glob("*/theme.json"))


def read_meta(directory: Path) -> dict:
    return json.loads(strip_jsonc((directory / "theme.json").read_text("utf-8")))["meta"]


def tag_of(meta: dict) -> str:
    return f"{meta['id']}-v{meta['version']}"


def packed_files(directory: Path) -> list[Path]:
    """主题包里的文件：不含 preview/ 与点开头的文件。"""
    files = (path for path in directory.rglob("*") if path.is_file())
    return sorted(
        path for path in files
        if (rel := path.relative_to(directory)).parts[0] != "preview" and not any(part.startswith(".") for part in rel.parts)
    )


def pack(directory: Path) -> Path:
    meta = read_meta(directory)
    tag = tag_of(meta)
    out = DIST / tag
    out.mkdir(parents=True, exist_ok=True)
    archive = out / f"{meta['id']}.qjt"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as package:
        for path in packed_files(directory):
            info = zipfile.ZipInfo(f"{meta['id']}/{path.relative_to(directory).as_posix()}", (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            package.writestr(info, path.read_bytes())
    data = archive.read_bytes()
    piece = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    manifest = {
        "theme": meta["id"],
        "version": meta["version"],
        "tag": tag,
        "archive": {"name": archive.name, **piece},
        "parts": [{"name": archive.name, **piece}],
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(f"{tag}：{len(data) / 1024:.0f} KB", file=sys.stderr)
    return out


def main(args: list[str]) -> int:
    for directory in [Path(arg).resolve() for arg in args] or theme_dirs():
        pack(directory)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
