#!/usr/bin/env python3
"""校验主题目录。

    python3 tools/check.py                     # 校验 themes/ 与 examples/ 下的全部主题
    python3 tools/check.py themes/foo          # 只校验这几个
    python3 tools/check.py --since origin/main # 另查：改了的主题 version 有没有升（PR 的 CI 这样跑）

规则见 README「提交主题」；改了规则同步那一节。
"""

import argparse
import functools
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SQUOOSH = "可以用 https://squoosh.app 转格式、压缩、改尺寸"

# 青简当前支持的主题格式版本（主仓库 crates/qingjian-render/src/theme/file/mod.rs 的 SCHEMA）。
SCHEMA = 1

# 内置主题与外观词：用户主题不能用这些 id（青简会拒绝加载）。examples/ 里放的是内置主题的源文件，不受此限。
RESERVED_IDS = {
    "qingjian", "system-blue", "wechat", "sujian", "glass", "slate", "sakura", "dafeiyu", "miku", "bocchi", "system", "light", "dark",
}

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
EXTRA_PREVIEW = re.compile(r"^\d{2}-[a-z0-9-]+\.png$")

COVER_SIZE = (1200, 630)
MAX_DESCRIPTION = 80
SURFACES = ["vertical", "horizontal", "panel", "keyboard", "status"]  # 青简 --theme-preview 画的五个显示面
MAX_SCREENSHOTS = 6  # 额外截图，不含封面与五个显示面
MAX_PREVIEW_BYTES = 500 * 1024
MAX_THEME_BYTES = 5 * 1024 * 1024
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
FONT_SUFFIXES = {".ttf", ".otf", ".ttc"}
# fonts/ 里除了字体只放许可证全文（OFL.txt、LICENSE 等）
FONT_LICENSE = re.compile(r"^(OFL|LICENSE|COPYING)[\w.-]*$", re.IGNORECASE)
# 显示面可以分文件写，每个文件直接写那一节的内容（与 qingjian-render 的 surface_files.rs 一致）
SURFACE_FILES = ("candidates.json", "status_bar.json", "panel.json", "keyboard.json", "menu.json")
TOP_LEVEL_FILES = {"theme.json", "README.md", "LICENSE", *SURFACE_FILES}


def strip_jsonc(text):
    """去掉 // 与 /* */ 注释和尾逗号（字符串里的不动），得到标准 JSON。"""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            out.append(text[i : j + 1])
            i = j + 1
        elif text.startswith("//", i):
            i = text.find("\n", i)
            i = n if i < 0 else i
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            i = n if end < 0 else end + 2
        else:
            out.append(c)
            i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def image_refs(node):
    """theme.json 里所有 `"image": "…"` 的值。"""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "image" and isinstance(value, str):
                yield value
            else:
                yield from image_refs(value)
    elif isinstance(node, list):
        for value in node:
            yield from image_refs(value)


def version_key(text):
    """`0.4.2` → (0, 4, 2)，用来比大小。"""
    return tuple(int(part) for part in text.split("."))


def is_fill(node):
    """填充（图片 / 渐变）是对象；单纯的颜色是字符串。"""
    return isinstance(node, dict) and ("image" in node or "stops" in node or "linear" in node or "radial" in node)


def newer_features(data, surface_files, image_files):
    """主题用到的较新写法，返回 [(最低青简版本, 说明)]。旧版青简读到这些写法会解析失败或画不对，所以 meta.min_qingjian 至少要写到这里列的版本。"""
    found = []

    def walk(node):
        if isinstance(node, dict):
            if node.get("repeat") == "round":
                found.append(("0.4.2", '图片平铺 "repeat": "round"'))
            if node.get("clip") is True:
                found.append(("0.4.2", '框裁剪子节点 "clip": true'))
            if set(node) == {"light", "dark"} and any(is_fill(v) for v in node.values()):
                found.append(("0.4.2", '按浅色 / 深色分开写的图片或渐变填充'))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(data)
    if "status_bar.json" in surface_files or any("status_bar" in section for section in data if isinstance(section, dict)):
        found.append(("0.4.2", "状态条 status_bar"))
    if surface_files:
        found.append(("0.4.1", f"分文件写显示面（{'、'.join(surface_files)}）"))
    if any(f.suffix.lower() in {".jpg", ".jpeg", ".webp"} for f in image_files):
        found.append(("0.4.1", "JPG / WebP 图片"))
    return found


