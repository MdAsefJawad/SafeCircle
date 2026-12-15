# API reference

Interactive schema is served at `/docs` by FastAPI.

## `POST /api/v1/analyze/url`

JSON body: `{ "url": "https://example.com" }` (1–2048 characters). Missing schemes are normalized to HTTPS. Only HTTP and HTTPS are accepted. The endpoint never opens the submitted address.

## `POST /api/v1/analyze/message`

JSON body: `{ "message": "..." }` (1–12,000 characters). Finds common urgency, credential, payment, prize and impersonation language and inspects up to five embedded links locally.

## `POST /api/v1/analyze/screenshot`

Multipart field `file`, PNG, JPEG or WebP, up to `SAFECIRCLE_MAX_UPLOAD_BYTES` (5 MiB default). Returns `outcome: unavailable` after format validation because no OCR/vision integration is configured. File data is not retained.

## Assessment format

Every result includes `outcome`, `headline`, `summary`, `evidence`, `next_steps`, `checks_performed`, `limitations` and `analyzed_type`. Evidence carries a rule code, plain-language explanation, severity and `heuristic` confidence label. `clear` means no implemented rule matched, not that an item is safe.

Requests to `/api/*` are limited to 30 per minute per client address by default. Set `SAFECIRCLE_RATE_LIMIT_PER_MINUTE` to configure the process-local limit. `SAFECIRCLE_CORS_ORIGINS` is a comma-separated allowlist, default `http://localhost:3000`.
