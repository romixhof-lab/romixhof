#!/usr/bin/env python3
"""Create a categorized contact sheet from manifest slots and optional PDF extractions."""

from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "src/data/image-manifest.json"
OUTPUT_PATH = ROOT / "reference/reports/asset-contact-sheet.jpg"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BG = (12, 12, 11)
GOLD = (212, 175, 55)
IVORY = (247, 243, 232)
MUTED = (188, 173, 137)
TILE_W, TILE_H = 350, 247
COLS = 4


def font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    cards: list[dict[str, str]] = []
    for asset in manifest["assets"]:
        output = ROOT / asset["outputPath"]
        cards.append({
            "path": str(output), "title": asset["title"], "filename": asset["expectedFilename"],
            "dimensions": f"{asset['width']} × {asset['height']}  ·  {asset['aspectRatio']}",
            "status": "PLACEHOLDER" if asset.get("isPlaceholder") else f"{asset.get('assetStatus', '').upper()} · {asset.get('approvalStatus', '').upper()}",
        })
    extracted_dir = ROOT / "reference/extracted"
    if extracted_dir.exists():
        for path in sorted(p for p in extracted_dir.iterdir() if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}):
            try:
                with Image.open(path) as source:
                    dimensions = f"{source.width} × {source.height}  ·  PDF EXTRACT"
            except OSError:
                dimensions = "PDF EXTRACT · unreadable"
            cards.append({"path": str(path), "title": "PDF extraction — review before use", "filename": path.name, "dimensions": dimensions, "status": "NOT PUBLISHED"})

    rows = math.ceil(len(cards) / COLS)
    width = COLS * TILE_W + (COLS + 1) * 18
    header_height = 118
    height = header_height + rows * TILE_H + (rows + 1) * 18
    sheet = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(sheet)
    draw.text((24, 20), "ROMIX  ·  HOUSE OF FLAVOURS", font=font(FONT_BOLD, 27), fill=GOLD)
    draw.text((25, 62), f"IMAGE ASSET CONTACT SHEET  ·  {len(cards)} visual slots", font=font(FONT, 17), fill=IVORY)
    draw.text((25, 89), "Synthetic placeholders are illustrations for development, not restaurant photography.", font=font(FONT, 13), fill=MUTED)

    for index, card in enumerate(cards):
        column, row = index % COLS, index // COLS
        x = 18 + column * (TILE_W + 18)
        y = header_height + 18 + row * (TILE_H + 18)
        draw.rounded_rectangle((x, y, x + TILE_W, y + TILE_H), radius=11, fill=(26, 25, 22), outline=(89, 72, 39), width=1)
        image_path = Path(card["path"])
        preview_box = (x + 10, y + 10, x + TILE_W - 10, y + 157)
        try:
            with Image.open(image_path) as source:
                preview = ImageOps.contain(source.convert("RGB"), (preview_box[2] - preview_box[0], preview_box[3] - preview_box[1]), method=Image.Resampling.LANCZOS)
            px = preview_box[0] + (preview_box[2] - preview_box[0] - preview.width) // 2
            py = preview_box[1] + (preview_box[3] - preview_box[1] - preview.height) // 2
            sheet.paste(preview, (px, py))
        except OSError:
            draw.rectangle(preview_box, fill=(49, 24, 22))
            draw.text((preview_box[0] + 12, preview_box[1] + 12), "MISSING OR UNREADABLE", font=font(FONT_BOLD, 14), fill=(240, 139, 118))
        title = card["title"][:42]
        filename = card["filename"][:43]
        draw.text((x + 13, y + 166), title, font=font(FONT_BOLD, 15), fill=IVORY)
        draw.text((x + 13, y + 190), filename, font=font(FONT, 12), fill=GOLD)
        draw.text((x + 13, y + 211), card["dimensions"], font=font(FONT, 11), fill=MUTED)
        draw.text((x + TILE_W - 12, y + 211), card["status"], font=font(FONT_BOLD, 10), fill=GOLD, anchor="ra")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUTPUT_PATH, format="JPEG", quality=88, optimize=True, progressive=True)
    print(f"Created {OUTPUT_PATH.relative_to(ROOT)} ({sheet.width}x{sheet.height}, {OUTPUT_PATH.stat().st_size} bytes) with {len(cards)} cards.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
