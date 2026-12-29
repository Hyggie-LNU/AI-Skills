#!/usr/bin/env python3
"""Convert a PPTX deck into a self-contained, keyboard-navigable HTML file.

On Windows this uses PowerPoint to export each slide, so the HTML matches the
original template chrome, fonts, and layout. Images are embedded as base64.

Usage:
    python scripts/pptx_to_html.py deck.pptx -o deck.html
    python scripts/pptx_to_html.py deck.pptx -o deck.html --width 1920 --height 1080
"""

from __future__ import annotations

import argparse
import base64
import html
import sys
import tempfile
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert PPTX slides to a single HTML deck.")
    parser.add_argument("pptx", help="Path to the source .pptx file")
    parser.add_argument("-o", "--output", help="Output HTML path (default: <stem>.html beside the PPTX)")
    parser.add_argument("--width", type=int, default=1920, help="Exported slide width in pixels")
    parser.add_argument("--height", type=int, default=1080, help="Exported slide height in pixels")
    parser.add_argument("--title", help="HTML document title (default: PPTX stem)")
    return parser.parse_args()


def slide_labels(pptx_path: Path) -> list[str]:
    try:
        from pptx import Presentation
    except ImportError:
        return []

    prs = Presentation(str(pptx_path))
    labels: list[str] = []
    for index, slide in enumerate(prs.slides, 1):
        layout = slide.slide_layout.name if slide.slide_layout is not None else f"Slide {index}"
        labels.append(layout)
    return labels


def export_slides_with_powerpoint(pptx_path: Path, out_dir: Path, width: int, height: int) -> list[Path]:
    try:
        import win32com.client
    except ImportError as exc:
        raise SystemExit("需要 pywin32，才能调用本机 PowerPoint 导出幻灯片。") from exc

    started = False
    try:
        ppt = win32com.client.GetActiveObject("PowerPoint.Application")
    except Exception:
        ppt = win32com.client.Dispatch("PowerPoint.Application")
        started = True

    ppt.Visible = 1
    pres = None
    exported: list[Path] = []
    try:
        pres = ppt.Presentations.Open(str(pptx_path), WithWindow=False)
        count = int(pres.Slides.Count)
        if count < 1:
            raise SystemExit(f"PPTX 里没有幻灯片：{pptx_path}")
        for index in range(1, count + 1):
            dest = out_dir / f"slide_{index:02d}.png"
            pres.Slides(index).Export(str(dest), "PNG", width, height)
            if not dest.exists() or dest.stat().st_size == 0:
                raise SystemExit(f"第 {index} 页导出失败：{dest}")
            exported.append(dest)
    finally:
        if pres is not None:
            pres.Close()
        if started:
            ppt.Quit()
    return exported


def png_data_uri(path: Path) -> str:
    payload = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{payload}"


def build_html(title: str, labels: list[str], images: list[Path]) -> str:
    slides_html = []
    for index, image in enumerate(images, 1):
        label = labels[index - 1] if index - 1 < len(labels) else f"Slide {index}"
        safe_label = html.escape(label)
        slides_html.append(
            "    <section class=\"slide{active}\" data-index=\"{index}\" data-label=\"{label}\">\n"
            "      <img src=\"{src}\" alt=\"Slide {index}: {label}\" />\n"
            "    </section>".format(
                active=" is-active" if index == 1 else "",
                index=index,
                label=safe_label,
                src=png_data_uri(image),
            )
        )

    first_label = html.escape(labels[0] if labels else "Slide 1")
    total = len(images)
    joined = "\n".join(slides_html)
    safe_title = html.escape(title)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{safe_title}</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      height: 100%;
      background: #1b1b1b;
      color: #f4f4f4;
      font-family: Calibri, "Segoe UI", sans-serif;
    }}
    .stage {{
      height: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 48px 24px 56px;
    }}
    .deck {{
      position: relative;
      width: min(100%, calc((100vh - 104px) * 16 / 9));
      aspect-ratio: 16 / 9;
      background: #000;
      box-shadow: 0 12px 40px rgba(0, 0, 0, 0.45);
      cursor: pointer;
    }}
    body.is-presenting {{
      background: #000;
    }}
    body.is-presenting .stage {{
      padding: 0;
      background: #000;
    }}
    body.is-presenting .deck {{
      width: min(100vw, calc(100vh * 16 / 9));
      height: min(100vh, calc(100vw * 9 / 16));
      box-shadow: none;
    }}
    body.is-presenting .bar {{
      display: none;
    }}
    .slide {{
      display: none;
      width: 100%;
      height: 100%;
    }}
    .slide.is-active {{ display: block; }}
    .slide img {{
      display: block;
      width: 100%;
      height: 100%;
      object-fit: contain;
      background: #fff;
    }}
    .bar {{
      position: fixed;
      left: 0;
      right: 0;
      bottom: 0;
      height: 40px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 0 16px;
      background: rgba(20, 20, 20, 0.92);
      font-size: 14px;
    }}
    .bar button {{
      font: inherit;
      color: #fff;
      background: #b22222;
      border: 0;
      padding: 4px 12px;
      cursor: pointer;
    }}
    .hint {{ opacity: 0.75; }}
  </style>
