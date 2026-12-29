#!/usr/bin/env python3
"""Fill template Section layouts from Outline.md and write HTML section pages.

Usage:
    python scripts/make_section_pages.py --template TemplateSlide.pptx --outline Outline.md --members Members.md -o section-pages.html
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Pt


KICKER_COLOR = RGBColor(0x75, 0x79, 0x7C)
NUMBER_COLOR = RGBColor(0xE3, 0x1E, 0x27)
TITLE_COLOR = RGBColor(0x18, 0x18, 0x18)
DESC_COLOR = RGBColor(0x75, 0x79, 0x7C)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Make Section HTML pages from Outline.md.")
    parser.add_argument("--template", required=True, help="Path to TemplateSlide.pptx")
    parser.add_argument("--outline", required=True, help="Path to Outline.md")
    parser.add_argument("--members", required=True, help="Path to Chinese-English member name table")
    parser.add_argument("-o", "--output", required=True, help="Output HTML path")
    parser.add_argument("--title", default="Section Pages", help="HTML document title")
    return parser.parse_args()


def parse_markdown_table(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    headers: list[str] | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if headers is None:
            headers = cells
            continue
        if all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
            continue
        rows.append({headers[i]: cells[i] if i < len(cells) else "" for i in range(len(headers))})
    if not rows:
        raise SystemExit(f"表格里没有数据行：{path}")
    return rows


def load_outline(path: Path) -> list[dict[str, str]]:
    rows = parse_markdown_table(path)
    required = {"No.", "Member", "Section", "Description"}
    if not required.issubset(rows[0].keys()):
        raise SystemExit("Outline.md 必须包含 No. / Member / Section / Description 四列")
    return rows


def load_member_names(path: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for row in parse_markdown_table(path):
        chinese = row.get("Member") or row.get("中文姓名") or ""
        english = row.get("English Name") or row.get("英文姓名") or ""
        if chinese and english:
            mapping[chinese] = english
    if not mapping:
        raise SystemExit(f"成员英文名表是空的：{path}")
    return mapping


def delete_slide(prs: Presentation, index: int) -> None:
    slide_id = prs.slides._sldIdLst[index]
    rel_id = slide_id.get(qn("r:id"))
    prs.part.drop_rel(rel_id)
    prs.slides._sldIdLst.remove(slide_id)


def find_layout(prs: Presentation, name: str):
    for layout in prs.slide_layouts:
        if layout.name == name:
            return layout
    raise SystemExit(f"模板里找不到版式：{name}")


def set_run_font(run, *, size_pt: float, bold: bool | None, color: RGBColor) -> None:
    run.font.name = "Calibri"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea"):
        node = rpr.find(qn(tag))
        if node is None:
            node = rpr.makeelement(qn(tag), {})
            rpr.append(node)
        node.set("typeface", "Calibri")


def write_slot(shape, text: str, *, size_pt: float, bold: bool | None, color: RGBColor) -> None:
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    paragraph = tf.paragraphs[0]
    paragraph.alignment = PP_ALIGN.LEFT
    run = paragraph.add_run()
    run.text = text
    set_run_font(run, size_pt=size_pt, bold=bold, color=color)


def find_slot(slide, prefix: str, fallback_index: int):
    for shape in slide.shapes:
        if shape.name.startswith(prefix):
            return shape
    placeholders = [shape for shape in slide.shapes if shape.is_placeholder]
    if 0 <= fallback_index < len(placeholders):
        return placeholders[fallback_index]
    raise SystemExit(f"Section 页缺少槽位：{prefix}")


def fill_section_slide(slide, *, english_name: str, number: str, title: str, description: str) -> None:
    write_slot(find_slot(slide, "chapter-kicker-slot", 0), english_name, size_pt=28, bold=False, color=KICKER_COLOR)
    write_slot(find_slot(slide, "chapter-num-slot", 1), number, size_pt=72, bold=True, color=NUMBER_COLOR)
    write_slot(find_slot(slide, "chapter-title-slot", 2), title, size_pt=36, bold=True, color=TITLE_COLOR)
    write_slot(find_slot(slide, "chapter-desc-slot", 3), description, size_pt=24, bold=False, color=DESC_COLOR)


def build_section_pptx(template: Path, outline_rows: list[dict[str, str]], names: dict[str, str], dest: Path) -> None:
    shutil.copy2(template, dest)
    prs = Presentation(str(dest))
    layout = find_layout(prs, "Section")
    for index in range(len(prs.slides) - 1, -1, -1):
        delete_slide(prs, index)

    for row in outline_rows:
        chinese = row["Member"]
        if chinese not in names:
            raise SystemExit(f"缺少英文名：{chinese}")
        slide = prs.slides.add_slide(layout)
        fill_section_slide(
            slide,
            english_name=names[chinese],
            number=f"{int(row['No.']):02d}",
            title=row["Section"],
            description=row["Description"],
        )
    prs.save(str(dest))


def main() -> int:
    args = parse_args()
    template = Path(args.template).expanduser().resolve()
    outline = Path(args.outline).expanduser().resolve()
    members = Path(args.members).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()

    for path, label in ((template, "模板"), (outline, "Outline.md"), (members, "成员英文名表")):
        if not path.exists():
            print(f"找不到{label}：{path}", file=sys.stderr)
            return 1
    if output.suffix.lower() != ".html":
        print(f"小章页输出必须是 .html：{output}", file=sys.stderr)
        return 1

    outline_rows = load_outline(outline)
    names = load_member_names(members)
    output.parent.mkdir(parents=True, exist_ok=True)

    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    from pptx_to_html import build_html, export_slides_with_powerpoint, slide_labels

    with tempfile.TemporaryDirectory(prefix="section_pages_") as tmp:
        temp_pptx = Path(tmp) / "section-pages.pptx"
        build_section_pptx(template, outline_rows, names, temp_pptx)
        labels = slide_labels(temp_pptx)
        images = export_slides_with_powerpoint(temp_pptx, Path(tmp), 1920, 1080)
        output.write_text(build_html(args.title, labels, images), encoding="utf-8")

    print(f"Wrote {output} ({len(outline_rows)} section pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
