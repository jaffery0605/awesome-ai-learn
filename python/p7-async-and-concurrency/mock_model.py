"""Provided simulated model calls and instrumentation. Do not modify."""
import asyncio
import time


class SimulatedServiceError(RuntimeError):
    """Predictable mock service failure."""


def make_response(job: dict) -> dict:
    return {
        "request_id": job["request_id"],
        "response": f'RESOLVED: {job["prompt"]}',
    }


class MockAsyncModel:
    """One instance is used in one event loop; use a fresh instance for each trial."""

    def __init__(self):
        self.active = 0
        self.peak_active = 0
        self.started = []
        self.finished = []
        self.cancelled = []
        self.started_event = asyncio.Event()

    async def generate(self, job: dict) -> dict:
        request_id = job["request_id"]
        self.active += 1
        self.peak_active = max(self.peak_active, self.active)
        self.started.append(request_id)
        self.started_event.set()
        try:
            await asyncio.sleep(job["delay"])
            if job.get("fail", False):
                raise SimulatedServiceError(f"{request_id}: mock service unavailable")
            return make_response(job)
        except asyncio.CancelledError:
            self.cancelled.append(request_id)
            raise
        finally:
            self.active -= 1
            self.finished.append(request_id)


def blocking_generate(job: dict) -> dict:
    """Simulate a synchronous, blocking SDK call; not safe to call on the event loop."""
    time.sleep(job["delay"])
    if job.get("fail", False):
        raise SimulatedServiceError(f'{job["request_id"]}: mock service unavailable')
    return make_response(job)