</head>
<body>
  <div class="stage">
    <div class="deck" id="deck">
{joined}
    </div>
  </div>
  <div class="bar">
    <button type="button" id="prev">Prev</button>
    <div><span id="label">{first_label}</span> · <span id="counter">1 / {total}</span></div>
    <div class="hint">Click halves, wheel, Prev/Next, F5 present, Esc exit</div>
    <button type="button" id="present">Present</button>
    <button type="button" id="next">Next</button>
  </div>
  <script>
    const slides = Array.from(document.querySelectorAll(".slide"));
    const labelEl = document.getElementById("label");
    const counterEl = document.getElementById("counter");
    let index = 0;

    function show(nextIndex) {{
      index = Math.max(0, Math.min(slides.length - 1, nextIndex));
      slides.forEach((slide, i) => slide.classList.toggle("is-active", i === index));
      labelEl.textContent = slides[index].dataset.label;
      counterEl.textContent = (index + 1) + " / " + slides.length;
    }}

    let usedNativeFullscreen = false;

    function isFullscreen() {{
      return Boolean(document.fullscreenElement || document.webkitFullscreenElement);
    }}

    function enterPresent() {{
      document.body.classList.add("is-presenting");
      const root = document.documentElement;
      const request = root.requestFullscreen || root.webkitRequestFullscreen;
      if (!request) return;
      Promise.resolve(request.call(root)).then(() => {{
        usedNativeFullscreen = isFullscreen();
      }}).catch(() => {{
        usedNativeFullscreen = false;
      }});
    }}

    function exitPresent() {{
      document.body.classList.remove("is-presenting");
      usedNativeFullscreen = false;
      if (!isFullscreen()) return;
      const exit = document.exitFullscreen || document.webkitExitFullscreen;
      if (exit) {{
        Promise.resolve(exit.call(document)).catch(() => {{}});
      }}
    }}

    function onFullscreenChange() {{
      if (isFullscreen()) {{
        usedNativeFullscreen = true;
        document.body.classList.add("is-presenting");
        return;
      }}
      if (usedNativeFullscreen) {{
        usedNativeFullscreen = false;
        document.body.classList.remove("is-presenting");
      }}
    }}

    document.getElementById("prev").addEventListener("click", () => show(index - 1));
    document.getElementById("next").addEventListener("click", () => show(index + 1));
    document.getElementById("present").addEventListener("click", enterPresent);
    document.getElementById("deck").addEventListener("click", (event) => {{
      const rect = event.currentTarget.getBoundingClientRect();
      const goNext = event.clientX > rect.left + rect.width / 2;
      show(index + (goNext ? 1 : -1));
    }});
    let wheelLocked = false;
    document.addEventListener("wheel", (event) => {{
      event.preventDefault();
      if (wheelLocked || Math.abs(event.deltaY) < 8) return;
      wheelLocked = true;
      show(index + (event.deltaY > 0 ? 1 : -1));
      window.setTimeout(() => {{ wheelLocked = false; }}, 280);
    }}, {{ passive: false }});
    document.addEventListener("fullscreenchange", onFullscreenChange);
    document.addEventListener("webkitfullscreenchange", onFullscreenChange);
    document.addEventListener("keydown", (event) => {{
      if (event.key === "F5") {{
        event.preventDefault();
        enterPresent();
      }} else if (event.key === "Escape") {{
        event.preventDefault();
        exitPresent();
      }} else if (event.key === "ArrowRight" || event.key === " " || event.key === "PageDown") {{
        event.preventDefault();
        show(index + 1);
      }} else if (event.key === "ArrowLeft" || event.key === "PageUp") {{
        event.preventDefault();
        show(index - 1);
      }} else if (event.key === "Home") {{
        event.preventDefault();
        show(0);
      }} else if (event.key === "End") {{
        event.preventDefault();
        show(slides.length - 1);
      }}
    }});
  </script>
</body>
</html>
"""


def main() -> int:
    args = parse_args()
    pptx_path = Path(args.pptx).expanduser().resolve()
    if not pptx_path.exists():
        print(f"找不到 PPTX：{pptx_path}", file=sys.stderr)
        return 1
    if pptx_path.suffix.lower() != ".pptx":
        print(f"只接受 .pptx：{pptx_path}", file=sys.stderr)
        return 1

    output_path = Path(args.output).expanduser().resolve() if args.output else pptx_path.with_suffix(".html")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    labels = slide_labels(pptx_path)
    with tempfile.TemporaryDirectory(prefix="pptx_to_html_") as tmp:
        images = export_slides_with_powerpoint(pptx_path, Path(tmp), args.width, args.height)
        if labels and len(labels) != len(images):
            print(
                f"警告：python-pptx 读到 {len(labels)} 页，PowerPoint 导出 {len(images)} 页。",
                file=sys.stderr,
            )
        html_text = build_html(args.title or pptx_path.stem, labels, images)
        output_path.write_text(html_text, encoding="utf-8")

    print(f"Wrote {output_path} ({len(images)} slides)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
