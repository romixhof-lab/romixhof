# Romix image asset inventory

`src/data/image-manifest.json` is the authoritative list of 63 permanent image slots. Asset IDs, expected filenames, and public output paths are stable interfaces for page components. Responsive variants are also listed there and preserve each slot's aspect ratio.

| Group | Slots | Base dimensions | Format |
| --- | ---: | ---: | --- |
| Brand | 2 | 600×240, 512×512 | PNG |
| Desktop hero | 3 | 1920×1080 | WebP |
| Mobile hero | 3 | 900×1200 | WebP |
| Internal banners | 8 | 1920×640 | WebP |
| Signature dishes | 6 | 1200×900 | WebP |
| Menu covers | 4 | 900×1200 | WebP |
| Food categories | 11 | 1200×900 | WebP |
| Restaurant | 10 | 1600×1200 | WebP |
| Gallery | 9 | 1200×900 | WebP |
| Promotions | 6 | 1600×800 | WebP |
| Social preview | 1 | 1200×630 | JPEG |

The required release slots are Romix logo and icon, primary desktop and mobile tandoori hero, chicken biryani, tandoori platter, dinner menu cover, and social preview. Other slots are optional and are omitted from a release until approved. Update the `required` flag in the manifest only when product requirements change.

Responsive widths are recorded per asset in `responsiveVariants`: desktop heroes 640/960/1280/1920; mobile heroes 600/900; food, signatures, and gallery 400/800/1200; restaurant 400/800/1200/1600; banners 960/1440/1920; promotions 800/1200/1600. The full-size slot is the permanent base output path.

`make assets-generate` produces synthetic illustrations for all slots and variants. `make assets-check` validates the manifest and generated files. `reference/reports/asset-status.csv` contains the latest validation details; `reference/reports/asset-contact-sheet.jpg` shows one card per slot and any optional PDF extractions.
