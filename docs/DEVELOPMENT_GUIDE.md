# Development guide

## Prerequisites

- Docker Desktop with its engine running, and Docker Compose v2
- Node.js 24 LTS and npm for host-based checks and builds

## Docker workflow

- `make dev`: build and run the live Astro development container at <http://localhost:4321>.
- `make dev-down`: stop project services.
- `make prod`: build and start the Nginx production preview at <http://localhost:8080>.
- `make prod-down`: stop the production profile.
- `make logs`: follow Compose logs.

The source tree is bind-mounted, while `node_modules` uses a separate named volume. The development service runs `npm ci` on startup so changes to the lockfile are synchronized. To force a clean dependency volume, use `docker compose down -v` followed by `make dev`.

## Host workflow

```sh
npm ci
npm run dev
npm run check
npm run build
```

Astro's development server defaults to port 4321. `npm run check` runs Astro and TypeScript diagnostics. The production build is written to `dist/`.

## Asset handling

Put approved site assets in `public/images/` or `public/menus/`. Keep source/reference photography under `reference/images/`; it is ignored by Git and excluded from Docker contexts. Obtain approval before tracking or publishing those originals.

## Synthetic image library

Use `make assets-generate` to create deterministic, labeled image placeholders from `src/data/image-manifest.json`. Use `make assets-sync` after uploading photographs to optimize them into their fixed slots. The optional `assets` profile uses Python in its own container; it does not change the Node or Nginx images. See the four image workflow guides in `docs/` for slot dimensions, replacing photographs, and approval.

The asset gallery is only served by Astro development mode at <http://localhost:4321/dev/assets/>. The standard Astro build is a local preview build, marked visibly and with `noindex`. A public build must use `make release-check` followed by `make release-build`; this creates a `public-release/` staging tree from approved assets only. Missing optional images are omitted.

## Pages and enquiry flows

- Contact details, service URLs, and availability flags live in `src/config/site.ts`. Keep unconfirmed values empty. Public release routes for reservations, ordering, catering, and offers remain suppressed until the corresponding feature and required contact channel are configured.
- Reservation and catering forms are browser-only: they do not store submissions. They use the `Asia/Kolkata` timezone for date validation and prepare WhatsApp messages through `src/utils/whatsapp.ts`. In local development, a missing WhatsApp number reveals a preview instead of sending anything.
- The gallery list is in `src/data/gallery.ts` and image paths come from the manifest. Use the native dialog controls for keyboard navigation and close behavior. Placeholder and unapproved gallery imagery is hidden in release builds.
- Privacy and terms pages are draft shells and must be reviewed by the business owner and legal adviser before publication.
