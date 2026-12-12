# Project status · 5 December 2026

## Application

- Astro generates a static, responsive restaurant site. The homepage includes a cinematic hero, About, six signature dishes, four menu cards, weekday lunch special, four menu commitments, bulk orders, six-image gallery, and visit details.
- Homepage image slots are bound to the manifest; desktop hero uses 16:9 and its mobile source uses 3:4, dish/gallery cards use 4:3, and menu covers use 3:4. The full-width hero slideshow appears below the text and rotates available images when more than one is present, with pause controls and reduced-motion support. The uploaded logo and all three desktop/mobile hero pairs are available for local review and remain pending approval. The tandoori and biryani desktop sources are undersized and padded during processing. Release output requires approved assets. Below-fold imagery is lazy-loaded and sections use reduced-motion-aware scroll reveals.
- `reference/Romix Menu Revised.pdf` is an 11-page scanned menu. Its text was transcribed into typed JSON datasets; the menu pages show source-backed prices and clearly mark unresolved rows. The original PDF is downloadable at `/menus/romix-menu.pdf`. Synthetic restaurant interior/exterior imagery remains labeled in local preview and omitted from release output.
- Static pages include `/catering/`, `/reserve/`, `/order/`, `/order/catering/`, `/about/`, `/contact/`, `/gallery/`, `/offers/`, `/privacy/`, and `/terms/`, alongside the existing menu routes. The former private dining and gifts preview pages have been removed; they were not enabled for public release. The custom 404 page provides navigation back to the site.
- Shared Astro components provide the sticky header, desktop and mobile navigation, accessible submenus, footer, editorial hero, buttons, breadcrumbs, social links, and optional WhatsApp shortcut. Contact and social links remain available in the footer.
- `src/config/site.ts` is the source of truth for contact details, external URLs, service flags, and build environment. Unconfirmed information is blank. All navigation remains visible locally; public release builds suppress disabled services and require configured contact channels for enquiries.
- `ResponsiveImage.astro` resolves image URLs, variants, dimensions, alt text, and focal point from `src/data/image-manifest.json`. Layouts use bundled Cormorant Garamond and Jost variable fonts.
- Synthetic imagery is labeled as development illustration. Local production preview remains visibly marked and noindex. Public About and Gallery content hides placeholder or unapproved photography; disabled services and unapproved offer previews are omitted from release routes.

## Asset and Docker baseline

- The manifest contains 76 permanent image slots, including ten for the catering page, a dedicated Our Story illustration, and two Made for Gathering images. The supplied story and gathering artwork is available locally, pending release approval. Original uploads for the logo, hero and two signature dishes have been processed for local review; remaining slots include synthetic placeholders. The supplied menu PDF is preserved in `reference/`.
- Docker Compose provides the live Astro development service at `localhost:4321` and optional Nginx production preview at `localhost:8080`.
- Raw references remain excluded from Git and Docker build contexts. Asset processing stays in the separate optional Python service.

## Menu data and review

- Static routes `/menu/`, `/menu/lunch/`, `/menu/dinner/`, `/menu/drinks/`, `/menu/desserts/`, and `/order/catering/` render source-backed menu datasets. The lunch page includes serving hours and PDF notes; regular food categories are not described as unavailable during lunch.
- 107 canonical regular menu records consolidated from 113 printed item/variant rows, 11 lunch combos, five bulk-order records, and six signature entries (four canonical references and two review-only entries) are represented in JSON. No synthetic prices are used. Eleven unavailable price cells remain null; beverages listed at MRP have no fabricated numeric price.
- See [MENU_VERIFICATION_REPORT.md](MENU_VERIFICATION_REPORT.md) for transcription method, counts and manual review issues. The PDF is image-only; rows flagged for review need owner/source clarification before public release.

## Enquiries and gallery

