# SafeCircle

SafeCircle is a privacy-first consumer safety MVP for checking suspicious links and messages. Its local rule engine explains warning signs in plain language; it never visits submitted links or claims that a clean scan proves something safe. Screenshot uploads are validated, then explicitly reported as unavailable until a vision provider is configured.

This MVP uses explainable rules and does not call an AI model. Vision and threat-intelligence integrations remain unconfigured extension points; the app never pretends those checks ran.

## Project structure

- `frontend/` — Next.js, TypeScript and Tailwind consumer interface
- `backend/` — FastAPI API and independent explainable detection engine
- `docs/` — architecture, methodology, privacy and threat model

## Run locally

### API

Python 3.11+ is recommended. From the repository root:

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```

Open `http://localhost:8000/docs` for the API schema. The API is stateless and does not persist submitted content.

### Frontend

Install Node.js 20+ and npm, then:

```sh
cd frontend
npm install
npm run dev
```

The frontend uses `NEXT_PUBLIC_API_URL`, defaulting to `http://localhost:8000`. See `.env.example`.

### Docker Compose

With Docker and Compose installed, run `docker compose up --build`. The initial deployment uses no database because scans are not retained.

## API

- `POST /api/v1/analyze/url` — analyze one URL using local parsing and heuristics
- `POST /api/v1/analyze/message` — analyze message text and any embedded links locally
- `POST /api/v1/analyze/screenshot` — validate image upload and return an explicit unavailable result
- `GET /health` — liveness check

See [API documentation](docs/API.md) and the interactive OpenAPI page.

## Privacy and security

Analysis runs locally in the API process. Submitted text and URLs are neither stored nor logged. URLs are never fetched, resolved, or sent to external services. The current release includes no threat-intelligence integration; the provider interface is an extension point only. Rate limiting is process-local and resets when the server restarts. Do not expose this MVP directly to the public internet without a production edge rate limiter, TLS, monitoring, and security review.

Read [privacy architecture](docs/PRIVACY.md), [threat model](docs/THREAT_MODEL.md), [detection methodology](docs/DETECTION.md), and [known limitations](docs/LIMITATIONS.md).

## Development

Run the backend tests with `python -m pytest backend/tests`. The test suite covers parsing, detection evidence, privacy-adjacent behavior and upload limits. Frontend checks are `npm run lint` and `npm run build` from `frontend/` when Node is available.

## License

MIT. See [LICENSE](LICENSE).