class Theme:
    def __init__(self, path):
        self.path = path
        self.example = path.parent.name == "examples"
        self.errors = []
        self.meta = {}
        self.previews = []

    def error(self, message):
        self.errors.append(f"{self.path.relative_to(ROOT)}: {message}")

    def check(self):
        self.check_files()
        self.check_theme_json()
        self.check_readme()
        self.check_preview()
        return self

    def check_files(self):
        total = 0
        fonts, font_licenses = [], []
        for file in self.path.rglob("*"):
            if file.is_dir():
                continue
            rel = file.relative_to(self.path)
            total += file.stat().st_size
            top = rel.parts[0]
            if len(rel.parts) == 1:
                if top not in TOP_LEVEL_FILES:
                    self.error(
                        f"多余的文件 {rel}：主题目录顶层只放 theme.json、{'、'.join(SURFACE_FILES)}、README.md、LICENSE"
                    )
            elif top == "images":
                if file.suffix.lower() not in IMAGE_SUFFIXES:
                    self.error(f"images/ 只放图片（png / jpg / webp / svg）：{rel}")
            elif top == "fonts":
                if file.suffix.lower() in FONT_SUFFIXES:
                    fonts.append(rel)
                elif FONT_LICENSE.match(file.name):
                    font_licenses.append(rel)
                else:
                    self.error(f"fonts/ 只放字体（ttf / otf / ttc）与许可证全文：{rel}")
            elif top != "preview":
                self.error(f"多余的目录 {top}/：只允许 images/、fonts/ 与 preview/")
        if fonts and not font_licenses:
            self.error("fonts/ 里的字体要附许可证全文（如 OFL.txt），只收允许再分发的字体")
        if total > MAX_THEME_BYTES:
            self.error(f"整个主题 {total / 1024 / 1024:.1f} MB，上限 {MAX_THEME_BYTES // 1024 // 1024} MB")

    def read_json(self, name):
        try:
            return json.loads(strip_jsonc((self.path / name).read_text(encoding="utf-8")))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            self.error(f"{name} 解析不了：{e}")
            return None

    def check_theme_json(self):
        if not (self.path / "theme.json").is_file():
            self.error("缺 theme.json")
            return
        data = self.read_json("theme.json")
        if data is None:
            return
        if "status" in data or (self.path / "status.json").is_file():
            self.error("状态条那一节改名叫 status_bar（分文件写的是 status_bar.json），换成新名字，meta.min_qingjian 写 0.4.2")
        surfaces = []
        for name in SURFACE_FILES:
            if (self.path / name).is_file():
                section = self.read_json(name)
                if section is not None and not isinstance(section, dict):
                    self.error(f"{name} 要写成一个对象")
                surfaces.append(section)
        schema = data.get("schema")
        if not isinstance(schema, int) or not 1 <= schema <= SCHEMA:
            self.error(f'theme.json 的 "schema" 要写 1–{SCHEMA} 的整数，现在是 {schema!r}')
        meta = data.get("meta")
        if not isinstance(meta, dict):
            self.error('theme.json 缺 "meta"')
            return
        self.meta = meta
        theme_id = meta.get("id")
        if theme_id != self.path.name:
            self.error(f'meta.id（{theme_id!r}）要与目录名（{self.path.name!r}）相同')
        if not isinstance(theme_id, str) or not ID_PATTERN.match(theme_id):
            self.error("meta.id 只能用小写字母、数字和连字符，如 my-theme")
        elif theme_id in RESERVED_IDS and not self.example:
            self.error(f"meta.id 不能用 {theme_id!r}：与内置主题或外观设置重名")
        for key in ("name", "author", "license", "description", "version"):
            if not isinstance(meta.get(key), str) or not meta[key].strip():
                self.error(f"meta.{key} 必填")
        if len(meta.get("description") or "") > MAX_DESCRIPTION:
            self.error(f"meta.description 不超过 {MAX_DESCRIPTION} 字，长介绍写在 README.md")
        if isinstance(meta.get("version"), str) and not VERSION_PATTERN.match(meta["version"]):
            self.error("meta.version 写成 1.0.0 这样的三段数字")
        self.check_min_qingjian(meta, [data, *surfaces])
        tags = meta.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            self.error("meta.tags 是字符串数组")
        elif not self.example and (unknown := [t for t in tags if t not in known_tags()]):
            print(f"{self.path.relative_to(ROOT)}: 标签 {'、'.join(unknown)} 不在 tags.json 里，优先从里面选意思相近的；确实没有就一起加上，带各语言译名")
        url = meta.get("author_url")
        if url is not None and not (isinstance(url, str) and url.startswith("https://")):
            self.error(f"meta.author_url 写 https:// 开头的网址，现在是 {url!r}")
        if meta.get("appearance") not in (None, "light", "dark"):
            self.error('meta.appearance 只能是 "light"、"dark" 或不写')
        for ref in image_refs([data, *surfaces]):
            target = (self.path / ref).resolve()
            if ref.startswith("/") or ".." in Path(ref).parts or not target.is_relative_to(self.path.resolve()):
                self.error(f"图片路径要写主题目录里的相对路径：{ref}")
            elif not target.is_file():
                self.error(f"引用的图片不存在：{ref}")

    def check_min_qingjian(self, meta, sections):
        surface_files = [name for name in SURFACE_FILES if (self.path / name).is_file()]
        images = [f for f in (self.path / "images").rglob("*") if f.is_file()] if (self.path / "images").is_dir() else []
        features = newer_features(sections, surface_files, images)
        declared = meta.get("min_qingjian")
        if declared is not None and (not isinstance(declared, str) or not VERSION_PATTERN.match(declared)):
            self.error(f'meta.min_qingjian 写成 "0.4.2" 这样的三段数字，现在是 {declared!r}')
            return
        if not features:
            return
        needed, _ = max(features, key=lambda f: version_key(f[0]))
        if declared is None or version_key(declared) < version_key(needed):
            uses = "；".join(f"{text}（青简 {version} 起）" for version, text in sorted(set(features), key=lambda f: version_key(f[0]), reverse=True))
            now = f"现在写的是 {declared}" if declared else "现在没写"
            self.error(f'用到了 {uses}，meta.min_qingjian 至少要写 "{needed}"，{now}')

    def check_readme(self):
        file = self.path / "README.md"
        if not file.is_file() or not file.read_text(encoding="utf-8").strip():
            self.error("缺 README.md（官网详情页的介绍）")

    def check_preview(self):
        directory = self.path / "preview"
        files = sorted(p.name for p in directory.iterdir()) if directory.is_dir() else []
        locked = bool(self.meta.get("appearance"))
        standard = [f"{surface}{suffix}.png" for surface in SURFACES for suffix in ([""] if locked else ["", "-dark"])]
        required = ["cover.png", "vertical.png", "horizontal.png"]
        if not locked:
            required.append("vertical-dark.png")
        for name in required:
            if name not in files:
                self.error(f"preview/ 缺 {name}")
        missing = [name for name in standard if name not in required and name not in files]
        if missing:
            print(f"{self.path.relative_to(ROOT)}: preview/ 建议补上 {'、'.join(missing)}（青简 0.4.1 起 tools/preview.py 会一起画）")
        for name in files:
            file = directory / name
            if name != "cover.png" and name not in standard and not EXTRA_PREVIEW.match(name):
                if locked and name.endswith("-dark.png") and name.removesuffix("-dark.png") in SURFACES:
                    self.error(f"preview/{name}：主题锁定了一种外观，不用深色截图")
                else:
                    self.error(f"preview/{name}：额外截图命名为 01-说明.png 这样（两位编号决定详情页顺序）")
                continue
            if file.stat().st_size > MAX_PREVIEW_BYTES:
                self.error(f"preview/{name} 超过 {MAX_PREVIEW_BYTES // 1024} KB，{SQUOOSH}")
            size = png_size(file)
            if size is None:
                self.error(f"preview/{name} 不是 PNG，{SQUOOSH}")
            elif name == "cover.png" and size != COVER_SIZE:
                self.error(f"preview/cover.png 要 {COVER_SIZE[0]}×{COVER_SIZE[1]}，现在是 {size[0]}×{size[1]}，{SQUOOSH}")
        extras = [f for f in files if EXTRA_PREVIEW.match(f)]
        if len(extras) > MAX_SCREENSHOTS:
            self.error(f"preview/ 额外截图 {len(extras)} 张，最多 {MAX_SCREENSHOTS} 张（不算封面与五个显示面）")
        order = {name: i for i, name in enumerate(standard)}
        self.previews = sorted((f for f in files if f != "cover.png"), key=lambda f: (order.get(f, len(order)), f))


