"""Experiment guide. Run from the P10 directory after editable installation."""
import asyncio
import json
from pathlib import Path
from statistics import median
from time import perf_counter
import tracemalloc
from triage_capstone.pipeline import process
from triage_capstone.simulator import Classifier, Catalogue

data = Path("data")
tickets = data / "tickets.jsonl"
articles = json.loads((data / "articles.json").read_text(encoding="utf-8"))
expected = json.loads((data / "expected.json").read_text(encoding="utf-8"))


async def main():
    # TODO 1: inspect input lines and expected output.
    # TODO 2: run your package with injected dependencies.
    # TODO 3: verify outcomes, calls, cancellation and peak concurrency.
    # TODO 4: check catalogue calls using repeated categories.
    # TODO 5: demonstrate CLI output and logs separately.
    # TODO 6: run the tests and inspect failures.
    # TODO 7: repeat each benchmark three times with fresh dependencies.
    raise NotImplementedError("Add your experiments here")


if __name__ == "__main__":
    asyncio.run(main())
