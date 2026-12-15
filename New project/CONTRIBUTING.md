# Contributing

Thanks for helping make online safety easier to understand. Keep changes small, explainable and privacy-preserving.

1. Open an issue describing the problem or proposed change.
2. Work on a focused branch and add tests for detection behavior.
3. Never add real personal messages, active malicious URLs, secrets or private datasets to fixtures.
4. Run `python -m pytest backend/tests`; for frontend changes run `npm run lint` and `npm run build` in `frontend/`.
5. Describe behavior changes, limitations and any new data flows in the pull request.

Detection rules must explain the evidence they use and avoid treating the absence of a warning as proof of safety. See `docs/DETECTION.md` and `SECURITY.md`.