- The dedicated catering page has service-specific enquiry links, a responsive action bar, FAQ and a client-side enquiry form. If WhatsApp is not configured, visitors can copy the enquiry or call; enquiries require restaurant confirmation. Its separate release feature requires an enabled flag and a configured phone or WhatsApp number. The ten catering image slots and replacement sizes are listed in [IMAGE_REPLACEMENT_GUIDE.md](IMAGE_REPLACEMENT_GUIDE.md); synthetic and unapproved catering images are suppressed in release output.
- Reservation and catering forms validate required fields in the browser, set the date minimum using `Asia/Kolkata`, and do not persist customer input. A configured WhatsApp number opens a URL-encoded message; local development shows a message preview when that number is empty. Enquiries are explicitly not confirmations.
- The homepage Locate Us section uses the owner-supplied address-based Google Maps embed. The contact page loads the same map only after a visitor clicks its button. Address, phone, Google Place ID, website and map links are centralized in `src/config/site.ts`; directions and the direct map link use the supplied Place ID. The embed marker and directions resolved to that same Romix listing during local review; coordinates remain unset.
- Populate `openingHours` for display and `structuredOpeningHours` for structured data only after confirmation.
- Gallery content is manifest-backed and uses the existing asset slots. Category filters and a native accessible dialog provide lightbox navigation, Escape handling and focus restoration. Placeholder entries remain visible only in local development.
- Privacy and terms routes are draft shells marked for owner/legal review. Offers are development-only concepts, with no prices or active sale claims.

## Pending owner information

WhatsApp, email, hours, verified coordinates, social/business profile URLs, ordering URLs, reservation services, final logo, and real restaurant photographs. Canonical URL and public indexing remain unset pending approval; the owner-supplied website URL is used in Restaurant structured data.

The catering page uses the supplied website URL as its canonical in local preview. Public indexing and sitemap inclusion remain gated on the approved canonical origin and indexing flag.

## Catering page validation

- Astro diagnostics and the static and Docker builds passed. Six requested viewport widths were checked for horizontal overflow, navigation and mobile action bar clearance; service preselection and form validation boundaries were exercised in the browser.
- Clipboard, manual-copy and mocked configured-WhatsApp handoffs were checked without sending customer data. A release-mode build retained `/catering/`, suppressed its unapproved images, omitted the older unconfigured `/order/catering/` route and stayed noindex with an empty sitemap.
- Asset validation found no missing slots but reported the existing uploaded logo's transparency issue. Replace or correct the logo separately; catering imagery remains placeholder-only until reviewed and approved.

## Validation

- `docker compose exec -T romix-dev npm run check`: passed with zero errors, warnings, or hints.
- `docker compose exec -T romix-dev npm run build`: passed; generated 26 static routes.
- Release-mode build passed and omitted private dining, reservation, online ordering, catering, gifts and offers while their features/channels remain unconfigured. It retained About, Contact, Gallery, Privacy and Terms pages; unapproved About/Gallery photography was absent. The regular development build was restored afterward.
- All 11 requested page routes returned HTTP 200 from both `localhost:4321` and `localhost:8080`; an unknown route returned the custom 404 with HTTP 404.
- Generated form and gallery controls were checked in both served pages. The WhatsApp utility passed URL-encoding and missing-number checks. DOM-mock interaction checks inside Docker passed for the Asia/Kolkata date minimum, local preview, WhatsApp handoff, gallery filtering, lightbox previous/next, close and focus return, and map click-to-load. Generated inline scripts passed Node syntax checks.
- At this validation stage the map had no configured address and rendered the pending-location message. Interactive browser screenshot review was not available in the environment.
- `romixhof-prod` was rebuilt from the normal local preview and reports healthy. No commit, push or deployment was performed.

## SEO and marketing foundation · 5 December 2026

