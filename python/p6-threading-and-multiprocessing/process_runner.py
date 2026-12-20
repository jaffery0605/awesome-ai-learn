"""Shared Task 4 and supplied script runner for both submission formats."""
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing as mp
from pathlib import Path
import subprocess
import sys

from workers import cpu_work


def run_processes(jobs: list[dict], max_workers: int = 2) -> list[dict]:
    """Task 4: execute the supplied CPU worker in a process pool."""
    # TODO: validate max_workers, create a ProcessPoolExecutor using
    # mp.get_context("spawn"), execute cpu_work and preserve input order.
    # Allow failures to propagate. Shut the pool down with a context manager.
    raise NotImplementedError("TODO: Task 4")


def run_process_trial(jobs: list[dict], max_workers: int = 2) -> list[dict]:
    """Supplied bridge: run the shared exercise in a fresh Python interpreter."""
    command = [sys.executable, str(Path(__file__).resolve())]
    completed = subprocess.run(
        command,
        input=json.dumps({"jobs": jobs, "max_workers": max_workers}),
        text=True,
        capture_output=True,
        check=False,
        timeout=120,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or "Process runner failed")
    return json.loads(completed.stdout)


if __name__ == "__main__":
    mp.freeze_support()
    payload = json.load(sys.stdin)
    result = run_processes(payload["jobs"], payload["max_workers"])
    print(json.dumps(result))
