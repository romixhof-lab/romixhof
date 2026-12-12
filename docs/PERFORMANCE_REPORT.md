# Romix performance report

**Review date:** 5 December 2026

**Build inspected:** ordinary static Astro build; synthetic development imagery.

## Measured build inventory

| Output | Count | Bytes | Notes |
|---|---:|---:|---|
| Entire `dist/` | 222 files | 49,922,286 | Includes the downloadable menu PDF. |
| HTML | 21 | 555,123 | Largest page: Menu overview, 134,815 bytes; Dinner Menu, 109,346 bytes. |
| CSS | 1 | 58,495 | About 57.1 KiB. |
| JavaScript | 1 | 4,617 | About 4.5 KiB emitted by the inspected build. |
| WOFF2 fonts | 8 | 181,000 | Local Jost and Cormorant Garamond; font CSS uses `font-display: swap`. |
| WebP images | 182 | 3,359,012 | About 3.20 MiB across base and responsive variants; largest was 37,804 bytes. |
| Social share JPEG | 1 | 38,500 | Development placeholder. |
| Menu PDF | 1 | 45,701,297 | About 43.58 MiB; served on click, not fetched as part of the page shell. |

The manifest validator measured base image storage at 1.66 MiB. All 63 permanent slots and their 122 responsive variants passed file integrity, dimensions, format, size-limit, checksum, ratio, and alt-text checks.

## Browser and loading observations

- The homepage hero image uses a responsive `<picture>` source, intrinsic width and height, `loading="eager"`, and `fetchpriority="high"`. The checked hero loaded in headless Chrome.
- Below-fold images default to lazy loading. CSS is emitted as one stylesheet; browser behavior and computed layout showed no overflow at the requested viewport widths.
- Image dimensions and aspect ratios are available before load, reducing layout shift risk. Cumulative Layout Shift was not measured.
- The local Nginx preview serves static images with a seven-day cache policy. Its cache header was `Cache-Control: max-age=604800`.
- The local-preview document includes a large menu PDF in the total build directory, but it is an explicit download and does not affect initial page transfer unless selected.

## PDF size check

The existing asset-container PDF preparation path reduced a temporary optimized copy from 45,701,297 to 45,575,764 bytes (about 0.27%). All 11 pages rendered to identical pixel hashes at the comparison scale. The small reduction did not justify replacing the existing public PDF; both source and public files remain unchanged.

## Lighthouse targets

The requested mobile targets (Performance 90+, Accessibility 95+, Best Practices 95+, SEO 95+) were **not measured**. Lighthouse was not installed in this environment, and no score is inferred from bundle sizes or local timing. A throttled Lighthouse run is still needed against the rebuilt local production preview.

No field Core Web Vitals or mobile-network timing was collected. Results with approved restaurant photographs may differ from this synthetic image set; replacements pass through the image processor and configured slot size limits.
