# Privacy architecture

- Scanning requires no account and there is no scan-history database.
- The API does not log request bodies or persist URLs, messages, screenshots or results.
- URL and text checks run inside the API process. There are no external calls from detection code.
- Screenshot upload is bounded, format-checked and discarded when request processing ends. No OCR provider is configured.
- The app has no advertising trackers or analytics integration.
- A process-local request counter stores recent client addresses and timestamps in memory for rate limiting; it expires entries after one minute and resets on restart.
- Infrastructure access logs may still be collected by a hosting or reverse-proxy provider. Deployers must configure them to avoid recording request bodies and should publish their own retention notice.

This MVP does not offer accounts, deletion requests, user-level retention settings, or third-party sharing controls because it does not persist scans or use external providers.
