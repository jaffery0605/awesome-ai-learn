"""Task 5 — verify behaviour using injected mocks."""
import unittest
from unittest.mock import Mock

from support_triage.domain import ProviderUnavailableError, TicketRequest, TicketResult
from support_triage.service import TicketTriageService


class ServiceTests(unittest.TestCase):
    def test_success_calls_classifier_once_with_normalized_description(self):
        # TODO: arrange a fresh mock, act, and assert response and call arguments.
        raise NotImplementedError("TODO")

    def test_invalid_request_does_not_call_classifier(self):
        # TODO: assert ValueError and assert_not_called.
        raise NotImplementedError("TODO")

    def test_provider_unavailable_propagates(self):
        # TODO: configure side_effect and assert propagation and call count.
        raise NotImplementedError("TODO")

    def test_unexpected_error_propagates(self):
        # TODO: configure a distinct unexpected error and assert it propagates.
        raise NotImplementedError("TODO")

    def test_invalid_provider_category_is_rejected(self):
        # TODO: verify invalid string and non-string/unhashable return values.
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    unittest.main()
