# Threat model

## Assets and users

Users may paste private conversations or links. The main assets are the confidentiality of submitted content and the integrity of the explanation. Users may be under time pressure or have limited technical knowledge.

## Threats and mitigations

- **Server-side request forgery / malicious URL:** the engine parses strings only; no HTTP client, DNS resolver or redirect follower is present.
- **Sensitive content retention:** no database or raw request logging is implemented. Content exists transiently in process memory while analysis runs. Hosting access logs need separate configuration.
- **Malicious upload:** allowlisted MIME plus magic-byte checks, size cap, no execution, no OCR, and no persistence.
- **Abuse / denial of service:** request field and upload limits plus process-local API rate limiting. Production still needs an edge limiter, request timeouts and operational monitoring.
- **Misleading assessment:** transparent rule evidence and explicit limitations; no result guarantees safety.
- **Cross-origin requests:** CORS is limited to the configured frontend origins.

## Out of scope / residual risk

The heuristic rules can be evaded and can produce false positives. There is no live domain reputation, DNS or page inspection, malware scanning, account protection, shared intelligence, or family sharing. HTTPS deployment, secret management, backups, abuse monitoring and dependency updates are responsibilities of the operator. This project is not an emergency service.
