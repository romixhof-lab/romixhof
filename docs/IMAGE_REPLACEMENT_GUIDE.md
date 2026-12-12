# Replacing development placeholders with restaurant photographs

## Upload and sync

1. Copy original photographs to `reference/images/`. Keep one file per filename stem, for example `chicken-biryani.jpg`. JPG, JPEG, PNG, WebP, and case-insensitive extensions are accepted. Originals are never modified or deleted.
2. Optionally run `make assets-scan` to list unique matches as `replacement-available` without changing the public outputs. Then run `make assets-sync`. Matching is case-insensitive by filename stem; an ambiguous duplicate is reported and left untouched.
3. Review `reference/reports/asset-sync-report.csv`, then regenerate the contact sheet with `make assets-contact-sheet`.

The matching stem maps to the permanent manifest slot. For example, `reference/images/chicken-biryani.jpg` becomes `public/images/signature/chicken-biryani.webp` plus its 400 px and 800 px variants. Public paths and manifest IDs do not change when a photograph replaces a placeholder, so components do not need edits.

Manifest-backed image URLs include the asset checksum so browsers fetch replacements instead of retaining cached earlier images.

The Our Story artwork uses the `romix-our-story-family-and-flavour` slot. For future replacements, use that filename stem and retain the complete 4:3 composition. The currently supplied artwork is pending release approval.

## Catering photography

The catering page uses labelled synthetic illustrations for local review. Place photographs in `reference/images/` with these filename stems; JPG, PNG, or WebP originals are accepted. The dimensions below are the target output sizes.

| Filename stem | Subject | Target size |
| --- | --- | --- |
| `catering-hero-desktop` | Catering buffet, landscape hero | 1920 × 1080 |
| `catering-hero-mobile` | Catering buffet, portrait hero | 900 × 1200 |
| `catering-corporate-lunch-boxes` | Corporate lunch boxes | 1200 × 900 |
| `catering-event-buffet` | Event or party buffet | 1200 × 900 |
| `catering-food-packets` | Individually packed meals | 1200 × 900 |
| `catering-biryani-handi` | Biryani handi for the service card | 1200 × 900 |
| `catering-corporate-special` | Corporate lunch boxes for the feature section | 1200 × 900 |
| `catering-special-biryani-handi` | Biryani handi for the feature section | 1200 × 900 |
| `catering-vegetarian-spread` | Vegetarian dishes | 1200 × 900 |
| `catering-non-vegetarian-spread` | Non-vegetarian dishes | 1200 × 900 |

Sync, review and approve each photograph as described above. Unapproved and synthetic catering imagery is not rendered in public release builds.

Photographs are auto-oriented from EXIF, cropped to the slot using its focal point, resized without enlarging source pixels, and re-encoded to the target format with metadata removed. If a source is smaller than a slot, output is padded and the report flags it for review. Change `focalPoint` in the manifest (normalized 0–1 `x` and `y`) to adjust crops. Desktop and mobile hero filenames match independently; if a desktop hero exists but its `-mobile` counterpart does not, a mobile crop is derived and explicitly flagged for visual review.

## Review and approval

Synced photographs get `sourceType: original`, `assetStatus: processed`, `isPlaceholder: false`, and `approvalStatus: pending`. Verify the crop, color, visual quality, rights, and alt text before changing both `approvalStatus` and `assetStatus` to `approved` in the manifest. Approval is intentionally a human action. A replacement run never overwrites an approved asset, and the placeholder generator never replaces any non-placeholder asset.

Approved SVG is accepted only for the `romix-logo` slot and is rasterized without stretching. Review the generated transparent PNG and approve it like any other actual asset.

## Menu PDF and extracted images

Keep the supplied source menu PDF under `reference/`. Run `docker compose --profile assets run --rm romix-assets scripts/prepare_assets.py --extract-pdf` to inspect pages and extract embedded images to `reference/extracted/`; the extraction report includes PDF filename and page number. Extracted images are not matched or published automatically. Confirm their intended use, then copy/rename them into `reference/images/` and sync normally.

Only an actual supplied PDF can be optimized to `public/menus/romix-menu.pdf`. Use `docker compose --profile assets run --rm romix-assets scripts/prepare_assets.py --prepare-menu-pdf` after adding a file such as `reference/romix-menu.pdf`; it records pending approval alongside the PDF. The public release stager includes it only after `public/menus/romix-menu.approval.json` says `approvalStatus: approved`.
