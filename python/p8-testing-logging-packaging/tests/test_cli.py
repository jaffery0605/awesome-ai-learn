"""Task 7 — smoke-test the CLI without shell or external services."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from support_triage.cli import main


class CLITests(unittest.TestCase):
    def test_valid_file_outputs_json_and_returns_zero(self):
        # TODO: create a temporary JSON file, capture stdout, call main([path]),
        # assert exit 0 and parse the expected JSON report.
        raise NotImplementedError("TODO")

    def test_malformed_file_returns_one_without_partial_json(self):
        # TODO: create an invalid JSON file, capture stdout, assert exit 1 and no report.
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    unittest.main()
