"""P2 starter: implement the TODOs without third-party libraries."""
import json
from pathlib import Path

class InvalidTicketError(ValueError):
    """Invalid ticket record."""

def load_tickets(path: str | Path) -> list:
    """Load JSON list; propagate file and JSON errors; reject non-list root."""
    raise NotImplementedError("TODO")

def normalize_ticket(record: dict) -> dict:
    """Validate required fields and normalize strings; raise InvalidTicketError for invalid records."""
    raise NotImplementedError("TODO")

def partition_tickets(records: list) -> tuple[list, list]:
    """Return valid normalized records and indexed rejection details."""
    raise NotImplementedError("TODO")

def deduplicate_tickets(records: list[dict]) -> list[dict]:
    """Keep first occurrence of each ticket ID, preserving order."""
    raise NotImplementedError("TODO")

def filter_tickets(records: list[dict], *, status: str | None = None, priority: str | None = None) -> list[dict]:
    """Apply optional filters together using a comprehension."""
    raise NotImplementedError("TODO")

def summarize_categories(records: list[dict]) -> dict[str, int]:
    """Return category counts."""
    raise NotImplementedError("TODO")

def process_tickets(path: str | Path) -> dict:
    """Compose previous functions into the report specified in README."""
    raise NotImplementedError("TODO")

if __name__ == "__main__":
    print(process_tickets(Path(__file__).parent / "data" / "tickets.json"))
