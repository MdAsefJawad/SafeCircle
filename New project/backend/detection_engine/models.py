from dataclasses import asdict, dataclass
from typing import Literal

Severity = Literal["high", "medium", "low", "info"]
Outcome = Literal["danger", "caution", "clear"]


@dataclass(frozen=True)
class Evidence:
    code: str
    title: str
    explanation: str
    severity: Severity
    confidence: str = "heuristic"

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


@dataclass(frozen=True)
class Assessment:
    outcome: Outcome
    headline: str
    summary: str
    evidence: tuple[Evidence, ...]
    next_steps: tuple[str, ...]
    checks_performed: tuple[str, ...]
    limitations: tuple[str, ...]
    analyzed_type: str

    def to_dict(self) -> dict:
        return {
            "outcome": self.outcome,
            "headline": self.headline,
            "summary": self.summary,
            "evidence": [item.to_dict() for item in self.evidence],
            "next_steps": list(self.next_steps),
            "checks_performed": list(self.checks_performed),
            "limitations": list(self.limitations),
            "analyzed_type": self.analyzed_type,
        }
