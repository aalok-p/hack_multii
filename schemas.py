
from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    row_id: int
    issue: str
    subject: str
    company: str

    @property
    def combined_text(self) -> str:
        return f"{self.subject} {self.issue}".strip()


@dataclass(frozen=True)
class RuleSignals:
    company: str
    request_type: str
    request_confidence: float
    risk_level: str
    hard_escalate: bool
    likely_out_of_scope: bool
    reasons: tuple[str, ...]
    product_area_hint: str


@dataclass(frozen=True)
class TriageResult:
    status: str
    product_area: str
    response: str
    justification: str
    request_type: str


@dataclass(frozen=True)
class AuditRecord:
    row_id: int
    company: str
    risk_level: str
    request_type: str
    confidence: float
    retrieval_quality: float
    grounding_score: float
    rule_alignment: float
    hard_escalate: bool
    evidence_ids: tuple[str, ...]
    rule_reasons: tuple[str, ...]