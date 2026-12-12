# Romix image asset test report

**Review date:** 5 December 2026

## Manifest validation

`make assets-check` passed through the optional `romix-assets` Compose profile.

- 63 stable manifest slots; 185 file records including responsive variants.
- 0 missing base files; all checksums matched.
- Expected widths, heights, aspect ratios, WebP/JPEG/PNG formats, file-size ceilings, and variant ratios passed.
- All slots have nonempty alternative text and valid asset and approval states.
- 63 assets are synthetic placeholders; 0 are real photographs and 0 are approved.
- Total base-image storage is 1.66 MiB. The full base and responsive image set is about 3.20 MiB in the ordinary build.

All 241 manifest image URLs (base files plus responsive variants) returned HTTP 200 from both the dev server and the running Nginx server. The route errors recorded in the QA report were HTML endpoints, not image files.

## Replacement matrix

Synthetic sources were processed in a disposable workspace with a copied manifest and copied placeholder outputs. The real `reference/images`, `public/images`, and `src/data/image-manifest.json` were not used as output targets. The test workspace was removed after each run.

| Fixture | Result |
|---|---|
| Landscape JPEG | Processed to its stable manifest output path. |
| Portrait JPEG | Processed to the slot canvas and responsive sizes. |
| PNG source | Processed to the configured slot format and dimensions. |
| WebP source | Processed to the configured slot dimensions. |
| EXIF orientation 6 JPEG | Auto-oriented before crop; orientation check passed. |
| Low-resolution JPEG | Kept native source-pixel size, padded to slot dimensions, and flagged in the sync report. |
| Duplicate filename stem (`.jpg` and `.png`) | Reported ambiguous; neither candidate was processed and the placeholder output stayed unchanged. |
| Approved slot with a matching new source | Existing approved output checksum remained unchanged. |

For each uniquely matched replacement, the manifest moved to `processed`, `approvalStatus: pending`, and `isPlaceholder: false`. All base and responsive output dimensions matched the manifest. Source fixture hashes remained unchanged. A color-band fixture confirmed the configured right-biased focal crop.

## Development dashboard

`/dev/assets/` returned HTTP 200 only on the development server. The dashboard rendered 63 asset cards. Its filters showed 63 placeholders, 0 actual photographs, and 0 approved assets. The static Nginx build returned HTTP 404 for this development-only page.

## Asset mapping and website coupling

Rendered `<img>` sources and responsive `srcset` values resolve through `ResponsiveImage.astro` and the manifest. Replacement outputs retain permanent slot paths, so the tested sync matrix required no component or route changes. Focal positions are carried through `object-position` from the manifest.

No real photographs were supplied, so restaurant-specific visual crop approval and real-photo alternative text were not tested. Processed assets remain pending approval and must not be released until reviewed.
