# Image dimensions and delivery targets

| Asset type | Base slot | Responsive widths | Maximum target |
| --- | --- | --- | ---: |
| Desktop hero | 1920×1080 (16:9) | 640, 960, 1280, 1920 px | 400 KB |
| Mobile hero | 900×1200 (3:4) | 600, 900 px | 250 KB |
| Internal banner | 1920×640 (3:1) | 960, 1440, 1920 px | 300 KB |
| Signature dish | 1200×900 (4:3) | 400, 800, 1200 px | 150 KB |
| Food category | 1200×900 (4:3) | 400, 800, 1200 px | 150 KB |
| Menu cover | 900×1200 (3:4) | Base only | 200 KB |
| Restaurant | 1600×1200 (4:3) | 400, 800, 1200, 1600 px | 250 KB |
| Gallery | 1200×900 (4:3) | 400, 800, 1200 px | 200 KB |
| Promotion | 1600×800 (2:1) | 800, 1200, 1600 px | 250 KB |
| Social preview | 1200×630 (40:21) | Base only | 200 KB |
| Temporary logo | 600×240 (5:2) | Base only | PNG, transparent |
| Temporary icon | 512×512 (1:1) | Base only | PNG |

The manifest stores width, height, ratio, compression quality, byte limit, focal point, and variant paths for every slot. Raster processing applies EXIF orientation, crops using the normalized focal point, and strips metadata by re-encoding. Low-resolution sources are never enlarged: the image is padded to the slot and a quality warning is recorded.
