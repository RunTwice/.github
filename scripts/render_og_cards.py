#!/usr/bin/env python3
"""Render RunTwice Design Language v1.0.0 1200x630 PNG social preview cards.

Generates crisp 2x-supersampled PNGs using Pillow and system DejaVu fonts:
  - runtwice-og.png (generic fallback, see BRAND.md for localized page cards)
  - racepin-og.png
  - subsim-og.png
"""
from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
W, H = 1200 * SCALE, 630 * SCALE

SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
MONO_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

# RunTwice Design Language v1.0.0 tokens
BG = "#fcfdfc"
INK = "#0f172a"
BODY = "#405066"
LINE = "#d9e2e7"
CONSOLE = "#0f172a"
CONSOLE_LINE = "#263449"
CONSOLE_INK = "#f4f8ff"
CONSOLE_MUTED = "#bdcfe4"
PASS_DARK = "#34d399"
FAIL_DARK = "#fb923c"
INFO_DARK = "#38bdf8"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size * SCALE)


def draw_product_icon(draw: ImageDraw.ImageDraw, product: str, x: int, y: int, size: int) -> None:
    s = size
    r = int(s * 0.24)
    draw.rounded_rectangle([x, y, x + s, y + s], radius=r, fill=INK)
    px = lambda v: x + int(v * s / 64)
    py = lambda v: y + int(v * s / 64)
    pw = lambda v: max(2, int(v * s / 64))

    if product == "runtwice":
        # Double chevron >>
        pts1 = [(px(19), py(19)), (px(32), py(32)), (px(19), py(45))]
        pts2 = [(px(34), py(19)), (px(47), py(32)), (px(34), py(45))]
        draw.line(pts1, fill=INFO_DARK, width=pw(5.2), joint="curve")
        draw.line(pts2, fill=PASS_DARK, width=pw(5.2), joint="curve")
        for cx, cy, col in [(19, 19, INFO_DARK), (19, 45, INFO_DARK), (34, 19, PASS_DARK), (34, 45, PASS_DARK), (32, 32, INFO_DARK), (47, 32, PASS_DARK)]:
            rad = pw(2.6)
            draw.ellipse([px(cx) - rad, py(cy) - rad, px(cx) + rad, py(cy) + rad], fill=col)
    elif product == "racepin":
        # Pin head + shaft + rendezvous barrier
        rad = pw(8.5)
        cx, cy = px(32), py(24)
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=FAIL_DARK, width=pw(4.4))
        draw.line([(px(32), py(33)), (px(32), py(47))], fill=INFO_DARK, width=pw(4.6))
        draw.line([(px(16), py(48)), (px(48), py(48))], fill=PASS_DARK, width=pw(4.6))
        for ex, ey, col in [(16, 48, PASS_DARK), (48, 48, PASS_DARK)]:
            er = pw(2.3)
            draw.ellipse([px(ex) - er, py(ey) - er, px(ex) + er, py(ey) + er], fill=col)
    elif product == "subsim":
        # 2x2 deterministic simulation grid
        draw.rounded_rectangle([px(14), py(14), px(29), py(29)], radius=pw(3.5), fill=INFO_DARK)
        draw.rounded_rectangle([px(35), py(14), px(50), py(29)], radius=pw(3.5), fill="#334155", outline="#64748b", width=pw(2))
        draw.rounded_rectangle([px(14), py(35), px(29), py(50)], radius=pw(3.5), fill="#334155", outline="#64748b", width=pw(2))
        draw.rounded_rectangle([px(35), py(35), px(50), py(50)], radius=pw(3.5), fill=PASS_DARK)


