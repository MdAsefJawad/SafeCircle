# Detection methodology

All current checks are deterministic local heuristics. They report evidence rather than inventing a numeric score.

| Indicator | Severity | What it suggests |
| --- | --- | --- |
| IP address used as host | High | Unusual direct numeric destination |
| Sign-in credentials embedded in URL | Rejected | URL is not accepted for analysis |
| Encoded internationalized domain | Medium | Visible domain may be harder to distinguish |
| Known shortener | Medium | Destination is hidden until opened |
| Brand string inside unrelated host | Medium | Possible lookalike or impersonation |
| Redirect-style query parameter | Medium | May direct the visitor elsewhere |
| HTTP scheme, long hostname, uncommon port, encoded path | Low | Contextual clues only |
| Message asks for password/one-time code or unusual payment | High | Requests sensitive access or hard-to-reverse payment |
| Urgency, prize, authority references | Medium/low | Common social-engineering patterns |

Multiple clues may be relevant, but no weighted score is calculated. A high-severity clue produces the danger presentation; other matched clues produce caution. No matches produce a neutral result. Text rules are intentionally simple and may miss new tactics or flag legitimate content. URLs are parsed only: no DNS, TLS, redirect, reputation or page-content inspection occurs. Future modules should return sourced evidence and document severity, confidence and limitations.
