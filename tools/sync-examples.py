#!/usr/bin/env python3
"""把青简仓库里的内置主题同步到 examples/：主题文件以青简仓库为准，meta 的介绍、版本与标签以这里为准。

    python3 tools/sync-examples.py ../ime/crates/qingjian-render/themes
    python3 tools/sync-examples.py ../ime/crates/qingjian-render/themes --bump minor

只同步 examples/ 下已有的主题：theme.json（meta 换成 examples 里的那份）、images/ 与按显示面分出去的文件；
README.md 与 preview/ 是这里自己写的，不动。主题文件有变化时按 --bump 升 meta.version（缺省 patch）。
同步完再跑 tools/preview.py 重出预览图。
"""

import argparse
import filecmp
import json
import shutil
import sys
from pathlib import Path

from check import strip_jsonc

ROOT = Path(__file__).resolve().parent.parent
SURFACE_FILES = ["candidates.json", "status_bar.json", "panel.json", "keyboard.json", "menu.json"]


def meta_span(text):
    """theme.json 里 "meta" 对象的起止下标（含花括号）；字符串里的花括号不算。"""
    start = text.index("{", text.index('"meta"'))
    depth = 0
    i = start
    while i < len(text):
        c = text[i]
        if c == '"':
            i += 1
            while text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return start, i + 1
        i += 1
    raise ValueError("meta 没有闭合")


def bumped(version, part):
    major, minor, patch = (int(n) for n in version.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def same_tree(a, b):
    if a.is_dir() != b.is_dir():
        return False
    if not a.is_dir():
        return True
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(same_tree(a / d, b / d) for d in cmp.common_dirs)


def sync(source, target, part):
    """把 source 主题同步进 target，返回新版本号；没变化返回 None。"""
    ours = json.loads(strip_jsonc((target / "theme.json").read_text(encoding="utf-8")))["meta"]
    text = (source / "theme.json").read_text(encoding="utf-8")
    start, end = meta_span(text)
    theirs = json.loads(strip_jsonc(text[start:end]))
    meta = {**theirs, **{k: ours[k] for k in ("description", "version", "tags") if k in ours}}

    current = (target / "theme.json").read_text(encoding="utf-8")
    current_start, current_end = meta_span(current)
    multiline = "\n" in current[current_start:current_end]

    def render(version):
        meta["version"] = version
        fields = [f'"{key}": {json.dumps(value, ensure_ascii=False)}' for key, value in meta.items()]
        body = "{\n    " + ",\n    ".join(fields) + "\n  }" if multiline else "{ " + ", ".join(fields) + " }"
        return text[:start] + body + text[end:]

    unchanged = render(ours["version"]) == current and all(
        (source / f).is_file() == (target / f).is_file()
        and (not (source / f).is_file() or filecmp.cmp(source / f, target / f, shallow=False))
        for f in SURFACE_FILES
    ) and same_tree(source / "images", target / "images")
    if unchanged:
        return None

    version = bumped(ours["version"], part)
    (target / "theme.json").write_text(render(version), encoding="utf-8")
    for name in SURFACE_FILES:
        if (source / name).is_file():
            shutil.copyfile(source / name, target / name)
        elif (target / name).exists():
            (target / name).unlink()
    if (target / "images").exists():
        shutil.rmtree(target / "images")
    if (source / "images").is_dir():
        shutil.copytree(source / "images", target / "images")
    return version


def main():
    parser = argparse.ArgumentParser(description="把青简仓库的内置主题同步到 examples/")
    parser.add_argument("themes", type=Path, help="青简仓库的内置主题目录，如 ../ime/crates/qingjian-render/themes")
    parser.add_argument("--bump", choices=["major", "minor", "patch"], default="patch", help="主题文件有变化时升哪一位版本号")
    args = parser.parse_args()

    for target in sorted((ROOT / "examples").iterdir()):
        if not target.is_dir():
            continue
        source = args.themes / target.name
        if not (source / "theme.json").is_file():
            print(f"{target.name}：青简仓库里没有这个主题，跳过", file=sys.stderr)
            continue
        version = sync(source, target, args.bump)
        print(f"{target.name}：{'已同步，版本 ' + version if version else '没有变化'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
