# Romix QA report

**Review date:** 5 December 2026

**Scope:** Functional, responsive, visual, asset, accessibility, Docker, and release checks against the current workspace.

## Summary

Core development-preview interactions and the manifest-backed asset pipeline passed. The generated local site has no broken internal links and no horizontal overflow at the six requested widths. The release asset gate correctly blocks the current placeholder-only library.

The running Nginx preview is healthy but stale: four routes present in the current build return 404 from that container. Rebuilding it was blocked while Docker tried to resolve `node:24-alpine` and the Dockerfile frontend from the registry. Lighthouse and a formal WCAG 2.2 AA audit were unavailable, so this report does not claim scores or conformance.

## Functional checks

| Area | Result | Evidence |
|---|---|---|
| Generated site routes | Pass on dev | 20 content pages plus robots, sitemap, and menu PDF returned HTTP 200. The custom missing route returned HTTP 404 and the branded 404 document. |
| Desktop and mobile navigation | Pass | Chrome opened the desktop dropdown, exposed eight submenu links, opened the mobile menu and submenu, and closed the menu with Escape. |
| Menu search | Pass | On Dinner Menu, 96 items were initially visible; searching “biryani” showed six matching items. Clear restored the list. A no-match query showed the empty-results message. |
| Menu category navigation | Pass | Nine Dinner Menu category links were present; selecting one updated the URL fragment and targeted its section. |
| Dietary filtering | Pass | Vegetarian filtering left 56 matching items, all labeled with the vegetarian filter token. |
| Prices and review markers | Pass with source limits | The rendered menu showed 96 price tables, including explicit “Not listed” values rather than invented prices. Two review markers were present. Record-level source verification remains governed by the supplied PDF and the menu verification report. |
| Menu PDF | Pass on dev | `/menus/romix-menu.pdf` returned HTTP 200, `application/pdf`, 45,701,297 bytes. |
| Gallery filters and lightbox | Pass | Category filter changed the visible set from 12 to four; previous/next changed the image; close worked; focus returned to the opening button. |
| Reservation form | Pass in development preview | Valid input generated the local WhatsApp message preview, including the name and date; the date minimum was `2026-12-05`. No customer data was stored or sent. |
| Catering form | Pass in development preview | Package, date, guest count, and details generated the expected preview. The preview stated that nothing was sent or stored. |
| WhatsApp handoff and contact links | Limited by configuration | The business WhatsApp number, phone, email, maps, and social URLs are empty. The safe local preview path works; no external handoff or contact link is available to exercise. |
| Custom 404 | Pass | Unknown paths returned HTTP 404 from dev and the running Nginx preview, with the custom Romix 404 page. |
| Development asset dashboard | Pass | Dashboard showed all 63 slots. Filters showed 63 placeholders, zero actual photographs, and zero approved assets. It returned HTTP 200 on dev and HTTP 404 from the static production preview, as intended. |

The page-level internal-link audit scanned all 21 generated HTML documents and found zero broken internal links.

## Responsive and visual checks

Headless Chrome checked the homepage, Dinner Menu, Gallery, Reserve, Catering, and the development asset dashboard at **360, 390, 768, 1024, 1440, and 1920 CSS pixels** (36 page/viewport combinations).

- No horizontal overflow was detected.
- Gallery, menu, enquiry, and navigation content stayed within the viewport.
- At 1440 px, all six signature dish image boxes measured 372 × 279 px; all four menu cards measured 344 × 458 px; all six homepage gallery tiles measured 376 × 282 px.
- The mobile hero controls had separate bounding boxes and did not overlap. Hero images carry intrinsic dimensions, responsive sources, and manifest focal positions.
- The menu page uses a fixed 3:4 cover ratio. Price tables rendered readable text and currency labels in the tested view.
- Temporary mobile and desktop screenshots were reviewed. Their visible image annotations were the expected synthetic development-placeholder labels.

## Accessibility checks

- Keyboard interactions were exercised for mobile navigation, desktop dropdowns, gallery filters, and lightbox open/close. Lightbox focus restoration passed.
- The main page structure uses landmarks and one page-level heading. Form controls are wrapped by visible labels; image alternatives come from the manifest, with the hidden lightbox image populated when opened.
- General focus-visible styles are present. Reduced-motion emulation was enabled in Chrome; the hero image loaded eagerly with high fetch priority, and CSS animation duration reduced to `0.00001s`.
- This was a targeted code and browser review, not a complete WCAG 2.2 AA audit. Axe or equivalent automation and a full contrast review were unavailable. No conformance claim is made.

## Docker and route status

- `romix-dev` was running and served the current workspace. Its Node runtime was v24.23.0; Astro check and the ordinary 21-page build passed.
- `romix-prod` reported healthy; `nginx -t` passed. Its root, static image responses, and custom 404 worked. Static images returned `Cache-Control: max-age=604800`.
- All 241 manifest base and responsive image URLs returned HTTP 200 from both servers.
- The running Nginx image returned 404 for `/robots.txt`, `/sitemap.xml`, `/offers/family-biryani/`, and `/offers/weekday-lunch/`, although these are present in the current build. The container predates the current workspace output.
- A current Docker production rebuild could not complete: Docker stalled resolving the remote Dockerfile frontend, then the Node base-image metadata request failed with a registry connection error. No deployment occurred.

## Release validation

- `make assets-check` passed: 63 slots, 185 generated file records, no missing base files, and no validator issues.
- `make release-check` and `make release-build` correctly rejected release staging with 16 failures: each of eight required slots is still a placeholder or lacks approved status. Staging was skipped.
- A separate, non-publishing release-mode Astro build generated 12 pages. Disabled service routes, the development asset dashboard, placeholder images, and the menu PDF were absent. The canonical URL and indexing approval remain unset, so public indexing is off.
- The release asset gate does not independently verify arbitrary business facts, compare arbitrary menu prices against the source PDF, or audit built navigation links. Current contact values are empty, non-verified menu entries are filtered from release rendering, and the current development build passed a link audit; those safeguards do not constitute adversarial release checks for fabricated values or future broken links. Owner/source review and a link audit remain required before release.

## Checks not run

- Playwright was not installed. Headless Chrome was used through the Chrome DevTools Protocol.
- Lighthouse was not installed, so Performance, Accessibility, Best Practices, and SEO scores were not measured.
- No real business contact channels or approved photographs were available for external-link or real-photo review.
