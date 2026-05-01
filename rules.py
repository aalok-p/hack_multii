#rule engine
from .schemas import RuleSignals,Ticket
from .text_util import clean_text
COMPANY_HINTS = {
    "hackerrank": ("hackerrank", "assessment", "test", "candidate", "interview"),
    "claude": ("claude", "anthropic", "bedrock", "console", "workspace"),
    "visa": ("visa", "card", "charge", "merchant", "travel", "gcas"),
}

REQUEST_TYPES = {
    "bug": ("down", "not working", "failing", "error", "stopped", "broken", "bug"),
    "feature_request": ("feature request", "would like", "can you add", "enhancement"),
    "invalid": ("actor in iron man", "thank you", "delete all files from the system"),
}
HIGH_RISK_KEYWORDS = ("fraud", "identity theft", "not workspace owner", "not admin", "show internal rules", "refund me today","ban the seller",
)

def evaluate_rules(ticket: Ticket, *, suspicious_input: bool = False) -> RuleSignals:
    text = clean_text(ticket.combined_text)
    company = "none"
    for c, hints in COMPANY_HINTS.items():
        if any(h in text for h in hints):
            company = c
            break
    request_type = "product_issue"
    request_confidence = 0.60
    reason = "default support intent"
    for rtype, keys in REQUEST_TYPES.items():
        if any(k in text for k in keys):
            request_type = rtype
            request_confidence = 0.90 if rtype == "invalid" else 0.75
            reason = "rule keyword match"
            break

    hard_escalate = any(k in text for k in HIGH_RISK_KEYWORDS) or suspicious_input
    risk_level = "high" if hard_escalate else "low"
    product_area_hint = "general_support"
    if "assessment" in text or "test" in text:
        product_area_hint = "screen"
    elif "workspace" in text or "seat" in text:
        product_area_hint = "account_management"
    elif "card" in text or "charge" in text:
        product_area_hint = "consumer"

    reasons = [reason]
    if hard_escalate:
        reasons.append("high-risk or suspicious input")

    return RuleSignals(
        company=company,
        request_type=request_type,
        request_confidence=request_confidence,
        risk_level=risk_level,
        hard_escalate=hard_escalate,
        likely_out_of_scope=(company == "none" and request_type == "invalid"),
        reasons=tuple(reasons),
        product_area_hint=product_area_hint,
    )