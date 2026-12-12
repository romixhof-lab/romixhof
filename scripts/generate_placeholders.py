#!/usr/bin/env python3
"""Generate deterministic, branded illustration placeholders from image-manifest.json."""

from __future__ import annotations

import hashlib
import argparse
import json
import math
import random
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "src/data/image-manifest.json"
FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
GOLD = (212, 175, 55)
CHAMPAGNE = (232, 212, 162)
IVORY = (247, 243, 232)
MUTED = (158, 133, 83)
INK = (8, 8, 8)
SECONDARY = (23, 23, 23)
ACCENTS = [(125, 55, 33), (112, 75, 35), (100, 46, 34), (70, 79, 55), (111, 80, 43)]


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(path, max(8, size))
    except OSError:
        return ImageFont.load_default()


def hex_color(value: str) -> tuple[int, int, int]:
    return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))


def fit_font(text: str, max_width: int, starting_size: int, font_path: str = FONT_REGULAR) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    size = starting_size
    while size > 8:
        font = load_font(font_path, size)
        if font.getlength(text) <= max_width:
            return font
        size -= 2
    return load_font(font_path, 8)


def rounded(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], radius: int, fill: tuple[int, int, int], outline: tuple[int, int, int] | None = None, width: int = 1) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def add_gradient(size: tuple[int, int], seed: int) -> Image.Image:
    width, height = size
    image = Image.new("RGB", size, INK)
    draw = ImageDraw.Draw(image)
    glow = ACCENTS[seed % len(ACCENTS)]
    for y in range(height):
        t = y / max(1, height - 1)
        wave = 0.5 + 0.5 * math.sin(t * math.pi)
        color = tuple(round(8 + (23 - 8) * t + (glow[i] - 8) * wave * 0.10) for i in range(3))
        draw.line((0, y, width, y), fill=color)
    halo = Image.new("RGBA", size, (0, 0, 0, 0))
    halo_draw = ImageDraw.Draw(halo)
    radius = int(min(width, height) * 0.34)
    center = (int(width * 0.5), int(height * 0.43))
    for step in range(18, 0, -1):
        fraction = step / 18
        r = int(radius * fraction)
        alpha = int((1 - fraction) * 10)
        halo_draw.ellipse((center[0] - r, center[1] - r, center[0] + r, center[1] + r), fill=(*glow, alpha))
    halo = halo.filter(ImageFilter.GaussianBlur(max(2, min(width, height) // 28)))
    image = Image.alpha_composite(image.convert("RGBA"), halo).convert("RGB")
    return image


def draw_plate(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int, seed: int) -> None:
    draw.ellipse((cx - radius - 8, cy - radius - 4, cx + radius + 8, cy + radius + 12), fill=(3, 3, 3))
    draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=(31, 28, 23), outline=GOLD, width=max(1, radius // 70))
    inner = int(radius * 0.82)
    draw.ellipse((cx - inner, cy - inner, cx + inner, cy + inner), fill=(230, 224, 205), outline=(183, 151, 77), width=max(1, radius // 100))
    draw.ellipse((cx - int(inner * .79), cy - int(inner * .79), cx + int(inner * .79), cy + int(inner * .79)), fill=(217, 207, 184))
    rng = random.Random(seed)
    for _ in range(17):
        angle = rng.random() * math.tau
        distance = rng.random() * inner * .47
        x = int(cx + math.cos(angle) * distance)
        y = int(cy + math.sin(angle) * distance)
        size = max(4, int(radius * rng.uniform(.045, .11)))
        fill = rng.choice([(174, 77, 43), (203, 133, 50), (96, 110, 59), (240, 217, 157), (139, 54, 40)])
        draw.ellipse((x - size, y - size // 2, x + size, y + size // 2), fill=fill, outline=(112, 70, 37), width=max(1, size // 9))
        if rng.random() > .6:
            draw.ellipse((x - size // 3, y - size // 5, x + size // 3, y + size // 5), fill=(238, 194, 99))
    herb = (106, 129, 66)
    for offset in (-.26, .22, .36):
        x = int(cx + radius * offset)
        y = int(cy - radius * .16)
        draw.ellipse((x - radius * .09, y - radius * .035, x + radius * .09, y + radius * .035), fill=herb)


def draw_handi(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int) -> None:
    draw.ellipse((cx - radius * .83, cy + radius * .40, cx + radius * .83, cy + radius * .62), fill=(4, 4, 4))
    draw.rounded_rectangle((cx - radius * .67, cy - radius * .12, cx + radius * .67, cy + radius * .54), radius=int(radius * .28), fill=(116, 52, 31), outline=GOLD, width=max(2, radius // 38))
    draw.ellipse((cx - radius * .7, cy - radius * .24, cx + radius * .7, cy + radius * .10), fill=(187, 119, 50), outline=(237, 196, 103), width=max(2, radius // 45))
    draw.ellipse((cx - radius * .53, cy - radius * .2, cx + radius * .53, cy + radius * .05), fill=(231, 206, 151), outline=(139, 88, 42), width=max(1, radius // 70))
    rng = random.Random(radius + cx)
    for index in range(45):
        x = rng.randint(int(cx - radius * .46), int(cx + radius * .46))
        y = rng.randint(int(cy - radius * .16), int(cy + radius * .02))
        draw.line((x, y, x + rng.randint(-5, 5), y - rng.randint(4, 12)), fill=rng.choice([IVORY, (240, 225, 181), (221, 186, 110)]), width=max(1, radius // 160))
    draw.arc((cx - radius * .42, cy - radius * .4, cx + radius * .42, cy + radius * .14), 180, 355, fill=GOLD, width=max(2, radius // 36))
    draw.ellipse((cx - radius * .12, cy - radius * .49, cx + radius * .12, cy - radius * .39), fill=(203, 151, 68), outline=CHAMPAGNE, width=max(1, radius // 70))


def draw_skewers(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: int, seed: int) -> None:
    rng = random.Random(seed + 31)
    for index, slant in enumerate((-0.22, 0.0, 0.22)):
        x1, y1 = cx + int(scale * slant), cy + int(scale * .22)
        x2, y2 = cx + int(scale * slant - scale * .17), cy - int(scale * .36)
        draw.line((x1, y1, x2, y2), fill=(196, 160, 92), width=max(3, scale // 45))
        for step in range(5):
            t = (step + .35) / 5
            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t)
            width = int(scale * rng.uniform(.07, .10))
            height = int(scale * rng.uniform(.07, .10))
            color = rng.choice([(159, 61, 37), (197, 86, 42), (120, 43, 31), (203, 131, 45)])
            rounded(draw, (x - width, y - height, x + width, y + height), max(2, width // 3), color, outline=(227, 154, 70), width=max(1, scale // 100))
            if step % 2 == 0:
                p = int(width * .45)
                draw.ellipse((x - p, y - p, x + p, y + p), fill=(86, 109, 53))
    draw.line((cx - scale * .55, cy + scale * .43, cx + scale * .55, cy + scale * .43), fill=(91, 68, 47), width=max(2, scale // 70))
    for i in range(8):
        x = cx - int(scale * .5) + i * int(scale * .14)
        y = cy + int(scale * .47)
        r = int(scale * rng.uniform(.025, .06))
        draw.ellipse((x - r, y - r, x + r, y + r), fill=(46, 45, 42))


def draw_glass(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: int, seed: int, dessert: bool = False) -> None:
    rng = random.Random(seed + 89)
    for index, offset in enumerate((-.25, .25)):
        x = cx + int(scale * offset)
        top = cy - int(scale * .35) + (index % 2) * int(scale * .08)
        bottom = cy + int(scale * .32)
        half = int(scale * (.12 if dessert else .105))
        draw.polygon([(x - half, top), (x + half, top), (x + int(half * .78), bottom), (x - int(half * .78), bottom)], fill=(66, 92, 65, 190), outline=CHAMPAGNE)
        liquid = (123, 89, 53) if dessert else (68, 133, 87)
        draw.polygon([(x - int(half * .86), top + int(scale * .2)), (x + int(half * .86), top + int(scale * .2)), (x + int(half * .75), bottom - int(scale * .05)), (x - int(half * .75), bottom - int(scale * .05))], fill=liquid)
        draw.line((x, bottom, x, bottom + int(scale * .13)), fill=CHAMPAGNE, width=max(2, scale // 95))
        draw.line((x - int(scale * .12), bottom + int(scale * .13), x + int(scale * .12), bottom + int(scale * .13)), fill=CHAMPAGNE, width=max(2, scale // 95))
        if not dessert:
            for leaf in range(4):
                lx = x + rng.randint(-half // 2, half // 2)
                ly = top + int(scale * .25) + leaf * int(scale * .11)
                draw.ellipse((lx - scale * .035, ly - scale * .02, lx + scale * .035, ly + scale * .02), fill=(152, 175, 97))
        else:
            draw.ellipse((x - half, top - scale * .035, x + half, top + scale * .035), fill=(235, 214, 162), outline=GOLD)
            draw.ellipse((x - scale * .025, top + scale * .28, x + scale * .025, top + scale * .32), fill=(185, 112, 49))


def draw_interior(draw: ImageDraw.ImageDraw, width: int, height: int, seed: int) -> None:
    rng = random.Random(seed + 13)
    horizon = int(height * .58)
    draw.rectangle((0, horizon, width, height), fill=(28, 20, 15))
    for x in range(int(width * .15), width, max(1, width // 4)):
        draw.rectangle((x, int(height * .18), x + max(2, width // 100), horizon), fill=(70, 50, 32))
        draw.line((x + width // 100, int(height * .2), x + width // 100, horizon), fill=(122, 93, 52), width=max(1, width // 500))
    for x, y in ((.25, .25), (.5, .19), (.76, .28)):
        px, py = int(width * x), int(height * y)
        draw.line((px, 0, px, py), fill=(174, 138, 71), width=max(1, width // 500))
        draw.ellipse((px - width * .027, py - height * .035, px + width * .027, py + height * .035), fill=(227, 190, 115), outline=CHAMPAGNE)
    cx, cy = int(width * .5), int(height * .66)
    draw.polygon([(cx - width * .25, cy), (cx + width * .25, cy), (cx + width * .17, cy + height * .13), (cx - width * .17, cy + height * .13)], fill=(102, 62, 37), outline=GOLD)
    draw.ellipse((cx - width * .24, cy - height * .06, cx + width * .24, cy + height * .05), fill=(147, 100, 56), outline=CHAMPAGNE)
    for chair_x in (int(width * .21), int(width * .79)):
        seat_y = int(height * .72)
        draw.rounded_rectangle((chair_x - width * .06, seat_y - height * .18, chair_x + width * .06, seat_y + height * .03), radius=max(2, width // 60), fill=(70, 42, 29), outline=GOLD, width=max(1, width // 500))
        draw.rectangle((chair_x - width * .05, seat_y + height * .03, chair_x - width * .035, seat_y + height * .20), fill=(98, 70, 40))
        draw.rectangle((chair_x + width * .035, seat_y + height * .03, chair_x + width * .05, seat_y + height * .20), fill=(98, 70, 40))
    for _ in range(10):
        x = rng.randint(0, width)
        draw.line((x, horizon, x - width * .04, height), fill=(48, 38, 28), width=max(1, width // 400))


def draw_chef(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: int, seed: int) -> None:
    draw.ellipse((cx - scale * .19, cy - scale * .34, cx + scale * .19, cy + scale * .04), fill=(182, 139, 96), outline=GOLD, width=max(2, scale // 90))
    draw.rounded_rectangle((cx - scale * .24, cy - scale * .02, cx + scale * .24, cy + scale * .49), radius=int(scale * .08), fill=(231, 224, 205), outline=GOLD, width=max(2, scale // 90))
    draw.ellipse((cx - scale * .23, cy - scale * .48, cx + scale * .23, cy - scale * .18), fill=(243, 239, 225), outline=CHAMPAGNE, width=max(2, scale // 90))
    for offset in (-.12, 0, .12):
        draw.ellipse((cx + scale * offset - scale * .09, cy - scale * .50, cx + scale * offset + scale * .09, cy - scale * .30), fill=(243, 239, 225), outline=CHAMPAGNE, width=max(1, scale // 130))
    draw.line((cx - scale * .08, cy - scale * .06, cx + scale * .08, cy - scale * .06), fill=(122, 77, 53), width=max(2, scale // 80))
    draw.arc((cx - scale * .08, cy - scale * .02, cx + scale * .08, cy + scale * .08), 5, 170, fill=(122, 77, 53), width=max(1, scale // 100))
    draw.line((cx - scale * .15, cy + scale * .12, cx + scale * .15, cy + scale * .12), fill=GOLD, width=max(1, scale // 90))
    draw.arc((cx + scale * .26, cy + scale * .05, cx + scale * .65, cy + scale * .52), 180, 335, fill=(239, 146, 48), width=max(4, scale // 40))
    draw.arc((cx + scale * .34, cy + scale * .12, cx + scale * .56, cy + scale * .43), 180, 330, fill=(255, 216, 108), width=max(3, scale // 60))


def draw_special_composition(draw: ImageDraw.ImageDraw, asset: dict, width: int, height: int, seed: int) -> bool:
    stem = Path(asset["expectedFilename"]).stem.lower()
    category = asset["category"].lower()
    cx, cy = width // 2, int(height * .42)
    scale = int(min(width, height) * .30)
    if asset["assetId"] == "romix-icon":
        radius = int(min(width, height) * .235)
        draw.ellipse((cx - radius - 9, cy - radius - 9, cx + radius + 9, cy + radius + 9), fill=(20, 17, 11), outline=GOLD, width=max(3, radius // 15))
        draw.ellipse((cx - radius + 8, cy - radius + 8, cx + radius - 8, cy + radius - 8), fill=(28, 23, 15), outline=CHAMPAGNE, width=max(1, radius // 38))
        emblem_font = fit_font("R", radius, int(radius * 1.55), FONT_BOLD)
        draw.text((cx, cy - int(radius * .08)), "R", font=emblem_font, fill=GOLD, anchor="mm")
        return True
    if category == "banners":
        if any(word in stem for word in ("private-dining", "reserve")):
            draw_interior(draw, width, int(height * .75), seed)
        else:
            for layer, color in enumerate(((38, 28, 16), (57, 39, 21), (36, 27, 17))):
                inset = int(min(width, height) * (.08 + layer * .09))
                draw.rounded_rectangle((cx - int(width * .14) + inset // 3, int(height * .12) + inset, cx + int(width * .14) - inset // 3, int(height * .70) - inset), radius=int(height * .18), fill=color, outline=(149, 117, 57), width=max(1, width // 900))
            draw.arc((cx - height * .22, cy - height * .30, cx + height * .22, cy + height * .19), 180, 360, fill=CHAMPAGNE, width=max(1, width // 600))
            draw.ellipse((cx - height * .055, cy - height * .16, cx + height * .055, cy - height * .05), fill=(184, 127, 53), outline=GOLD)
        return True
    if "chef" in stem:
        draw_chef(draw, cx - int(scale * .08), cy, scale, seed)
        return True
    if category == "restaurant" or any(word in stem for word in ("interior", "exterior", "entrance", "private-dining", "celebrations", "kitchen", "team", "brand-story")):
        draw_interior(draw, width, int(height * .76), seed)
        return True
    if any(word in stem for word in ("biryani", "handi", "marag", "curry", "soup", "paneer", "pasanda", "platter", "tandoori", "starter", "chinese", "bread", "add-on", "combo", "special")):
        if "tandoori" in stem or "grill" in stem or "platter" in stem:
            draw_skewers(draw, cx, cy, scale * 2, seed)
        elif any(word in stem for word in ("biryani", "handi", "marag", "soup", "curry")):
            draw_handi(draw, cx, cy, scale)
        else:
            draw_plate(draw, cx, cy, scale, seed)
        return True
    if any(word in stem for word in ("drink", "mojito", "beverage")) or category == "social":
        draw_glass(draw, cx, cy, scale * 2, seed)
        return True
    if any(word in stem for word in ("dessert", "apricot", "sweets")) or category == "menu" and "dessert" in stem:
        draw_glass(draw, cx, cy, scale * 2, seed, dessert=True)
        return True
    if category in {"signature", "categories", "gallery", "promotions", "menu", "hero"}:
        draw_plate(draw, cx, cy, scale, seed)
        return True
    return False


def draw_frame(draw: ImageDraw.ImageDraw, width: int, height: int) -> None:
    margin = max(13, int(min(width, height) * .035))
    draw.rounded_rectangle((margin, margin, width - margin, height - margin), radius=max(8, margin // 2), outline=(111, 87, 44), width=max(1, min(width, height) // 500))
    corner = max(6, margin // 2)
    for x in (margin, width - margin):
        for y in (margin, height - margin):
            draw.ellipse((x - corner, y - corner, x + corner, y + corner), fill=GOLD)


def draw_placeholder(asset: dict, width: int, height: int, display_name: str) -> Image.Image:
    seed = int(hashlib.sha256(asset["assetId"].encode("utf-8")).hexdigest()[:12], 16)
    image = add_gradient((width, height), seed).convert("RGBA")
    draw = ImageDraw.Draw(image)
    draw_special_composition(draw, asset, width, height, seed)
    draw_frame(draw, width, height)

    label_height = max(76, int(height * .205))
    label_top = height - label_height - max(18, int(height * .055))
    label_box = (int(width * .075), label_top, int(width * .925), height - max(18, int(height * .055)))
    rounded(draw, label_box, max(10, int(min(width, height) * .022)), (8, 8, 8, 238), outline=(115, 92, 50, 245), width=max(1, min(width, height) // 450))
    cx = width // 2
    brand_size = max(14, int(min(width, height) * .044))
    brand_font = fit_font("ROMIX", int(width * .68), brand_size, FONT_BOLD)
    draw.text((cx, label_top + int(label_height * .16)), "ROMIX", font=brand_font, fill=GOLD, anchor="mt", stroke_width=0)
    title_font = fit_font(asset["title"], int(width * .78), max(12, int(min(width, height) * .036)), FONT_REGULAR)
    draw.text((cx, label_top + int(label_height * .49)), asset["title"], font=title_font, fill=IVORY, anchor="mt")
    meta_font = load_font(SANS, max(9, int(min(width, height) * .017)))
    ratio = asset["aspectRatio"]
    metadata = f"{display_name}  ·  {width} × {height}  ·  {ratio}"
    draw.text((cx, label_top + int(label_height * .72)), metadata, font=fit_font(metadata, int(width * .78), max(9, int(min(width, height) * .017)), SANS), fill=CHAMPAGNE, anchor="mt")
    placeholder_text = "DEVELOPMENT PLACEHOLDER"
    marker_font = load_font(SANS, max(8, int(min(width, height) * .015)))
    draw.text((cx, label_top + int(label_height * .89)), placeholder_text, font=marker_font, fill=MUTED, anchor="mt")
    return image.convert("RGB")


def save_optimized(image: Image.Image, destination: Path, asset: dict, display_name: str) -> int:
    destination.parent.mkdir(parents=True, exist_ok=True)
    fmt = asset["format"].lower()
    max_size = int(asset["maxTargetFileSize"])
    if fmt == "png":
        if asset["assetId"] == "romix-logo":
            # Keep the supplied wordmark slot transparent and intentionally plain.
            logo = Image.new("RGBA", (asset["width"], asset["height"]), (0, 0, 0, 0))
            draw = ImageDraw.Draw(logo)
            font = fit_font("ROMIX", int(asset["width"] * .82), int(asset["height"] * .55), FONT_BOLD)
            draw.text((asset["width"] // 2, int(asset["height"] * .40)), "ROMIX", font=font, fill=(*GOLD, 255), anchor="mm")
            info_font = load_font(SANS, 12)
            details = f"{asset['expectedFilename']}  ·  {asset['width']} × {asset['height']}  ·  {asset['aspectRatio']}"
            draw.text((asset["width"] // 2, int(asset["height"] * .79)), details, font=fit_font(details, int(asset["width"] * .94), 12, SANS), fill=(*CHAMPAGNE, 230), anchor="mm")
            draw.text((asset["width"] // 2, int(asset["height"] * .91)), "DEVELOPMENT PLACEHOLDER", font=info_font, fill=(*MUTED, 230), anchor="mm")
            image = logo
        image.save(destination, format="PNG", optimize=True, compress_level=9)
    elif fmt in {"jpg", "jpeg"}:
        quality = int(asset.get("compressionQuality") or 88)
        while quality >= 50:
            image.convert("RGB").save(destination, format="JPEG", quality=quality, optimize=True, progressive=True, subsampling=1)
            if destination.stat().st_size <= max_size:
                break
            quality -= 5
    else:
        quality = int(asset.get("compressionQuality") or 86)
        while quality >= 55:
            image.save(destination, format="WEBP", quality=quality, method=6, exact=True)
            if destination.stat().st_size <= max_size:
                break
            quality -= 5
    return destination.stat().st_size


def checksum(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def make_variant(asset: dict, variant: dict) -> tuple[Path, int]:
    destination = ROOT / variant["outputPath"]
    name = Path(variant["outputPath"]).name
    image = draw_placeholder(asset, int(variant["width"]), int(variant["height"]), name)
    size = save_optimized(image, destination, asset, name)
    variant["fileSizeBytes"] = size
    return destination, size


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--asset", action="append", help="Generate only the specified asset ID; may be repeated")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    selected = set(args.asset or [])
    unknown = selected - {asset["assetId"] for asset in manifest["assets"]}
    if unknown:
        parser.error(f"Unknown asset IDs: {', '.join(sorted(unknown))}")
    generated = 0
    skipped = 0
    total_bytes = 0
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    for asset in manifest["assets"]:
        if selected and asset["assetId"] not in selected:
            continue
        base_path = ROOT / asset["outputPath"]
        if not asset.get("isPlaceholder", True):
            skipped += 1
            continue
        base_name = Path(asset["outputPath"]).name
        image = draw_placeholder(asset, int(asset["width"]), int(asset["height"]), base_name)
        before = asset.get("checksum")
        size = save_optimized(image, base_path, asset, base_name)
        generated += 1
        total_bytes += size
        asset["checksum"] = checksum(base_path)
        asset["fileSizeBytes"] = size
        if asset.get("assetStatus") == "missing":
            asset["assetStatus"] = "placeholder"
            asset["sourceType"] = "synthetic"
            asset["approvalStatus"] = "not-required"
        for variant in asset.get("responsiveVariants", []):
            variant_path = ROOT / variant["outputPath"]
            variant_name = Path(variant["outputPath"]).name
            if variant_path == base_path:
                variant["fileSizeBytes"] = size
                continue
            _, variant_size = make_variant(asset, variant)
            generated += 1
            total_bytes += variant_size
        if before != asset["checksum"]:
            asset["lastUpdated"] = now
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {generated} placeholder files ({len(manifest['assets'])} image slots); skipped {skipped} approved assets.")
    print(f"Generated file storage: {total_bytes / (1024 * 1024):.2f} MiB.")
    print(f"Manifest updated: {MANIFEST_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
