#!/usr/bin/env python3
"""Optimize uploaded reference images into permanent public image slots."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path

import cairosvg
import pymupdf
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "src/data/image-manifest.json"
SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".svg"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def open_source(path: Path, asset: dict) -> Image.Image:
    if path.suffix.lower() == ".svg":
        if asset["assetId"] != "romix-logo":
            raise ValueError("SVG is supported only for the approved vector logo slot.")
        png = cairosvg.svg2png(url=str(path), output_width=max(1200, asset["width"] * 2), unsafe=False)
        return Image.open(io.BytesIO(png)).convert("RGBA")
    with Image.open(path) as opened:
        return ImageOps.exif_transpose(opened).copy()


def focal_crop(image: Image.Image, target_width: int, target_height: int, focal: dict[str, float]) -> Image.Image:
    width, height = image.size
    target_ratio = target_width / target_height
    source_ratio = width / height
    fx = min(1.0, max(0.0, float(focal.get("x", .5))))
    fy = min(1.0, max(0.0, float(focal.get("y", .5))))
    if source_ratio > target_ratio:
        crop_width = max(1, int(round(height * target_ratio)))
        left = int(round((width - crop_width) * fx))
        left = min(max(0, left), width - crop_width)
        return image.crop((left, 0, left + crop_width, height))
    crop_height = max(1, int(round(width / target_ratio)))
    top = int(round((height - crop_height) * fy))
    top = min(max(0, top), height - crop_height)
    return image.crop((0, top, width, top + crop_height))


def normalize_image(source: Image.Image, asset: dict, width: int, height: int) -> tuple[Image.Image, bool]:
    is_logo = asset["assetId"] == "romix-logo"
    original = source.convert("RGBA" if is_logo else "RGB")
    source_width, source_height = original.size
    low_resolution = source_width < width or source_height < height
    if is_logo:
        contained = ImageOps.contain(original, (width, height), method=Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        canvas.alpha_composite(contained, ((width - contained.width) // 2, (height - contained.height) // 2))
        return canvas, low_resolution

    cropped = focal_crop(original, width, height, asset.get("focalPoint", {}))
    scale = min(1.0, width / cropped.width, height / cropped.height)
    resized_width = max(1, int(round(cropped.width * scale)))
    resized_height = max(1, int(round(cropped.height * scale)))
    if (resized_width, resized_height) != cropped.size:
        cropped = cropped.resize((resized_width, resized_height), Image.Resampling.LANCZOS)
    if cropped.size == (width, height):
        return cropped.convert("RGB"), low_resolution

    # Keep the original pixels at native scale and pad the slot instead of upscaling.
    canvas = Image.new("RGB", (width, height), (18, 16, 13))
    x = (width - cropped.width) // 2
    y = (height - cropped.height) // 2
    canvas.paste(cropped.convert("RGB"), (x, y))
    return canvas, low_resolution


def save_output(image: Image.Image, output: Path, asset: dict) -> int:
    output.parent.mkdir(parents=True, exist_ok=True)
    fmt = asset["format"].lower()
    max_bytes = int(asset["maxTargetFileSize"])
    quality = int(asset.get("compressionQuality") or (88 if fmt in {"jpg", "jpeg"} else 86))
    if fmt == "png":
        image.save(output, format="PNG", optimize=True, compress_level=9)
    elif fmt in {"jpg", "jpeg"}:
        image.convert("RGB").save(output, format="JPEG", quality=quality, optimize=True, progressive=True, subsampling=1)
    else:
        while quality >= 50:
            image.convert("RGB").save(output, format="WEBP", quality=quality, method=6, exact=True)
            if output.stat().st_size <= max_bytes:
                break
            quality -= 5
    return output.stat().st_size


def extract_pdf(pdf_path: Path) -> list[dict[str, str | int]]:
    output_dir = ROOT / "reference/extracted"
    output_dir.mkdir(parents=True, exist_ok=True)
    results: list[dict[str, str | int]] = []
    document = pymupdf.open(pdf_path)
    for page_index, page in enumerate(document, start=1):
        for image_index, image_info in enumerate(page.get_images(full=True), start=1):
            xref = image_info[0]
            extracted = document.extract_image(xref)
            extension = extracted.get("ext", "png").lower()
            filename = f"{pdf_path.stem}-page-{page_index:02d}-image-{image_index:02d}.{extension}"
            destination = output_dir / filename
            destination.write_bytes(extracted["image"])
            results.append({"sourcePdf": pdf_path.name, "page": page_index, "image": filename, "width": extracted["width"], "height": extracted["height"]})
    return results


def prepare_menu_pdf() -> bool:
    candidates = sorted(path for path in (ROOT / "reference").glob("*.pdf") if path.is_file() and "menu" in path.stem.casefold())
    if not candidates:
        print("No menu PDF found in reference/; no downloadable PDF was created.")
        return True
    if len(candidates) > 1:
        print("Ambiguous menu PDFs: " + ", ".join(path.name for path in candidates))
        return False
    source = candidates[0]
    destination = ROOT / "public/menus/romix-menu.pdf"
    approval_path = ROOT / "public/menus/romix-menu.approval.json"
    if destination.is_file() and approval_path.is_file():
        approval = json.loads(approval_path.read_text(encoding="utf-8"))
        if approval.get("approvalStatus") == "approved":
            print("An approved public menu already exists; it was preserved.")
            return True
    with pymupdf.open(source) as document:
        optimized = document.tobytes(garbage=4, deflate=True, clean=True, deflate_images=True, deflate_fonts=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(optimized)
    digest = hashlib.sha256(optimized).hexdigest()
    approval_path.write_text(json.dumps({
        "sourceFilename": source.name,
        "sourceType": "original",
        "approvalStatus": "pending",
        "checksum": digest,
        "fileSizeBytes": len(optimized),
        "lastUpdated": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared supplied PDF {source.name} -> {destination.relative_to(ROOT)} ({len(optimized)} bytes, pending approval). Source preserved.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", default="reference/images", help="Source folder relative to repository root")
    parser.add_argument("--source-type", choices=("original", "pdf-extracted"), default="original")
    parser.add_argument("--extract-pdf", action="store_true", help="Extract embedded images from PDFs in reference/")
    parser.add_argument("--prepare-menu-pdf", action="store_true", help="Optimize a supplied *menu*.pdf into public/menus/ as pending approval")
    parser.add_argument("--scan-only", action="store_true", help="Mark uniquely matched sources replacement-available without processing them")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    source_dir = (ROOT / args.source_dir).resolve()
    sources = [path for path in source_dir.iterdir() if path.is_file() and path.suffix.lower() in SUPPORTED] if source_dir.exists() else []
    grouped: dict[str, list[Path]] = {}
    for path in sources:
        grouped.setdefault(path.stem.casefold(), []).append(path)
    updates: list[dict[str, str | int]] = []
    warnings: list[dict[str, str]] = []
    ambiguous: list[str] = []
    errors: list[str] = []
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    for asset in manifest["assets"]:
        # Match against the stable slot name; sourceFilename records the latest actual input.
        stem = Path(asset["expectedFilename"]).stem.casefold()
        candidates = grouped.get(stem, [])
        derived_mobile = False
        if not candidates and asset.get("category") == "hero" and stem.endswith("-mobile"):
            desktop_stem = stem.removesuffix("-mobile")
            candidates = grouped.get(desktop_stem, [])
            derived_mobile = bool(candidates)
        if len(candidates) > 1:
            issue = f"Ambiguous sources for {asset['assetId']}: {', '.join(sorted(p.name for p in candidates))}"
            print(f"AMBIGUOUS: {issue}")
            ambiguous.append(issue)
            warnings.append({"assetId": asset["assetId"], "source": ", ".join(sorted(p.name for p in candidates)), "warning": "ambiguous duplicate source stems; no file was processed"})
            continue
        if not candidates:
            if not (ROOT / asset["outputPath"]).is_file():
                asset["assetStatus"] = "missing"
                asset["isPlaceholder"] = True
            continue
        if args.scan_only:
            if len(candidates) == 1 and not (asset.get("assetStatus") == "approved" and asset.get("approvalStatus") == "approved"):
                asset["sourceFilename"] = candidates[0].name
                asset["sourceType"] = args.source_type
                asset["assetStatus"] = "replacement-available"
                print(f"AVAILABLE: {candidates[0].name} -> {asset['assetId']} (not processed)")
            continue
        if asset.get("assetStatus") == "approved" and asset.get("approvalStatus") == "approved" and not asset.get("isPlaceholder", True):
            print(f"PRESERVED: {asset['assetId']} is approved; existing public file was not overwritten.")
            continue
        source_path = candidates[0]
        try:
            source_image = open_source(source_path, asset)
        except Exception as error:  # noqa: BLE001 - report bad uploads and keep processing other slots.
            warnings.append({"assetId": asset["assetId"], "source": source_path.name, "warning": str(error)})
            errors.append(f"{asset['assetId']} from {source_path.name}: {error}")
            print(f"ERROR: {asset['assetId']} from {source_path.name}: {error}")
            continue
        sizes: list[int] = []
        low_resolution = False
        for output in [{"width": asset["width"], "height": asset["height"], "outputPath": asset["outputPath"]}, *asset.get("responsiveVariants", [])]:
            destination = ROOT / output["outputPath"]
            normalized, low = normalize_image(source_image, asset, int(output["width"]), int(output["height"]))
            low_resolution = low_resolution or low
            sizes.append(save_output(normalized, destination, asset))
            output["fileSizeBytes"] = destination.stat().st_size
        asset["sourceFilename"] = source_path.name
        asset["sourceType"] = args.source_type
        asset["assetStatus"] = "processed"
        asset["approvalStatus"] = "pending"
        asset["isPlaceholder"] = False
        if derived_mobile:
            asset["derivedFrom"] = source_path.name
            asset["reviewRequired"] = True
        else:
            asset.pop("derivedFrom", None)
            asset.pop("reviewRequired", None)
        asset["checksum"] = hashlib.sha256((ROOT / asset["outputPath"]).read_bytes()).hexdigest()
        asset["fileSizeBytes"] = (ROOT / asset["outputPath"]).stat().st_size
        asset["lastUpdated"] = now
        asset["altText"] = f"{asset['title']} at Romix."
        quality_notes = []
        if low_resolution:
            quality_notes.append("source resolution below at least one requested slot size; output padded without enlarging source pixels")
        if derived_mobile:
            quality_notes.append("derived from desktop hero crop; visual review required")
        quality_note = "; ".join(quality_notes)
        if quality_note:
            warnings.append({"assetId": asset["assetId"], "source": source_path.name, "warning": quality_note})
        updates.append({"assetId": asset["assetId"], "source": source_path.name, "sourceType": args.source_type, "outputPath": asset["outputPath"], "bytes": asset["fileSizeBytes"], "qualityWarning": quality_note})
        origin_note = " (derived mobile crop; review required)" if derived_mobile else ""
        print(f"PROCESSED: {source_path.name} -> {asset['outputPath']} ({asset['width']}x{asset['height']}){origin_note}")

    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    reports = ROOT / "reference/reports"
    reports.mkdir(parents=True, exist_ok=True)
    with (reports / "asset-sync-report.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["assetId", "source", "sourceType", "outputPath", "bytes", "qualityWarning"])
        writer.writeheader()
        writer.writerows(updates + [{"assetId": "warning", "source": row["source"], "qualityWarning": row["warning"]} for row in warnings])
    pdf_files = sorted(path for path in (ROOT / "reference").glob("*.pdf") if path.is_file())
    if args.extract_pdf:
        pdf_results = []
        for pdf in pdf_files:
            pdf_results.extend(extract_pdf(pdf))
        (reports / "pdf-extraction-report.json").write_text(json.dumps(pdf_results, indent=2) + "\n", encoding="utf-8")
        print(f"Extracted {len(pdf_results)} embedded images from {len(pdf_files)} PDF file(s); extraction does not approve or publish them.")
    if args.prepare_menu_pdf:
        if not prepare_menu_pdf():
            return 1
    print(f"Processed {len(updates)} image slot(s); ambiguous matches: {len(ambiguous)}; warnings/errors: {len(warnings)}.")
    return 1 if ambiguous or errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
