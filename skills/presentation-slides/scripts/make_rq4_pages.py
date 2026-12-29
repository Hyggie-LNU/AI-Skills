#!/usr/bin/env python3
"""Build RQ4 body pages from the template and write HTML. No PPTX is kept."""

from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt


TITLE_COLOR = RGBColor(0x18, 0x18, 0x18)
ACCENT_COLOR = RGBColor(0xE3, 0x1E, 0x27)
BODY_COLOR = RGBColor(0x18, 0x18, 0x18)
MUTED_COLOR = RGBColor(0x75, 0x79, 0x7C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEADER_BG = RGBColor(0xE3, 0x1E, 0x27)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Make RQ4 body-page HTML from the template.")
    parser.add_argument("--template", required=True)
    parser.add_argument("--assets", required=True, help="Folder with RQ4 images")
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("--title", default="RQ4")
    return parser.parse_args()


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


def find_slot(slide, prefix: str, fallback_index: int | None = None):
    for shape in slide.shapes:
        if shape.name.startswith(prefix):
            return shape
    if fallback_index is not None:
        placeholders = [shape for shape in slide.shapes if shape.is_placeholder]
        if 0 <= fallback_index < len(placeholders):
            return placeholders[fallback_index]
    raise SystemExit(f"缺少槽位：{prefix}")


def write_lines(shape, lines: list[str], *, size_pt: float, bold: bool | None, color: RGBColor) -> None:
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    for index, line in enumerate(lines):
        paragraph = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        paragraph.alignment = PP_ALIGN.LEFT
        paragraph.space_after = Pt(6)
        run = paragraph.add_run()
        run.text = line
        set_run_font(run, size_pt=size_pt, bold=bold, color=color)


def write_title(slide, text: str) -> None:
    write_lines(find_slot(slide, "page-title-slot", 0), [text], size_pt=36, bold=True, color=TITLE_COLOR)


def write_source(slide, text: str) -> None:
    placeholders = [shape for shape in slide.shapes if shape.is_placeholder]
    write_lines(find_slot(slide, "source-slot", len(placeholders) - 1), [text], size_pt=12, bold=False, color=MUTED_COLOR)


def clear_slot(slide, prefix: str, fallback_index: int) -> None:
    shape = find_slot(slide, prefix, fallback_index)
    if shape.has_text_frame:
        shape.text_frame.clear()


def set_cell(cell, text: str, *, size_pt: float, bold: bool, color: RGBColor, fill: RGBColor | None = None) -> None:
    cell.text_frame.clear()
    cell.text_frame.word_wrap = True
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    paragraph = cell.text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.LEFT
    run = paragraph.add_run()
    run.text = text
    set_run_font(run, size_pt=size_pt, bold=bold, color=color)
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    tc_pr = cell._tc.get_or_add_tcPr()
    for attr, value in (("marL", "50000"), ("marR", "50000"), ("marT", "20000"), ("marB", "20000")):
        tc_pr.set(attr, value)


def add_table(slide, rows: list[list[str]], left: int, top: int, width: int, height: int) -> None:
    table_shape = slide.shapes.add_table(len(rows), len(rows[0]), Emu(left), Emu(top), Emu(width), Emu(height))
    table = table_shape.table
    row_height = int(height / len(rows))
    for r, row in enumerate(rows):
        table.rows[r].height = Emu(row_height)
        for c, value in enumerate(row):
            header = r == 0
            set_cell(
                table.cell(r, c),
                value,
                size_pt=16 if not header else 16,
                bold=header,
                color=WHITE if header else BODY_COLOR,
                fill=HEADER_BG if header else None,
            )


def render_table_png(rows: list[list[str]], dest: Path, width: int = 1600, height: int = 620) -> None:
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    try:
        header_font = ImageFont.truetype("calibri.ttf", 22)
        body_font = ImageFont.truetype("calibri.ttf", 20)
    except OSError:
        header_font = ImageFont.load_default()
        body_font = header_font
    col_widths = [420, 620, 560]
    row_h = height // len(rows)
    y = 0
    for r, row in enumerate(rows):
        x = 0
        fill = (227, 30, 39) if r == 0 else ((245, 247, 250) if r % 2 else (255, 255, 255))
        text_fill = (255, 255, 255) if r == 0 else (24, 24, 24)
        font = header_font if r == 0 else body_font
        for c, value in enumerate(row):
            draw.rectangle([x, y, x + col_widths[c], y + row_h], fill=fill, outline=(220, 220, 220))
            words = value.split()
            lines: list[str] = []
            current = ""
            for word in words:
                trial = word if not current else current + " " + word
                if draw.textlength(trial, font=font) <= col_widths[c] - 20:
                    current = trial
                else:
                    if current:
                        lines.append(current)
                    current = word
            if current:
                lines.append(current)
            text_y = y + 6
            for line in lines[:2]:
                draw.text((x + 10, text_y), line, fill=text_fill, font=font)
                text_y += 22
            x += col_widths[c]
        y += row_h
    image.save(dest)


def add_picture_fit(slide, path: Path, left: int, top: int, max_width: int, max_height: int) -> None:
    pic = slide.shapes.add_picture(str(path), Emu(left), Emu(top))
    image_ratio = pic.width / pic.height
    box_ratio = max_width / max_height
    if image_ratio > box_ratio:
        pic.width = Emu(max_width)
        pic.height = Emu(int(max_width / image_ratio))
    else:
        pic.height = Emu(max_height)
        pic.width = Emu(int(max_height * image_ratio))
    pic.left = Emu(left + (max_width - pic.width) // 2)
    pic.top = Emu(top + (max_height - pic.height) // 2)


def build_pptx(template: Path, assets: Path, dest: Path) -> None:
    table_png = dest.parent / "preprocess_table.png"
    pies = assets / "rq4_final_dropone_pies.png"
    recs = assets / "RQ4_Recs.png"
    city = assets / "rq4_final_logit_city_table.png"
    resort = assets / "rq4_final_logit_resort_table.png"
    for path in (pies, recs, city, resort):
        if not path.exists():
            raise SystemExit(f"缺少图片：{path}")

    shutil.copy2(template, dest)
    prs = Presentation(str(dest))
    for index in range(len(prs.slides) - 1, -1, -1):
        delete_slide(prs, index)

    # Page 1: modelling scope
    slide = prs.slides.add_slide(find_layout(prs, "Contrast"))
    write_title(slide, "Modelling Scope")
    write_lines(find_slot(slide, "left-title-slot", 1), ["Potential High-Value Customers"], size_pt=28, bold=True, color=ACCENT_COLOR)
    write_lines(
        find_slot(slide, "left-body-slot", 2),
        [
            "All orders with Sales > the Sales Cutoff in RQ1",
            "Y = 1: Check-out",
            "Y = 0: Cancelled and reservation_status != No-Show",
        ],
        size_pt=20,
        bold=False,
        color=BODY_COLOR,
    )
    write_lines(find_slot(slide, "right-title-slot", 3), ["Selected Variables"], size_pt=28, bold=True, color=ACCENT_COLOR)
    write_lines(
        find_slot(slide, "right-body-slot", 4),
        ["adr", "agent", "deposit_type", "distribution_channel", "market_segment", "meal"],
        size_pt=24,
        bold=False,
        color=BODY_COLOR,
    )
    write_source(slide, "Exclude personal reason, Related & Controllable")

    # Page 2: preprocessing table
    slide = prs.slides.add_slide(find_layout(prs, "Open Brief"))
    write_title(slide, "Preprocessing")
    clear_slot(slide, "brief-body-slot", 1)
    render_table_png(
        [
            ["Attributes", "Preprocess", "Reason"],
            ["adr", "No process", "only has a little right-skew with skewness < 1"],
            ["agent", "Not Join", "Strongly depends on market_segment"],
            ["deposit_type=Refundable", "Exclude", "too few data"],
            ["deposit_type=Non Refund", "Exclude", "extreme cancel rate (over 99%)"],
            ["deposit_type=No Deposit", "Include", ""],
            ["distribution_channel", "Not Join", "Strongly depends on market_segment"],
            ["market_segment", "Online TA, Offline TA/TO, Direct, Groups, Others", "The percentage of Others is much too small"],
            ["meal (City Hotel)", "BB, HB, SC (No process)", ""],
            ["meal (Resort Hotel)", "BB, HB, Others", "The percentage of Others is much too small"],
        ],
        table_png,
    )
    add_picture_fit(slide, table_png, 609600, 2100000, 10972800, 3800000)
    write_source(slide, "How preprocess & Why, NEXT: Contribution Percentage")

    # Page 3: contribution pies
    slide = prs.slides.add_slide(find_layout(prs, "Open Brief"))
    write_title(slide, "Contribution Pies")
    write_lines(
        find_slot(slide, "brief-body-slot", 1),
        ["Normalized then Drop-one to see Delta McFadden R^2"],
        size_pt=20,
        bold=False,
        color=BODY_COLOR,
    )
    add_picture_fit(slide, pies, 609600, 2750000, 10972800, 3150000)
    write_source(slide, "market_segment, Almost 100%, NEXT: coefs")

    # Page 4: coefficient tables
    slide = prs.slides.add_slide(find_layout(prs, "Open Brief"))
    write_title(slide, "Model Results")
    clear_slot(slide, "brief-body-slot", 1)
    add_picture_fit(slide, city, 350000, 2150000, 5700000, 3700000)
    add_picture_fit(slide, resort, 6150000, 2150000, 5700000, 3700000)
    write_source(slide, "market_segment coef<1, Online TA highest cancel rate")

    # Page 5: recommendations
    slide = prs.slides.add_slide(find_layout(prs, "Open Brief"))
    write_title(slide, "Managerial Recommendations")
    write_lines(
        find_slot(slide, "brief-body-slot", 1),
        [
            "Re-think over partnerships",
            "Hands-on experience",
            "Evaluate cancellation performance",
        ],
        size_pt=20,
        bold=False,
        color=BODY_COLOR,
    )
    add_picture_fit(slide, recs, 609600, 3600000, 10972800, 2300000)
    write_source(slide, "Re-think partnerships with Online TA platforms")

    prs.save(str(dest))


def main() -> int:
    args = parse_args()
    template = Path(args.template).expanduser().resolve()
    assets = Path(args.assets).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    if not template.exists():
        print(f"找不到模板：{template}", file=sys.stderr)
        return 1
    if output.suffix.lower() != ".html":
        print(f"正文页输出必须是 .html：{output}", file=sys.stderr)
        return 1

    output.parent.mkdir(parents=True, exist_ok=True)
    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    from pptx_to_html import build_html, export_slides_with_powerpoint, slide_labels

    with tempfile.TemporaryDirectory(prefix="rq4_pages_") as tmp:
        temp_pptx = Path(tmp) / "rq4.pptx"
        build_pptx(template, assets, temp_pptx)
        labels = slide_labels(temp_pptx)
        images = export_slides_with_powerpoint(temp_pptx, Path(tmp), 1920, 1080)
        output.write_text(build_html(args.title, labels, images), encoding="utf-8")

    print(f"Wrote {output} (5 body pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
