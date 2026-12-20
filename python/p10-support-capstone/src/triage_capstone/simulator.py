"""Supplied offline dependencies. Use fresh instances for each run."""
import asyncio
from collections import Counter
import time


class TemporaryFailure(Exception):
    pass


class Classifier:
    def __init__(self):
        self.calls = Counter()
        self.active = self.peak = 0

    async def classify(self, ticket_id: str, description: str) -> str:
        self.calls[ticket_id] += 1
        self.active += 1
        self.peak = max(self.peak, self.active)
        try:
            await asyncio.sleep(1.5 if ticket_id == "INC005" else 0.03)
            if ticket_id == "INC006" or (ticket_id == "INC002" and self.calls[ticket_id] == 1):
                raise TemporaryFailure(ticket_id)
            text = description.casefold()
            for label, words in (("access", ("vpn", "password")), ("payment", ("claim", "payment")), ("application", ("app",))):
                if any(word in text for word in words):
                    return label
            return "unknown"
        finally:
            self.active -= 1


class Catalogue:
    def __init__(self, data: dict):
        self.version = data["version"]
        self.articles = data["articles"]
        self.calls = 0

    def lookup(self, version: str, category: str) -> str | None:
        """Simulate blocking input/output. The call count is diagnostic only."""
        time.sleep(0.01)
        self.calls += 1
        if version != self.version:
            raise ValueError("Unknown version")
        return self.articles.get(category)
