"""Provided acceptance check. Add your own independent tests alongside this file."""
from pathlib import Path
import json
from unittest import IsolatedAsyncioTestCase
from triage_capstone.pipeline import process
from triage_capstone.simulator import Classifier, Catalogue

DATA = Path(__file__).resolve().parents[1] / "data"


class Acceptance(IsolatedAsyncioTestCase):
    async def test_sample(self):
        classifier = Classifier()
        catalogue = Catalogue(json.loads((DATA / "articles.json").read_text(encoding="utf-8")))
        result = await process(DATA / "tickets.jsonl", classifier, catalogue)
        expected = json.loads((DATA / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(result, expected)
        self.assertEqual(classifier.active, 0)
        self.assertLessEqual(classifier.peak, 2)
        self.assertEqual(dict(classifier.calls), {
            "INC001": 1, "INC002": 2, "INC003": 1, "INC004": 1,
            "INC005": 1, "INC006": 2, "INC007": 1,
        })
