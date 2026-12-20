"""Tasks 1–3: validation, injectable service and safe logging."""
from collections.abc import Callable
import logging
import re

from .domain import (
    ALLOWED_CATEGORIES,
    ProviderUnavailableError,
    TicketRequest,
    TicketResult,
)

logger = logging.getLogger(__name__)


def validate_ticket(request: TicketRequest) -> str:
    """Return the stripped description or raise ValueError."""
    # TODO Task 1: validate the ID and description as specified in README.
    raise NotImplementedError("TODO: Task 1")


class TicketTriageService:
    def __init__(self, classifier: Callable[[str], str]):
        # TODO Task 2: retain the injected classifier.
        raise NotImplementedError("TODO: Task 2")

    def classify(self, request: TicketRequest) -> TicketResult:
        # TODO Task 2: validate, call the injected classifier and validate its result.
        # TODO Task 3: log only the prescribed safe events at appropriate levels.
        # TODO: propagate failures; do not log descriptions or provider error text.
        raise NotImplementedError("TODO: Tasks 2–3")
