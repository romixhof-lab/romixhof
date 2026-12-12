# Instructions for Codex and contributors

## Product scope

- This repository is Romix, a premium multi-cuisine restaurant website. Brand line: “House of Flavours”.
- The site is a static Astro website. Generate HTML at build time and serve `dist/` from Nginx.
- Do not add React, Next.js, a backend API, a database, authentication, or server-side rendering unless the owner explicitly changes the requirements.
- The approved current product scope is a polished static restaurant website using synthetic imagery in local development and source-backed menu data from the supplied Romix PDF. Do not invent restaurant contact details, opening hours, menu items, prices, booking integrations, or third-party ordering links.

## Architecture

- Use Astro pages and layouts for the UI; TypeScript for scripts and shared data; Tailwind CSS 4 through `@tailwindcss/vite`; custom CSS for site-wide tokens and bespoke visual styling.
- Use vanilla JavaScript for browser behavior. Use Lucide icons through the Astro-compatible Lucide package when icons are needed.
- Enquiry forms must remain client-side only, must not persist customer information, and may open WhatsApp only with the configured business number. State that a reservation or catering enquiry requires restaurant confirmation.
- Keep reusable UI in `src/components/`, page shells in `src/layouts/`, content in `src/data/`, site configuration in `src/config/`, styles in `src/styles/`, and shared types in `src/types/`.
- `src/config/site.ts` is the only source for business contact details, external service URLs, release flags, and environment metadata. Keep unconfirmed values empty and disable unconfirmed services in public releases.
- Route and image decisions must remain data-driven. `ResponsiveImage.astro` resolves all public image URLs and responsive variants from `src/data/image-manifest.json`.
- Preserve all navigation destinations during local design review. Public release builds may omit service pages whose feature flags are disabled.
- Public, approved website assets belong under `public/`. Raw reference assets stay under `reference/` and must not enter Git or Docker contexts unless explicitly approved.
- `src/data/image-manifest.json` is the authoritative image-slot manifest. Keep IDs and public paths stable; bind UI to manifest paths instead of changing component markup when photos are replaced.
- Run image generation, processing, validation, and contact-sheet tooling through the optional `romix-assets` Compose profile. Do not add image-processing dependencies to Astro or Nginx images.
- Synthetic assets are explicitly labeled illustrations. Never describe them as real Romix photographs. Do not replace actual assets with generated placeholders, and do not publish an asset until its approval state is `approved`.
- SEO metadata is emitted through `SEOHead.astro`; keep page titles and descriptions unique and source-backed. Public indexing requires an approved HTTPS canonical URL and `seo.indexingApproved`; local and development output must remain noindex. Do not add geographic targeting before the actual locality is confirmed.
- Restaurant JSON-LD must contain only verified values from `src/config/site.ts`. Never add ratings or reviews. Keep the sitemap limited to approved public routes and the robots endpoint fail-closed outside approved public releases.
- GA4 and Meta Pixel stay disabled until separately approved and a consent-management integration has been configured. Never send form values or other customer information in analytics events. Add only allowlisted event names and non-personal parameters.
- Campaign pages are data-driven through `src/data/campaigns.ts`; keep sample campaigns development-only until the owner approves their content and terms. UTM values must not contain personal information.
- The ordinary build is a local preview and may include placeholders. Public release must pass `make release-check` and be staged with `make release-build`; release output contains approved assets only.
- Docker Compose is the standard development workflow. Production preview is a static Nginx image built from Astro's `dist/` output.

## Design principles

- Make the website feel premium, welcoming, and grounded in Romix's food and hospitality.
- Favor responsive layouts, accessible semantics, keyboard access, visible focus, sufficient contrast, and reduced-motion support.
- Avoid unnecessary dependencies and client-side JavaScript. Prefer static HTML and CSS.
- Preserve existing user files, restaurant photographs, the Git repository, and its remotes.

## Coding standards

- Use TypeScript strict mode and Astro's `astro check` before considering work complete.
- Prefer small, named components and typed data over duplicated markup.
- Keep content and presentation separate where practical. Use descriptive names and concise comments only where intent is not clear from the code.
- Do not commit, push, deploy, or alter Git remotes unless explicitly requested.
- Do not add tests unless requested. When a task requests validation, run the named checks/builds and report actual outcomes.

## Instructions for future tasks

- Read this file and `docs/PROJECT_STATUS.md` before making changes.
- Implement only the approved scope. Use the supplied menu PDF as the source for menu data, preserve uncertainty flags for unclear transcription, and never invent prices. Do not create opening hours, restaurant addresses, or booking details that have not been confirmed.
- Keep raw references out of the build and version control. Ask before promoting a raw reference asset into `public/` or Git.
- Update the project docs when architecture, workflows, or status materially changes.
- Report changed files, checks run, their results, and any remaining blockers. Never commit or push automatically.
