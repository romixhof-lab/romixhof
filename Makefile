.PHONY: dev dev-down prod prod-down build check logs assets-generate assets-scan assets-sync assets-check assets-contact-sheet assets-report release-check release-build

dev:
	docker compose up --build romix-dev

dev-down:
	docker compose down

prod:
	docker compose --profile production up --build -d romix-prod

prod-down:
	docker compose --profile production down

build:
	npm run build

check:
	npm run check

logs:
	docker compose logs -f

assets-generate:
	docker compose --profile assets run --rm romix-assets scripts/generate_placeholders.py

assets-scan:
	docker compose --profile assets run --rm romix-assets scripts/prepare_assets.py --scan-only

assets-sync:
	docker compose --profile assets run --rm romix-assets scripts/prepare_assets.py

assets-check:
	docker compose --profile assets run --rm romix-assets scripts/validate_assets.py

assets-contact-sheet:
	docker compose --profile assets run --rm romix-assets scripts/generate_contact_sheet.py

assets-report:
	docker compose --profile assets run --rm romix-assets scripts/validate_assets.py --report-only

release-check:
	docker compose --profile assets run --rm romix-assets scripts/validate_assets.py --release

release-build:
	docker compose --profile assets run --rm romix-assets scripts/validate_assets.py --release --stage-release public-release
	ASSET_ENV=release npm run build -- --mode release
