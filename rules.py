#rule engine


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