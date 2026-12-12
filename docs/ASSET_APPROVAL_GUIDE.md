# Asset approval and release safety

Synthetic placeholders are illustrations, labeled inside the image with ROMIX, slot title, filename, dimensions, ratio, and “DEVELOPMENT PLACEHOLDER”. They are not restaurant photographs. Placeholder records use `sourceType: synthetic`, `assetStatus: placeholder`, `isPlaceholder: true`, and `approvalStatus: not-required`. The other supported `assetStatus` values are `replacement-available` (a unique upload was scanned but not processed), `processed` (optimized and awaiting review), `missing`, and `approved`.

Synced originals are not approved for public use. Review photo rights, brand fit, crop, sharpness, color, text in the image, and alt text. After review, update the asset record in `src/data/image-manifest.json` to `assetStatus: approved` and `approvalStatus: approved`. Keep `isPlaceholder: false` and the generated SHA-256 checksum. The social preview and menu PDF require the same human approval. PDF approval is recorded in `public/menus/romix-menu.approval.json`.

## Environments

- **Development:** `make dev` serves the full manifest gallery at `/dev/assets/` and allows synthetic placeholders. The gallery is generated only by Astro development mode.
- **Local production preview:** `make prod` uses the ordinary static build, allows placeholders, shows a visible “LOCAL PRODUCTION PREVIEW” banner, and adds `noindex, nofollow` metadata.
- **Public release:** run `make release-check`, then `make release-build`. The check rejects required assets that are missing, placeholder, or not approved. Staging copies approved image files only; optional missing/unapproved assets are omitted. Release mode uses `public-release/`, excludes the development gallery, omits the preview banner and `noindex`, and never includes placeholder outputs.

A fresh asset library is expected to fail `make release-check`: actual photos and approvals have not been supplied yet. Do not weaken the check to make a placeholder release pass.
