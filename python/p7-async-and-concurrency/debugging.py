"""Section C — Debugging (20 marks).

Four independent exercises. Diagnosis: 2 marks, repair: 3 marks each.
Uncomment one asyncio.run call at a time in the script entry point.
"""
import asyncio
import time


# Exercise 1 — Blocking the event loop.
# Contract: delayed operation must yield control to other coroutines.
# Diagnosis:
# TODO: replace the blocking operation while keeping the requested delay.
async def delayed_message():
    time.sleep(0.08)
    print("message")


async def demo_blocking():
    async def heartbeat():
        for _ in range(3):
            print("tick")
            await asyncio.sleep(0.02)

    await asyncio.gather(delayed_message(), heartbeat())


# Exercise 2 — Coroutine never awaited.
# Contract: print the actual returned status, not a coroutine object.
# Diagnosis:
# TODO: repair the call site.
async def get_status():
    await asyncio.sleep(0)
    return "healthy"


async def demo_missing_await():
    status = get_status()
    print(status)


# Exercise 3 — Semaphore created separately by every task.
# Contract: no more than one active job across the entire invocation.
# Diagnosis:
# TODO: make all workers share the same semaphore.
async def demo_semaphore():
    active = 0
    peak = 0

    async def work():
        nonlocal active, peak
        semaphore = asyncio.Semaphore(1)
        async with semaphore:
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.05)
            active -= 1

    await asyncio.gather(work(), work(), work())
    print("peak:", peak)  # Must be 1.


# Exercise 4 — Cancellation silently swallowed.
# Contract: run cleanup and propagate cancellation to the awaiting caller.
# Diagnosis:
# TODO: correct the cancellation handler; retain the cleanup.
async def demo_swallowed_cancel():
    started = asyncio.Event()

    async def work():
        started.set()
        try:
            await asyncio.sleep(10)
        except asyncio.CancelledError:
            print("cancel signal received")
            return "success"
        finally:
            print("cleanup")

    task = asyncio.create_task(work())
    await started.wait()
    task.cancel()
    try:
        print(await task)
    except asyncio.CancelledError:
        print("caller observed cancellation")
    print("cancelled:", task.cancelled())  # Must be True.


if __name__ == "__main__":
    # asyncio.run(demo_blocking())
    # asyncio.run(demo_missing_await())
    # asyncio.run(demo_semaphore())
    # asyncio.run(demo_swallowed_cancel())
    pass
