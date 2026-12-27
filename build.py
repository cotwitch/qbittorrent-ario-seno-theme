#!/usr/bin/env python3
"""Build the qBittorrent themes. Needs only Python 3, no Qt tools.

  python3 build.py            build all themes
  python3 build.py NAME ...   build only the named themes

Results:
  dist/NAME.qbtheme   the file to select in qBittorrent
  build/NAME/         the same theme as a folder (select its config.json)
"""
import json
import re
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

THEMES = {
    "black": ("dark", "normal"),
    "black-condensed": ("dark", "condensed"),
    "light": ("light", "normal"),
    "light-condensed": ("light", "condensed"),
}


def render(text, tokens, name):
    def value(match):
        if match[1] not in tokens:
            sys.exit(f"{name}: unknown token ${{{match[1]}}}")
        return tokens[match[1]]
    return re.sub(r"\$\{(\w+)\}", value, text)


def collect(palette, density):
    """Return {path in theme: bytes} with every token filled in."""
    tokens = json.loads((SRC / "palettes" / f"{palette}.json").read_text())
    tokens |= json.loads((SRC / "density" / f"{density}.json").read_text())
    sources = [SRC / "stylesheet.qss", SRC / "config.json"]
    sources += sorted((SRC / "icons").glob("*.svg")) + sorted((SRC / "assets").glob("*.svg"))
    files = {}
    for path in sources:
        name = path.relative_to(SRC).as_posix()
        files[name] = render(path.read_text(encoding="utf-8"), tokens, name).encode()

    json.loads(files["config.json"])
    for used in re.findall(r"url\(:/uitheme/([^)]+)\)", files["stylesheet.qss"].decode()):
        if used not in files:
            sys.exit(f"stylesheet.qss: missing file {used}")
    return files


def qt_hash(name):
    h = 0
    for char in name:
        h = ((h << 4) + ord(char)) & 0xFFFFFFFF
        h ^= (h & 0xF0000000) >> 23
        h &= 0x0FFFFFFF
    return h


def pack(files):
    """Pack files into Qt's binary resource format (version 1, uncompressed)."""
    tree = {}
    for path, content in files.items():
        *folders, leaf = path.split("/")
        node = tree
        for folder in folders:
            node = node.setdefault(folder, {})
        node[leaf] = content

    names, offsets, data = bytearray(), {}, bytearray()

    def name_offset(name):
        if name not in offsets:
            offsets[name] = len(names)
            names.extend(struct.pack(">HI", len(name), qt_hash(name)) + name.encode("utf-16-be"))
        return offsets[name]

    # Breadth first: children of a folder must be adjacent and sorted by hash.
    rows, queue = [b""], [("", tree, 0)]
    for name, node, index in queue:
        offset = name_offset(name) if name else 0
        if isinstance(node, dict):
            children = sorted(node.items(), key=lambda item: qt_hash(item[0]))
            rows[index] = struct.pack(">IHII", offset, 2, len(children), len(rows))
            for child, value in children:
                queue.append((child, value, len(rows)))
                rows.append(b"")
        else:
            rows[index] = struct.pack(">IHHHI", offset, 0, 0, 1, len(data))
            data += struct.pack(">I", len(node)) + node

    header = 20
    names_at = header + len(data)
    return b"qres" + struct.pack(">IIII", 1, names_at + len(names), header, names_at) + data + names + b"".join(rows)


def main():
    wanted = sys.argv[1:] or list(THEMES)
    for name in wanted:
        if name not in THEMES:
            sys.exit(f"Unknown theme {name}. Choose from: {', '.join(THEMES)}")
    (ROOT / "dist").mkdir(exist_ok=True)
    for name in wanted:
        files = collect(*THEMES[name])
        folder = ROOT / "build" / name
        shutil.rmtree(folder, ignore_errors=True)
        for path, content in files.items():
            target = folder / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        out = ROOT / "dist" / f"{name}.qbtheme"
        # A running qBittorrent keeps the file mapped, so replace it instead of writing into it.
        part = out.with_suffix(".part")
        part.write_bytes(pack(files))
        part.replace(out)
        print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} kB, {len(files)} files")


if __name__ == "__main__":
    main()
