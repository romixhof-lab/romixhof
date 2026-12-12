# Romix go-live checklist

Current state: **not ready for public release**. The asset gate blocks release staging, business details and external services are unconfigured, and the local Nginx preview is stale.

## Required before release

- [ ] Supply actual approved logo and icon assets.
- [ ] Supply and review the required hero, signature dish, dinner cover, and social-share photographs. The asset manifest currently has 0 approved real photographs out of 63 slots. Do not change approval state until visual, rights, crop, focal point, and alt-text review is complete.
- [ ] Re-run `make assets-check`, then `make release-check`; every required slot must be present, non-placeholder, and approved.
- [ ] Confirm business name presentation, address, phone, WhatsApp number, email, opening hours, canonical HTTPS origin, and any map/social/order URLs. Keep unavailable facts blank and related services disabled.
- [ ] Manually verify every menu item, price, serving size, lunch term, and dietary classification against the supplied PDF. Resolve all review flags; do not infer missing prices.
- [ ] Approve the downloadable menu PDF. The current release staging omitted it because no approved PDF sidecar is present.
- [ ] Review and approve Privacy and Terms content. Their current pages are review shells and remain noindex while legal approval is false.
- [ ] Approve or remove campaign sample content and terms. Keep unconfigured services disabled.
- [ ] Audit internal links in the final built output. Current workspace link audit passed, but the release gate does not automate this check.
- [ ] Confirm all business facts and menu data are source-backed. The automated release gate cannot independently detect a false fact or a fabricated price that has been incorrectly marked verified.
- [ ] Configure an approved canonical URL and indexing approval only when public indexing is intended. Verify robots and sitemap from the final output.
- [ ] Keep GA4 and Meta Pixel disabled until their separate approvals and consent-management setup are complete.
- [ ] Rebuild the Docker production preview from the current tree and confirm it serves the same routes and assets as the final build. The current running Nginx image returned 404 for current robots, sitemap, and campaign routes.
- [ ] Run `make release-build` successfully and inspect the staged output. The latest run correctly stopped before staging because required photography is still placeholder-only.
- [ ] Run mobile Lighthouse and accessibility checks on the rebuilt production preview. Scores and full WCAG 2.2 AA conformance have not been measured.

## Verified in this QA pass

- [x] Static Astro check and ordinary build passed.
- [x] Asset manifest validation passed with no missing files or image-integrity issues.
- [x] Development functional and responsive checks passed for exercised controls and viewports.
- [x] Release mode omitted disabled services, the development asset dashboard, placeholder images, and the unapproved menu PDF.
- [x] No commit, push, or deployment was performed.
