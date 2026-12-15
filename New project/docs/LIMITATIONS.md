# Known limitations

- URL checks use address text and do not inspect the destination, DNS, certificates, redirects, page content, or live threat feeds.
- Message checks use a small English-language pattern set. Context and multilingual scams can be missed.
- Screenshot checks validate format and size only. No OCR or vision provider is configured, and the user interface says so clearly.
- Threat-intelligence adapters are interfaces only; no provider is configured and no external calls occur.
- Rate limiting is local to one API process and is not suitable alone for a public production deployment.
- No user accounts, saved history, persistent database or operational telemetry are implemented.
- The frontend has not been built in the current development environment because Node.js and npm are unavailable.
