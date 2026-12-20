"""Supplied models and exception types. Do not edit."""
from dataclasses import dataclass

ALLOWED_CATEGORIES = frozenset({"access", "payment", "application", "general"})


@dataclass(frozen=True)
class TicketRequest:
    ticket_id: str
    description: str


@dataclass(frozen=True)
class TicketResult:
    ticket_id: str
    category: str


class ProviderUnavailableError(RuntimeError):
    """Simulated classifier-provider failure."""
