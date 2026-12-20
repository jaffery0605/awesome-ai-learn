"""Task 6 — test safe logs, not print output."""
import logging
import unittest
from unittest.mock import Mock

from support_triage.domain import ProviderUnavailableError, TicketRequest
from support_triage.service import TicketTriageService


class LoggingTests(unittest.TestCase):
    def test_success_info_log(self):
        # TODO: capture INFO; verify event and no raw description.
        raise NotImplementedError("TODO")

    def test_invalid_ticket_warning(self):
        # TODO: capture WARNING; verify ValueError and no invalid raw ID.
        raise NotImplementedError("TODO")

    def test_provider_unavailable_warning(self):
        # TODO: capture WARNING; verify propagated error and no provider error text.
        raise NotImplementedError("TODO")

    def test_invalid_category_error(self):
        # TODO: capture ERROR; verify ValueError and no unsafe provider result.
        raise NotImplementedError("TODO")

    def test_unexpected_error_log_is_sanitized(self):
        # TODO: capture ERROR; verify propagated error, no sensitive error text or traceback.
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    unittest.main()
