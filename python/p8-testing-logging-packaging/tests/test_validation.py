"""Task 4 — implement every test. TODOs deliberately fail, not silently pass."""
import unittest

from support_triage.domain import TicketRequest
from support_triage.service import validate_ticket


class ValidationTests(unittest.TestCase):
    def test_valid_description_is_stripped(self):
        # TODO: assert expected output and original request unchanged.
        raise NotImplementedError("TODO")

    def test_malformed_ticket_ids(self):
        # TODO: use subTest and assertRaises for the invalid ID cases.
        raise NotImplementedError("TODO")

    def test_blank_and_non_string_descriptions(self):
        # TODO: use subTest to cover invalid descriptions.
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    unittest.main()
