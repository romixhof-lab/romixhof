# Search engine optimization

## Current state

The site generates page titles, descriptions, canonical links, Open Graph tags, Twitter/X tags, robots directives, favicon links, and Restaurant JSON-LD through `SEOHead.astro`, `RestaurantSchema.astro`, and `BaseLayout.astro`.

Business details that have not been confirmed remain blank in `src/config/site.ts`. Do not add a city, locality, address, phone number, operating hours, or service area based on assumptions. In particular, do not publish the target phrase “Paneer Pasanda” as a Romix menu item until the owner verifies it against the current menu.

Development and local production preview builds use `noindex, nofollow, noarchive`; the sitemap is empty. `robots.txt` allows crawlers to read those directives. Public indexing requires all of the following:

1. `src/config/site.ts`: set `seo.indexingApproved` to `true` after owner review.
2. Set `canonicalUrl` to the approved HTTPS website origin.
3. Review current title and description copy, asset approvals, legal approval, and enabled routes.
4. Build in `release` mode. Search directives remain noindex if the canonical URL is missing or not HTTPS.

`make release-check` validates required assets and `make release-build` creates the release output. Do not publish that output until the business owner explicitly approves it.

## Page metadata

Supply a distinct, useful `title` and `description` to `BaseLayout`. Descriptions should summarize the page in natural language. The current copy uses confirmed restaurant and menu terms, but avoids a geographic claim because Romix's locality is not configured. Do not add ratings, reviews, awards, dietary or safety claims beyond the supplied menu, or unverified offers.

Canonical and social image URLs are absolute when an approved canonical host is configured. The `social-share` image comes from `src/data/image-manifest.json`; release metadata omits it while it remains a placeholder or lacks approval. The favicon is a temporary text-based mark and must be replaced or approved with the final brand identity.

## Structured data

The home and contact routes can emit Schema.org `Restaurant` JSON-LD. It includes the configured restaurant name and only populated verified fields for address, coordinates, telephone, cuisine, opening hours, logo, website, menu, and social profiles. It intentionally emits no aggregate rating or reviews. Add structured opening hours only when the owner confirms them using Schema.org day names and 24-hour `HH:MM` times.

## Sitemap and robots

`/robots.txt` allows crawling in both states so search engines can see page-level `noindex` directives; it points to `/sitemap.xml` only when public indexing is approved. The generated sitemap contains only approved core routes, enabled services, approved offers, and legal routes when legal content is approved. It never includes `/dev/` or unapproved campaign pages. Verify both files after each release build.

## Google Search Console

1. Add the verified website as a Domain or URL-prefix property in [Search Console](https://search.google.com/search-console/about).
2. Complete ownership verification using the method offered for that property. See Google's [ownership verification guide](https://support.google.com/webmasters/answer/9008080?hl=en).
3. After an approved public release is hosted, open the Sitemaps report and submit `https://<approved-host>/sitemap.xml`. Google's [sitemap report guide](https://support.google.com/webmasters/answer/7451001) describes submission and status checks.
4. Inspect representative URLs and confirm the canonical, robots directive, rendered metadata, and indexed state. Search Console processing can take time; submission does not guarantee indexing.

Keep ownership verification tokens out of public source control where possible. Never submit a localhost URL.
