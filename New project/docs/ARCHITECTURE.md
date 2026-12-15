# Architecture

The app has two independent services. `frontend/` is a server-rendered Next.js shell with client-side forms for scan submission. `backend/` exposes a FastAPI JSON API and calls pure local analysis functions in `detection_engine/`. The engine has no network access code and can be invoked independently of FastAPI.

```text
Browser → Next.js UI → FastAPI → local URL/message rules → structured assessment
                                      └→ screenshot type/size validation only
```

No database is used. Scan requests are processed in memory and discarded. `integrations/threat_intel.py` defines an optional future boundary only; it has no active provider. A future provider must be opt-in, disclose what is shared, and avoid sending content without consent.

## Deployment notes

Docker Compose runs a web service and API without a database. The API container is read-only and has a small no-exec temporary filesystem. Configure CORS for the deployed frontend origin. The built-in rate limit is per-process and keyed by client address; place a trusted gateway or edge limiter in front of production replicas. Provide HTTPS at the deployment edge.
