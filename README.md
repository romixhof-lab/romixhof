# Romix — House of Flavours

Responsive static restaurant website for Romix, with editorial page shells, accessible navigation, manifest-driven imagery, and a Docker-first development workflow. Restaurant-specific contact details and service links remain unset until confirmed.

## Start locally with Docker

```sh
make dev
```

Open <http://localhost:4321>. Stop the development service with `make dev-down`.

Compose runs `npm ci` at startup. When `package.json` or `package-lock.json` changes, this synchronizes dependencies into the named `node_modules` volume. If the volume gets out of sync, run `docker compose down -v` and then `make dev` to recreate it. This removes Compose volumes for this project, including the dependency volume.

## Production preview

```sh
make prod
```

Open <http://localhost:8080>. Stop it with `make prod-down`. This uses the Docker `production` profile and serves the generated static site through Nginx.

## Host commands

Node.js 24 LTS and npm are required for host-based development and checks.

```sh
npm ci
npm run dev
npm run check
npm run build
```

Build output is written to `dist/`. See [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Image assets

The permanent image slots are defined in [src/data/image-manifest.json](src/data/image-manifest.json). Generate branded development illustrations with `make assets-generate`; they are explicitly marked as placeholders and are not photographs of the restaurant.

```sh
make assets-generate
make assets-scan
make assets-sync
make assets-check
make assets-contact-sheet
make assets-report
```

These commands use the optional Python `romix-assets` Compose profile. Upload originals to `reference/images/`; originals stay untouched and ignored by Git and Docker build contexts. `make assets-sync` optimizes matching uploads into the permanent `public/images/` paths and marks them pending approval. Review the contact sheet and [docs/IMAGE_REPLACEMENT_GUIDE.md](docs/IMAGE_REPLACEMENT_GUIDE.md) before changing approval states.

The development-only gallery is available at <http://localhost:4321/dev/assets/> and is not emitted into ordinary or public release builds. The normal local production preview uses the Nginx profile and is visibly marked as a preview with `noindex` metadata.

`make release-check` rejects required placeholders or unapproved assets. `make release-build` stages approved assets only and builds in release mode. A fresh repository intentionally fails this gate until required real assets have been supplied and approved.
# SEO and marketing configuration

Search indexing and trackers are disabled by default. Review [docs/SEO_GUIDE.md](docs/SEO_GUIDE.md), [docs/ANALYTICS_GUIDE.md](docs/ANALYTICS_GUIDE.md), and [docs/DIGITAL_MARKETING_INTEGRATION.md](docs/DIGITAL_MARKETING_INTEGRATION.md) before approving a public release or enabling campaigns.
