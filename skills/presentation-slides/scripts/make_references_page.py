#!/usr/bin/env python3
"""Fill the template References layout and write a one-slide HTML page.

Usage:
    python scripts/make_references_page.py --template TemplateSlide.pptx --references References.md -o references.html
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
from pptx.util import Emu, Pt


TITLE_COLOR = RGBColor(0xE3, 0x1E, 0x27)
BODY_COLOR = RGBColor(0x18, 0x18, 0x18)
HANGING = Emu(228600)  # 0.25 inch


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Make a one-slide References HTML page from the template.")
    parser.add_argument("--template", required=True, help="Path to TemplateSlide.pptx")
    parser.add_argument("--references", required=True, help="Path to References.md or a text file of APA entries")
    parser.add_argument("-o", "--output", required=True, help="Output HTML path")
    parser.add_argument("--title", default="References", help="Slide title")
    return parser.parse_args()


def load_entries(path: Path) -> list[str]:
    entries: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^[-*]\s+", "", line)
        entries.append(line)
    if not entries:
        raise SystemExit(f"References 文件里没有条目：{path}")
    return entries


def delete_slide(prs: Presentation, index: int) -> None:
    slide_id = prs.slides._sldIdLst[index]
    rel_id = slide_id.get(qn("r:id"))
    prs.part.drop_rel(rel_id)
    prs.slides._sldIdLst.remove(slide_id)


def find_references_slide_index(prs: Presentation) -> int:
    for index, slide in enumerate(prs.slides):
        if slide.slide_layout.name == "References":
            return index
    raise SystemExit("模板里找不到 References 版式页")


def set_run_font(run, *, name: str, size_pt: float, bold: bool | None, color: RGBColor, italic: bool = False) -> None:
    run.font.name = name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    latin = rpr.find(qn("a:latin"))
    if latin is None:
        latin = rpr.makeelement(qn("a:latin"), {})
        rpr.append(latin)
    latin.set("typeface", name)
    ea = rpr.find(qn("a:ea"))
    if ea is None:
        ea = rpr.makeelement(qn("a:ea"), {})
        rpr.append(ea)
    ea.set("typeface", name)


def clear_text_frame(text_frame) -> None:
    text_frame.clear()
    text_frame.word_wrap = True


def write_title(shape, title: str) -> None:
    tf = shape.text_frame
    clear_text_frame(tf)
    paragraph = tf.paragraphs[0]
    paragraph.alignment = PP_ALIGN.LEFT
    run = paragraph.add_run()
    run.text = title
    set_run_font(run, name="Calibri", size_pt=36, bold=True, color=TITLE_COLOR)


def add_apa_runs(paragraph, text: str) -> None:
    parts = re.split(r"(\*[^*]+\*)", text)
    for part in parts:
        if not part:
            continue
        italic = part.startswith("*") and part.endswith("*") and len(part) >= 2
        run = paragraph.add_run()
        run.text = part[1:-1] if italic else part
        set_run_font(run, name="Calibri", size_pt=12, bold=False, color=BODY_COLOR, italic=italic)


def write_references(shape, entries: list[str]) -> None:
    tf = shape.text_frame
    clear_text_frame(tf)
    for index, entry in enumerate(entries):
        paragraph = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        paragraph.alignment = PP_ALIGN.LEFT
        paragraph.level = 0
        paragraph.space_after = Pt(10)
        paragraph.line_spacing = 1.15
        p_pr = paragraph._p.get_or_add_pPr()
        p_pr.set("marL", str(int(HANGING)))
        p_pr.set("indent", str(int(-HANGING)))
        add_apa_runs(paragraph, entry)


def fill_references_slide(slide, title: str, entries: list[str]) -> None:
    title_shape = None
    body_shape = None
    for shape in slide.shapes:
        if shape.name.startswith("page-title-slot"):
            title_shape = shape
        elif shape.name.startswith("references-body-slot"):
            body_shape = shape
    if title_shape is None or body_shape is None:
        raise SystemExit("References 页缺少 page-title-slot 或 references-body-slot")
    write_title(title_shape, title)
    write_references(body_shape, entries)


def main() -> int:
    args = parse_args()
    template = Path(args.template).expanduser().resolve()
    references = Path(args.references).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    if not template.exists():
        print(f"找不到模板：{template}", file=sys.stderr)
        return 1
    if not references.exists():
        print(f"找不到 References 文件：{references}", file=sys.stderr)
        return 1

    entries = load_entries(references)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() != ".html":
        print(f"References 页输出必须是 .html：{output}", file=sys.stderr)
        return 1

    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    from pptx_to_html import build_html, export_slides_with_powerpoint, slide_labels

    with tempfile.TemporaryDirectory(prefix="references_page_") as tmp:
        temp_pptx = Path(tmp) / "references.pptx"
        shutil.copy2(template, temp_pptx)
        prs = Presentation(str(temp_pptx))
        keep = find_references_slide_index(prs)
        fill_references_slide(prs.slides[keep], args.title, entries)
        for index in range(len(prs.slides) - 1, -1, -1):
            if index != keep:
                delete_slide(prs, index)
        prs.save(str(temp_pptx))

        labels = slide_labels(temp_pptx) or [args.title]
        images = export_slides_with_powerpoint(temp_pptx, Path(tmp), 1920, 1080)
        output.write_text(build_html(args.title, labels, images), encoding="utf-8")

    print(f"Wrote {output} ({len(entries)} references)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