@functools.cache
def known_tags():
    return json.loads((ROOT / "tags.json").read_text(encoding="utf-8")).keys()


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def unbumped(since):
    """进主题包的文件改了，meta.version 就要升：青简按版本号判断有没有更新，发版也按它。只改介绍（README.md）与截图不用升。"""
    changed = {}
    for name in git("diff", "--name-only", f"{since}...HEAD", "--", "themes").splitlines():
        parts = name.split("/")
        if len(parts) > 2 and parts[2] not in ("preview", "README.md"):
            changed.setdefault(parts[1], []).append("/".join(parts[2:]))
    errors = []
    for theme_id, files in sorted(changed.items()):
        path = f"themes/{theme_id}/theme.json"
        if not (ROOT / path).is_file() or not git("ls-tree", "--name-only", since, "--", path):
            continue
        old = json.loads(strip_jsonc(git("show", f"{since}:{path}")))["meta"]["version"]
        new = json.loads(strip_jsonc((ROOT / path).read_text(encoding="utf-8")))["meta"]["version"]
        if version_key(new) <= version_key(old):
            errors.append(f"themes/{theme_id}: 改了 {'、'.join(files[:3])}{' 等' if len(files) > 3 else ''}，meta.version 要比 {old} 高，现在是 {new}")
    return errors


def all_theme_dirs():
    for parent in ("themes", "examples"):
        for path in sorted((ROOT / parent).iterdir()) if (ROOT / parent).is_dir() else []:
            if path.is_dir():
                yield path


def main():
    parser = argparse.ArgumentParser(description="校验青简主题")
    parser.add_argument("dirs", nargs="*", type=Path, help="只校验这些主题目录")
    parser.add_argument("--since", help="和这个提交比，改了的主题要升版本号")
    args = parser.parse_args()
    dirs = [d.resolve() for d in args.dirs] if args.dirs else list(all_theme_dirs())
    themes = [Theme(d).check() for d in dirs]
    errors = [e for t in themes for e in t.errors]
    if args.since and not errors:
        errors = unbumped(args.since)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"\n{len(errors)} 处不合规，规则见 README「提交主题」。", file=sys.stderr)
        return 1
    print(f"{len(themes)} 个主题校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
