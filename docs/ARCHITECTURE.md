# Architecture

Romix is a static, multi-page website built with Astro. Astro renders pages to HTML during `npm run build`; there is no runtime application server or backend. TypeScript is used for project configuration and shared code. Tailwind CSS 4 is integrated through its supported Vite plugin, with custom CSS alongside it. Browser behavior should use vanilla JavaScript; Lucide provides icons as needed.

## Runtime and delivery

- Development: the `romix-dev` Compose service runs Astro on `0.0.0.0:4321`, published only on host loopback at port 4321.
- Build: the Docker `build` stage runs `npm run build` and produces `dist/`.
- Production preview: the `romix-prod` service is enabled with the `production` profile. Nginx serves the static files on container port 80, published on loopback port 8080.
- Route resolution serves exact files, directory `index.html` pages, and `.html` paths. Missing routes return the custom 404 page; there is no SPA fallback.

## Source map

- `src/pages/`: routes
- `src/layouts/`: shared document shells
- `src/components/`: reusable UI, including manifest-backed responsive images and shared navigation
- `src/data/`: content data
- `src/config/`: site configuration, including business details and release feature flags
- `src/styles/`: global and custom CSS
- `src/types/`: shared TypeScript types
- `public/`: approved static assets copied to the build
- `reference/`: local-only raw reference material
- `docker/`: Nginx configuration

Pages are prerendered to static HTML. Small vanilla scripts provide filters, gallery lightbox controls, and validated enquiry forms. Forms do not persist customer information; WhatsApp messages use the configured contact number and open only when the visitor chooses to continue in WhatsApp. Unavailable service routes are omitted from release output through `src/config/site.ts` feature flags.

Raw reference material is excluded from Git and Docker build contexts. Only approved assets should be copied into `public/`.
## SEO and marketing controls

- `SEOHead.astro` builds canonical, social, and robots metadata for each page. Public indexing is gated by an approved canonical HTTPS URL and `seo.indexingApproved`; preview builds stay noindex.
- `RestaurantSchema.astro` serializes configured, verified business facts only. `/robots.txt` and `/sitemap.xml` are static endpoints that omit development, disabled, and unapproved routes.
- `src/data/campaigns.ts` controls campaign route generation and approval. Campaign query parameters are allowlisted by `src/utils/utm.ts` and only forwarded to same-origin links.
- `src/utils/marketing.ts` loads GA4 and Meta Pixel only in approved release builds after a consent event. Event parameters are allowlisted and exclude form/customer fields.
