# Security policy

Please report suspected vulnerabilities privately to the repository maintainers rather than publishing exploit details. Include affected version, impact and a minimal reproduction. This repository has no configured private reporting address yet; do not include sensitive personal data in a public issue.

SafeCircle's backend never fetches user-submitted URLs. Do not add URL fetching, DNS lookups, redirects, or third-party submissions without a reviewed threat model and explicit user consent. Do not log submitted content. Uploaded files must remain bounded, validated and unexecuted.

This is an MVP, not an emergency response or guarantee of protection. See `docs/THREAT_MODEL.md` for scope and mitigations.
