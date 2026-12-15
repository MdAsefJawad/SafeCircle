from typing import Protocol


class ThreatIntelProvider(Protocol):
    """A future opt-in adapter must disclose what user data it sends."""

    name: str

    def check_domain(self, domain: str) -> list[dict[str, str]]:
        """Return sourced provider indicators for a domain; never fetch URLs."""
        ...
