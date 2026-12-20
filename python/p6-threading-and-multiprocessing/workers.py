"""Supplied deterministic workload simulations. Do not edit."""
from math import isqrt
import os
import threading
import time


class SimulatedServiceError(RuntimeError):
    """A predictable failure in a mock remote service."""

def io_work(job: dict) -> dict:
    """Simulate a blocking network call, without contacting any service."""
    time.sleep(job["delay"])
    if job.get("fail", False):
        raise SimulatedServiceError(f'{job["job_id"]}: mock service unavailable')
    return {
        "job_id": job["job_id"],
        "result": f'RESOLVED: {job["prompt"]}',
        "pid": os.getpid(),
        "thread_name": threading.current_thread().name,
    }

def cpu_work(job: dict) -> dict:
    """Count primes up to and including limit: artificial pure-Python CPU work."""
    limit = job["limit"]
    count = 0
    for n in range(2, limit + 1):
        for d in range(2, isqrt(n) + 1):
            if n % d == 0:
                break
        else:
            count += 1
    return {
        "job_id": job["job_id"],
        "result": count,
        "pid": os.getpid(),
        "thread_name": threading.current_thread().name,
    }
