"""Section D — Practical assessment (40 marks). Implement the TODOs."""

import asyncio
import json
import math
from pathlib import Path
from time import perf_counter

from mock_model import MockAsyncModel, SimulatedServiceError, blocking_generate

DATA_PATH = Path(__file__).resolve().parent / "data" / "requests.json"
with DATA_PATH.open(encoding="utf-8") as file:
    workload = json.load(file)

normal_jobs = workload["normal_jobs"]
failure_jobs = workload["failure_jobs"]
cancel_job = workload["cancel_job"]


# Task 1 — Sequential coroutines (4 marks)
# See README.md for full task requirements.
async def run_sequential(model: MockAsyncModel, jobs: list[dict]) -> list[dict]:
    # TODO: await each request sequentially and collect results.
    raise NotImplementedError("TODO")


# Task 2 — Concurrent execution with gather (5 marks)
# See README.md for full task requirements.
async def run_concurrent(model: MockAsyncModel, jobs: list[dict]) -> list[dict]:
    # TODO: gather model calls concurrently and return results.
    raise NotImplementedError("TODO")


# Task 3 — Bounded concurrency (6 marks)
# See README.md for full task requirements.
async def run_bounded(
    model: MockAsyncModel, jobs: list[dict], limit: int = 2
) -> list[dict]:
    # TODO: share one semaphore across calls and gather the results.
    raise NotImplementedError("TODO")


# Task 4 — Request timeouts and isolated failures (7 marks)
# See README.md for full task requirements.
async def run_protected(
    model: MockAsyncModel,
    jobs: list[dict],
    limit: int = 2,
    timeout: float = 0.25,
) -> list[dict]:
    # TODO: create a shared semaphore and per-call deadline.
    # TODO: handle expected errors per job and collect TaskGroup results in order.
    raise NotImplementedError("TODO")


# Task 5 — Explicit request cancellation (6 marks)
# See README.md for full task requirements.
async def cancel_inflight(model: MockAsyncModel, job: dict) -> dict:
    # TODO: start, synchronize, cancel, and await a child task.
    raise NotImplementedError("TODO")


# Task 6 — Blocking SDK integration (5 marks)
# See README.md for full task requirements.
async def run_blocking_offloaded(jobs: list[dict]) -> list[dict]:
    # TODO: offload blocking work and gather its results.
    raise NotImplementedError("TODO")


# Task 7 — Benchmark and interpret (7 marks)
# See README.md for full task requirements.
async def benchmark(jobs: list[dict], limit: int = 2) -> list[dict]:
    # TODO: measure four modes, verify output equality, and compute metrics.
    raise NotImplementedError("TODO")


async def main():
    # TODO: demonstrate the completed benchmark, protected batch, cancellation,
    # and blocking-call offloading. Record your measured observations.
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    asyncio.run(main())
