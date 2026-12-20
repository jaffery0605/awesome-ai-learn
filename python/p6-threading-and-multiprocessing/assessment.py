"""Section D — Practical assessment (40 marks). Complete each TODO."""

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter
import json
import threading

from workers import io_work, cpu_work, SimulatedServiceError
from process_runner import run_process_trial

DATA_PATH = Path(__file__).resolve().parent / "data" / "workloads.json"
with DATA_PATH.open(encoding="utf-8") as file:
    workloads = json.load(file)

io_jobs = workloads["io_jobs"]
failure_jobs = workloads["failure_jobs"]
cpu_jobs = workloads["cpu_jobs"]


# Task 1 — Sequential execution (4 marks)
# See README.md for the full task contract.
def run_sequential(worker: Callable, jobs: list[dict]) -> list[dict]:
    # TODO: call each worker sequentially and collect results.
    raise NotImplementedError("TODO")


# Task 2 — Thread pool execution (6 marks)
# See README.md for the full task contract.
def run_thread_pool(
    worker: Callable, jobs: list[dict], max_workers: int = 2
) -> list[dict]:
    # TODO: validate workers, run jobs with an executor, and collect results.
    raise NotImplementedError("TODO")


# Task 3 — Futures and isolated request failures (6 marks)
# See README.md for the full task contract.
def run_thread_report(jobs: list[dict], max_workers: int = 2) -> dict:
    # TODO: submit futures, track their job IDs and handle expected failures.
    raise NotImplementedError("TODO")


# Task 4 — Process pool execution (7 marks)
# Complete run_processes in process_runner.py (required for both formats).
# Use run_process_trial to invoke it from this script.


# Task 5 — Deliberately reproduce a race condition (6 marks)
# See README.md for the full task contract.
def demonstrate_race(increments: int = 10) -> int:
    # TODO: create shared counter, barrier and two workers.
    # TODO: start both, join both, return counter.
    raise NotImplementedError("TODO")


# Task 6 — Synchronize shared state with a lock (5 marks)
# See README.md for the full task contract.
def demonstrate_lock(increments: int = 10) -> int:
    # TODO: protect the shared counter with one lock.
    # TODO: start both threads, join both, return the counter.
    raise NotImplementedError("TODO")


# Task 7 — Benchmark and interpret (6 marks)
# See README.md for the full task contract.
def benchmark(
    io_jobs: list[dict], cpu_jobs: list[dict], max_workers: int = 2
) -> list[dict]:
    # TODO: run and time the five trials; validate result equivalence and compute metrics.
    raise NotImplementedError("TODO")


def main():
    # TODO: demonstrate correctness of each task; print benchmark rows
    # and record your observations in the selected review format.
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    main()