- Added reusable page metadata for title, description, canonical, Open Graph, Twitter/X, favicon, and crawler directives. The social share image is read from the asset manifest and is emitted in release metadata only after the asset is real and approved.
- Added Restaurant JSON-LD using configured business facts only. No rating or review schema is produced. Locality, address, phone, hours, canonical host, and social URLs remain blank until verified.
- Added static `robots.txt` and `sitemap.xml` endpoints. Local and unapproved release builds are noindex; robots allows crawling so engines can read the noindex directive. The sitemap is empty unless release indexing is approved. Disabled services, development routes, unapproved offers, and unapproved legal pages are excluded from sitemap output.
- Added configuration-driven campaign landing routes. Existing campaign entries remain development-only samples with no offer prices or active terms.
- Added optional GA4 and Meta Pixel integration with disabled defaults, release and approval gates, consent-event gating, allowlisted events and parameters, and no customer form data. Consent withdrawal updates Google consent and revokes Meta Pixel consent.
- Added allowlisted UTM forwarding across same-origin links. UTM data is not stored or sent to external URLs.
- Added Google Search Console, Google Business Profile, metadata, consent, event, and campaign setup instructions in `docs/SEO_GUIDE.md`, `docs/ANALYTICS_GUIDE.md`, and `docs/DIGITAL_MARKETING_INTEGRATION.md`.

- Validation: `docker compose exec -T romix-dev npm run check` passed with zero diagnostics. The normal build generated 21 static pages. The approved-only staging step found 0 approved image files out of 63 slots (all 63 are placeholders), staged the favicon, and reported no missing image slots.
- The rendered preview metadata audit found 20 content pages with unique titles and nonempty descriptions. The homepage includes the favicon and Restaurant schema, uses noindex while the canonical host is unset, and has no unverified address/phone/location or fake rating/review fields. Robots allows crawling for noindex evaluation, and the sitemap has no URLs until indexing is approved.
- A non-publishing release-mode Astro build generated 12 pages. Inspection confirmed `noindex`, no placeholder social image, verified-only Restaurant JSON-LD, crawlable robots directives for reading noindex, an empty sitemap, the favicon, and omission of disabled service, offers, and development routes. Strict public release remains blocked by the required placeholder assets and the unconfigured canonical/business details.
- Normal preview output was restored after release-mode validation. No commit, push, or deployment was performed.

## QA and performance review · 5 December 2026

- Added [QA_REPORT.md](QA_REPORT.md), [PERFORMANCE_REPORT.md](PERFORMANCE_REPORT.md), [ASSET_TEST_REPORT.md](ASSET_TEST_REPORT.md), and [GO_LIVE_CHECKLIST.md](GO_LIVE_CHECKLIST.md).
- Current `astro check` passed with zero diagnostics; the ordinary static build generated 21 HTML documents. The `make assets-check` validator passed all 63 slots and 185 file records with no missing assets.
- Headless Chrome exercised six viewports (360, 390, 768, 1024, 1440, and 1920 px) across six page types. No horizontal overflow was observed. Navigation, menu search/dietary and category navigation, gallery filters/lightbox, reservation/catering preview generation, and the asset dashboard filters passed.
- An isolated replacement matrix passed landscape/portrait JPEG, PNG, WebP, EXIF orientation, low-resolution padding, focal crop, responsive dimensions, duplicate-source handling, source preservation, and approved-output protection. Temporary fixtures were removed.
- Release validation correctly rejected staging: eight required slots remain placeholders or unapproved. A non-publishing release-mode build omitted disabled services, the dev asset dashboard, placeholder images, and the unapproved menu PDF. The release gate does not independently validate arbitrary business facts, fabricated prices incorrectly marked verified, or built links.
- The running Nginx preview is healthy but predates the current workspace: it returned 404 for the current robots, sitemap, and two campaign routes. A rebuild could not resolve the remote Dockerfile frontend and Node base-image metadata due registry connection errors. All manifest image URLs still returned HTTP 200 from both running servers.
- Lighthouse and a full WCAG 2.2 AA audit were unavailable; no scores or conformance are claimed. The public release remains blocked by the missing required approved photos and owner-confirmed business information.
- No source assets, menu PDF, manifest, or components were changed for this QA task. Temporary test workspaces were removed. No commit, push, or deployment was performed.