def render_card(spec: dict, out_path: Path) -> None:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Top product identity bar (thin crisp edge)
    draw.rectangle([0, 0, W, 12 * SCALE], fill=spec["product_light"])

    # Subtle outer border
    draw.rectangle([0, 0, W - 1, H - 1], outline=LINE, width=2 * SCALE)

    # Left column: Editorial Paper
    lx = 68 * SCALE
    # Eyebrow with product badge
    draw_product_icon(draw, spec["id"], lx, 64 * SCALE, 62 * SCALE)
    draw.text((lx + 80 * SCALE, 74 * SCALE), spec["eyebrow"], font=font(MONO_BOLD, 20), fill=spec["product_light"])
    draw.text((lx + 80 * SCALE, 102 * SCALE), spec["version"], font=font(MONO_REG, 16), fill=BODY)

    # Main title
    draw.text((lx, 174 * SCALE), spec["title"], font=font(SANS_BOLD, 58), fill=INK)

    # Two-line value prop
    ty = 264 * SCALE
    for line in spec["subtitle_lines"]:
        draw.text((lx, ty), line, font=font(SANS_REG, 25), fill=BODY)
        ty += 37 * SCALE

    # Subtle divider + slogan footer
    draw.line([(lx, 500 * SCALE), (540 * SCALE, 500 * SCALE)], fill=LINE, width=2 * SCALE)
    draw.text((lx, 524 * SCALE), "Once to reproduce. Twice to verify.", font=font(SANS_BOLD, 19), fill=INK)
    draw.text((lx, 556 * SCALE), spec["url"], font=font(MONO_REG, 16), fill="#006b5b")

    # Right column: Dark Evidence Console
    cx1, cy1, cx2, cy2 = 588 * SCALE, 64 * SCALE, 1132 * SCALE, 566 * SCALE
    draw.rounded_rectangle([cx1, cy1, cx2, cy2], radius=22 * SCALE, fill=CONSOLE, outline=CONSOLE_LINE, width=2 * SCALE)

    # Console header bar
    draw.text((cx1 + 34 * SCALE, cy1 + 30 * SCALE), spec["console_file"], font=font(MONO_BOLD, 19), fill=PASS_DARK)
    tw_tag = draw.textbbox((0, 0), spec["console_tag"], font=font(MONO_REG, 17))[2]
    draw.text((cx2 - 34 * SCALE - tw_tag, cy1 + 31 * SCALE), spec["console_tag"], font=font(MONO_REG, 17), fill=CONSOLE_MUTED)
    draw.line([(cx1 + 30 * SCALE, cy1 + 72 * SCALE), (cx2 - 30 * SCALE, cy1 + 72 * SCALE)], fill=CONSOLE_LINE, width=2 * SCALE)

    # Console evidence rows (oversized for 300px thumbnail legibility)
    ry = cy1 + 102 * SCALE
    row_h = 114 * SCALE
    for i, row in enumerate(spec["rows"]):
        if row.get("highlight"):
            draw.rounded_rectangle(
                [cx1 + 22 * SCALE, ry - 12 * SCALE, cx2 - 22 * SCALE, ry + 86 * SCALE],
                radius=12 * SCALE,
                fill="#162d3d",
            )
        draw.text((cx1 + 34 * SCALE, ry), row["label"], font=font(MONO_REG, 20), fill=CONSOLE_MUTED)
        draw.text((cx1 + 34 * SCALE, ry + 34 * SCALE), row["value"], font=font(MONO_BOLD, 28), fill=row["color"])
        if i < len(spec["rows"]) - 1:
            draw.line(
                [(cx1 + 34 * SCALE, ry + row_h - 14 * SCALE), (cx2 - 34 * SCALE, ry + row_h - 14 * SCALE)],
                fill=CONSOLE_LINE,
                width=2 * SCALE,
            )
        ry += row_h

    # Console footer caption
    draw.text((cx1 + 34 * SCALE, cy2 - 52 * SCALE), spec["console_foot"], font=font(SANS_REG, 17), fill=CONSOLE_MUTED)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.resize((1200, 630), Image.Resampling.LANCZOS).save(out_path, "PNG", optimize=True)


CARDS = [
    {
        "id": "runtwice",
        "out": "runtwice-og.png",
        "eyebrow": "RUNTWICE",
        "version": "Testing toolkit for coding agents",
        "product_light": "#006b5b",
        "title": "RunTwice",
        "subtitle_lines": [
            "Catch regressions earlier",
            "with the tests you already have.",
            "Try a focused mutation test.",
        ],
        "url": "runtwice.github.io/runtwice",
        "console_file": "pricing.py",
        "console_tag": ">= 100  ->  > 100",
        "rows": [
            {"label": "Order total = 100", "value": "90  ->  100", "color": "#ffd797", "highlight": True},
            {"label": "tests_a (50, 200)", "value": "SURVIVED: 1  (missed)", "color": FAIL_DARK},
            {"label": "tests_b (99, 100, 200)", "value": "KILLED: 1  (caught)", "color": PASS_DARK},
        ],
        "console_foot": "Both suites pass on original code. Only one catches it.",
    },
    {
        "id": "racepin",
        "out": "racepin-og.png",
        "eyebrow": "RUNTWICE / RACEPIN",
        "version": "Linux x86_64 · DR0-DR3 · v0.1.3",
        "product_light": "#ea580c",
        "title": "racepin",
        "subtitle_lines": [
            "Reproduce hidden thread races",
            "without recompiling or root.",
            "Hardware rendezvous barrier.",
        ],
        "url": "runtwice.github.io/racepin",
        "console_file": "bank_race",
        "console_tag": "PTRACE_SEIZE · DR0-DR3",
        "rows": [
            {"label": "Native execution (5 runs)", "value": "0/5 fail · exit 0", "color": CONSOLE_MUTED},
            {"label": "barrier b-first (25 ms)", "value": "OVERDRAFT · exit 42", "color": FAIL_DARK, "highlight": True},
            {"label": "Receipt verdict", "value": "triggered · hits: 2", "color": PASS_DARK},
        ],
        "console_foot": "Receipt proves the race window actually executed.",
    },
    {
        "id": "subsim",
        "out": "subsim-og.png",
        "eyebrow": "RUNTWICE / SUBSIM",
        "version": "C++17 Header-Only DST · v0.1.2",
        "product_light": "#0369a1",
        "title": "subsim",
        "subtitle_lines": [
            "Deterministic simulation testing",
            "for C++17 modules.",
            "Auto-shrink & SHA-256 replay.",
        ],
        "url": "runtwice.github.io/subsim",
        "console_file": "wal_kv",
        "console_tag": "CrashModel::TornWrite",
        "rows": [
            {"label": "before/ · 100 seeds", "value": "FAIL seed=2 · 2 ops", "color": FAIL_DARK, "highlight": True},
            {"label": "subsim replay · SHA-256", "value": "REPRODUCED_VERIFIED", "color": INFO_DARK},
            {"label": "after/ · 500 seeds + ASan", "value": "PASS · 822 faults · 98 ms", "color": PASS_DARK},
        ],
        "console_foot": "Anti-shadowing -MMD audit rejects stubbed SUTs.",
    },
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args()
    for spec in CARDS:
        dest = args.out_dir / spec["out"]
        render_card(spec, dest)
        print(f"Wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
