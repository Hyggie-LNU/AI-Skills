#!/usr/bin/env python3
"""Merge selected slides from existing HTML decks into one navigable HTML deck.

Usage:
    python scripts/merge_html_decks.py -o draft.html --part section-pages.html:3 --part RQ3.html --part section-pages.html:4 --part RQ4.html
"""

from __future__ import annotations

import argparse
import html
import re
import sys
import tempfile
from pathlib import Path


SLIDE_RE = re.compile(
    r'<section class="slide[^"]*" data-index="\d+" data-label="([^"]*)">\s*'
    r'<img src="([^"]+)" alt="[^"]*" />\s*'
    r"</section>",
    re.S,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Merge HTML slide decks.")
    parser.add_argument("-o", "--output", required=True, help="Output HTML path")
    parser.add_argument(
        "--part",
        action="append",
        required=True,
        help="Source HTML, optionally with 1-based slide numbers: file.html or file.html:3 or file.html:3,4",
    )
    parser.add_argument("--title", default="Presentation Draft")
    return parser.parse_args()


def parse_part(spec: str) -> tuple[Path, list[int] | None]:
    if ":" not in spec:
        return Path(spec), None
    path_text, slide_text = spec.rsplit(":", 1)
    if not slide_text or not all(chunk.strip().isdigit() for chunk in slide_text.split(",")):
        return Path(spec), None
    return Path(path_text), [int(chunk.strip()) for chunk in slide_text.split(",")]


def load_slides(path: Path) -> list[tuple[str, str]]:
    slides = SLIDE_RE.findall(path.read_text(encoding="utf-8"))
    if not slides:
        raise SystemExit(f"HTML 里找不到幻灯片：{path}")
    return slides


def select_slides(path: Path, numbers: list[int] | None) -> list[tuple[str, str]]:
    slides = load_slides(path)
    if numbers is None:
        return slides
    selected: list[tuple[str, str]] = []
    for number in numbers:
        if number < 1 or number > len(slides):
            raise SystemExit(f"{path} 没有第 {number} 页，共 {len(slides)} 页")
        selected.append(slides[number - 1])
    return selected


def deck_shell(title: str) -> str:
    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    from pptx_to_html import build_html

    png_bytes = (
        b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
        b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc\xf8\xcf\xc0"
        b"\x00\x00\x00\x03\x00\x01\x00\x05\xfe\xd4\xef\x00\x00\x00\x00IEND\xaeB`\x82"
    )
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "blank.png"
        png.write_bytes(png_bytes)
        return build_html(title, ["Slide"], [png])


def build_merged_html(title: str, slides: list[tuple[str, str]]) -> str:
    sections = []
    for index, (label, src) in enumerate(slides, 1):
        safe_label = html.escape(label)
        sections.append(
            "    <section class=\"slide{active}\" data-index=\"{index}\" data-label=\"{label}\">\n"
            "      <img src=\"{src}\" alt=\"Slide {index}: {label}\" />\n"
            "    </section>".format(
                active=" is-active" if index == 1 else "",
                index=index,
                label=safe_label,
                src=src,
            )
        )
    first_label = html.escape(slides[0][0])
    total = len(slides)
    shell = deck_shell(title)
    start = shell.index('<div class="deck" id="deck">')
    end = shell.index('</div>\n  </div>\n  <div class="bar">')
    shell = shell[:start] + '<div class="deck" id="deck">\n' + "\n".join(sections) + "\n    " + shell[end:]
    shell = re.sub(
        r'<span id="label">.*?</span> · <span id="counter">1 / 1</span>',
        f'<span id="label">{first_label}</span> · <span id="counter">1 / {total}</span>',
        shell,
        count=1,
    )
    return shell


def main() -> int:
    args = parse_args()
    output = Path(args.output).expanduser().resolve()
    merged: list[tuple[str, str]] = []
    for spec in args.part:
        path, numbers = parse_part(spec)
        path = path.expanduser().resolve()
        if not path.exists():
            print(f"找不到 HTML：{path}", file=sys.stderr)
            return 1
        merged.extend(select_slides(path, numbers))
    if not merged:
        print("没有可合并的幻灯片", file=sys.stderr)
        return 1
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_merged_html(args.title, merged), encoding="utf-8")
    print(f"Wrote {output} ({len(merged)} slides)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
