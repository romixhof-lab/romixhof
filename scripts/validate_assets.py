#!/usr/bin/env python3
"""Validate image slots, write the asset status CSV, and optionally gate/stage a release."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "src/data/image-manifest.json"
REPORT_PATH = ROOT / "reference/reports/asset-status.csv"
REPORT_FIELDS = [
    "assetId", "title", "category", "expectedFilename", "sourceFilename", "outputPath",
    "width", "height", "aspectRatio", "fileSizeBytes", "assetStatus", "approvalStatus",
    "sourceType", "isPlaceholder", "required", "checksum", "issue",
]
REQUIRED_FIELDS = {
    "assetId", "title", "category", "expectedFilename", "sourceFilename", "outputPath", "width", "height",
    "aspectRatio", "responsiveVariants", "format", "compressionQuality", "maxTargetFileSize", "focalPoint",
    "altText", "sourceType", "assetStatus", "approvalStatus", "isPlaceholder", "checksum", "lastUpdated",
}
SOURCE_TYPES = {"synthetic", "original", "pdf-extracted"}
ASSET_STATUSES = {"placeholder", "replacement-available", "processed", "missing", "approved"}
APPROVAL_STATUSES = {"not-required", "pending", "approved", "rejected"}


def sha256(path: Path) -> str:
    import hashlib

    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def expected_format(name: str) -> str:
    suffix = Path(name).suffix.lower()
    return {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}.get(suffix, "")


def inspect_image(path: Path, width: int, height: int, fmt: str, max_bytes: int) -> tuple[list[str], int]:
    problems: list[str] = []
    if not path.is_file():
        return ["missing file"], 0
    try:
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            actual = image.size
            actual_format = (image.format or "").upper()
            bands = image.getbands()
            alpha_extrema = image.getchannel("A").getextrema() if "A" in bands else None
        if actual != (width, height):
            problems.append(f"dimensions {actual[0]}x{actual[1]} != {width}x{height}")
        if fmt and actual_format != fmt.upper():
            problems.append(f"format {actual_format} != {fmt.upper()}")
        if path.name == "romix-logo.png" and (alpha_extrema is None or alpha_extrema[0] == 255):
            problems.append("temporary logo must have a transparent background")
    except Exception as error:  # noqa: BLE001 - corrupt files are reported per slot.
        problems.append(f"image integrity: {error}")
    size = path.stat().st_size
    if max_bytes > 0 and size > max_bytes:
        problems.append(f"file size {size} exceeds {max_bytes} bytes")
    return problems, size


def stage_release(manifest: dict, target: Path) -> int:
    target = target.resolve()
    if ROOT not in target.parents:
        raise ValueError("Release staging path must stay inside the repository.")
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    copied: set[str] = set()
    favicon = ROOT / "public/favicon.svg"
    if favicon.is_file():
        shutil.copy2(favicon, target / "favicon.svg")
    for asset in manifest["assets"]:
        if asset.get("isPlaceholder") or asset.get("approvalStatus") != "approved" or asset.get("assetStatus") != "approved":
            continue
        paths = [
            {"outputPath": asset["outputPath"], "width": asset["width"], "height": asset["height"], "format": asset["format"]},
            *asset.get("responsiveVariants", []),
        ]
        verified: list[dict[str, object]] = []
        valid = True
        seen: set[str] = set()
        for item in paths:
            relative = str(item["outputPath"])
            if relative in seen:
                continue
            seen.add(relative)
            source = ROOT / relative
            problems, _ = inspect_image(source, int(item["width"]), int(item["height"]), expected_format(Path(relative).name), int(asset.get("maxTargetFileSize", 0)))
            if problems:
                valid = False
                break
            verified.append({"path": source, "relative": relative})
        base = ROOT / asset["outputPath"]
        if valid and asset.get("checksum") and base.is_file() and sha256(base) != asset["checksum"]:
            valid = False
        if not valid:
            continue
        for item in verified:
            source = item["path"]
            relative = str(item["relative"])
            public_relative = Path(relative).relative_to("public")
            destination = target / "images" / public_relative.relative_to("images")
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            copied.add(relative)
    # A real menu may be deployed only after the owner supplies and approves it.
    menu_pdf = ROOT / "public/menus/romix-menu.pdf"
    menu_approval = ROOT / "public/menus/romix-menu.approval.json"
    if menu_pdf.is_file() and menu_approval.is_file():
        approval = json.loads(menu_approval.read_text(encoding="utf-8"))
        if approval.get("approvalStatus") == "approved":
            shutil.copy2(menu_pdf, target / "menus/romix-menu.pdf")
    print(f"Staged {len(copied)} approved image file(s) and {int(favicon.is_file())} favicon to {target.relative_to(ROOT)}.")
    return len(copied)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help="Fail unless each required slot is approved and non-placeholder")
    parser.add_argument("--stage-release", metavar="DIR", help="Stage only approved non-placeholder assets for public release")
    parser.add_argument("--report-only", action="store_true", help="Write the status CSV and always exit successfully")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    issues: list[str] = []
    manifest_issues: list[str] = []
    release_issues: list[str] = []
    ids: set[str] = set()
    outputs: dict[str, str] = {}
    rows: list[dict[str, object]] = []

    def manifest_problem(message: str) -> None:
        issues.append(message)
        manifest_issues.append(message)

    for asset in manifest.get("assets", []):
        asset_id = str(asset.get("assetId", ""))
        missing_fields = REQUIRED_FIELDS - asset.keys()
        if missing_fields:
            manifest_problem(f"{asset_id or '<unknown>'}: missing manifest fields: {', '.join(sorted(missing_fields))}")
        if asset.get("sourceType") not in SOURCE_TYPES:
            manifest_problem(f"{asset_id}: invalid sourceType {asset.get('sourceType')!r}")
        if asset.get("assetStatus") not in ASSET_STATUSES:
            manifest_problem(f"{asset_id}: invalid assetStatus {asset.get('assetStatus')!r}")
        if asset.get("approvalStatus") not in APPROVAL_STATUSES:
            manifest_problem(f"{asset_id}: invalid approvalStatus {asset.get('approvalStatus')!r}")
        if not isinstance(asset.get("isPlaceholder"), bool) or not isinstance(asset.get("required"), bool):
            manifest_problem(f"{asset_id}: isPlaceholder and required must be booleans")
        if not str(asset.get("altText", "")).strip():
            manifest_problem(f"{asset_id}: altText is empty")
        try:
            datetime.fromisoformat(str(asset.get("lastUpdated", "")).replace("Z", "+00:00"))
        except ValueError:
            manifest_problem(f"{asset_id}: lastUpdated is not an ISO-8601 timestamp")
        if not asset_id or asset_id in ids:
            manifest_problem(f"duplicate or empty assetId: {asset_id!r}")
        ids.add(asset_id)
        output_path = str(asset.get("outputPath", ""))
        output_parts = Path(output_path).parts
        if not output_path.startswith("public/images/") or ".." in output_parts:
            manifest_problem(f"{asset_id}: outputPath must be a permanent public/images path")
        if Path(output_path).name != asset.get("expectedFilename"):
            manifest_problem(f"{asset_id}: expectedFilename does not match outputPath basename")
        if Path(output_path).suffix.lower().lstrip(".") != str(asset.get("format", "")).lower():
            manifest_problem(f"{asset_id}: format does not match outputPath extension")
        if output_path in outputs and outputs[output_path] != asset_id:
            manifest_problem(f"duplicate outputPath: {output_path} ({outputs[output_path]}, {asset_id})")
        outputs[output_path] = asset_id
        width, height = int(asset["width"]), int(asset["height"])
        expected_ratio = str(asset["aspectRatio"])
        try:
            numerator, denominator = (int(part) for part in expected_ratio.split(":"))
            if abs(width / height - numerator / denominator) > 0.002:
                manifest_problem(f"{asset_id}: manifest ratio {expected_ratio} does not match {width}x{height}")
        except (ValueError, ZeroDivisionError):
            manifest_problem(f"{asset_id}: invalid aspectRatio {expected_ratio!r}")

        base_path = ROOT / output_path
        base_problems, base_size = inspect_image(base_path, width, height, expected_format(asset["expectedFilename"]), int(asset.get("maxTargetFileSize", 0)))
        asset_checksum = asset.get("checksum")
        if base_path.is_file() and asset_checksum and sha256(base_path) != asset_checksum:
            base_problems.append("checksum mismatch")
        if base_path.is_file() and not asset_checksum:
            base_problems.append("checksum missing")
        issue = "; ".join(base_problems)
        if issue:
            issues.append(f"{asset_id}: {issue}")
            if args.release and asset.get("required", False):
                release_issues.append(f"release blocked: required asset {asset_id}: {issue}")
        rows.append({
            "assetId": asset_id, "title": asset.get("title", ""), "category": asset.get("category", ""),
            "expectedFilename": asset.get("expectedFilename", ""), "sourceFilename": asset.get("sourceFilename", ""),
            "outputPath": output_path, "width": width, "height": height, "aspectRatio": expected_ratio,
            "fileSizeBytes": base_size, "assetStatus": asset.get("assetStatus", ""),
            "approvalStatus": asset.get("approvalStatus", ""), "sourceType": asset.get("sourceType", ""),
            "isPlaceholder": asset.get("isPlaceholder", True), "required": asset.get("required", False),
            "checksum": asset_checksum or "", "issue": issue,
        })
        for variant in asset.get("responsiveVariants", []):
            variant_path = ROOT / variant["outputPath"]
            if not str(variant.get("outputPath", "")).startswith("public/images/") or ".." in Path(variant.get("outputPath", "")).parts:
                manifest_problem(f"{asset_id}: invalid responsive variant path {variant.get('outputPath')!r}")
            if variant_path.resolve() == base_path.resolve():
                continue
            variant_width, variant_height = int(variant["width"]), int(variant["height"])
            variant_issues, variant_size = inspect_image(variant_path, variant_width, variant_height, expected_format(Path(variant["outputPath"]).name), int(asset.get("maxTargetFileSize", 0)))
            if abs(variant_width / variant_height - width / height) > 0.002:
                variant_issues.append("variant aspect ratio differs from its slot")
            if variant_issues:
                issues.append(f"{asset_id} variant {variant_path.name}: {'; '.join(variant_issues)}")
                if args.release and asset.get("required", False):
                    release_issues.append(f"release blocked: required asset {asset_id} variant {variant_path.name}: {'; '.join(variant_issues)}")
            if variant_path.is_file():
                rows.append({
                    "assetId": f"{asset_id}@{variant_width}", "title": asset.get("title", ""), "category": asset.get("category", ""),
                    "expectedFilename": variant_path.name, "sourceFilename": asset.get("sourceFilename", ""),
                    "outputPath": variant["outputPath"], "width": variant_width, "height": variant_height,
                    "aspectRatio": expected_ratio, "fileSizeBytes": variant_size, "assetStatus": asset.get("assetStatus", ""),
                    "approvalStatus": asset.get("approvalStatus", ""), "sourceType": asset.get("sourceType", ""),
                    "isPlaceholder": asset.get("isPlaceholder", True), "required": asset.get("required", False),
                    "checksum": "", "issue": "; ".join(variant_issues),
                })

        if args.release and asset.get("required", False):
            if asset.get("isPlaceholder") or asset.get("assetStatus") != "approved":
                release_issues.append(f"release blocked: required asset {asset_id} is still a placeholder or not approved")
            if asset.get("approvalStatus") != "approved":
                release_issues.append(f"release blocked: required asset {asset_id} approvalStatus is {asset.get('approvalStatus')!r}")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=REPORT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    if args.stage_release:
        if args.release and (manifest_issues or release_issues):
            print("Release staging skipped because validation failed.")
        else:
            stage_release(manifest, ROOT / args.stage_release)

    placeholder_count = sum(bool(asset.get("isPlaceholder")) for asset in manifest["assets"])
    approved_count = sum(asset.get("approvalStatus") == "approved" and asset.get("assetStatus") == "approved" and not asset.get("isPlaceholder") for asset in manifest["assets"])
    actual_count = sum(not asset.get("isPlaceholder") for asset in manifest["assets"])
    total_bytes = sum(int(row["fileSizeBytes"]) for row in rows if "@" not in str(row["assetId"]))
    missing_slots = [asset["assetId"] for asset in manifest["assets"] if not (ROOT / asset["outputPath"]).is_file()]
    print(f"Image slots: {len(manifest['assets'])}; generated file records: {len(rows)}; actual: {actual_count}; placeholders: {placeholder_count}; approved: {approved_count}.")
    print(f"Base image storage: {total_bytes / (1024 * 1024):.2f} MiB. Status report: {REPORT_PATH.relative_to(ROOT)}")
    print(f"Missing base slots: {', '.join(missing_slots) if missing_slots else 'none'}.")
    blocking_issues = manifest_issues + release_issues if args.release else issues
    if blocking_issues:
        print(f"Validation issues: {len(blocking_issues)}")
        for problem in blocking_issues:
            print(f"- {problem}")
        return 0 if args.report_only else 1
    print("Asset validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
