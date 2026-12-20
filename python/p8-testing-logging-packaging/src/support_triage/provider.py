"""Supplied deterministic classifier; no external services or API keys."""
def mock_classify(description: str) -> str:
    text = description.lower()
    if any(word in text for word in ("vpn", "password", "login", "sign in")):
        return "access"
    if any(word in text for word in ("claim", "payment", "invoice")):
        return "payment"
    if any(word in text for word in ("application", "crash", "software")):
        return "application"
    return "general"
